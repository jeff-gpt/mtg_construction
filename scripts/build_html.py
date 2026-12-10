#!/usr/bin/env python3
"""Render staples/{slug}.md as a page of card images (from Scryfall) at data/{slug}.html.

usage: python3 scripts/build_html.py esper [grixis ...]   (or: all)
Card image lookups are cached in data/.scryfall_cache.json, and the images themselves are
downloaded once into data/img/, so the pages work offline when served from data/.
Also writes data/index.html, linking every page.
Prices come from Card Kingdom's public price list (api.cardkingdom.com/api/v2/pricelist), saved to
data/ck/pricelist.json and refreshed when older than a day. Each card shows the cheapest near-mint,
non-foil, tournament-legal printing.
Needs a Python with working SSL certificates (on macOS, /usr/bin/python3).
"""
import html, json, pathlib, re, sys, time, unicodedata, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CACHE = DATA / ".scryfall_cache.json"
TAIL = re.compile(r"\s+(\d+(?:\.\d+)?%|#\d+)$")
PAREN = re.compile(r"\s+\(([^()]*)\)$")


def parse_item(raw):
    s = re.sub(r"^\d+\.\s+", "", raw.strip())
    caps = []
    while True:
        m = TAIL.search(s) or PAREN.search(s)
        if not m:
            break
        caps.insert(0, m.group(1))
        s = s[:m.start()]
    caps = [c for c in caps if c != "land"]
    return s.strip(), " ".join(caps)


def split_items(text):
    text = text.strip().rstrip(".")
    head, sep, tail = text.partition(" · then ")
    items = [parse_item(x) for x in head.split(" · ") if x.strip()]
    if sep:  # "then A, B, C" lists unranked rocks separated by commas
        items += [(n.strip(), "") for n in tail.split(", ") if n.strip()]
    return items


def parse(md):
    title, sub, sections = "", [], []
    sec = grp = None

    def new_sec(name):
        nonlocal sec, grp
        sec = {"title": name, "notes": [], "groups": []}
        sections.append(sec)
        grp = None

    def new_grp(label, note=""):
        nonlocal grp
        grp = {"label": label, "note": note, "cards": []}
        sec["groups"].append(grp)

    for line in md.splitlines():
        line = line.strip()
        if not line or line.startswith("<!--"):
            continue
        if line.startswith("# "):
            title = line[2:]
        elif line.startswith("> "):
            sub.append(line[2:])
        elif line.startswith("## ") or line.startswith("### "):
            new_sec(line.lstrip("#").strip())
        elif m := re.match(r"^-?\s*\*\*(.+?)\*\*\s*(\([^)]*\))?\s*:\s*(.*)$", line):
            label, note, rest = m.group(1), (m.group(2) or "").strip("()"), m.group(3)
            if rest and " · " not in rest and not re.search(r"\d+%|#\d+", rest) and rest.endswith("."):
                sec["notes"].append(f"{label}: {rest}")
                continue
            new_grp(label, note)
            grp["cards"] += split_items(rest)
        elif line.startswith("Then:"):
            grp["cards"] += split_items(line[5:])
        elif line.startswith("- ") and " — " in line:
            name, _, cap = line[2:].partition(" — ")
            if not grp or grp["label"] != "Core":
                new_grp("Core")
            grp["cards"].append((name.replace(" (land)", ""), cap))
        else:
            sec["notes"].append(line.strip("_"))
    return title, sub, sections


def scryfall(names):
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    todo = sorted(n for n in names if n not in cache)
    for i in range(0, len(todo), 75):
        batch = todo[i:i + 75]
        # Scryfall matches double-faced cards by their front face.
        body = json.dumps({"identifiers": [{"name": n.split(" // ")[0]} for n in batch]}).encode()
        req = urllib.request.Request("https://api.scryfall.com/cards/collection", data=body, headers={
            "Content-Type": "application/json", "Accept": "application/json", "User-Agent": "mtg-staples-page/1.0"})
        data = json.load(urllib.request.urlopen(req))
        for c in data["data"]:
            uris = c.get("image_uris") or c["card_faces"][0]["image_uris"]
            entry = {"img": uris["normal"], "url": c["scryfall_uri"]}
            for n in [c["name"]] + [f["name"] for f in c.get("card_faces", [])]:
                cache[n] = entry
        for n in batch:
            front = n.split(" // ")[0]
            if n not in cache and front in cache:
                cache[n] = cache[front]
        for nf in data.get("not_found", []):
            print("not found on Scryfall:", nf.get("name"), file=sys.stderr)
        time.sleep(0.2)
    CACHE.write_text(json.dumps(cache, indent=0, sort_keys=True))
    return cache


IMG = DATA / "img"


