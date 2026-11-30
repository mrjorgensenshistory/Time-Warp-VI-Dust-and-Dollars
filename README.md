# Time Warp VI — Dust and Dollars (1929–1939)

Branching first-person history game for 11th Grade U.S. History, Unit 4 (The Great Depression and the New Deal). Day 71, Wed 12/2/2026.
Live: https://mrjorgensenshistory.github.io/Time-Warp-VI-Dust-and-Dollars/ (GitHub Pages, `main` / root).

- `index.html` — hub / character select (shows the shared timeline lit so far on this device)
- `henderson.html`, `thompson.html`, `waters.html`, `perkins.html` — one route page per real person (real public-domain photographs in `images/`, meme GIFs in `memes/`)
- `hub_theme.mp3`, `price.mp3`, `titans.mp3` — reused from Time Warp V
- `Time Warp VI - Worksheet (short answer).pdf` — one per student, four questions
- `content/*_route.md` — slide-by-slide route source (generated)
- `build/` — generator: `python build/build.py` rebuilds every page from `build/routes/*.py` + `build/engine.py`; `python build/worksheet.py` rebuilds the PDF
- `THEME_dust_and_dollars.md`, `SOURCES.md`, `SUMMARY.md`, `QC_TIME_WARP_VI.md`

Tracker: posts to the ACE Game Tracker web app as game `Time Warp VI Dust and Dollars` → sheet "Tracker — Time Warp VI Dust and Dollars (25-26)".
Period dropdown is P4 / P5 / P6. Reset a device: DevTools console → `ACETracker.clearIdentity()` (clock-in) or `ACETracker.clearTimeline()` (shared timeline).
