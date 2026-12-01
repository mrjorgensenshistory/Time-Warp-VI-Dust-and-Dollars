# -*- coding: utf-8 -*-
"""Time Warp VI engine template. build.py pours route data into this."""
import json

TRACKER_URL = "https://script.google.com/macros/s/AKfycbyFnWe7mqg6A7qcUdN_XYwHeWA7nOY8RpXK7dYl779fp4AKNMfBdc1jAr8tBYLRPolzyg/exec"
GAME_NAME = "Time Warp VI Dust and Dollars"

# Shared timeline: id, fractional year, short label, owner route id ('all' = crossing)
TIMELINE = [
    ("1929-crash",    1929.83, "Oct 29, 1929 · Black Tuesday",                    "all"),
    ("1931-cleo",     1931.50, "1931 · Thompson: husband dies of TB",             "thompson"),
    ("1932-dust",     1932.05, "Jan 1932 · First black blizzards",                "henderson"),
    ("1932-portland", 1932.36, "May 11, 1932 · Bonus Army leaves Portland",        "waters"),
    ("1932-senate",   1932.46, "June 17, 1932 · Senate kills the bonus bill",      "waters"),
    ("1932-anacostia",1932.57, "July 28, 1932 · Anacostia camp burns",             "all"),
    ("1932-election", 1932.85, "Nov 1932 · Roosevelt elected",                     "all"),
    ("1933-perkins",  1933.17, "Mar 4, 1933 · Perkins sworn in",                   "perkins"),
    ("1933-bank",     1933.18, "Mar 6, 1933 · Bank holiday",                       "all"),
    ("1933-aaa",      1933.37, "May 1933 · Farm Act: wheat allotments",            "henderson"),
    ("1934-ces",      1934.49, "June 1934 · Committee on Economic Security",       "perkins"),
    ("1935-sunday",   1935.28, "Apr 14, 1935 · Black Sunday",                      "henderson"),
    ("1935-ssa",      1935.62, "Aug 14, 1935 · Social Security signed",            "all"),
    ("1936-bonus",    1936.07, "Jan 1936 · Bonus paid over veto",                  "waters"),
    ("1936-camera",   1936.18, "Mar 1936 · The camera at Nipomo",                  "all"),
    ("1936-atlantic", 1936.37, "May 1936 · Henderson's letters in The Atlantic",   "henderson"),
    ("1937-court",    1937.40, "May 24, 1937 · Court upholds Social Security",     "perkins"),
    ("1939-war",      1939.67, "Sept 1939 · War in Europe",                        "all"),
    ("1941-orders",   1941.45, "1941 · War orders arrive",                         "all"),
]
ROUTE_COLORS = {"henderson": "#D9A441", "thompson": "#8FB3A9", "waters": "#B0A08C", "perkins": "#6FA3D8", "all": "#F2E8D5"}

# ------------------------------------------------------------------ real photographs (Library of Congress, public domain)
# scene key -> default photo file in images/ (per-slide `photo=` overrides it). Credits in images/CREDITS.md.
SCENES = {
 "plains":   "fleeing_dust_1936.jpg",
 "wheat":    "combine_montana_1941.jpg",
 "blizzard": "dust_damage_1936.jpg",
 "bank":     "bank_closed_police_1933.jpg",
 "kitchen":  "kitchen_warner_ok_1939.jpg",
 "field":    "farmer_fence_1936.jpg",
 "radio":    "radio_family_1939.jpg",
 "roadside": "refugees_roadside_1936.jpg",
 "factory":  "gm_defense_plant_1941.jpg",
 "tent":     "nipomo_family_1936.jpg",
 "street":   "unemployed_street.jpg",
 "trailer":  "trailer_camp_1941.jpg",
 "train":    "bonus_train.jpg",
 "capitol":  "bonus_capitol.jpg",
 "camp":     "bonus_camp.jpg",
 "fire":     "bonus_fire.jpg",
 "dark":     "bonus_fire.jpg",
 "office":   "perkins_desk.jpg",
 "court":    "supreme_court_1935.jpg",
}

def _dust(n=7, color="#b78a4a", op=".55"):
    out = ""
    for i in range(n):
        cx = 200 + i * 230; cy = 520 - (i % 3) * 60; r = 260 + (i % 4) * 40
        out += f'<ellipse class="drift d{i%3}" cx="{cx}" cy="{cy}" rx="{r}" ry="{r//2}" fill="{color}" opacity="{op}"/>'
    return out

