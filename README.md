# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/ixuxoinzo/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/ixuxoinzo/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

The World in One Day — Sunday 29 November 2026: a single broadsheet image summing up the day's world news (40 stories, 13 front-page cards with flat vector scenes, a 13-pin world map, a KPI strip, a timeline and a date-check box). Drawn, not photographed. All stories verified against 29 November 2026 reporting (Reuters, AP, BBC, NYT, Al Jazeera, The Hindu, The Guardian, VTV — see RESEARCH.md).

`draw29.py` draws `entry.png` (Pillow, deterministic, no network). `main.ts` writes it to `/output/entry.png` (Node 22, stdlib only, no network).

Revised 29 Nov 2026 (~15:00 WIB): a second-pass date audit caught four misdated items in the first draft — the lead story (US strike on the Pacific Archer, 26 Nov), the Durov iPhone warning (27 Nov), the Noah's Ark wood dating (22 Nov) and the Newton Emerald Tablet (not a news event) — and replaced them with verified 29 Nov stories (Spain election as lead, Black Friday record, France recession, Mike Love, Victoria). See RESEARCH.md, "Audit" section.