def local_img(url):
    """Download a Scryfall image once into data/img/ and return its path relative to data/."""
    name = url.split("?")[0].rsplit("/", 1)[-1]
    path = IMG / name
    if not path.exists():
        IMG.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(url, headers={"User-Agent": "mtg-staples-page/1.0"})
        path.write_bytes(urllib.request.urlopen(req).read())
        time.sleep(0.1)  # stay well under Scryfall's rate limit
    return f"img/{name}"


CK_FILE = DATA / "ck" / "pricelist.json"
CK_URL = "https://api.cardkingdom.com/api/v2/pricelist"
# Printings that are not legal to play (or not single cards).
CK_SKIP = re.compile(r"Collectors Ed|30th Anniversary|World Championship|Art Series|Oversize|Token|Playtest|Not Tournament Legal", re.I)


def norm(name):
    return unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower().strip()


def ck_prices():
    if not CK_FILE.exists() or time.time() - CK_FILE.stat().st_mtime > 86400:
        CK_FILE.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(CK_URL, headers={"User-Agent": "mtg-staples-page/1.0"})
        CK_FILE.write_bytes(urllib.request.urlopen(req).read())
    raw = json.loads(CK_FILE.read_text())
    base, best, foil = raw["meta"]["base_url"], {}, {}
    for e in raw["data"]:
        if CK_SKIP.search(e["edition"]) or CK_SKIP.search(e["variation"]):
            continue
        price = float(e["condition_values"].get("nm_price") or e["price_retail"] or 0)
        if price <= 0:
            continue
        k, d = norm(e["name"]), (best if e["is_foil"] == "false" else foil)
        if k not in d or price < d[k]["price"]:
            d[k] = {"price": price, "url": base + e["url"], "in_stock": e["qty_retail"] > 0,
                    "edition": e["edition"] + (" (foil only)" if d is foil else "")}
    for k, v in foil.items():  # cards printed only in foil
        best.setdefault(k, v)
    return best, raw["meta"]["created_at"]


def ck_lookup(prices, name):
    for k in (name, name.split(" // ")[0]):
        if norm(k) in prices:
            return prices[norm(k)]
    return None


def money(x):
    return f"${x:,.2f}" if x < 100 else f"${x:,.0f}"


CSS = """
:root { --bg:#f6f5f2; --ink:#1d1f24; --muted:#6b6f78; --line:#e4e2dc; }
@media (prefers-color-scheme: dark) { :root { --bg:#15161a; --ink:#ecebe7; --muted:#9a9ea8; --line:#2e3038; } }
body { margin:0; background:var(--bg); color:var(--ink); font:15px/1.5 -apple-system,system-ui,sans-serif; }
main { max-width:1100px; margin:0 auto; padding:20px 12px 60px; }
h1 { margin:0 0 6px; font-size:28px; }
nav { position:sticky; top:0; background:var(--bg); padding:8px 0; border-bottom:1px solid var(--line);
      display:flex; gap:6px; overflow-x:auto; white-space:nowrap; z-index:1; }
nav a { color:var(--ink); text-decoration:none; font-size:13px; border:1px solid var(--line); border-radius:999px; padding:2px 10px; }
.sub, .note { color:var(--muted); font-size:13px; margin:0 0 8px; }
section { margin:28px 0 0; }
h2 { margin:8px 0 4px; font-size:22px; scroll-margin-top:50px; }
h3 { margin:18px 0 8px; font-size:15px; }
h3 small { color:var(--muted); font-weight:400; }
.grid { display:grid; grid-template-columns:repeat(auto-fill,minmax(140px,1fr)); gap:14px 10px; }
figure { margin:0; }
img, .missing { width:100%; aspect-ratio:488/680; border-radius:4.75%/3.5%; display:block; box-shadow:0 1px 4px rgba(0,0,0,.25); }
.missing { display:flex; align-items:center; justify-content:center; text-align:center; background:var(--line); padding:8px; box-sizing:border-box; font-size:13px; }
figcaption { font-size:12px; color:var(--muted); text-align:center; margin-top:4px; font-variant-numeric:tabular-nums; }
figcaption b { color:var(--ink); font-weight:500; display:block; }
figcaption a.ck { color:#0a7d4f; text-decoration:none; font-weight:600; }
@media (prefers-color-scheme: dark) { figcaption a.ck { color:#5fd3a0; } }
footer { color:var(--muted); font-size:12px; margin-top:36px; }
"""


