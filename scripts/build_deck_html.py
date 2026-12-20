#!/usr/bin/env python3
"""Render a decklist (decks/*.txt) as a page of card images at data/deck-<name>.html.

usage: /usr/bin/python3 scripts/build_deck_html.py decks/yshtola-b4-v1.2.txt

Reuses the staples pages' Scryfall image cache and Card Kingdom prices (build_html.py),
the deck checker's card data (deck_check.py) and the Archidekt converter (to_archidekt.py).
The page has an "Export to Archidekt" button: it copies the list in Archidekt's import
format and opens Archidekt's new-deck page, where it can be pasted into Import.
"""
import html, json, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_html as B
import deck_check as D
import to_archidekt as A

CSS_EXTRA = """
.top { display:flex; gap:20px; align-items:flex-start; flex-wrap:wrap; margin:10px 0 14px; }
.top .cmdr { width:230px; flex:none; }
.stats { flex:1; min-width:240px; }
.stats table { border-collapse:collapse; font-size:14px; font-variant-numeric:tabular-nums; }
.stats td { padding:2px 14px 2px 0; border-bottom:1px solid var(--line); }
.stats td:first-child { color:var(--muted); }
.btns { display:flex; gap:8px; flex-wrap:wrap; margin:14px 0 6px; }
button { font:inherit; font-size:14px; padding:8px 14px; border-radius:8px; border:1px solid var(--line);
         background:var(--bg); color:var(--ink); cursor:pointer; }
button.primary { background:#1f6feb; border-color:#1f6feb; color:#fff; font-weight:600; }
#msg { font-size:13px; color:var(--muted); min-height:1.4em; }
textarea { width:100%; height:180px; font:12px ui-monospace,monospace; background:var(--bg); color:var(--ink);
           border:1px solid var(--line); border-radius:6px; display:none; }
figure { position:relative; }
.gc { position:absolute; top:6px; right:6px; background:#c2410c; color:#fff; font-size:10px; font-weight:700;
      padding:1px 5px; border-radius:4px; letter-spacing:.03em; }
.qty { position:absolute; top:6px; left:6px; background:rgba(0,0,0,.75); color:#fff; font-size:12px; font-weight:700;
       padding:1px 6px; border-radius:4px; }
"""

JS = """
const LIST = document.getElementById('list').value;
const msg = t => document.getElementById('msg').textContent = t;
async function copyList() {
  try { await navigator.clipboard.writeText(LIST); return true; }
  catch (e) {
    const ta = document.getElementById('list'); ta.style.display = 'block'; ta.select();
    try { if (document.execCommand('copy')) return true; } catch (e2) {}
    return false;
  }
}
document.getElementById('archidekt').onclick = async () => {
  const ok = await copyList();
  msg(ok ? 'Copied. In Archidekt: Import, paste, then Import.' : 'Could not copy automatically: copy the list below, then Import in Archidekt.');
  window.open('https://archidekt.com/new-deck', '_blank', 'noopener');
};
document.getElementById('copy').onclick = async () => msg(await copyList() ? 'Copied in Archidekt format.' : 'Select the list below and copy it.');
document.getElementById('show').onclick = () => {
  const ta = document.getElementById('list'); ta.style.display = ta.style.display === 'block' ? 'none' : 'block';
};
document.getElementById('dl').onclick = () => {
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([LIST], {type: 'text/plain'}));
  a.download = document.body.dataset.name + '.archidekt.txt'; a.click();
};
"""


