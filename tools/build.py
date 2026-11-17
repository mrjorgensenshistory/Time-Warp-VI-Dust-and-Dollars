"""Build docs/*.html from content/*_route.md.
    python -I tools/build.py            # build everything
Content format (content/<lane>_route.md):
    ---            front matter: name, short, lane, page, color, role, card, side
    ---
    ## id | type | YYYY-MM | Title            type: intro story decision gameover reveal
    when: April 14, 1935                     (optional display date; defaults from YYYY-MM)
    bg: hen_boise                            (optional background image key)
    img: hen_storm_family                    (optional side photograph key, credit added automatically)
    <blank line>
    paragraph                                each paragraph = one revealed line; *italic* allowed
    -> [2] Button text | target_id           score in brackets only on decision buttons
A review slide is appended automatically. The tracker URL comes from TRACKER_URL below.
"""
import glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")
DOCS = os.path.join(ROOT, "docs")
TOOLS = os.path.join(ROOT, "tools")

# Same ACE Game Tracker web app that Time Warp V posts to; the Apps Script files rows by the `game` field.
TRACKER_URL = "https://script.google.com/macros/s/AKfycbyFnWe7mqg6A7qcUdN_XYwHeWA7nOY8RpXK7dYl779fp4AKNMfBdc1jAr8tBYLRPolzyg/exec"

# Order on the hub. side: dust | dollars
ORDER = ["henderson", "thompson", "cobb", "waters", "dollinger", "perkins"]

# Shared timeline crossings. lane 'all' draws a vertical tick across every lane.
EVENTS = [
    {"id": "crash",      "lane": "all",       "date": "1929-10", "when": "Oct 1929",      "label": "The stock market crashes."},
    {"id": "cleo",       "lane": "thompson",  "date": "1931-04", "when": "Spring 1931",   "label": "Cleo Owens dies of tuberculosis. Florence has six children and a seventh coming."},
    {"id": "camphill",   "lane": "cobb",      "date": "1931-07", "when": "Jul 1931",      "label": "Camp Hill, Alabama: the sheriff's men fire on the Sharecroppers' Union."},
    {"id": "wheat38",    "lane": "henderson", "date": "1931-08", "when": "Aug 1931",      "label": "Wheat sells for 38 cents a bushel, less than it cost to grow."},
    {"id": "senate",     "lane": "waters",    "date": "1932-06", "when": "Jun 17, 1932",  "label": "The Senate kills the bonus bill, 62 to 18. Ten thousand veterans sing 'America' and walk back to camp."},
    {"id": "anacostia",  "lane": "waters",    "date": "1932-07", "when": "Jul 28, 1932",  "label": "The Army clears the Bonus Army out of Washington. The camp at Anacostia burns."},
    {"id": "winterwheat","lane": "henderson", "date": "1932-08", "when": "Aug 1932",      "label": "Caroline Henderson decides whether to plant winter wheat at all."},
    {"id": "reeltown",   "lane": "cobb",      "date": "1932-12", "when": "Dec 19, 1932",  "label": "Reeltown, Alabama: deputies come for a union man's livestock. Ned Cobb is standing in the road."},
    {"id": "bank",       "lane": "all",       "date": "1933-03", "when": "Mar 6, 1933",   "label": "Every bank in the country closes for the bank holiday."},
    {"id": "sworn",      "lane": "perkins",   "date": "1933-03", "when": "Mar 5, 1933",   "label": "Frances Perkins is sworn in, the first woman in a cabinet."},
    {"id": "dustny",     "lane": "henderson", "date": "1934-05", "when": "May 1934",      "label": "A plains dust storm darkens New York at noon."},
    {"id": "blacksun",   "lane": "henderson", "date": "1935-04", "when": "Apr 14, 1935",  "label": "Black Sunday. Forty minutes of total darkness in the Oklahoma panhandle."},
    {"id": "ssa",        "lane": "perkins",   "date": "1935-08", "when": "Aug 14, 1935",  "label": "Social Security is signed. Farm and domestic workers are left out."},
    {"id": "bonuspaid",  "lane": "waters",    "date": "1936-01", "when": "Jan 1936",      "label": "Congress pays the bonus over the President's veto. $580 a man, on average."},
    {"id": "camera",     "lane": "thompson",  "date": "1936-03", "when": "Mar 1936",      "label": "A woman with a government camera stops at the pea-pickers' camp at Nipomo."},
    {"id": "letters",    "lane": "henderson", "date": "1936-05", "when": "May 1936",      "label": "'Letters from the Dust Bowl' runs in the Atlantic Monthly."},
    {"id": "sitdown",    "lane": "dollinger", "date": "1936-12", "when": "Dec 30, 1936",  "label": "Flint: the men sit down inside Fisher Body No. 1 and refuse to leave."},
    {"id": "gmsigns",    "lane": "dollinger", "date": "1937-02", "when": "Feb 11, 1937",  "label": "General Motors signs. The Women's Emergency Brigade held the line."},
    {"id": "court",      "lane": "perkins",   "date": "1937-05", "when": "May 24, 1937",  "label": "The Supreme Court upholds Social Security, 7 to 2."},
    {"id": "flsa",       "lane": "perkins",   "date": "1938-06", "when": "Jun 25, 1938",  "label": "Fair Labor Standards Act: 25 cents an hour, 44 hours, no child labor."},
    {"id": "impeach",    "lane": "perkins",   "date": "1939-01", "when": "Jan 1939",      "label": "A congressman files to impeach Frances Perkins."},
    {"id": "edwards",    "lane": "thompson",  "date": "1941-11", "when": "Nov 24, 1941",  "label": "The Supreme Court strikes down California's law against bringing in poor migrants."},
    {"id": "war",        "lane": "all",       "date": "1941-12", "when": "Dec 1941",      "label": "War orders arrive. The Depression ends."},
]

