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

# ------------------------------------------------------------------ SVG scenes
def _sky(top, bottom):
    return (f'<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs><rect width="1600" height="900" fill="url(#sk)"/>')

def _dust(n=7, color="#b78a4a", op=".55"):
    out = ""
    for i in range(n):
        cx = 200 + i * 230; cy = 520 - (i % 3) * 60; r = 260 + (i % 4) * 40
        out += f'<ellipse class="drift d{i%3}" cx="{cx}" cy="{cy}" rx="{r}" ry="{r//2}" fill="{color}" opacity="{op}"/>'
    return out

def _house(x, y, op="1"):
    return (f'<g transform="translate({x} {y})" opacity="{op}"><rect width="260" height="120" fill="#4a3320"/>'
            f'<path d="M-10 0 L130 -80 L270 0Z" fill="#2d1e12"/><rect x="40" y="40" width="40" height="40" fill="#e8d7a8"/>'
            f'<rect x="170" y="40" width="40" height="40" fill="#e8d7a8"/></g>')

def _tents(fill="#7a7260"):
    return "".join(f'<path d="M{120+i*210} 700 L{200+i*210} 600 L{280+i*210} 700Z" fill="{fill}" opacity=".9"/>' for i in range(7))

SCENES = {
 "plains": _sky("#d8c4a0", "#8a6a3a") + '<rect y="640" width="1600" height="260" fill="#6b4c2a"/>'
   '<path d="M0 650 Q400 600 800 650 T1600 640 V900 H0Z" fill="#7a5a33"/>' + _dust(5, "#c9a26a", ".35") +
   '<g transform="translate(1180 470)"><rect x="-6" y="0" width="12" height="200" fill="#3a2a16"/><g class="spin"><rect x="-80" y="-4" width="160" height="8" fill="#3a2a16"/><rect x="-4" y="-80" width="8" height="160" fill="#3a2a16"/></g></g>'
   + _house(300, 540),
 "wheat": _sky("#9fc3e6", "#e8d9a8") + '<rect y="600" width="1600" height="300" fill="#c9a640"/>'
   + "".join(f'<rect x="{i*40}" y="{560+(i%3)*10}" width="6" height="{80-(i%3)*10}" fill="#a8841e"/>' for i in range(40))
   + '<circle cx="1300" cy="180" r="70" fill="#fff3c4" opacity=".9"/><g transform="translate(200 460)"><rect width="300" height="110" fill="#5a3a1c"/><rect x="60" y="-60" width="60" height="60" fill="#5a3a1c"/><circle cx="60" cy="130" r="40" fill="#222"/><circle cx="250" cy="130" r="40" fill="#222"/></g>',
 "blizzard": _sky("#3a2a1a", "#1a120a") + '<rect y="700" width="1600" height="200" fill="#1a1109"/>' + _dust(9, "#5a3f22", ".8") + _dust(6, "#2a1c0e", ".9")
   + _house(300, 600, ".55"),
 "kitchen": _sky("#8a7a5a", "#4a3a26") + '<rect y="560" width="1600" height="340" fill="#5a4630"/><rect x="200" y="300" width="500" height="260" fill="#9c8a66"/><rect x="230" y="330" width="440" height="200" fill="#6b5a3e"/>'
   '<rect x="900" y="480" width="520" height="80" fill="#3e2e1c"/><rect x="920" y="560" width="30" height="300" fill="#3e2e1c"/><rect x="1370" y="560" width="30" height="300" fill="#3e2e1c"/>' + _dust(4, "#c9a26a", ".25"),
 "bank": _sky("#5a5e66", "#2a2c30") + '<rect y="720" width="1600" height="180" fill="#1e1f22"/><rect x="350" y="200" width="900" height="520" fill="#8c8a80"/>'
   '<rect x="400" y="260" width="60" height="460" fill="#b5b2a6"/><rect x="520" y="260" width="60" height="460" fill="#b5b2a6"/><rect x="1020" y="260" width="60" height="460" fill="#b5b2a6"/><rect x="1140" y="260" width="60" height="460" fill="#b5b2a6"/>'
   '<rect x="660" y="380" width="280" height="340" fill="#2a2420"/><rect x="690" y="470" width="220" height="90" fill="#e8d7a8"/><text x="800" y="530" font-family="Georgia" font-weight="bold" font-size="54" text-anchor="middle" fill="#7a1a1a">CLOSED</text>',
 "camp": _sky("#2a3340", "#141a22") + '<rect y="680" width="1600" height="220" fill="#1a1c18"/>' + _tents()
   + '<circle cx="820" cy="690" r="16" fill="#ff9a3a" class="flick"/><circle cx="820" cy="690" r="40" fill="#ff7a1a" opacity=".25" class="flick"/>',
 "capitol": _sky("#cfd6e3", "#7f8ea6") + '<rect y="700" width="1600" height="200" fill="#5a6a4a"/><rect x="300" y="520" width="1000" height="180" fill="#e9e6dc"/>'
   + "".join(f'<rect x="{330+i*68}" y="540" width="22" height="160" fill="#c9c5b8"/>' for i in range(14))
   + '<rect x="650" y="380" width="300" height="140" fill="#e9e6dc"/><path d="M620 380 A180 180 0 0 1 980 380Z" fill="#f2efe6"/><rect x="790" y="140" width="20" height="80" fill="#e9e6dc"/><circle cx="800" cy="130" r="18" fill="#e9e6dc"/>'
   + "".join(f'<circle cx="{200+i*37}" cy="{690+(i%3)*4}" r="9" fill="#2a2a2a"/>' for i in range(34)),
 "fire": _sky("#2a140a", "#0a0503") + '<rect y="700" width="1600" height="200" fill="#120a05"/>'
   + "".join(f'<path d="M{120+i*210} 700 L{200+i*210} 600 L{280+i*210} 700Z" fill="#3a2a1a"/><path class="flick" d="M{150+i*210} 700 Q{200+i*210} {520-(i%3)*40} {250+i*210} 700Z" fill="#ff6a1a" opacity=".85"/>' for i in range(7))
   + _dust(5, "#3a2a1a", ".7") + '<rect x="650" y="300" width="300" height="140" fill="#2a2a2a" opacity=".6"/><path d="M620 300 A180 180 0 0 1 980 300Z" fill="#333" opacity=".6"/>',
 "roadside": _sky("#e8dcc0", "#b7a27a") + '<rect y="640" width="1600" height="260" fill="#8a7a56"/><path d="M0 760 L1600 700 L1600 740 L0 820Z" fill="#555"/>'
   '<g transform="translate(900 560)"><rect x="0" y="60" width="360" height="90" rx="10" fill="#4a3a2a"/><rect x="70" y="0" width="200" height="80" rx="14" fill="#5a4a38"/><rect x="90" y="12" width="70" height="50" fill="#cbd6d8"/><rect x="180" y="12" width="70" height="50" fill="#cbd6d8"/><circle cx="70" cy="160" r="34" fill="#111"/><circle cx="300" cy="160" r="34" fill="#111"/><g class="steam"><circle cx="20" cy="40" r="18" fill="#fff" opacity=".6"/><circle cx="0" cy="10" r="14" fill="#fff" opacity=".5"/></g></g>'
   + "".join(f'<path d="M{100+i*180} 640 L{160+i*180} 560 L{220+i*180} 640Z" fill="#c9bfa5"/>' for i in range(4)),
 "tent": _sky("#c9b99a", "#8c7a5a") + '<rect y="640" width="1600" height="260" fill="#7a6a4a"/><path d="M300 660 L800 300 L1300 660Z" fill="#cbbf9f"/><path d="M620 660 L800 420 L980 660Z" fill="#3a3028"/>'
   '<rect x="1100" y="520" width="300" height="60" fill="#5a4a38"/><rect x="1120" y="580" width="20" height="60" fill="#5a4a38"/><rect x="1360" y="580" width="20" height="60" fill="#5a4a38"/>',
 "field": _sky("#dfe6ea", "#b9c7b0") + '<rect y="600" width="1600" height="300" fill="#5f7a3f"/>'
   + "".join(f'<path d="M0 {620+i*45} Q800 {600+i*45} 1600 {620+i*45}" stroke="#4a6130" stroke-width="10" fill="none"/>' for i in range(7))
   + "".join(f'<ellipse cx="{150+i*180}" cy="{660+(i%2)*60}" rx="26" ry="40" fill="#2a2a2a"/>' for i in range(8)),
 "office": _sky("#4a4238", "#2a2520") + '<rect y="620" width="1600" height="280" fill="#2a2016"/><rect x="200" y="200" width="1200" height="420" fill="#3a3028"/><rect x="260" y="240" width="320" height="300" fill="#6f7a86"/><rect x="700" y="240" width="320" height="300" fill="#6f7a86"/>'
   '<rect x="300" y="620" width="1000" height="40" fill="#5a3a1c"/><rect x="340" y="660" width="40" height="200" fill="#4a2e14"/><rect x="1220" y="660" width="40" height="200" fill="#4a2e14"/>'
   '<rect x="520" y="560" width="200" height="60" fill="#f2ead6"/><rect x="760" y="565" width="200" height="55" fill="#f2ead6"/><rect x="1020" y="540" width="30" height="80" fill="#1a1a1a"/>',
 "radio": _sky("#2a2420", "#120e0a") + '<rect y="640" width="1600" height="260" fill="#1a140e"/><rect x="620" y="360" width="360" height="280" rx="30" fill="#5a3a1c"/><rect x="660" y="400" width="280" height="120" rx="12" fill="#2a1c0e"/><circle cx="700" cy="580" r="24" fill="#c9a26a"/><circle cx="900" cy="580" r="24" fill="#c9a26a"/>'
   '<circle cx="800" cy="460" r="80" fill="#e8b547" opacity=".12" class="flick"/>',
 "factory": _sky("#8a8f96", "#4a4f56") + '<rect y="640" width="1600" height="260" fill="#3a3a3a"/><rect x="200" y="400" width="1200" height="240" fill="#5a4a3a"/>'
   + "".join(f'<rect x="{300+i*140}" y="440" width="60" height="80" fill="#c9d4e0"/>' for i in range(8))
   + "".join(f'<rect x="{360+i*300}" y="240" width="50" height="160" fill="#3a3030"/><g class="smoke"><circle cx="{385+i*300}" cy="220" r="30" fill="#ccc" opacity=".6"/><circle cx="{400+i*300}" cy="170" r="40" fill="#ddd" opacity=".45"/></g>' for i in range(4)),
 "court": _sky("#dfe3ea", "#9aa3b3") + '<rect y="700" width="1600" height="200" fill="#6a6a6a"/><rect x="250" y="440" width="1100" height="260" fill="#eeeae0"/>'
   + "".join(f'<rect x="{300+i*70}" y="460" width="24" height="240" fill="#cfcabc"/>' for i in range(15))
   + '<path d="M230 440 L800 300 L1370 440Z" fill="#f4f1e8"/>',
 "train": _sky("#6a7a8a", "#2a3038") + '<rect y="640" width="1600" height="260" fill="#2a2620"/><rect y="700" width="1600" height="14" fill="#555"/>'
   + "".join(f'<rect x="{i*330}" y="520" width="300" height="180" rx="6" fill="#5a3a2a"/><rect x="{i*330+20}" y="540" width="260" height="20" fill="#3a2418"/><circle cx="{i*330+60}" cy="705" r="30" fill="#111"/><circle cx="{i*330+240}" cy="705" r="30" fill="#111"/>' for i in range(5)),
 "street": _sky("#7a7a7a", "#3a3a3a") + '<rect y="700" width="1600" height="200" fill="#2a2a2a"/>'
   + "".join(f'<rect x="{i*200}" y="{300+(i%3)*60}" width="180" height="{400-(i%3)*60}" fill="#5a5048"/>' + "".join(f'<rect x="{i*200+20+j*50}" y="{340+(i%3)*60+k*70}" width="24" height="36" fill="#cfd6d8" opacity=".7"/>' for j in range(3) for k in range(4)) for i in range(8))
   + _dust(6, "#777", ".45") + "".join(f'<circle cx="{150+i*45}" cy="{690+(i%3)*4}" r="9" fill="#111"/>' for i in range(30)),
 "trailer": _sky("#b9c7d8", "#7a8a6a") + '<rect y="640" width="1600" height="260" fill="#5a6a3a"/><rect x="400" y="440" width="800" height="200" rx="40" fill="#cfd6d8"/><rect x="440" y="480" width="120" height="80" fill="#5a6a7a"/><rect x="700" y="480" width="120" height="80" fill="#5a6a7a"/><rect x="960" y="480" width="120" height="80" fill="#5a6a7a"/><rect x="560" y="560" width="80" height="80" fill="#3a3a3a"/><circle cx="520" cy="660" r="30" fill="#111"/><circle cx="1080" cy="660" r="30" fill="#111"/>',
 "dark": '<rect width="1600" height="900" fill="#0b0907"/>',
}

