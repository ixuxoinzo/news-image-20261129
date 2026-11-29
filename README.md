# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/ixuxoinzo/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/ixuxoinzo/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

The World in One Day — Sunday 29 November 2026: a single broadsheet image summing up the day's world news (40 stories, 13 front-page cards with flat vector scenes, a 13-pin world map, a KPI strip, a timeline and a date-check box). Drawn, not photographed. All stories verified against 29 November 2026 reporting (Reuters, AP, BBC, NYT, Al Jazeera, The Hindu, The Guardian, VTV — see RESEARCH.md).

`draw29.py` draws `entry.png` (Pillow, deterministic, no network). `main.ts` writes it to `/output/entry.png` (Node 22, stdlib only, no network).

Revised 29 Nov 2026 (~15:00 WIB): a second-pass date audit caught four misdated items in the first draft — the lead story (US strike on the Pacific Archer, 26 Nov), the Durov iPhone warning (27 Nov), the Noah's Ark wood dating (22 Nov) and the Newton Emerald Tablet (not a news event) — and replaced them with verified 29 Nov stories (Spain election as lead, Black Friday record, France recession, Mike Love, Victoria). See RESEARCH.md, "Audit" section.

## Verification

How each of the 40 stories was dated and checked for 29 November 2026:

- **The day rule.** A story belongs on this page only if it happened
  on 29 Nov 2026, or a major outlet first reported it on 29 Nov.
  Anything dated 28 Nov — even by a few hours — is 28 Nov's news
  and was kept off the page. The image says so itself: the
  date-check box lists five 28 Nov stories that were deliberately
  excluded, so the reader sees the cut being made rather than
  having to take it on trust.
- **Named sources.** Every card carries its outlet (Reuters, AP,
  BBC, NYT, Al Jazeera, The Hindu, The Guardian, VTV, wire
  services). Where a claim comes from one side it is attributed
  inside the deck — "Russia says ...", "the coalition says ..." —
  instead of being printed as settled fact.
- **Near misses kept out.** Five stories that read like 29 Nov news
  were checked and excluded on purpose: the Kunar school blast, the
  Taiwan local elections, Netanyahu's rotation offer, the California
  5.0 quake (all 28 Nov), and the US strike on the Pacific Archer
  (26 Nov, announced 27 Nov). They are printed on the image in the
  date-check box, with the dates that disqualify them.
- **Audit corrections.** The second-pass audit (29 Nov ~15:00 WIB)
  replaced four misdated first-draft items: the Pacific Archer
  strike (26 Nov, not 29 Nov), the Durov iPhone warning (27 Nov),
  the Noah's Ark wood dating (22 Nov), and the Newton Emerald
  Tablet (catalogued for centuries, not a news event). The new lead
  is the Spain snap election; the other replacements are the Black
  Friday record, the France recession, Mike Love's death, and
  Labor's defeat in Victoria. Full detail in RESEARCH.md, "Audit".
- **Build checks.** `python3 draw29.py` run twice gives byte-identical
  output; `entry.png` is 1024x1024, 168,715 bytes, inside the gate
  (max 1 MiB, max 1024x1024); `main.ts` reproduces the same bytes
  at `/output/entry.png`. The LATE UPDATE strip above the timeline
  names the audit on the image itself, so the verification claim
  travels with the picture rather than living only in this file.
