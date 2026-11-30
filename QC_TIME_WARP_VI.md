# QC Report — Time Warp VI: Dust and Dollars

**QC'd 2026-11-18**, same session as the build. Method: static graph check at build time + live play in the built-in browser over `http://127.0.0.1:8765` + automated render of every slide on every route + a real tracker post. Classroom slot: Wed 12/2/2026.

## Verdict
**All four routes pass. One open item for Michael: delete two test rows from the tracker sheet before class.** Push to GitHub Pages is pending (left to Michael by instruction).

## Static (build/build.py, runs on every build)
| Route | Slides | Decisions | Game-overs | Dead targets | Unreachable | Bad scene/cut/tick | Voice lint |
|---|---|---|---|---|---|---|---|
| henderson | 28 | 7 | 7 | 0 | 0 | 0 | clean |
| thompson | 27 | 7 | 3 | 0 | 0 | 0 | clean |
| waters | 29 | 7 | 9 | 0 | 0 | 0 | clean |
| perkins | 28 | 7 | 6 | 0 | 0 | 0 | clean |

Voice lint flags "imagine / it's like / just like / similar to / the lesson is / as you can see / historians believe" in any story line. Nothing flagged.

## Live (built-in browser)
- Hub: title → info → character select renders; four cards link to the four pages; shared-timeline strip on the hub reads lit ticks from `localStorage`.
- Clock-in modal: Period 4 / 5 / 6 dropdown, first, last, student ID; START disabled until all four are filled; identity persists on the device.
- Henderson route: intro (fast reveal, portrait), story slide (line-by-line reveal, scene art, key term), timeline tick lit with label flash (Black Tuesday), decision slide with shuffled buttons, wrong choice → GAME OVER cutscene (farm ledger, 0 bushels) → "Try Again (Back to Start)" returns to the same decision; restarts = 1; first pick recorded as not defensible.
- Automated render of every slide on all four routes: every slide has a scene photo, text lines and at least one button; every game-over has its cutscene photo. Zero console errors.
- Review slide: chronicle list, "6 / 7 first choices held up," restart count. End slide: "What really happened" + CHOOSE ANOTHER LIFE → `index.html?back=1`.
- Tracker: `navigator.sendBeacon` fired on the review slide with `{game:"Time Warp VI Dust and Dollars", period:"Period 4", firstName, lastName, studentId, status:"character_complete", score:86, restarts, timeSpent, path:"Caroline Henderson"}`. The sheet row for TEST / DELETE ME updated (Attempts 2, Completions 1, Restarts 2, Time 2:03, Last Played 2026-11-19T05:23Z).
- Shared timeline persists across routes: ticks lit on Henderson showed on the Perkins page in Henderson's color.

## Content checks against the Unit 4 Test (Version M)
Dust Bowl = drought + plowed-up grass (Henderson slides 1–2) · Hooverville term (Waters) · bank holiday = closed so examiners could find the sound banks (all four) · Social Security = pensions for the old + payments for the jobless (all four; exclusions stated) · Bonus Army = veterans camped in Washington for an early bonus (Waters) · "Okies" as a label put on migrants by others (Thompson) · war spending ended the Depression (every route's 1941 slide) · unemployment one in four in 1933 (Perkins) · Black Tuesday Oct 29, 1929 (timeline + Henderson).
The game never states the brief's underlying question about control; the end slides stay biographical.

## Notes (non-blocking)
- The tracker sheet's two existing test rows carry text scores (`12/14`, `14/14`) from an earlier test; the Apps Script's "keep best score" compares numbers, so those rows will never update their score. Delete them. Real students insert fresh rows with numeric percents.
- Pages are ~350 KB each; the three MP3s are referenced files (26 MB total), as in Time Warp V.
- Screenshots in the browser pane lag the CSS fades by a second or two; that is the capture, not the page.
- No lesson plans or decks were edited. Nothing was shared or emailed.

## QC after the 2026-11-29 rebuild (photos, memes, restart)
- `build/build.py`: 0 errors on all four routes (targets, reachability, ticks, cut keys, and now every photo file present).
- Asset check against the local server: 211 referenced files (65 photos, 4 cards, 34 GIFs) all return 200.
- Built pages pass `node --check` (a quoting bug in the first pass was caught this way and fixed).
- Browser pane: intro, decision, game-over and restart checked on Henderson; Perkins intro and the hub cards checked; game-over shows a GIF over
  the greyed decision photo and "Try Again (Back to Start)" returns to slide 0.
- Live check after push: see SUMMARY.md.