SCENE_CSS = """
.scene svg{width:100%;height:100%;display:block}
.scene .drift{animation:drift 14s linear infinite}.scene .d1{animation-duration:19s;animation-direction:reverse}.scene .d2{animation-duration:24s}
@keyframes drift{0%{transform:translateX(-120px)}100%{transform:translateX(120px)}}
.scene .spin{animation:spin 6s linear infinite;transform-origin:0 0}@keyframes spin{to{transform:rotate(360deg)}}
.scene .flick{animation:flick .35s ease-in-out infinite alternate}@keyframes flick{to{opacity:.55;transform:scale(1.08)}}
.scene .steam{animation:steam 2.4s ease-in-out infinite}@keyframes steam{0%{transform:translateY(0);opacity:.7}100%{transform:translateY(-40px);opacity:0}}
.scene .smoke{animation:smoke 5s linear infinite}@keyframes smoke{0%{transform:translateY(0)}100%{transform:translateY(-60px);opacity:0}}
"""

# ------------------------------------------------------------------ game-over cutscenes (inline SVG)
CUTSCENES = {
 "ledger": '<svg viewBox="0 0 600 340"><rect x="40" y="30" width="520" height="280" rx="8" fill="#f2ead6" stroke="#6b4c2a" stroke-width="6"/><text x="300" y="90" text-anchor="middle" font-family="Georgia" font-size="30" fill="#3a2a16">FARM LEDGER · HARVEST</text><text x="80" y="160" font-family="Georgia" font-size="26" fill="#3a2a16">Acres planted ........... 640</text><text x="80" y="210" font-family="Georgia" font-size="26" fill="#3a2a16">Bushels harvested ......</text><text class="pop" x="440" y="212" font-family="Georgia" font-weight="bold" font-size="40" fill="#8a1a1a">0</text><text x="80" y="265" font-family="Georgia" font-size="22" fill="#6b4c2a" font-style="italic">Topsoil: see Kansas.</text></svg>',
 "radiator": '<svg viewBox="0 0 600 340"><rect width="600" height="340" fill="#1a1a1a"/><rect x="120" y="180" width="360" height="90" rx="10" fill="#4a3a2a"/><rect x="190" y="120" width="200" height="80" rx="14" fill="#5a4a38"/><circle cx="190" cy="280" r="34" fill="#111"/><circle cx="420" cy="280" r="34" fill="#111"/><g class="rise"><circle cx="130" cy="150" r="22" fill="#fff" opacity=".7"/><circle cx="110" cy="110" r="18" fill="#fff" opacity=".5"/><circle cx="150" cy="80" r="14" fill="#fff" opacity=".35"/></g><text x="300" y="60" text-anchor="middle" font-family="Arial Black" font-size="34" fill="#ff6a3a">HSSSSSSSSS</text></svg>',
 "notires": '<svg viewBox="0 0 600 340"><rect width="600" height="340" fill="#c9b99a"/><rect x="120" y="180" width="360" height="90" rx="10" fill="#4a3a2a"/><rect x="190" y="120" width="200" height="80" rx="14" fill="#5a4a38"/><rect x="150" y="270" width="80" height="30" fill="#5a3a1c"/><rect x="380" y="270" width="80" height="30" fill="#5a3a1c"/><text class="pop" x="300" y="70" text-anchor="middle" font-family="Georgia" font-size="28" fill="#3a2a16">FOR SALE: TIRES</text><text class="pop" x="300" y="325" text-anchor="middle" font-family="Georgia" font-size="22" fill="#8a1a1a" font-style="italic">Quantity on hand: 0.</text></svg>',
 "brawl": '<svg viewBox="0 0 600 340"><rect width="600" height="340" fill="#2a2420"/><ellipse class="shake" cx="300" cy="220" rx="200" ry="80" fill="#8a7a66"/><text class="pop" x="150" y="120" font-family="Arial Black" font-size="48" fill="#ffd24a">POW</text><text class="pop" x="340" y="90" font-family="Arial Black" font-size="48" fill="#ff6a3a">BIFF</text><text class="pop" x="250" y="300" font-family="Arial Black" font-size="40" fill="#fff">OOF</text></svg>',
 "blank": '<svg viewBox="0 0 600 340"><rect x="110" y="20" width="380" height="300" fill="#f4efe2" stroke="#6b4c2a" stroke-width="5"/><text x="300" y="70" text-anchor="middle" font-family="Georgia" font-size="22" fill="#3a2a16">THE ATLANTIC MONTHLY · MAY 1936</text><text x="300" y="110" text-anchor="middle" font-family="Georgia" font-style="italic" font-size="20" fill="#3a2a16">Letters from the Dust Bowl</text><text x="300" y="140" text-anchor="middle" font-family="Georgia" font-size="16" fill="#8a1a1a">by Nobody</text><line x1="150" y1="190" x2="450" y2="190" stroke="#ccc"/><line x1="150" y1="220" x2="450" y2="220" stroke="#ccc"/><line x1="150" y1="250" x2="450" y2="250" stroke="#ccc"/><line x1="150" y1="280" x2="450" y2="280" stroke="#ccc"/></svg>',
 "suitcases": '<svg viewBox="0 0 600 340"><rect width="600" height="340" fill="#c9b99a"/>' + "".join(f'<g class="pop" style="animation-delay:{i*.15}s"><rect x="{40+i*78}" y="{200-(i%2)*30}" width="66" height="50" rx="6" fill="#5a3a1c"/><rect x="{62+i*78}" y="{190-(i%2)*30}" width="22" height="10" fill="#3a2a16"/></g>' for i in range(7)) + '<text x="300" y="100" text-anchor="middle" font-family="Georgia" font-size="28" fill="#3a2a16">Seven suitcases. Seven addresses.</text><text x="300" y="300" text-anchor="middle" font-family="Georgia" font-size="22" fill="#8a1a1a" font-style="italic">They are all back by Tuesday.</text></svg>',
 "wind": '<svg viewBox="0 0 600 340"><rect width="600" height="340" fill="#8a6a3a"/><ellipse class="shake" cx="300" cy="180" rx="240" ry="90" fill="#b78a4a" opacity=".8"/><text x="300" y="120" text-anchor="middle" font-family="Georgia" font-size="30" fill="#2a1c0e">THE WIND TAKES A VOTE</text><text x="300" y="200" text-anchor="middle" font-family="Georgia" font-size="26" fill="#2a1c0e">Wind: 1 &#160;&#160; You: 0</text><text x="300" y="280" text-anchor="middle" font-family="Georgia" font-size="22" fill="#2a1c0e" font-style="italic">Your topsoil is now in Ohio.</text></svg>',
 "cash": '<svg viewBox="0 0 600 340"><rect width="600" height="340" fill="#e8dcc0"/><rect x="60" y="60" width="480" height="220" rx="12" fill="#f2ead6" stroke="#6b4c2a" stroke-width="5"/><text x="300" y="120" text-anchor="middle" font-family="Georgia" font-size="26" fill="#3a2a16">Gas to California ........ $18.00</text><text x="300" y="170" text-anchor="middle" font-family="Georgia" font-size="26" fill="#3a2a16">Food for three ............ $9.00</text><text x="300" y="235" text-anchor="middle" font-family="Georgia" font-weight="bold" font-size="30" fill="#8a1a1a" class="pop">Cash in the jar ............ $4.10</text></svg>',
 "steps": '<svg viewBox="0 0 600 340"><rect width="600" height="340" fill="#2a3340"/>' + "".join(f'<rect x="{60+i*20}" y="{300-i*22}" width="{480-i*40}" height="22" fill="#cfcabc"/>' for i in range(8)) + '<text class="pop" x="300" y="90" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#ffd24a">NOPE.</text></svg>',
 "shirt": '<svg viewBox="0 0 600 340"><rect width="600" height="340" fill="#3a3a2a"/><g class="shrink" style="transform-origin:300px 190px"><path d="M200 120 L260 90 L300 110 L340 90 L400 120 L380 170 L350 160 L350 300 L250 300 L250 160 L220 170Z" fill="#8a7a4a"/></g><text x="300" y="60" text-anchor="middle" font-family="Georgia" font-size="26" fill="#f2e8d5">Wash cold. Hang dry.</text><text x="300" y="325" text-anchor="middle" font-family="Georgia" font-size="22" fill="#ffd24a" font-style="italic">It shrinks anyway. So does the movement.</text></svg>',
 "stamp": '<svg viewBox="0 0 600 340"><rect x="80" y="40" width="440" height="260" fill="#f2ead6" stroke="#6b4c2a" stroke-width="5"/><line x1="120" y1="100" x2="480" y2="100" stroke="#999"/><line x1="120" y1="140" x2="480" y2="140" stroke="#999"/><line x1="120" y1="180" x2="480" y2="180" stroke="#999"/><line x1="120" y1="220" x2="480" y2="220" stroke="#999"/><g class="pop" style="transform-origin:300px 170px"><rect x="150" y="120" width="300" height="100" fill="none" stroke="#8a1a1a" stroke-width="8" transform="rotate(-12 300 170)"/><text x="300" y="190" text-anchor="middle" font-family="Arial Black" font-size="46" fill="#8a1a1a" transform="rotate(-12 300 170)">NO BILL</text></g></svg>',
 "chair": '<svg viewBox="0 0 600 340"><rect width="600" height="340" fill="#2a2520"/><rect x="200" y="200" width="200" height="20" fill="#5a3a1c"/><rect x="210" y="220" width="16" height="90" fill="#5a3a1c"/><rect x="374" y="220" width="16" height="90" fill="#5a3a1c"/><rect x="210" y="90" width="16" height="110" fill="#5a3a1c"/><rect x="374" y="90" width="16" height="110" fill="#5a3a1c"/><rect x="210" y="90" width="180" height="20" fill="#5a3a1c"/><text x="300" y="60" text-anchor="middle" font-family="Georgia" font-size="26" fill="#f2e8d5">An empty chair at the Cabinet table.</text><text x="300" y="320" text-anchor="middle" font-family="Georgia" font-size="20" fill="#ffd24a" font-style="italic">The next woman sits in one in 1953.</text></svg>',
 "clock": '<svg viewBox="0 0 600 340"><rect width="600" height="340" fill="#1a1a2a"/><circle cx="300" cy="170" r="120" fill="#f2ead6" stroke="#6b4c2a" stroke-width="8"/><line x1="300" y1="170" x2="300" y2="80" stroke="#1a1a1a" stroke-width="8"/><line class="spin" style="transform-origin:300px 170px" x1="300" y1="170" x2="370" y2="170" stroke="#8a1a1a" stroke-width="6"/><text x="300" y="320" text-anchor="middle" font-family="Georgia" font-size="22" fill="#ffd24a" font-style="italic">Congress convenes. Your report does not.</text></svg>',
 "paper": '<svg viewBox="0 0 600 340"><rect width="600" height="340" fill="#dcd4c0"/><rect x="120" y="30" width="360" height="280" fill="#f7f3ea" stroke="#333" stroke-width="3"/><text x="300" y="80" text-anchor="middle" font-family="Georgia" font-weight="bold" font-size="22" fill="#111">THE OREGONIAN · JAN 1936</text><text x="300" y="130" text-anchor="middle" font-family="Georgia" font-size="18" fill="#111">BONUS PAID TO VETERANS</text><text x="300" y="160" text-anchor="middle" font-family="Georgia" font-size="14" fill="#555">Congress overrides veto, 76 to 19</text><text x="300" y="250" text-anchor="middle" font-family="Georgia" font-size="18" fill="#8a1a1a" font-style="italic">You read about it. From the couch.</text></svg>',
 "gavel": '<svg viewBox="0 0 600 340"><rect width="600" height="340" fill="#2a2520"/><g class="pop" style="transform-origin:300px 170px"><rect x="180" y="150" width="240" height="60" rx="10" fill="#8a5a2a"/><rect x="290" y="210" width="20" height="90" fill="#8a5a2a"/></g><text x="300" y="80" text-anchor="middle" font-family="Arial Black" font-size="34" fill="#ffd24a">UNCONSTITUTIONAL</text><text x="300" y="325" text-anchor="middle" font-family="Georgia" font-size="20" fill="#f2e8d5" font-style="italic">The Court sends its regards. Again.</text></svg>',
 "pride": '<svg viewBox="0 0 600 340"><rect width="600" height="340" fill="#e8dcc0"/><rect x="60" y="50" width="480" height="240" rx="12" fill="#f2ead6" stroke="#6b4c2a" stroke-width="5"/><text x="300" y="110" text-anchor="middle" font-family="Georgia" font-size="28" fill="#3a2a16">HOUSEHOLD ACCOUNTS · JULY 1933</text><text x="300" y="170" text-anchor="middle" font-family="Georgia" font-size="26" fill="#3a2a16">Pride ............................ 1</text><text class="pop" x="300" y="225" text-anchor="middle" font-family="Georgia" font-weight="bold" font-size="30" fill="#8a1a1a">Flour ............................ 0</text><text x="300" y="270" text-anchor="middle" font-family="Georgia" font-size="20" fill="#6b4c2a" font-style="italic">The neighbor\'s check came Tuesday.</text></svg>',
 "mob": '<svg viewBox="0 0 600 340"><rect width="600" height="340" fill="#1a1a1a"/>' + "".join(f'<circle class="pop" style="animation-delay:{i*.05}s" cx="{40+i*38}" cy="{250-(i%3)*25}" r="16" fill="#777"/>' for i in range(14)) + '<rect x="120" y="60" width="360" height="90" fill="#cfcabc"/><text class="shake" x="300" y="120" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#8a1a1a">CAPITOL POLICE</text></svg>',
}