# Photo credits, keyed by image name. Shown as a caption under every side photograph.
CREDITS = {
    "hen_storm_family": "Arthur Rothstein, Cimarron County, Oklahoma, April 1936. Library of Congress, FSA/OWI.",
    "hen_buried": "Arthur Rothstein, buried farm machinery, Cimarron County, Oklahoma, April 1936. Library of Congress.",
    "hen_boise": "Arthur Rothstein, dust storm approaching Boise City, Oklahoma, April 1936. Library of Congress.",
    "hen_abandoned": "Arthur Rothstein, an abandoned farm, Cimarron County, Oklahoma, April 1936. Library of Congress.",
    "hen_erosion": "Arthur Rothstein, wind erosion, Cimarron County, Oklahoma, April 1936. Library of Congress.",
    "hen_contour": "Dorothea Lange, contour plowing, Texas panhandle, June 1938. Library of Congress.",
    "hen_implements": "Arthur Rothstein, buried farm implements, Oklahoma, April 1936. Library of Congress.",
    "tho_mm": "Dorothea Lange, Nipomo, California, March 1936. Library of Congress, FSA/OWI.",
    "tho_mm_thumb": "Dorothea Lange, Nipomo, March 1936, unretouched print showing the thumb. Library of Congress.",
    "tho_tent": "Dorothea Lange, pea-pickers' camp, Nipomo, March 1936. Library of Congress.",
    "tho_nursing": "Dorothea Lange, Nipomo, March 1936. Library of Congress.",
    "tho_teen": "Dorothea Lange, Nipomo, March 1936. Library of Congress.",
    "tho_fileprint": "Dorothea Lange, Nipomo, March 1936. Library of Congress.",
    "tho_peahome1": "Dorothea Lange, a pea picker's home off Highway 101, Nipomo, March 1936. Library of Congress.",
    "tho_peahome2": "Dorothea Lange, pea picker's home, Nipomo, 1936. Library of Congress.",
    "tho_blythe": "Dorothea Lange, family camped by the roadside, Blythe, California, August 1936. Library of Congress.",
    "tho_towardla": "Dorothea Lange, 'Toward Los Angeles,' 1937. Library of Congress.",
    "wat_capitolsteps": "Underwood & Underwood, Bonus Army at the Capitol, July 2, 1932. Library of Congress.",
    "wat_lawn_night": "Underwood & Underwood, veterans on the Capitol lawn overnight, July 13, 1932. Library of Congress.",
    "wat_shacks": "National Photo Co., B.E.F. camp, Anacostia, 1932. Library of Congress.",
    "wat_shacks2": "National Photo Co., B.E.F. camp, Anacostia, 1932. Library of Congress.",
    "wat_tomb": "Harris & Ewing, 'Who killed the bonus,' Anacostia camp, 1932. Library of Congress.",
    "wat_camp2": "Harris & Ewing, Anacostia camp, 1932. Library of Congress.",
    "wat_downtown": "Underwood & Underwood, Bonus Army camp in the shadow of the Capitol, June 21, 1932. Library of Congress.",
    "wat_burned": "Harris & Ewing, the Anacostia camp after the eviction, 1932. Library of Congress.",
    "wat_march": "Bonus marchers on Pennsylvania Avenue, July 5, 1932. Library of Congress.",
    "per_testify": "Harris & Ewing, Frances Perkins before House Ways and Means, January 22, 1935. Library of Congress.",
    "per_portrait": "Harris & Ewing, Secretary of Labor Frances Perkins, December 1936. Library of Congress.",
    "per_cabinet": "Harris & Ewing, Perkins arriving for a cabinet meeting, September 1938. Library of Congress.",
    "per_breadline": "Bread line beside the Brooklyn Bridge, New York, early 1930s. Library of Congress, FSA/OWI.",
    "per_court": "Harris & Ewing, crowd at the Supreme Court, October 5, 1936. Library of Congress.",
    "per_court_ext": "Harris & Ewing, the Supreme Court, October 1937. Library of Congress.",
    "per_poster": "Social Security Board poster, 1935. Library of Congress.",
    "per_ssb_office": "Harris & Ewing, Social Security Board records office, Baltimore, 1937. Library of Congress.",
    "dol_window": "Sheldon Dick, strikers at a window of a Fisher Body plant, Flint, Michigan, January 1937. Library of Congress, FSA/OWI.",
    "dol_inside": "Sheldon Dick, sit-down strikers inside a Fisher Body plant, Flint, January 1937. Library of Congress.",
    "dol_sleeping": "Sheldon Dick, a striker off sentry duty asleep on a line of auto seats, Flint, 1937. Library of Congress.",
    "dol_auxiliary": "Sheldon Dick, members of the strikers' Ladies Auxiliary, Flint, 1937. Library of Congress.",
    "dol_kitchen": "Sheldon Dick, the Women's Auxiliary kitchen opposite the Fisher Body plant, Flint, 1937. Library of Congress.",
    "dol_guard": "Sheldon Dick, National Guardsman overlooking Chevrolet plants No. 9 and No. 4, Flint, February 1937. Library of Congress.",
    "dol_machinegun": "Sheldon Dick, National Guard machine gun overlooking Chevrolet No. 9 and No. 4, Flint, 1937. Library of Congress.",
    "dol_assembly": "Alfred T. Palmer, Detroit assembly line, February 1942. Library of Congress, OWI.",
    "cob_plowing": "Arthur Rothstein, sharecropper plowing, Montgomery County, Alabama, April 1937. Library of Congress, FSA/OWI.",
    "cob_coop": "Arthur Rothstein, tenant farmers plowing cooperatively, Macon County, Alabama, April 1937. Library of Congress.",
    "cob_dogrun": "Arthur Rothstein, a tenant farmer's house, Montgomery County, Alabama, April 1937. Library of Congress.",
    "cob_cabin": "Arthur Rothstein, tenant farmer in his cabin, Macon County, Alabama, April 1937. Library of Congress.",
    "cob_picking": "Walker Evans, picking cotton, Hale County, Alabama, 1936. Library of Congress.",
    "cob_hoe": "Dorothea Lange, hoe culture, near Birmingham, Alabama, July 1936. Library of Congress.",
    "cob_store": "Walker Evans, country store near Moundville, Alabama, 1936. Library of Congress.",
    "cob_courthouse": "Walker Evans, main street and courthouse, Greensboro, Alabama, August 1936. Library of Congress.",
    "per_signing": "Franklin Roosevelt signs the Social Security Act, August 14, 1935; Perkins stands behind him. Social Security Administration History Archives.",
}

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

