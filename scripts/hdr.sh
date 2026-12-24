#!/bin/sh
# usage: hdr.sh "Title (colours)" SLUG OPT_DECKS UPG_DECKS ROCK_DECKS
cat <<H
# $1 — Commander staples

> Source: EDHREC (edhrec.com/staples/$2, /lands/$2, /mana-rocks/$2), fetched 2026-12-10, default 2-year window.
> Only counts decks whose colour identity is exactly this one. Lands and mana rocks cover all brackets ($5 decks).
> Staples cover EDHREC's Optimized filter (the old bracket 4, now bracket 5; $3 decks) and Upgraded (the old bracket 3, now brackets 3–4; $4 decks). See [METHOD.md](../METHOD.md).
> Only the top ~10 of each EDHREC list shows a %. Later entries are listed in rank order.

H
