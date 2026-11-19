# THEME — Time Warp VI: Dust and Dollars (1929–1939)

**Course / slot:** 11th Grade U.S. History · Unit 4 (Topic 5, The Great Depression and the New Deal) · Day 71, Wed 12/2/2026 · one 60-minute period.
**Governing spec:** `Claude Built\Time Warps\TIME_WARP_BUILD_SPEC.md` (wins on any conflict). Content deltas from the Drive brief *Unit 4 - Time Warp VI (Dust and Dollars) - BUILD BRIEF.md*.
**Repo / deploy:** `Time-Warp-VI-Dust-and-Dollars`, GitHub Pages from `main` / root → `https://mrjorgensenshistory.github.io/Time-Warp-VI-Dust-and-Dollars/`
**Architecture:** copies Time-Warp-V-Gilded-Age: `index.html` hub + one self-contained page per route (`henderson.html`, `thompson.html`, `waters.html`, `perkins.html`). Visuals are CSS and inline SVG only. Music reuses V's three MP3s (`hub_theme.mp3`, `price.mp3`, `titans.mp3`). Fully offline.

## Essential question (teacher-side only — never stated in the game)
The Depression hit everyone. It did not hit everyone the same way, and it did not leave everyone the same amount of choice. Whose life did you hold, and how much of it did you actually steer?
The shared timeline bar and the stacking review slide carry the point without saying it.

## Voice rules (from the spec, restated)
- Strict first person, present tense. "I am standing in the doorway." Never "Florence stood."
- No Brain Snacks, no meta-analogies, no narrator summary, no "imagine."
- Dialogue for real people only from their recorded words (letters, interviews, speeches, memoirs). Anything not confirmed carries a `<!-- VERIFY -->` comment in the route source.
- ~70% straight history / ~30% comedy, and the comedy lives only in game-over cutscenes.
- Reading level ~2 grades below nominal: short lines, plain words.
- Thompson's narration never calls her an "Okie." The word is spoken only by other people in the story, as it was.
- The Bonus Army eviction is stated factually: serving soldiers cleared out veterans. No editorial.
- Social Security's farm and domestic exclusions are stated plainly as a fact of the law.

## Mood (frame only, never in slide text)
Bleached photo-grey, dust tan, bank-ledger green, Capitol marble. Period voice. Music: V's beds (hub theme on the hub; `price.mp3` under Henderson, Thompson and Waters; `titans.mp3` under Perkins). Game-over bed: music pauses, V's retro game-over sting plays.

## The four routes (all real people)
| Route | File | Side | Years | Control over own life |
|---|---|---|---|---|
| Caroline Henderson, Eva, Oklahoma panhandle | henderson.html | the ones who stayed | 1931–1941 | some — stays by choice, but the land decides the rest |
| Florence Owens Thompson, California crop camps | thompson.html | the migrant labor system | 1931–1941 (+1978 coda) | least — one real choice (the camera), and even that is taken from her |
| Walter W. Waters, Bonus Expeditionary Force | waters.html | the veterans | 1932 (+1936 coda) | some — holds a camp together; Congress and the Army decide the rest |
| Frances Perkins, Secretary of Labor | perkins.html | the room where it gets written | 1933–1941 | most — but even she must trade away coverage to pass anything |

## Hard-coded crossings on the shared timeline (all four routes light these)
| When | Event | Lit by |
|---|---|---|
| Summer 1932 | The Bonus Army camp at Anacostia burns (July 28) | Waters' route; visible dim from Henderson's planting decision |
| March 1933 | The bank holiday (March 6–13) hits all four in the same week | every route |
| August 1935 | Social Security Act signed (Aug 14) | Perkins' route; visible from the other three |
| March 1936 | The camera at Nipomo | Thompson's route; visible from the other three |
| 1941 | War orders arrive; every route ends here | every route |
The timeline persists in `localStorage` (`tw6_timeline`) so a student who plays a second route sees the first route's ticks still lit.

## Anchor SFX (synthesized in-page with WebAudio — no files, fully offline)
1. **Black blizzard** — low filtered wind swell (Henderson storms; Black Sunday).
2. **Bank doors** — heavy thud + bolt (March 1933 bank holiday, all routes).
3. **Camera shutter** — click-clack (Nipomo, March 1936).
4. **Pen on paper** — scratch + stamp (Aug 14, 1935 signing).
5. **Factory whistle** — rising steam-whistle tone (1941 war orders, end of every route).
Plus V's reused button click and game-over sting.

## Scoring (posted to tracker)
Score = decisions where the player's **first** choice was historically defensible on the evidence the character had ÷ total decisions on the route, shown as X/N on the review slide and posted as a percent. Survival is not scored; game-overs return the player to the decision, not the route start.

## Tracker
Game name `Time Warp VI Dust and Dollars` → the existing ACE Game Tracker web app files it to the existing sheet **"Tracker — Time Warp VI Dust and Dollars (25-26)"**. Clock-in modal: **Period 4 / Period 5 / Period 6**, first, last, student ID. Payload (name, period, route, score, restarts, time, timestamp) is sent with `navigator.sendBeacon` when the review slide opens, before the end screen. Deployment URL unchanged (same `/exec` as Time Warp V). If the Apps Script is ever redeployed: Manage deployments → pencil → New version. Never "New deployment."

## Standards (teacher-side only)
CASSUSH 11.6.2, 11.6.3 · CCSS RH.11-12.3, RH.11-12.7.

## QC anchors (from the Unit 4 Test, Version M)
Dust Bowl = drought + plowed-up grass · Hooverville · relief/recovery/reform · "Okies" from Oklahoma and nearby states · Social Security = pensions for the elderly + payments for the jobless · Bonus Army = veterans camped in Washington demanding an early bonus · bank holiday closed the banks so inspectors could find the sound ones · WWII spending ended the Depression · unemployment peak 1933 (24.9%) · Black Tuesday Oct 29, 1929.