def inline(s):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\*(.+?)\*", r"<i>\1</i>", s)
    s = s.replace("--", "&mdash;")
    return s

def parse_route(path):
    text = open(path, encoding="utf-8").read().replace("\r\n", "\n")
    # strip HTML comments (VERIFY notes etc.)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m: raise SystemExit(f"{path}: missing front matter")
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1); meta[k.strip()] = v.strip().strip('"')
    body = m.group(2)
    slides = []
    for chunk in re.split(r"\n(?=## )", body):
        chunk = chunk.strip()
        if not chunk.startswith("## "): continue
        lines = chunk.split("\n")
        head = [p.strip() for p in lines[0][3:].split("|")]
        sid, stype, date = head[0], head[1], head[2]
        title = head[3] if len(head) > 3 else ""
        s = {"id": sid, "type": stype, "date": date, "title": inline(title), "body": [], "buttons": []}
        if date and date != "-":
            y, mo = date.split("-"); s["when"] = f"{MONTHS[int(mo)-1]} {y}"
        else:
            s["date"] = None; s["when"] = ""
        paras, cur = [], []
        for ln in lines[1:]:
            if ln.startswith("->"):
                if cur: paras.append(" ".join(cur)); cur = []
                mm = re.match(r"->\s*(?:\[(\d+)\])?\s*(.+?)\s*\|\s*(\S+)\s*$", ln)
                if not mm: raise SystemExit(f"{path}: bad button line in {sid}: {ln}")
                b = {"text": inline(mm.group(2)), "target": mm.group(3)}
                if mm.group(1) is not None: b["score"] = int(mm.group(1))
                s["buttons"].append(b)
            elif re.match(r"^(when|bg|img):", ln):
                k, v = ln.split(":", 1); v = v.strip()
                if k == "when": s["when"] = v
                elif k == "bg": s["bg"] = f"assets/img/{v}.jpg"
                elif k == "img": s["img"] = f"assets/img/{v}.jpg"; s["img_key"] = v
            elif ln.strip() == "":
                if cur: paras.append(" ".join(cur)); cur = []
            else:
                cur.append(ln.strip())
        if cur: paras.append(" ".join(cur))
        s["body"] = [inline(p) for p in paras]
        slides.append(s)
    return meta, slides