SCENE_CSS = """
.scene{background:#0b0907 center center/cover no-repeat;animation:kb 28s ease-in-out infinite alternate}
@keyframes kb{from{transform:scale(1)}to{transform:scale(1.07)}}
"""

# ------------------------------------------------------------------ game-over cutscenes (meme GIFs in memes/, rotated at random)
# cut key (from the routes) -> meme family. MEMES lists the files of each family; the engine picks one at random every time.
CUTSCENES = {
 "ledger": "broke", "pride": "bobby", "wind": "dust", "blank": "facepalm", "cash": "broke",
 "suitcases": "yzma", "radiator": "terrytate", "notires": "facepalm",
 "paper": "rickroll", "brawl": "terrytate", "mob": "bobby", "shirt": "yzma",
 "chair": "rickroll", "stamp": "facepalm", "gavel": "gameover", "clock": "trombone", "steps": "bobby",
}
import os as _os
def meme_pool():
    root = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), "memes")
    pool = {}
    for f in sorted(_os.listdir(root)):
        if f.lower().endswith(".gif"):
            pool.setdefault(f.rsplit("_", 1)[0], []).append("memes/" + f)
    return pool

ENGINE_CSS = r"""
*{margin:0;padding:0;box-sizing:border-box}
html,body{height:100%;background:#0b0907;color:#f2e8d5;font-family:Georgia,'Times New Roman',serif;overflow:hidden}
#game{position:fixed;inset:0 0 64px 0;overflow:hidden}
.slide{position:absolute;inset:0;display:none;opacity:0;transition:opacity .6s ease}
.slide.active{display:block;opacity:1}
.scene{position:absolute;inset:0;z-index:0}
.scene::after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.15),rgba(0,0,0,.45))}
.content{position:relative;z-index:2;height:100%;display:flex;flex-direction:column;padding:3vh 4vw 0}
.year{font-family:'Bangers','Arial Black',Impact,sans-serif;letter-spacing:2px;font-size:clamp(1rem,1.6vw,1.3rem);color:var(--c);text-shadow:0 2px 6px #000}
.title{font-family:'Bangers','Arial Black',Impact,sans-serif;font-size:clamp(1.6rem,3.6vw,3rem);letter-spacing:2px;color:#f2e8d5;text-shadow:2px 2px 0 #000,0 0 18px rgba(0,0,0,.6);margin:.4vh 0 1.4vh;line-height:1}
.box{background:rgba(14,10,6,.8);border-left:6px solid var(--c);border-radius:0 10px 10px 0;padding:2.2vh 2.4vw;max-width:62%;font-size:clamp(1rem,1.75vw,1.35rem);line-height:1.55}
.line{margin-bottom:.7em;opacity:0;transform:translateY(8px);transition:opacity .5s,transform .5s}
.line.on{opacity:1;transform:none}
.line em{color:#f6d78a;font-style:italic}
.line q{quotes:'\201C' '\201D';color:#f6d78a}
.terms{margin-top:1.2vh;font-size:.82em;color:#cdbf9e;border-top:1px dashed rgba(255,255,255,.25);padding-top:.8vh}
.terms b{color:var(--c);font-family:Arial,sans-serif;letter-spacing:1px}
.buttons{position:absolute;left:0;right:0;bottom:2.5vh;display:flex;gap:1.4vw;justify-content:center;flex-wrap:wrap;padding:0 3vw;z-index:3;opacity:0;pointer-events:none;transition:opacity .6s}
.buttons.on{opacity:1;pointer-events:auto}
.btn{background:rgba(242,232,213,.93);color:#1a120a;border:3px solid var(--c);border-radius:8px;padding:1.4vh 2.2vw;font-family:'Arial Black',Arial,sans-serif;font-size:clamp(.78rem,1.25vw,1.05rem);cursor:pointer;min-width:14vw;max-width:30vw;text-align:center;transition:transform .15s,box-shadow .15s}
.skip{position:fixed;right:1vw;bottom:72px;z-index:60;font:.75rem Arial;color:#E8B547;background:rgba(0,0,0,.5);border:1px solid #6b5728;border-radius:4px;padding:3px 8px;cursor:pointer}
.btn:hover{transform:translateY(-3px);box-shadow:0 8px 22px rgba(0,0,0,.5)}
.decision .btn{min-width:20vw}
.intro .box{max-width:66%;background:rgba(14,10,6,.62);font-size:clamp(1.05rem,1.9vw,1.45rem)}
.intro .title{font-size:clamp(2.2rem,5vw,4.2rem);color:var(--c)}
.portrait{position:absolute;right:5vw;top:9vh;width:clamp(160px,20vw,300px);z-index:2;filter:drop-shadow(0 0 18px rgba(0,0,0,.7))}
.portrait img,.portrait svg{width:100%;height:auto;border:5px solid var(--c);border-radius:10px;background:#000}
.gameover .content{align-items:center;text-align:center}
.gameover .scene{filter:grayscale(.6) brightness(.55)}
.gameover .title{color:#ff5a3a;animation:shake .5s ease}
.cut{width:min(52vw,560px);max-height:40vh;margin:0 auto 1.5vh;border:4px solid #3a2a1a;border-radius:10px;background:#000;box-shadow:0 10px 40px rgba(0,0,0,.6);overflow:hidden}
.cut img{width:100%;height:auto;max-height:40vh;object-fit:contain;display:block;background:#000}
.gameover .box{max-width:70%;text-align:left;border-left-color:#ff5a3a;font-size:clamp(.9rem,1.5vw,1.15rem);line-height:1.4;padding:1.4vh 2vw}
.gameover .btn{border-color:#ff5a3a}
.fact{margin-top:1vh;padding-top:1vh;border-top:1px solid rgba(255,255,255,.2);color:#f6d78a}
.review .box{max-width:78%;max-height:62vh;overflow:auto}
.review .box ol{padding-left:1.4em}.review .box li{margin-bottom:.5em}
.review .score{font-family:'Bangers','Arial Black',Impact,sans-serif;letter-spacing:2px;font-size:clamp(1.4rem,2.6vw,2.2rem);color:var(--c);margin-bottom:1vh}
.end .box{max-width:72%}
.end .title{color:#f6d78a}
@keyframes shake{0%,100%{transform:translateX(0)}20%{transform:translateX(-10px)}40%{transform:translateX(10px)}60%{transform:translateX(-5px)}80%{transform:translateX(5px)}}
.cut .pop{animation:pop .6s cubic-bezier(.2,1.6,.4,1) both;transform-origin:center}@keyframes pop{from{transform:scale(0);opacity:0}to{transform:scale(1);opacity:1}}
.cut .shake{animation:shake .5s ease infinite}
.cut .rise{animation:steam 1.8s ease-in-out infinite}
.cut .shrink{animation:shrink 2.5s ease-in forwards}@keyframes shrink{to{transform:scale(.45)}}
.cut .spin{animation:spin 2s linear infinite}
#tl{position:fixed;left:0;right:0;bottom:0;height:64px;background:linear-gradient(180deg,#120d08,#070503);border-top:2px solid #3a2a16;z-index:50;font-family:Arial,sans-serif}
#tl .rail{position:absolute;left:4vw;right:4vw;top:30px;height:3px;background:#5a4630}
#tl .yr{position:absolute;top:40px;transform:translateX(-50%);font-size:11px;color:#8a7a5a;letter-spacing:1px}
#tl .tick{position:absolute;top:22px;width:5px;height:19px;transform:translateX(-50%);background:#3a2e1e;border:1px solid #5a4630;border-radius:2px;cursor:default;transition:background .4s,box-shadow .4s}
#tl .tick.lit{background:var(--tc);box-shadow:0 0 10px var(--tc);border-color:#000}
#tl .tick.cross{height:25px;top:19px;width:7px}
#tl .tick:hover .lab,#tl .tick.show .lab{opacity:1}
#tl .lab{position:absolute;bottom:30px;left:50%;transform:translateX(-50%);white-space:nowrap;background:#1a120a;border:1px solid var(--tc,#5a4630);color:#f2e8d5;font-size:12px;padding:4px 8px;border-radius:4px;opacity:0;transition:opacity .3s;pointer-events:none}
#tl .tlt{position:absolute;left:4vw;top:6px;font-size:10px;letter-spacing:2px;color:#8a7a5a}
#tl .leg{position:absolute;right:4vw;top:5px;font-size:10px;color:#8a7a5a}
#tl .leg i{display:inline-block;width:9px;height:9px;border-radius:2px;margin:0 3px 0 8px;vertical-align:middle}
#fsb{position:fixed;top:1vh;right:1vw;z-index:60;background:rgba(0,0,0,.55);color:#f2e8d5;border:1px solid rgba(255,255,255,.3);border-radius:5px;padding:.5vh 1vw;font:.8rem Arial;cursor:pointer;opacity:.6}
#fsb:hover{opacity:1}
#home{position:fixed;top:1vh;left:1vw;z-index:60;background:rgba(0,0,0,.55);color:#f2e8d5;border:1px solid rgba(255,255,255,.3);border-radius:5px;padding:.5vh 1vw;font:.8rem Arial;cursor:pointer;opacity:.6;text-decoration:none}
#home:hover{opacity:1}
"""

