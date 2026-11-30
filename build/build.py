# -*- coding: utf-8 -*-
"""Build Time Warp VI: generates index.html + one page per route + content/*.md from build/routes/*.py.
Run:  python build/build.py   (from the repo root)"""
import os, sys, json, importlib, re
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import engine

ASSETS = os.path.join(HERE, "assets")
sounds = json.load(open(os.path.join(ASSETS, "v_button_sounds.json")))
font_uri = open(os.path.join(ASSETS, "bangers_font.txt")).read().strip()

ROUTES = ["henderson", "thompson", "waters", "perkins"]

def check(route, slides):
    ids = {s["id"] for s in slides}
    errs = []
    for s in slides:
        for b in s.get("buttons", []):
            t = b["target"]
            if t in ("HOME", "BACK"): continue
            if t not in ids: errs.append(f"{route}: {s['id']} -> missing target {t}")
        if s.get("tick") and s["tick"] not in {e[0] for e in engine.TIMELINE}: errs.append(f"{route}: {s['id']} bad tick {s['tick']}")
        if s.get("scene") and s["scene"] not in engine.SCENES: errs.append(f"{route}: {s['id']} bad scene {s['scene']}")
        if s.get("cut") and s["cut"] not in engine.CUTSCENES: errs.append(f"{route}: {s['id']} bad cut {s['cut']}")
        ph = s.get("photo") or engine.SCENES.get(s.get("scene") or "dark")
        if s["type"] != "gameover" and not os.path.exists(os.path.join(ROOT, "images", ph)): errs.append(f"{route}: {s['id']} missing photo images/{ph}")
    # reachability
    seen, stack = set(), [slides[0]["id"]]
    while stack:
        i = stack.pop()
        if i in seen: continue
        seen.add(i)
        s = next(x for x in slides if x["id"] == i)
        for b in s.get("buttons", []):
            t = b["target"]
            if t == "BACK": t = slides[0]["id"]
            if t and t not in ("HOME",) and t not in seen: stack.append(t)
    for i in ids - seen: errs.append(f"{route}: unreachable slide {i}")
    # voice lint
    bad = re.compile(r"\b(imagine|it's like|just like|similar to|the lesson is|as you can see|historians believe)\b", re.I)
    for s in slides:
        for l in s.get("lines", []) + ([s["fact"]] if s.get("fact") else []):
            if bad.search(l) and s["type"] != "gameover": errs.append(f"{route}: voice lint {s['id']}: {l[:60]}")
    dec = [s for s in slides if s["type"] == "decision"]
    go = [s for s in slides if s["type"] == "gameover"]
    story = [s for s in slides if s["type"] not in ("gameover",)]
    print(f"  {route}: {len(story)} story/decision slides, {len(dec)} decisions, {len(go)} game-overs, {len(slides)} total")
    return errs

def content_md(route, slides):
    out = [f"# {route['name']} — route source (generated from build/routes/{route['id']}.py)", "",
           f"**Side:** {route['role']} · **Years:** {route['years']} · **Music:** {route['music']}", "",
           "Voice rule: strict first person, present tense. Quoted words (q / em) are the person's recorded words.", ""]
    for s in slides:
        out.append(f"## {s['id']} — {s.get('title','')} ({s['type']})")
        if s.get("year"): out.append(f"**When:** {s['year']}")
        out.append(f"**Photo:** images/{s.get('photo') or engine.SCENES.get(s.get('scene') or 'dark')}" + (f" · **Game-over meme family:** {engine.CUTSCENES.get(s['cut'])}" if s.get('cut') else ""))
        if s.get("sfx"): out.append(f"**Anchor SFX:** {s['sfx']}")
        if s.get("tick"): out.append(f"**Timeline bar:** lights `{s['tick']}`")
        for l in s.get("lines", []): out.append(f"> {re.sub('<[^>]+>','',l)}")
        if s.get("fact"): out.append(f"> _{re.sub('<[^>]+>','',s['fact'])}_")
        if s.get("terms"): out.append("**KEY TERMS:** " + "; ".join(f"**{a}** — {b}" for a, b in s["terms"]))
        if s.get("buttons"):
            out.append("**Buttons:** " + " / ".join(f"[{b['text']} → {b['target']}{' ✓' if b.get('good') else ''}]" for b in s["buttons"]))
        out.append("")
    return "\n".join(out)