def main(path):
    path = pathlib.Path(path)
    name = path.stem
    rows = D.parse(path)                       # (section, qty, card)
    names = {c for _, _, c in rows}
    info = D.fetch(names)
    imgs = B.scryfall(names)
    prices, ck_date = B.ck_prices()
    e = html.escape

    sections, order = {}, []
    for sec, qty, card in rows:
        if sec not in sections:
            sections[sec] = []
            order.append(sec)
        sections[sec].append((qty, card))
    commander = sections.get("Commander", [(1, "")])[0][1]

    def price(n):
        p = B.ck_lookup(prices, n)
        return p["price"] if p else 0

    total_cards = sum(q for _, q, _ in rows)
    nonland = [(q, c) for _, q, c in rows if "Land" not in info.get(c, {}).get("type", "") and c != commander]
    avg_mv = sum(info[c]["cmc"] * q for q, c in nonland) / max(1, sum(q for q, _ in nonland))
    lands = sum(q for _, q, c in rows if "Land" in info.get(c, {}).get("type", ""))
    gcs = sorted(c for c in names if c in D.GC)
    cost = sum(price(c) * q for _, q, c in rows)

    def card(qty, n, big=False):
        c = imgs.get(n)
        img = (f'<img loading="lazy" src="{e(B.local_img(c["img"]))}" alt="{e(n)}">' if c
               else f'<div class="missing">{e(n)}</div>')
        link = e(c["url"]) if c else "#"
        p = B.ck_lookup(prices, n)
        cap = (f'<a class="ck" href="{e(p["url"])}" target="_blank" rel="noopener" title="{e(p["edition"])}">'
               f'CK {B.money(p["price"])}</a>') if p else "CK —"
        badges = ('<span class="gc" title="Game Changer">GC</span>' if n in D.GC else "") + \
                 (f'<span class="qty">×{qty}</span>' if qty > 1 else "")
        return (f'<figure{" class=cmdr" if big else ""}><a href="{link}" target="_blank" rel="noopener">{img}</a>{badges}'
                f'<figcaption><b>{e(n)}</b>{cap}</figcaption></figure>')

    nav, body = [], []
    for i, sec in enumerate(order):
        if sec == "Commander":
            continue
        cards = sections[sec]
        n = sum(q for q, _ in cards)
        nav.append(f'<a href="#s{i}">{e(sec.split(":")[0])} ({n})</a>')
        sub = sum(price(c) * q for q, c in cards)
        body.append(f'<section><h2 id="s{i}">{e(sec)} <small class="sub">{n} cards · about {B.money(sub)}</small></h2>'
                    f'<div class="grid">{"".join(card(q, c) for q, c in cards)}</div></section>')

    title = f"{commander} — {name}"
    notes = path.with_suffix(".md")
    stats = [("Cards", total_cards), ("Lands", lands), ("Average MV (non-land)", f"{avg_mv:.2f}"),
             ("Game Changers", len(gcs)), ("Card Kingdom total", f"about {B.money(cost)}"), ("Prices from", ck_date)]
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><style>{B.CSS}{CSS_EXTRA}</style></head><body data-name="{e(name)}"><main>
<h1>{e(commander)}</h1>
<p class="sub">Deck {e(name)}{f" · notes in decks/{e(notes.name)}" if notes.exists() else ""}</p>
<div class="top">{card(1, commander, big=True)}
<div class="stats"><table>{"".join(f"<tr><td>{e(k)}</td><td>{e(str(v))}</td></tr>" for k, v in stats)}</table>
<div class="btns"><button class="primary" id="archidekt">Export to Archidekt</button>
<button id="copy">Copy list</button><button id="dl">Download .txt</button><button id="show">Show list</button></div>
<div id="msg"></div></div></div>
<textarea id="list" readonly>{e(A.convert(path))}</textarea>
<nav>{"".join(nav)}</nav>
{"".join(body)}
<footer>Card images from Scryfall, saved locally. Card data and images © Wizards of the Coast. Tap a card to open it on Scryfall; tap a price for Card Kingdom. GC marks a Game Changer.</footer>
</main><script>{JS}</script></body></html>"""
    out = B.DATA / f"deck-{name}.html"
    out.write_text(page)
    print(f"wrote {out}")


if __name__ == "__main__":
    for p in sys.argv[1:]:
        main(p)