ENGINE_JS = r"""
const SLIDES = __SLIDES__;
const ROUTE = __ROUTE__;
const TIMELINE = __TIMELINE__;
const ROUTE_COLORS = __COLORS__;
const SCENES = __SCENES__;
const CUTSCENES = __CUTS__;
const MEMES = __MEMES__;
const BUTTON_SOUNDS = __SOUNDS__;
const TRACKER_URL = __TRACKER__;
const GAME_NAME = __GAME__;
const TL_KEY = 'tw6_timeline';
const DONE_KEY = 'tw6_done';   // routes this student has finished on this device: {studentId: [routeId, ...]}
function doneLoad(){ try{ return JSON.parse(localStorage.getItem(DONE_KEY))||{}; }catch(e){ return {}; } }
function doneKey(){ return (identity&&identity.studentId)||'anon'; }
function isDone(rid){ const d=doneLoad(); return !!(d[doneKey()]&&d[doneKey()].indexOf(rid)>=0); }
function markDone(rid){ const d=doneLoad(); const k=doneKey(); d[k]=d[k]||[]; if(d[k].indexOf(rid)<0){ d[k].push(rid); try{ localStorage.setItem(DONE_KEY,JSON.stringify(d)); }catch(e){} } }

// ---------------- audio: WebAudio anchor SFX (no files) + V's sting ----------------
let actx=null;
function ac(){ if(!actx){ try{ actx=new (window.AudioContext||window.webkitAudioContext)(); }catch(e){} } if(actx&&actx.state==='suspended') actx.resume().catch(()=>{}); return actx; }
function noiseBuf(sec){ const c=ac(); if(!c) return null; const b=c.createBuffer(1,Math.floor(c.sampleRate*sec),c.sampleRate); const d=b.getChannelData(0); for(let i=0;i<d.length;i++) d[i]=Math.random()*2-1; return b; }
const SFX = {
  wind(){ const c=ac(); if(!c) return; const s=c.createBufferSource(); s.buffer=noiseBuf(6); const f=c.createBiquadFilter(); f.type='lowpass'; f.frequency.setValueAtTime(220,c.currentTime); f.frequency.linearRampToValueAtTime(900,c.currentTime+2.5); f.frequency.linearRampToValueAtTime(180,c.currentTime+6); const g=c.createGain(); g.gain.setValueAtTime(0,c.currentTime); g.gain.linearRampToValueAtTime(.55,c.currentTime+1.8); g.gain.linearRampToValueAtTime(0,c.currentTime+6); s.connect(f).connect(g).connect(c.destination); s.start(); },
  bank(){ const c=ac(); if(!c) return; const o=c.createOscillator(); o.type='sine'; o.frequency.setValueAtTime(70,c.currentTime); o.frequency.exponentialRampToValueAtTime(28,c.currentTime+.5); const g=c.createGain(); g.gain.setValueAtTime(.9,c.currentTime); g.gain.exponentialRampToValueAtTime(.001,c.currentTime+.7); o.connect(g).connect(c.destination); o.start(); o.stop(c.currentTime+.75); const s=c.createBufferSource(); s.buffer=noiseBuf(.15); const g2=c.createGain(); g2.gain.setValueAtTime(.4,c.currentTime+.35); g2.gain.exponentialRampToValueAtTime(.001,c.currentTime+.5); s.connect(g2).connect(c.destination); s.start(c.currentTime+.35); },
  camera(){ const c=ac(); if(!c) return; [0,.09].forEach((t,i)=>{ const s=c.createBufferSource(); s.buffer=noiseBuf(.05); const f=c.createBiquadFilter(); f.type='highpass'; f.frequency.value=i?1800:3200; const g=c.createGain(); g.gain.setValueAtTime(.7,c.currentTime+t); g.gain.exponentialRampToValueAtTime(.001,c.currentTime+t+.05); s.connect(f).connect(g).connect(c.destination); s.start(c.currentTime+t); }); },
  pen(){ const c=ac(); if(!c) return; for(let i=0;i<5;i++){ const s=c.createBufferSource(); s.buffer=noiseBuf(.18); const f=c.createBiquadFilter(); f.type='bandpass'; f.frequency.value=2600+i*150; f.Q.value=2; const g=c.createGain(); const t=c.currentTime+i*.22; g.gain.setValueAtTime(.25,t); g.gain.linearRampToValueAtTime(0,t+.18); s.connect(f).connect(g).connect(c.destination); s.start(t); } const o=c.createOscillator(); o.type='square'; o.frequency.value=90; const g=c.createGain(); const t=c.currentTime+1.3; g.gain.setValueAtTime(.5,t); g.gain.exponentialRampToValueAtTime(.001,t+.15); o.connect(g).connect(c.destination); o.start(t); o.stop(t+.16); },
  whistle(){ const c=ac(); if(!c) return; const o=c.createOscillator(); o.type='sawtooth'; o.frequency.setValueAtTime(420,c.currentTime); o.frequency.linearRampToValueAtTime(620,c.currentTime+.4); o.frequency.setValueAtTime(620,c.currentTime+2.2); const f=c.createBiquadFilter(); f.type='lowpass'; f.frequency.value=1400; const g=c.createGain(); g.gain.setValueAtTime(0,c.currentTime); g.gain.linearRampToValueAtTime(.3,c.currentTime+.4); g.gain.setValueAtTime(.3,c.currentTime+2.2); g.gain.linearRampToValueAtTime(0,c.currentTime+2.9); const s=c.createBufferSource(); s.buffer=noiseBuf(3); const g2=c.createGain(); g2.gain.value=.08; o.connect(f).connect(g).connect(c.destination); s.connect(g2).connect(g); o.start(); o.stop(c.currentTime+3); s.start(); },
};
function playData(uri,vol){ if(!uri) return; try{ const a=new Audio(uri); a.volume=vol||.5; a.play().catch(()=>{}); }catch(e){} }
const music=document.getElementById('bg');
function musicOn(){ if(!music) return; if(music.paused&&music.currentTime===0){ music.volume=0; music.play().then(()=>{ let v=0; const t=setInterval(()=>{ v+=.02; if(v>=.22){music.volume=.22;clearInterval(t);} else music.volume=v; },100); }).catch(()=>{}); } }
document.addEventListener('click',()=>{ ac(); });

// ---------------- shared timeline ----------------
function tlLoad(){ try{ return JSON.parse(localStorage.getItem(TL_KEY))||{}; }catch(e){ return {}; } }
function tlSave(o){ try{ localStorage.setItem(TL_KEY,JSON.stringify(o)); }catch(e){} }
function pct(y){ return 4+(y-1929)/(1941.8-1929)*92; }
function tlBuild(){
  const tl=document.getElementById('tl'); const lit=tlLoad();
  let h='<div class="tlt">THE TIMELINE · 1929–1941 · four lives on one line</div><div class="leg">'+Object.keys(ROUTE_COLORS).filter(k=>k!=='all').map(k=>'<i style="background:'+ROUTE_COLORS[k]+'"></i>'+k.toUpperCase()).join('')+'<i style="background:'+ROUTE_COLORS.all+'"></i>SHARED</div><div class="rail"></div>';
  for(let y=1929;y<=1941;y++){ h+='<div class="yr" style="left:'+pct(y)+'%">'+y+'</div>'; }
  TIMELINE.forEach(e=>{ const [id,yr,lab,own]=e; const by=lit[id]; const col=ROUTE_COLORS[by||own]||ROUTE_COLORS.all;
    h+='<div class="tick'+(by?' lit':'')+(own==='all'?' cross':'')+'" id="tk-'+id+'" style="left:'+pct(yr)+'%;--tc:'+col+'"><span class="lab">'+lab+(by&&by!==ROUTE.id?' — lit on your '+by.toUpperCase()+' route':'')+'</span></div>'; });
  tl.innerHTML=h;
}
function tlLight(id){ if(!id) return; const lit=tlLoad(); if(!TIMELINE.find(e=>e[0]===id)) return; if(!lit[id]){ lit[id]=ROUTE.id; tlSave(lit); }
  const el=document.getElementById('tk-'+id); if(!el) return; el.style.setProperty('--tc',ROUTE_COLORS[lit[id]]||ROUTE_COLORS.all); el.classList.add('lit','show'); setTimeout(()=>el.classList.remove('show'),4200); }

// ---------------- state ----------------
let cur=null, firstPick={}, chronicle=[], restarts=0, t0=Date.now(), sent=false, lastDecision=null, timers=[];
function clearTimers(){ timers.forEach(clearTimeout); timers=[]; }
function later(fn,ms){ timers.push(setTimeout(fn,ms)); }

function render(id){
  if(id==='HOME'){ location.href='index.html?back=1'; return; }
  const s=SLIDES.find(x=>x.id===id); if(!s){ console.warn('missing slide',id); return; }
  clearTimers();
  const g=document.getElementById('game');
  g.querySelectorAll('.slide').forEach(el=>{ el.classList.remove('active'); setTimeout(()=>el.remove(),650); });
  const el=document.createElement('div'); el.className='slide '+s.type; el.style.setProperty('--c',ROUTE.color);
  let pf=s.photo||(s.scene&&SCENES[s.scene]);
  if(!pf&&s.type==='gameover'&&lastDecision){ const d=SLIDES.find(x=>x.id===lastDecision); pf=d&&(d.photo||SCENES[d.scene]); }
  const photo='images/'+(pf||SCENES.dark);
  let h='<div class="scene" style="background-image:url(&quot;'+photo+'&quot;)"></div><div class="content">';
  if(s.year&&s.type!=='gameover') h+='<div class="year">'+s.year+'</div>';
  if(s.type==='gameover'){ const fam=MEMES[CUTSCENES[s.cut]]||MEMES.gameover||[]; const gif=fam.length?fam[Math.floor(Math.random()*fam.length)]:''; h+='<div class="title">GAME OVER</div>'+(gif?'<div class="cut"><img src="'+gif+'" alt=""></div>':''); }
  else if(s.title) h+='<div class="title">'+s.title+'</div>';
  if(s.type==='review'){ h+=reviewHTML(); }
  else {
    h+='<div class="box">';
    (s.lines||[]).forEach((l,i)=>{ h+='<div class="line">'+l+'</div>'; });
    if(s.fact) h+='<div class="line fact">'+s.fact+'</div>';
    if(s.terms&&s.terms.length) h+='<div class="terms">'+s.terms.map(t=>'<b>'+t[0]+'</b> — '+t[1]).join('<br>')+'</div>';
    h+='</div>';
  }
  h+='</div>';
  if(s.type==='intro'&&ROUTE.portrait) h+='<div class="portrait">'+(ROUTE.portrait.indexOf('<')===0?ROUTE.portrait:'<img src="images/'+ROUTE.portrait+'" alt="">')+'</div>';
  let btns=(s.buttons||[]).map((b,i)=>Object.assign({_i:i},b));
  if(s.type==='decision'){ for(let i=btns.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [btns[i],btns[j]]=[btns[j],btns[i]]; } }
  h+='<div class="buttons">'+btns.map(b=>'<button class="btn" data-i="'+b._i+'">'+b.text+'</button>').join('')+'</div>';
  el.innerHTML=h; g.appendChild(el);
  el.querySelectorAll('.btn').forEach(bt=>bt.addEventListener('click',()=>choose(s,parseInt(bt.dataset.i))));
  setTimeout(()=>el.classList.add('active'),40);   // timer, not rAF: a background tab never fires rAF, and the slide must still appear when the tab is shown
  const lines=el.querySelectorAll('.line'), bb=el.querySelector('.buttons');
  const unlocked=isDone(ROUTE.id);   // finished this life once: replays reveal at once and may skip
  const fast=unlocked||(s.type==='intro'||s.type==='review'||s.type==='end');
  const speed=Math.pow(0.7, Math.floor(restarts/2));   // every 2 game-overs the reveal runs 30% faster (they have read these slides), floor 500 ms a line
  const step=fast?350:Math.max(500, Math.round(1900*speed));
  lines.forEach((l,i)=>later(()=>l.classList.add('on'),(i+1)*step));
  later(()=>{ if(bb) bb.classList.add('on'); }, lines.length*step+(unlocked?300:Math.max(400, Math.round((s.type==='decision'?2600:1400)*speed))));
  const sk=document.getElementById('skip'); if(sk) sk.style.display=unlocked?'block':'none';
  if(s.sfx&&SFX[s.sfx]) later(()=>{ try{SFX[s.sfx]();}catch(e){} },500);
  if(s.tick) later(()=>tlLight(s.tick),900);
  if(s.type==='gameover'){ if(music&&!music.paused) music.pause(); later(()=>playData(BUTTON_SOUNDS.gameover,.5),300); }
  else if(music&&music.paused&&music.currentTime>0){ music.volume=.22; music.play().catch(()=>{}); }
  if(s.type==='decision') lastDecision=s.id;
  if(s.type==='review'&&!sent){ sent=true; postTracker(); markDone(ROUTE.id); }
  cur=s.id;
}
function choose(s,i){
  const b=(s.buttons||[])[i]; if(!b) return;
  playData(BUTTON_SOUNDS.click,.3);
  if(s.type==='decision'){
    if(!(s.id in firstPick)) firstPick[s.id]=!!b.good;
    const tgt=SLIDES.find(x=>x.id===b.target);
    if(tgt&&tgt.type==='gameover'){ restarts++; } else if(b.log){ chronicle.push({when:s.year||'',text:b.log}); }
  } else if(s.log&&!chronicle.find(c=>c.text===s.log)) chronicle.push({when:s.year||'',text:s.log});
  if(b.target==='BACK'){ chronicle=[]; render(SLIDES[0].id); return; }   // GAME OVER = start the life over
  render(b.target);
}
function scoreObj(){ const dec=SLIDES.filter(x=>x.type==='decision'); let k=0; dec.forEach(d=>{ if(firstPick[d.id]) k++; }); const n=dec.length; return {k,n,pct:n?Math.round(100*k/n):0}; }
function reviewHTML(){
  const sc=scoreObj();
  let h='<div class="box"><div class="score">MY CHRONICLE · '+ROUTE.name.toUpperCase()+' · '+sc.k+' / '+sc.n+' first choices held up</div><ol>';
  chronicle.forEach(c=>{ h+='<li><em>'+c.when+'</em> — '+c.text+'</li>'; });
  if(!chronicle.length) h+='<li>(no entries)</li>';
  h+='</ol><div class="fact">Times I hit GAME OVER and started this life over: '+restarts+'.</div></div>';
  return h;
}
// ---------------- tracker ----------------
const ID_KEY='ace_identity'; let identity=null; try{ identity=JSON.parse(localStorage.getItem(ID_KEY)); }catch(e){}
function postTracker(){
  const sc=scoreObj();
  const payload={ timestamp:new Date().toISOString(), game:GAME_NAME, period:identity?identity.period:'', firstName:identity?identity.firstName:'(anonymous)', lastName:identity?identity.lastName:'', studentId:identity?(identity.studentId||''):'', status:'character_complete', score:sc.pct, restarts:restarts, timeSpent:Math.round((Date.now()-t0)/1000), path:ROUTE.name };
  try{ if(navigator.sendBeacon){ navigator.sendBeacon(TRACKER_URL, JSON.stringify(payload)); } else { fetch(TRACKER_URL,{method:'POST',headers:{'Content-Type':'text/plain'},body:JSON.stringify(payload),keepalive:true}).catch(()=>{}); } }catch(e){}
}
function clockIn(){
  const w=document.createElement('div');
  w.innerHTML='<div style="position:fixed;inset:0;background:rgba(5,4,2,.94);z-index:99999;display:flex;align-items:center;justify-content:center;font-family:Arial,sans-serif;">'
   +'<div style="background:#1a120a;border:3px solid '+ROUTE.color+';border-radius:12px;padding:26px 32px;max-width:420px;width:90%;">'
   +'<h2 style="color:'+ROUTE.color+';letter-spacing:2px;margin:0 0 4px;font-family:Arial Black,Arial">CLOCK IN</h2>'
   +'<p style="color:#bbb;font-size:14px;margin:0 0 14px;">So your teacher knows you completed this route.</p>'
   +'<select id="acet-p" style="width:100%;padding:10px;font-size:16px;margin-bottom:8px;border-radius:6px;border:2px solid '+ROUTE.color+';"><option value="">- class period -</option><option>Period 4</option><option>Period 5</option><option>Period 6</option></select>'
   +'<input id="acet-f" placeholder="First name" style="width:100%;padding:10px;font-size:16px;margin-bottom:8px;border-radius:6px;border:2px solid '+ROUTE.color+';">'
   +'<input id="acet-l" placeholder="Last name" style="width:100%;padding:10px;font-size:16px;margin-bottom:8px;border-radius:6px;border:2px solid '+ROUTE.color+';">'
   +'<input id="acet-s" placeholder="Student ID number" inputmode="numeric" style="width:100%;padding:10px;font-size:16px;margin-bottom:14px;border-radius:6px;border:2px solid '+ROUTE.color+';">'
   +'<button id="acet-go" disabled style="width:100%;padding:13px;font-size:18px;font-weight:bold;letter-spacing:2px;background:#2e7d32;color:#fff;border:none;border-radius:8px;cursor:pointer;opacity:.5;">START</button></div></div>';
  document.body.appendChild(w);
  const p=w.querySelector('#acet-p'),f=w.querySelector('#acet-f'),l=w.querySelector('#acet-l'),sid=w.querySelector('#acet-s'),go=w.querySelector('#acet-go');
  function v(){ go.disabled=!(p.value&&f.value.trim()&&l.value.trim()&&sid.value.trim()); go.style.opacity=go.disabled?'.5':'1'; }
  [p,f,l,sid].forEach(e=>e.addEventListener('input',v));
  go.onclick=()=>{ identity={period:p.value,firstName:f.value.trim(),lastName:l.value.trim(),studentId:sid.value.trim()}; try{ localStorage.setItem(ID_KEY,JSON.stringify(identity)); }catch(e){} w.remove(); musicOn(); };
}
window.ACETracker={ clearIdentity(){ try{ localStorage.removeItem(ID_KEY);}catch(e){} }, clearTimeline(){ try{ localStorage.removeItem(TL_KEY);}catch(e){} } };
document.addEventListener('click',e=>{ if(e.target&&e.target.id==='skip'){ clearTimers(); document.querySelectorAll('.slide.active .line').forEach(l=>l.classList.add('on')); const b=document.querySelector('.slide.active .buttons'); if(b) b.classList.add('on'); } });
// ---------------- boot ----------------
function tf(){ if(!document.fullscreenElement) document.documentElement.requestFullscreen(); else document.exitFullscreen(); }
document.addEventListener('keydown',e=>{ if(e.key==='f'||e.key==='F') tf(); });
document.addEventListener('click',()=>musicOn(),{once:true});
window.addEventListener('load',()=>{ tlBuild(); if(!identity) clockIn(); render(SLIDES[0].id); });
"""