def hub(routes):
    cards = ""
    for r in routes:
        cards += f'''      <a href="{r['id']}.html" class="card" style="--c:{r['color']}">
        <div class="frame"><div class="photo">{r['portrait'] if r['portrait'].startswith('<') else '<img src="images/'+r['portrait']+'" alt="">'}</div>
          <div class="name">{r['name'].upper()}</div>
          <div class="role">{r['role']}</div>
          <div class="yrs">{r['years']}</div></div>
      </a>\n'''
    return f'''<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Time Warp VI: Dust and Dollars</title>
<style>
@font-face {{ font-family:'Bangers'; src:url({font_uri}) format('truetype'); font-display:swap; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html,body {{ width:100%; min-height:100%; background:#0b0907; font-family:'Bangers','Arial Black',Impact,sans-serif; overflow-x:hidden; }}
.screen {{ display:none; min-height:100vh; width:100%; position:relative; }}
.screen.active {{ display:flex; flex-direction:column; align-items:center; justify-content:center; padding:4vh 3vw; }}
.bg {{ position:fixed; inset:0; z-index:0; background:linear-gradient(160deg, rgba(26,18,6,.82) 0%, rgba(11,9,7,.86) 55%, rgba(5,4,3,.92) 100%), url(images/fleeing_dust_1936.jpg) center/cover no-repeat; }}
body.title .bg {{ background:linear-gradient(180deg, rgba(11,9,7,.25), rgba(11,9,7,.6)), url(images/fleeing_dust_1936.jpg) center/cover no-repeat; filter:sepia(.3) contrast(1.05); }}
body.title .dust {{ display:none; }}
.bg::after {{ content:''; position:fixed; inset:0; background-image:repeating-linear-gradient(90deg, rgba(217,164,65,.035) 0 2px, transparent 2px 60px); }}
.dust {{ position:fixed; inset:0; z-index:1; pointer-events:none; opacity:.35; }}
.dust svg {{ width:100%; height:100%; }}
.dust .drift {{ animation:drift 22s linear infinite; }} .dust .d1 {{ animation-duration:31s; animation-direction:reverse; }} .dust .d2 {{ animation-duration:40s; }}
@keyframes drift {{ 0%{{transform:translateX(-160px)}} 100%{{transform:translateX(160px)}} }}
.wrap {{ position:relative; z-index:2; text-align:center; width:100%; max-width:1200px; }}
h1 {{ font-size:clamp(2.6rem,8vw,5.5rem); color:#D9A441; letter-spacing:3px; text-shadow:0 0 26px rgba(217,164,65,.45), 3px 3px 0 #5a3d0a; line-height:1; }}
h2 {{ font-size:clamp(1.2rem,3.5vw,2.4rem); color:#f2e8d5; letter-spacing:4px; margin-top:0.4vh; }}
.tag {{ font-family:Georgia,serif; font-style:italic; color:#bfa878; font-size:clamp(.85rem,1.6vw,1.05rem); margin:2.4vh auto 0; max-width:680px; line-height:1.6; }}
.tag b {{ color:#D9A441; font-style:normal; }}
.btn {{ display:inline-block; font-family:'Bangers',sans-serif; cursor:pointer; text-decoration:none; background:linear-gradient(#D9A441,#b07f22); color:#2a1c04; border:none; border-radius:6px; padding:1.9vh 6vw; font-size:clamp(1.3rem,3vw,2rem); letter-spacing:2px; margin:3.2vh 1vw 0; box-shadow:0 6px 0 #6b4c1a, 0 10px 22px rgba(0,0,0,.5); transition:transform .12s, box-shadow .12s; }}
.btn:hover {{ transform:translateY(-3px); box-shadow:0 9px 0 #6b4c1a,0 14px 30px rgba(217,164,65,.35); }}
.infobox {{ background:linear-gradient(160deg,#241c0a,#12100a); border:4px solid #D9A441; border-radius:12px; padding:4vh 5vw; max-width:840px; margin:0 auto; color:#f0e6cd; font-family:Georgia,serif; font-size:clamp(1rem,2vw,1.3rem); line-height:1.75; text-align:left; box-shadow:inset 0 0 0 2px #6b4c1a; }}
.title-screen {{ font-family:'Bangers'; color:#D9A441; font-size:clamp(1.6rem,4vw,2.6rem); letter-spacing:2px; margin-bottom:3vh; }}
.cards {{ display:flex; flex-wrap:wrap; gap:2.2vw; justify-content:center; margin-top:2vh; }}
.card {{ width:clamp(170px,21vw,250px); text-decoration:none; }}
.frame {{ border:5px solid var(--c); border-radius:12px; background:linear-gradient(160deg,#241c0a,#0d0a04); padding:12px 12px 14px; box-shadow:inset 0 0 0 2px #3a2a16, 0 8px 22px rgba(0,0,0,.6); transition:transform .16s, box-shadow .16s; }}
.card:hover .frame {{ transform:translateY(-7px); box-shadow:inset 0 0 0 2px var(--c), 0 16px 34px rgba(0,0,0,.6); }}
.photo {{ width:100%; aspect-ratio:1/1; display:block; }}
.photo svg,.photo img {{ width:100%; height:100%; object-fit:cover; border-radius:6px; display:block; filter:sepia(.25) contrast(1.05); }}
.name {{ font-family:'Bangers'; color:var(--c); font-size:clamp(1rem,1.9vw,1.3rem); letter-spacing:1px; margin-top:10px; line-height:1.05; }}
.role {{ font-family:Georgia,serif; font-style:italic; color:#bfa878; font-size:clamp(.62rem,1.05vw,.78rem); margin-top:4px; line-height:1.4; }}
.yrs {{ font-family:Arial,sans-serif; color:#8a7a5a; font-size:.7rem; letter-spacing:2px; margin-top:6px; }}
.back {{ position:fixed; top:14px; left:16px; z-index:5; font-family:'Bangers'; color:#D9A441; background:rgba(0,0,0,.5); border:2px solid #6b4c1a; border-radius:6px; padding:6px 16px; cursor:pointer; font-size:1rem; letter-spacing:1px; }}
.credit {{ position:fixed; bottom:6px; left:0; width:100%; text-align:center; font-family:Arial; font-size:.72rem; color:#6b5c3a; z-index:5; }}
.fs {{ position:fixed; top:14px; right:16px; z-index:5; font-family:Arial; color:#8a7a52; background:rgba(0,0,0,.4); border:1px solid #5a4d2f; border-radius:5px; padding:5px 10px; cursor:pointer; font-size:.78rem; }}
.tl {{ margin:3vh auto 0; max-width:900px; font-family:Arial,sans-serif; color:#8a7a5a; font-size:.78rem; letter-spacing:1px; }}
.tl .rail {{ height:3px; background:#5a4630; position:relative; margin:14px 0 6px; }}
.tl .rail i {{ position:absolute; top:-6px; width:6px; height:15px; border-radius:2px; transform:translateX(-50%); background:#3a2e1e; border:1px solid #5a4630; }}
.tl .rail i.lit {{ background:var(--tc); box-shadow:0 0 8px var(--tc); border-color:#000; }}
.tl .yrs2 {{ display:flex; justify-content:space-between; }}
</style></head>
<body class="title">
<div class="bg"></div>
<div class="dust"><svg viewBox="0 0 1600 900" preserveAspectRatio="none">{engine._dust(6, "#8a6a3a", ".5")}</svg></div>
<div class="credit">Time Warp VI &mdash; 11th Grade U.S. History &middot; For educational use only.</div>
<button class="fs" onclick="tf()">&#x26F6; Fullscreen</button>

<div class="screen active" id="s0"><div class="wrap">
  <h1>TIME WARP VI</h1>
  <h2>DUST AND DOLLARS &middot; 1929&ndash;1939</h2>
  <p class="tag">The Depression hit everyone. It did not hit everyone the same way.<br>
    Live one of four real lives. Make the choices they faced, with what they knew at the time.<br>
    <b>The right choice is always what REALLY happened.</b></p>
  <button class="btn" onclick="show('s1')">Click Here to Play</button>
</div></div>

<div class="screen" id="s1"><div class="wrap">
  <div class="infobox">October 1929: the stock market breaks. By 1933 one worker in four has no job, the banks are closed, and the sky over the Plains has turned black.<br><br>
    You will live as a real person from those years. Read each scene. Make the choices they faced. Choose what they really did, and the story goes on. Choose wrong, and it is <b>GAME OVER</b> &mdash; back to the start of that life. Read carefully. Guessing costs you the whole road. (A few forks have no wrong road: both things really happened.)<br><br>
    Every life you play lights up the same <b>timeline</b> at the bottom of the screen. Watch what the other three are doing while you decide.<br><br>
    <b>Finish the route your teacher assigns. Fill in your worksheet as you go. Finishers may play another.</b></div>
  <button class="btn" onclick="show('s2')">Choose a Life</button>
</div></div>

<div class="screen" id="s2"><button class="back" onclick="show('s1')">&#8592; Back</button><div class="wrap">
  <div class="title-screen">WHO WILL YOU BE?</div>
  <div class="cards">
{cards}  </div>
  <div class="tl" id="hubtl"></div>
</div></div>

<audio id="m-hub" loop preload="auto"><source src="hub_theme.mp3" type="audio/mpeg"></audio>
<script>
var TIMELINE={json.dumps(engine.TIMELINE, ensure_ascii=False)}, RC={json.dumps(engine.ROUTE_COLORS)};
function pct(y){{ return (y-1929)/(1941.8-1929)*100; }}
function hubTL(){{ var lit={{}}; try{{ lit=JSON.parse(localStorage.getItem('tw6_timeline'))||{{}}; }}catch(e){{}}
  var n=Object.keys(lit).length; var h='<div>THE SHARED TIMELINE &middot; '+(n?n+' moments lit so far on this device':'nothing lit yet &mdash; your first life starts it')+'</div><div class="rail">';
  TIMELINE.forEach(function(e){{ var by=lit[e[0]]; h+='<i class="'+(by?'lit':'')+'" style="left:'+pct(e[1])+'%;--tc:'+(RC[by]||RC.all)+'" title="'+e[2]+'"></i>'; }});
  h+='</div><div class="yrs2"><span>1929</span><span>1931</span><span>1933</span><span>1935</span><span>1937</span><span>1939</span><span>1941</span></div>';
  document.getElementById('hubtl').innerHTML=h; }}
function play(){{ var a=document.getElementById('m-hub'); if(a){{ a.volume=0.3; a.play().catch(function(){{}}); }} }}
function show(id){{ document.body.classList.toggle('title', id==='s0'); document.querySelectorAll('.screen').forEach(function(s){{ s.classList.remove('active'); }}); document.getElementById(id).classList.add('active'); window.scrollTo(0,0); if(id==='s2') hubTL(); play(); }}
function tf(){{ if(!document.fullscreenElement) document.documentElement.requestFullscreen(); else document.exitFullscreen(); }}
document.addEventListener('keydown', function(e){{ if(e.key==='f'||e.key==='F') tf(); }});
document.addEventListener('click', function(){{ play(); }}, {{once:true}});
var params=new URLSearchParams(location.search); if(params.get('back')==='1') show('s2');
</script>
</body></html>
'''

def main():
    allerrs, routes = [], []
    print("Building Time Warp VI")
    for name in ROUTES:
        mod = importlib.import_module(f"routes.{name}")
        route, slides = mod.ROUTE, mod.SLIDES
        allerrs += check(name, slides)
        html = engine.make_route_page(route, slides, sounds, font_uri)
        open(os.path.join(ROOT, f"{name}.html"), "w", encoding="utf-8").write(html)
        open(os.path.join(ROOT, "content", f"{name}_route.md"), "w", encoding="utf-8").write(content_md(route, slides))
        routes.append(route)
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(hub(routes))
    if allerrs:
        print("ERRORS:"); [print("  ", e) for e in allerrs]; sys.exit(1)
    print("OK: index.html + 4 route pages + content/*.md written")

if __name__ == "__main__":
    main()