ENGINE_CSS = r"""
*{margin:0;padding:0;box-sizing:border-box}
html,body{height:100%;background:#0b0907;color:#f2e8d5;font-family:Georgia,'Times New Roman',serif;overflow:hidden}
#game{position:fixed;inset:0 0 64px 0;overflow:hidden}
.slide{position:absolute;inset:0;display:none;opacity:0;transition:opacity .6s ease}
.slide.active{display:block;opacity:1}
.scene{position:absolute;inset:0;z-index:0}
.scene::after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.25),rgba(0,0,0,.55))}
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
.btn:hover{transform:translateY(-3px);box-shadow:0 8px 22px rgba(0,0,0,.5)}
.decision .btn{min-width:20vw}
.intro .box{max-width:66%;background:rgba(14,10,6,.62);font-size:clamp(1.05rem,1.9vw,1.45rem)}
.intro .title{font-size:clamp(2.2rem,5vw,4.2rem);color:var(--c)}
.portrait{position:absolute;right:5vw;top:9vh;width:clamp(160px,20vw,300px);z-index:2;filter:drop-shadow(0 0 18px rgba(0,0,0,.7))}
.portrait svg{width:100%;height:auto}
.gameover .content{align-items:center;text-align:center}
.gameover .title{color:#ff5a3a;animation:shake .5s ease}
.cut{width:min(52vw,560px);max-height:40vh;margin:0 auto 1.5vh;border:4px solid #3a2a1a;border-radius:10px;background:#000;box-shadow:0 10px 40px rgba(0,0,0,.6);overflow:hidden}
.cut svg{width:100%;height:100%;display:block}
.gameover .box{max-width:70%;text-align:left;border-left-color:#ff5a3a}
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
.skip{position:fixed;right:1vw;bottom:72px;z-index:60;font:.75rem Arial;color:#8a7a5a;background:rgba(0,0,0,.4);border:1px solid #3a2a16;border-radius:4px;padding:3px 8px;cursor:pointer}
"""