def make_route_page(route, slides, sounds, font_uri):
    html = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Time Warp VI — __NAME__</title>
<style>
@font-face { font-family:'Bangers'; src:url(__FONT__) format('truetype'); font-display:swap; }
__CSS__
__SCENECSS__
</style></head>
<body>
<a id="home" href="index.html?back=1">&#8592; Hub</a>
<button id="fsb" onclick="tf()">&#x26F6; Fullscreen</button>
<button class="skip" id="skip" style="display:none" title="You have finished this life once, so replays can skip">replay: skip &#9654;</button>
<div id="game"></div>
<div id="tl"></div>
<audio id="bg" loop preload="auto"><source src="__MUSIC__" type="audio/mpeg"></audio>
<script>
__JS__
</script>
</body></html>"""
    rj = json.dumps({k: route[k] for k in ("id", "name", "color", "portrait")}, ensure_ascii=False)
    js = (ENGINE_JS.replace("__SLIDES__", json.dumps(slides, ensure_ascii=False))
                   .replace("__ROUTE__", rj)
                   .replace("__TIMELINE__", json.dumps(TIMELINE, ensure_ascii=False))
                   .replace("__COLORS__", json.dumps(ROUTE_COLORS))
                   .replace("__SCENES__", json.dumps(SCENES))
                   .replace("__CUTS__", json.dumps(CUTSCENES)).replace("__MEMES__", json.dumps(meme_pool()))
                   .replace("__SOUNDS__", json.dumps({"click": sounds["click"], "gameover": sounds["gameover"]}))
                   .replace("__TRACKER__", json.dumps(TRACKER_URL))
                   .replace("__GAME__", json.dumps(GAME_NAME)))
    return (html.replace("__NAME__", route["name"]).replace("__FONT__", font_uri)
                .replace("__CSS__", ENGINE_CSS).replace("__SCENECSS__", SCENE_CSS)
                .replace("__MUSIC__", route["music"]).replace("__JS__", js))
