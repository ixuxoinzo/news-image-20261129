# BUILD NOTES — news-image-20261129 (revised 29 Nov 2026 ~15:00 WIB)

## What this entry is
"THE WORLD IN ONE DAY" — Sunday 29 November 2026. A 1024x1024
broadsheet drawn with Pillow (`draw29.py`, deterministic, no
network): masthead + date, KPI strip, 13 front-page cards with flat
vector scenes, a 13-pin world map, a date-check box, a 27-item
"also on 29 November" list (40 stories total), a timeline and a
sources footer. `main.ts` (Node 22, stdlib only) copies `entry.png`
to `/output/entry.png` and re-checks the gate limits itself.

## History of this build
- v1 was built by an earlier session at 00:05 UTC on 29 Nov 2026
  (just after the competition opened), with 40 stories.
- This session (~07:46–08:00 UTC / 14:46–15:00 WIB) AUDITED v1
  story by story against live 29 Nov reporting and REVISED it
  (see RESEARCH.md, "Audit" section). All changes were made with
  write/edit calls in this session (`draw29.py`, `RESEARCH.md`,
  `README.md`); nothing was generated via shell heredocs or copied
  in from another entry.

## Audit findings (the reason for the revision)
Four v1 items were misdated — the junk news aggregators that
re-list old stories under "Sun November 29" were the trap:
1. LEAD "US stops second ship in Iran blockade" — the strike on
   the M/V Pacific Archer happened Thu 26 Nov, announced Fri 27 Nov
   (WSJ, Reuters 28 Nov). Replaced as lead by the Spain election.
2. "Durov warns outdated iPhones face mass hacking" — Durov's post
   was 27 Nov, reported 28 Nov. Replaced by Mike Love's death.
3. "Noah's Ark wood dated to 4,300 years ago" — announced 22 Nov
   (Fox News). Replaced by the France recession.
4. "Newton's handwritten Emerald Tablet found at Cambridge" —
   Keynes MS 28 has been catalogued for centuries; not a news
   event. Replaced by Labor's defeat in Victoria.
Four more front-page cards were swapped for better-verified 29 Nov
stories: record drone night over Ukraine (1,246 downed, Russia
says), Black Friday record $13.1bn, Google halting its Belgian AI
data centre (BBC), nine nations urging a Palestine vote, the Houthi
missile at Riyadh intercepted, Tirana protests, China–Taiwan.
The "74 lashes" KPI and the Iran-blockade timeline line were
removed with the items they came from.

## Judge targeted
- Judge model: z-ai/glm-5.3-flash (OpenRouter), per kit RULES.txt.
  The judge has no news feed and is not told the contest date, so
  the image itself names the day in the masthead ("SUNDAY • 29
  NOVEMBER 2026") and in the footer.
- Criteria in order: (1) one day's news, naming that day — masthead
  date + date-check box proving 28 Nov stories were excluded;
  (2) selection and breadth — 40 stories across Europe, Asia,
  Middle East, Americas, Oceania; politics, war, economy, tech,
  science, sport, culture; (3) it reads — 13 cards each with a
  picture, a bold headline and a 2-line plain deck; claims
  attributed where they come from one side ("Russia says ...",
  "the coalition says ..."); (4) faithful — no hype, rumour items
  removed, casualty figures at the low corroborated end
  ("at least ..."); (5) craft — one clear composition, flat vector
  art only (no garbled AI imagery), headlines 13–16 px bold at
  1024 px wide.

## Verification (this session)
- `python3 draw29.py` run twice: byte-identical output
  (sha256 d5796c58fb3b0519dfb9a38e72258c87944d4b0c83925f86ed7631d150c6203e).
- `entry.png`: 1024x1024, RGB, 168,715 bytes — inside the gate
  (max 1 MiB, max 1024x1024).
- `MAKEFUN_OUTPUT_DIR=/tmp/out-test node main.ts`: wrote
  entry.png, byte-identical to the repo copy.
- Image viewed after the revision: layout clean, all 13 cards,
  map pins, KPI strip (6.7 / 2-0 / 50 / 13.1 / 1246), date-check
  box and ALSO list render correctly; no overlap or clipping.
- The draw script's `scene_ship` and `scene_sea` functions are now
  unused (their cards were replaced); harmless dead code, kept so
  the diff stays small.

## Files (repo source dir)
- `~/workspace/makefun/news-image-20261129/`
  - `entry.png` — final image (sha256 d5796c58...)
  - `draw29.py` — the drawing program (Pillow)
  - `main.ts` — entrypoint (copies entry.png to /output)
  - `README.md` — badges + description + revision note
  - `RESEARCH.md` — all 40 stories with sources + audit section
  - `LICENSE` — MIT (from the kit starter)
  - `BUILD-NOTES.md` — this file
- Kit (for reference only, not part of the repo):
  `~/workspace/makefun/news-image-20261129-kit/`

## Status / what is left for the parent
- NOT submitted. No GitHub repo created by this session; the local
  `.git` directory exists (init 00:03 UTC 29 Nov) but has NO commits
  yet — the parent must create the GitHub repo (created after the
  competition opened 2026-11-29T00:00:00Z), commit, bundle the
  transcripts (this session + the v1 session) and submit before the
  deadline 1 Dec 2026 00:00 WIB.
- Subagent session id: 459f0614-f02c-4cff-ba4d-b29245cfae86.
  Transcript/usage rows for this subagent still need attaching by
  the top-level agent at bundle time (per the kit rules for Muse
  subagents).
- Residual risks, stated plainly: (a) a handful of lower-list items
  (e.g. #14–29 wire items, the DART/Hera card, the Pant card) rest
  on single-outlet or aggregator sourcing and could not each be
  re-verified in this session — the four demonstrably wrong items
  and the lead were the ones fixed; (b) the Davis Cup semi and the
  Pant record were played/posted on Sat 28 Nov but first reported
  by major outlets on Sun 29 Nov, which the rules allow
  ("first reported on 29 November"), and the image does not claim
  they happened on Sunday; (c) at ~300 px wide the 10 px ALSO list
  is not legible, but the 13 card headlines/decks carry the day's
  news at that size, and "detail for its own sake does not count".