def render(slug):
    md = (ROOT / "staples" / f"{slug}.md").read_text()
    title, sub, sections = parse(md)
    cards = scryfall({n for s in sections for g in s["groups"] for n, _ in g["cards"]})
    prices, ck_date = ck_prices()
    e = html.escape

    def card(n, cap):
        c = cards.get(n)
        img = (f'<img loading="lazy" src="{e(local_img(c["img"]))}" alt="{e(n)}">' if c else f'<div class="missing">{e(n)}</div>')
        link = e(c["url"]) if c else "#"
        p = ck_lookup(prices, n)
        price = (f'<a class="ck" href="{e(p["url"])}" target="_blank" rel="noopener" title="{e(p["edition"])}">'
                 f'CK {money(p["price"])}{"" if p["in_stock"] else " (out of stock)"}</a>') if p else "CK —"
        if not p:
            print(f"no Card Kingdom price: {n}", file=sys.stderr)
        return (f'<figure><a href="{link}" target="_blank" rel="noopener">{img}</a>'
                f'<figcaption>{"<b>" + e(cap) + "</b>" if cap else ""}{price}</figcaption></figure>')

    def total(group):
        found = [ck_lookup(prices, n) for n, _ in group]
        return sum(p["price"] for p in found if p)

    body, nav = [], ['<a href="index.html">← All colours</a>']
    for i, s in enumerate(sections):
        nav.append(f'<a href="#s{i}">{e(s["title"])}</a>')
        body.append(f'<section><h2 id="s{i}">{e(s["title"])}</h2>')
        body += [f'<p class="note">{e(n)}</p>' for n in s["notes"]]
        for g in s["groups"]:
            note = f' <small>{e(g["note"])}</small>' if g["note"] else ""
            note += f' <small>· about {money(total(g["cards"]))} for all</small>' 
            body.append(f'<h3>{e(g["label"])}{note}</h3><div class="grid">'
                        + "".join(card(n, c) for n, c in g["cards"]) + "</div>")
        body.append("</section>")

    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><style>{CSS}</style></head><body><main>
<h1>{e(title)}</h1>
{''.join(f'<p class="sub">{e(x)}</p>' for x in sub)}
<p class="sub">Prices: Card Kingdom retail, price list of {e(ck_date)}. Each card shows the cheapest near-mint, non-foil, tournament-legal printing (hover or tap the price for the edition). Section totals add up one copy of each card.</p>
<nav>{''.join(nav)}</nav>
{''.join(body)}
<footer>Card images from Scryfall, saved locally. Card data and images © Wizards of the Coast. Tap a card to open it on Scryfall.</footer>
</main></body></html>"""
    DATA.mkdir(exist_ok=True)
    out = DATA / f"{slug}.html"
    out.write_text(page)
    print(f"wrote {out}")


GROUPS = [
    ("Colourless", ["colorless"]),
    ("Mono-colour", ["mono-white", "mono-blue", "mono-black", "mono-red", "mono-green"]),
    ("Allied pairs", ["azorius", "dimir", "rakdos", "gruul", "selesnya"]),
    ("Enemy pairs", ["orzhov", "izzet", "golgari", "boros", "simic"]),
    ("Shards", ["bant", "esper", "grixis", "jund", "naya"]),
    ("Wedges", ["abzan", "jeskai", "sultai", "mardu", "temur"]),
    ("Four-colour", ["yore-tiller", "glint-eye", "dune-brood", "ink-treader", "witch-maw"]),
    ("Five-colour", ["five-color"]),
]
PIP = {"W": "#e9e1c4", "U": "#2f6db5", "B": "#3b3540", "R": "#d0453a", "G": "#2f8a4f", "C": "#b9b4ab"}


def render_index():
    e = html.escape
    rows = []
    for label, slugs in GROUPS:
        links = []
        for slug in slugs:
            title = (ROOT / "staples" / f"{slug}.md").read_text().splitlines()[0][2:]
            name, colours = re.match(r"(.*?) \((\w+)[,)]", title).groups()
            pips = "".join(f'<i style="background:{PIP[c]}"></i>' for c in colours)
            links.append(f'<a href="{slug}.html"><span class="pips">{pips}</span>{e(name)}</a>')
        rows.append(f"<h2>{e(label)}</h2><div class=\"ids\">{''.join(links)}</div>")
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Commander staples by colour identity</title><style>{CSS}
.ids {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(170px,1fr)); gap:8px; }}
.ids a {{ display:flex; align-items:center; gap:8px; padding:10px 12px; border:1px solid var(--line);
         border-radius:10px; color:var(--ink); text-decoration:none; }}
.pips {{ display:inline-flex; gap:2px; }}
.pips i {{ width:14px; height:14px; border-radius:50%; border:1px solid rgba(0,0,0,.2); }}
</style></head><body><main>
<h1>Commander staples by colour identity</h1>
<p class="sub">Each page shows the manabase (EDHREC data plus a price-insensitive version), the Upgraded/Optimized staples and the cEDH staples, with card images and Card Kingdom prices.</p>
{''.join(rows)}
</main></body></html>"""
    (DATA / "index.html").write_text(page)
    print(f"wrote {DATA / 'index.html'}")


if __name__ == "__main__":
    slugs = sys.argv[1:] or ["esper"]
    if slugs == ["all"]:
        slugs = sorted(p.stem for p in (ROOT / "staples").glob("*.md"))
    for slug in slugs:
        render(slug)
    render_index()