def validate(meta, slides):
    ids = {s["id"] for s in slides} | {"review"}
    errs = []
    for s in slides:
        if not s["buttons"] and s["type"] != "review": errs.append(f"{s['id']}: no buttons")
        for b in s["buttons"]:
            if b["target"] not in ids and b["target"] != "HOME": errs.append(f"{s['id']}: target {b['target']} missing")
        if s["type"] == "decision":
            if len(s["buttons"]) < 2: errs.append(f"{s['id']}: decision needs 2+ options")
            if any("score" not in b for b in s["buttons"]): errs.append(f"{s['id']}: every decision button needs [score]")
            if max(b.get("score", 0) for b in s["buttons"]) != 2: errs.append(f"{s['id']}: best option should score 2")
        if s["type"] == "gameover":
            tgt = [b["target"] for b in s["buttons"]]
            if not all(next((x for x in slides if x["id"] == t), {}).get("type") == "decision" for t in tgt):
                errs.append(f"{s['id']}: game-over must return to a decision")
        for k in ("bg", "img"):
            if k in s and not os.path.exists(os.path.join(DOCS, s[k])): errs.append(f"{s['id']}: missing file {s[k]}")
    if errs: raise SystemExit("\n".join(f"{meta.get('lane')}: {e}" for e in errs))
    n_dec = sum(1 for s in slides if s["type"] == "decision")
    n_go = sum(1 for s in slides if s["type"] == "gameover")
    n_hist = len(slides) - n_go
    print(f"  {meta['lane']}: {len(slides)} slides, {n_hist} history, {n_dec} decisions, {n_go} game-overs")

def build():
    tpl = open(os.path.join(TOOLS, "template_route.html"), encoding="utf-8").read()
    routes = {}
    for path in glob.glob(os.path.join(CONTENT, "*_route.md")):
        meta, slides = parse_route(path)
        validate(meta, slides)
        routes[meta["lane"]] = (meta, slides)
    lanes = [{"lane": l, "short": routes[l][0]["short"], "color": routes[l][0]["color"], "name": routes[l][0]["name"]} for l in ORDER if l in routes]
    # lanes for routes not yet written still appear on the bar so the shape is right
    for l in ORDER:
        if l not in routes: lanes.append({"lane": l, "short": l.upper(), "color": "#777", "name": l})
    for lane, (meta, slides) in routes.items():
        last = [s for s in slides if s["type"] == "reveal"]
        review = {"id": "review", "type": "review", "date": last[0]["date"] if last else "1941-12", "when": "", "title": "THE WHOLE DECADE", "body": [], "buttons": [{"text": "Choose your next life", "target": "HOME"}]}
        slides = slides + [review]
        route = {"name": meta["name"], "short": meta["short"], "lane": lane, "color": meta["color"]}
        html = (tpl.replace("__NAME__", meta["name"]).replace("__ROUTE_JSON__", json.dumps(route)).replace("__LANES_JSON__", json.dumps(lanes))
                .replace("__EVENTS_JSON__", json.dumps(EVENTS)).replace("__SLIDES_JSON__", json.dumps(slides, ensure_ascii=False))
                .replace("__CREDITS_JSON__", json.dumps(CREDITS)).replace("__TRACKER_URL__", TRACKER_URL))
        open(os.path.join(DOCS, meta["page"]), "w", encoding="utf-8").write(html)
    # hub
    hub = open(os.path.join(TOOLS, "template_hub.html"), encoding="utf-8").read()
    def card(meta):
        return (f'<a href="{meta["page"]}" class="card"><div class="frame"><img class="photo" src="assets/img/{meta["card"]}.jpg" alt="{meta["name"]}">'
                f'<div class="name">{meta["name"].upper()}</div><div class="role">{meta["role"]}</div></div></a>')
    dust = "".join(card(routes[l][0]) for l in ORDER if l in routes and routes[l][0].get("side") == "dust")
    dollars = "".join(card(routes[l][0]) for l in ORDER if l in routes and routes[l][0].get("side") == "dollars")
    open(os.path.join(DOCS, "index.html"), "w", encoding="utf-8").write(hub.replace("__DUST_CARDS__", dust).replace("__DOLLAR_CARDS__", dollars))
    print("built", len(routes), "routes + hub")

if __name__ == "__main__":
    build()