ENGINE_JS = r"""
const SLIDES = __SLIDES__;
const ROUTE = __ROUTE__;
const TIMELINE = __TIMELINE__;
const ROUTE_COLORS = __COLORS__;
const SCENES = __SCENES__;
const CUTSCENES = __CUTS__;
const BUTTON_SOUNDS = __SOUNDS__;
const TRACKER_URL = __TRACKER__;
const GAME_NAME = __GAME__;
const TL_KEY = 'tw6_timeline';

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
  let h='<div class="scene">'+(SCENES[s.scene||'dark']||SCENES.dark)+'</div><div class="content">';
  if(s.year&&s.type!=='gameover') h+='<div class="year">'+s.year+'</div>';
  if(s.type==='gameover') h+='<div class="title">GAME OVER</div><div class="cut">'+(CUTSCENES[s.cut]||'')+'</div>';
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
  if(s.type==='intro'&&ROUTE.portrait) h+='<div class="portrait">'+ROUTE.portrait+'</div>';
  let btns=(s.buttons||[]).map((b,i)=>Object.assign({_i:i},b));
  if(s.type==='decision'){ for(let i=btns.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [btns[i],btns[j]]=[btns[j],btns[i]]; } }
  h+='<div class="buttons">'+btns.map(b=>'<button class="btn" data-i="'+b._i+'">'+b.text+'</button>').join('')+'</div>';
  el.innerHTML=h; g.appendChild(el);
  el.querySelectorAll('.btn').forEach(bt=>bt.addEventListener('click',()=>choose(s,parseInt(bt.dataset.i))));
  requestAnimationFrame(()=>requestAnimationFrame(()=>el.classList.add('active')));
  const lines=el.querySelectorAll('.line'), bb=el.querySelector('.buttons');
  const fast=(s.type==='intro'||s.type==='review'||s.type==='end');
  const step=fast?350:1900;
  lines.forEach((l,i)=>later(()=>l.classList.add('on'),(i+1)*step));
  later(()=>{ if(bb) bb.classList.add('on'); }, lines.length*step+(s.type==='decision'?2600:1400));
  if(s.sfx&&SFX[s.sfx]) later(()=>{ try{SFX[s.sfx]();}catch(e){} },500);
  if(s.tick) later(()=>tlLight(s.tick),900);
  if(s.type==='gameover'){ if(music&&!music.paused) music.pause(); later(()=>playData(BUTTON_SOUNDS.gameover,.5),300); }
  else if(music&&music.paused&&music.currentTime>0){ music.volume=.22; music.play().catch(()=>{}); }
  if(s.type==='decision') lastDecision=s.id;
  if(s.type==='review'&&!sent){ sent=true; postTracker(); }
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
  if(b.target==='BACK'){ render(s.back||lastDecision); return; }
  render(b.target);
}
function scoreObj(){ const dec=SLIDES.filter(x=>x.type==='decision'); let k=0; dec.forEach(d=>{ if(firstPick[d.id]) k++; }); const n=dec.length; return {k,n,pct:n?Math.round(100*k/n):0}; }
function reviewHTML(){
  const sc=scoreObj();
  let h='<div class="box"><div class="score">MY CHRONICLE · '+ROUTE.name.toUpperCase()+' · '+sc.k+' / '+sc.n+' first choices held up</div><ol>';
  chronicle.forEach(c=>{ h+='<li><em>'+c.when+'</em> — '+c.text+'</li>'; });
  if(!chronicle.length) h+='<li>(no entries)</li>';
  h+='</ol><div class="fact">Times the road ended and I had to choose again: '+restarts+'.</div></div>';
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
// ---------------- boot ----------------
function tf(){ if(!document.fullscreenElement) document.documentElement.requestFullscreen(); else document.exitFullscreen(); }
document.addEventListener('keydown',e=>{ if(e.key==='f'||e.key==='F') tf(); });
document.getElementById('skip').addEventListener('click',()=>{ clearTimers(); document.querySelectorAll('.slide.active .line').forEach(l=>l.classList.add('on')); const b=document.querySelector('.slide.active .buttons'); if(b) b.classList.add('on'); });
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
<button class="skip" id="skip" title="Show the whole slide now">show all &#9654;</button>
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
                   .replace("__SCENES__", json.dumps({k: '<svg viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">' + v + '</svg>' for k, v in SCENES.items()}))
                   .replace("__CUTS__", json.dumps(CUTSCENES))
                   .replace("__SOUNDS__", json.dumps({"click": sounds["click"], "gameover": sounds["gameover"]}))
                   .replace("__TRACKER__", json.dumps(TRACKER_URL))
                   .replace("__GAME__", json.dumps(GAME_NAME)))
    return (html.replace("__NAME__", route["name"]).replace("__FONT__", font_uri)
                .replace("__CSS__", ENGINE_CSS).replace("__SCENECSS__", SCENE_CSS)
                .replace("__MUSIC__", route["music"]).replace("__JS__", js))
