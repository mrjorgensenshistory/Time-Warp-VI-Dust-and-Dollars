# SUMMARY — Time Warp VI: Dust and Dollars (built 2026-11-18)

**Slot:** Day 71, Wed 12/2/2026, 11th US History, Unit 4. **Repo:** `Time-Warp-VI-Dust-and-Dollars` (Pages from `main` / root).
**Governing spec:** `TIME_WARP_BUILD_SPEC.md`; content from the Drive brief *Unit 4 - Time Warp VI (Dust and Dollars) - BUILD BRIEF.md*.

## What was built
- `index.html` hub + `henderson.html`, `thompson.html`, `waters.html`, `perkins.html` (self-contained, CSS + inline SVG, offline).
- 28 / 27 / 29 / 28 slides per route; **7 decisions per route**; 7 / 3 / 9 / 6 comedic game-overs. Every game-over restarts the life from slide 0 (changed 2026-11-29; it originally returned to the decision).
- Shared growing timeline bar (1929–1941), persisted in `localStorage` so a second route shows the first route's ticks in that route's color. Hub shows it too.
- Five hard-coded crossings: July 28, 1932 (Anacostia burns), March 6, 1933 (bank holiday), Aug 14, 1935 (Social Security), March 1936 (the camera at Nipomo), 1941 (war orders ends every route).
- Stacking review slide ("My Chronicle"): the player's own decision log + score + restarts, then a "What really happened" end screen.
- Tracker: clock-in modal with **Period 4 / 5 / 6**, `navigator.sendBeacon` fired when the review slide opens (before the end screen); payload = name, period, student ID, route, score (percent), restarts, time, timestamp. Verified live: the existing test row in *Tracker — Time Warp VI Dust and Dollars (25-26)* updated.
- `Time Warp VI - Worksheet (short answer).pdf` (one page, four questions from the brief), also copied to `G:\My Drive\ACE\11th Grade\05 Great Depression & New Deal\Worksheets\`.
- `THEME_dust_and_dollars.md`, `content/*_route.md` (generated route source), `SOURCES.md`, `QC_TIME_WARP_VI.md`, `build/` generator.

## Choices made without asking (reasonable defaults)
1. **Tracker deployment reused, not redeployed.** The deployed ACE Game Tracker files any unmapped game name to its own spreadsheet; the game name `Time Warp VI Dust and Dollars` lands in the sheet that already exists. No Apps Script change was needed, so the "New version, never New deployment" rule never came up.
2. **Score is posted as a percent (0–100)**, not `X/N`. The Apps Script keeps a student's *best* score by numeric comparison, which only works with numbers. The two existing test rows have `12/14` and `14/14` text scores from an earlier test; delete those two rows before class (`Test Build` and `TEST DELETE ME`) so real students insert clean.
3. **Scoring rule:** a decision scores if the player's *first* pick was historically defensible. Both options score on soft decisions (the camera; the "Okie" remark; fight vs. bank the exclusions; stay vs. let the fields lie). Survival is not scored.
4. **Student ID kept in the clock-in modal** (as in Time Warp V) so the roster gate and Aeries export still work. Dropdown reads Period 4 / 5 / 6 only.
5. **sendBeacon means no roster-rejection alert.** Time Warp V used `fetch` and alerted a student whose ID the roster rejected. `sendBeacon` cannot read a response, so a rejected ID is dropped silently. Because the brief asked for `sendBeacon`, that is what ships; if you would rather have the alert back, it is a one-line change in `build/engine.py` (`postTracker`).
6. **No photographs or GIFs.** The brief says visuals are CSS and inline SVG; so game-over cutscenes are small animated SVG cards (a farm ledger reading 0 bushels, a steaming radiator, a "for sale: tires, quantity 0" card, a "NO BILL" stamp, a shrinking khaki shirt, an empty Cabinet chair, a newspaper read "from the couch").
7. **Anchor SFX are synthesized** with the Web Audio API (wind, bank doors, camera shutter, pen + stamp, factory whistle) so the site needs no extra files. The button click and game-over sting are Time Warp V's, embedded.
8. **Music:** `hub_theme.mp3` on the hub; `price.mp3` under Henderson, Thompson and Waters; `titans.mp3` under Perkins (the Washington room). Files are referenced, not base64-embedded, which keeps each route page ~350 KB instead of ~40 MB.
9. **A "show all ▸" button** (bottom right) reveals the whole slide at once, for re-reads and for the teacher demo. Line-by-line reveal still runs by default at 1.9 s per line.
10. **Thompson's coda runs to 1978 and 1983** (the reporter, the medical-fund letters) even though the timeline bar ends in 1941; the brief's "camera decision is the heart" needed the ending where she finally speaks. Her 1941 war-orders slide is still the shared crossing.
11. **The "camera: no" branch continues honestly:** she turns away, the photographer waits, she lets her hand drop, the pictures are taken. The record only says Lange "did not ask her name"; nothing documents a refusal.
12. **Waters' route states the eviction factually** (Hushka and Carlson shot by police; Army under MacArthur with Patton and Eisenhower; Hoover's two orders not to cross the bridge; the camp burned, cause unsettled; Hoover's July 29 statement quoted). Waters' later life is left at "faded out of public life" because his death details were not confirmed.
13. **Perkins' exclusions slide** states plainly that farm and household workers were left out at the Treasury's request with Southern committee chairs holding the votes, and that this fell on most Black and Mexican American workers. No moralizing line follows it.
14. **Henderson's husband is "Will"** (the brief and OHS use Will; Wikipedia gives Wilhelmine Eugene "Bill"). <!-- VERIFY --> noted in the route file.
15. **Nothing was posted, shared or emailed.** The worksheet PDF sits in your own Drive folder; the repo is local only (see below).

## Flagged `<!-- VERIFY -->` items (in `build/routes/*.py` headers)
- Waters: pre-march cannery job; exact WWI unit; the 1932 Khaki Shirts episode (from Dickson & Allen, stated as brief and abandoned).
- Thompson: later jobs after Modesto ("whatever pays").
- Henderson: "Will" vs "Bill."

## PUSHED 2026-11-29
Repo created (`mrjorgensenshistory/Time-Warp-VI-Dust-and-Dollars`, public, branch `master`), Pages enabled from master / root, build reported `built`, hub + henderson/thompson/waters/perkins all return 200 and load in a browser with no console errors. Live: https://mrjorgensenshistory.github.io/Time-Warp-VI-Dust-and-Dollars/

## Left for you
- **Push to GitHub** (not done, per your instruction). From the repo folder:
  ```
  gh repo create mrjorgensenshistory/Time-Warp-VI-Dust-and-Dollars --public --source=. --push
  ```
  then Settings → Pages → Deploy from branch → `main` / `/ (root)`. URL: https://mrjorgensenshistory.github.io/Time-Warp-VI-Dust-and-Dollars/
- Delete the two test rows in the tracker sheet before 12/2.
- The Day 71 lesson plan's PURPOSE line still describes "a CCC enrollee" as one of the four; the built routes are Henderson, Thompson, Waters, Perkins (as the brief specified). Lesson plans were not edited.

## REBUILT 2026-11-29 (evening): real photographs, meme game-overs, restart from the start
Michael's call after seeing it live: a failed choice must restart the life (otherwise kids guess their way through), the game-overs need the
rickroll / Terry Tate / Yzma / Bobby cutscenes of the earlier Time Warps, and every slide needs a real picture, at the quality of the
Civil War Time Warp. Done:
- **Every slide is a real period photograph** (full-bleed 1600x900, slow Ken Burns drift, light dark gradient so the text reads). 65 public-domain
  photos in `images/` from the Library of Congress FSA/OWI, Harris & Ewing and NARA collections, each picked for its beat (the "Federal men"
  slide is Rothstein's farmer raising a buried fence in Cimarron County; the Bonus Army scenes are the 1932 press photos of the march, Camp
  Marks, Waters drilling the men, the eviction and the fire; Perkins is at her Labor Department desk and behind FDR at the Social Security
  signing; Thompson's route uses Lange's Nipomo series). Per-slide `photo=` in `build/routes/*.py`; `images/CREDITS.md` lists every source.
  Hub cards and intro portraits are square crops of real photos (Migrant Mother, Waters in 1932, Perkins' Harris & Ewing portrait; Henderson
  has no public-domain portrait, so her card is Rothstein's farmer-and-sons dust-storm photo).
- **Game over = GIF meme centerpiece** (34 GIFs in `memes/`, nine families: rickroll, terrytate, yzma, bobby, trombone, facepalm, gameover,
  dust, broke). Each game-over's `cut` key maps to a family in `engine.CUTSCENES`; the engine picks a random GIF from that family every time,
  over a greyed-out copy of the decision's photo. Sources in `memes/MEMES.md`.
- **Game over restarts the life.** The button is now "Try Again (Back to Start)"; it clears the chronicle and renders slide 0. First picks
  are still remembered for the score, and restarts are still counted and sent to the tracker. The hub's rules text says so.
- Build check now also verifies every photo file exists. The SVG scene/cutscene code is gone from `build/engine.py`.
- Page size is unchanged (0.3 MB each; photos and GIFs are separate files, 38 MB + 71 MB in the repo). Pushed to `master`; Pages rebuilt.

**Live check 2026-11-29 (evening):** Pages build of commit 7c9b4e2 finished; hub, four routes, all 69 photos and 34 GIFs return 200 at https://mrjorgensenshistory.github.io/Time-Warp-VI-Dust-and-Dollars/ .

**2026-11-30 QC pass (click-walk agent + pane):** all targets/reachability/assets clean locally and live; buttons shuffle (correct answer landed first 16/30, 14/30, 8/30 across sampled decisions; the three decisions where it always came first are the both-good forks); every button visible and in view after the lines finish on a full Thompson walk. Fixes: the three story-branch choices that quietly cost score (t13 keep following the crops, t15 shut the door, p14 stay quiet) now count as good, since both roads were real; worksheet tally line reads "Number of times I hit GAME OVER and started my life over"; hub rules note that a few forks have no wrong road. Slides now activate on a timer instead of requestAnimationFrame so a background tab still renders.

**Live button QC 2026-11-30:** on the published pages, every decision was rendered 20 times and the correct button landed in each position (e.g. Henderson h10 10/10 left/right, Waters w3 5/7/8 across three); only the both-good forks always show a good button first, since every button there is good. Real DOM-click walks through the correct path reached the end slide on all four routes with every button block on and clickable.
