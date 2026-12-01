# Time Warp VI: Dust and Dollars (1929–1941)

11th Grade U.S. History · Unit 4, The Great Depression and the New Deal · one 50-minute period.

Live (six-lives edition): https://mrjorgensenshistory.github.io/Time-Warp-VI-Dust-and-Dollars/six/

The four-route build made on the PC lives on branch `master` and is served at the repo's main link. This branch (`main`) is the
six-route edition; its `docs/` folder is copied into `master`'s `six/` folder to publish it. Tracker sheet: "Tracker — Time Warp VI Dust and Dollars (Six Lives)".

Six real lives, first person, present tense. Students finish at least two routes and fill in the worksheet for one.
A shared timeline across the top of every route shows the other five lives moving while theirs does.

| Route | Page | Side |
|---|---|---|
| Caroline Henderson, Oklahoma panhandle | `docs/henderson.html` | The Dust |
| Florence Owens Thompson, Nipomo and the crop circuit | `docs/thompson.html` | The Dust |
| Ned Cobb, Tallapoosa County, Alabama | `docs/cobb.html` | The Dust |
| Walter Waters, the Bonus Army | `docs/waters.html` | The Dollars |
| Genora Johnson Dollinger, Flint sit-down strike | `docs/dollinger.html` | The Dollars |
| Frances Perkins, Washington | `docs/perkins.html` | The Dollars |

## Layout

- `content/<lane>_route.md` — **source of truth** for every route. Edit these, not the HTML.
- `tools/build.py` — turns the content files into `docs/*.html` and the hub. Run `python -I tools/build.py` after any edit.
  Also holds the shared timeline crossings (`EVENTS`), photo credits, and the tracker URL.
- `tools/template_route.html`, `tools/template_hub.html` — the engine.
- `docs/` — what GitHub Pages serves. `docs/assets/img` are Library of Congress public-domain photographs
  (fetched and trimmed by `tools/fetch_photos.py`); `docs/assets/sfx` are synthesized WAV sound effects (`tools/make_sfx.py`).
- `research/*-facts.md` — the fact-check behind each route, with sources. Anything the slides could not confirm is marked.
- `tracker/apps-script-template.gs` — documents the tracker payload. No redeploy needed; see the file header.
- `worksheet/` — the one-page worksheet, HTML and PDF.

## Content format

```
## slide_id | type | YYYY-MM | TITLE          type: intro story decision gameover reveal
when: April 14, 1935                           optional display date
bg: image_key                                  background photo (docs/assets/img/<key>.jpg)
img: image_key                                 side photo; the credit line is added automatically

One paragraph per revealed line. *Italics* mark the person's own recorded words.

-> [2] Button text | target_id                 [score] only on decision buttons: 2 best, 1 defensible, 0 game-over
```

Scoring is first-try only; a game-over sends the player back to the decision, not the route start.
The review slide (stacked timeline, decisions, score) is generated and posts to the tracker.

## Tracker

Posts to the existing ACE Game Tracker web app with the same payload as Time Warp V plus `score` (a percent).
The script files rows by game name into its own sheet for **Time Warp VI Dust and Dollars (Six Lives)**.
Period dropdown is **P4 / P5 / P6**.

## Deploy

Copy `docs/` into `master`'s `six/` folder and push `master`; Pages serves `master` root. Pages sends `Cache-Control: max-age=600`, so students need a hard refresh after an update.
