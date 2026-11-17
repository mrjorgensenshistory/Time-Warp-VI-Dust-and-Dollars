"""Download the verified Library of Congress public-domain photographs and resize for the web.
Every URL here was HEAD-checked by the fact-check pass (research/*.md). Rights: "No known restrictions."
Run from the repo root:  python -I tools/fetch_photos.py
"""
import os, sys, urllib.request
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "assets", "img")
os.makedirs(OUT, exist_ok=True)
T = "https://tile.loc.gov/storage-services/service/pnp/"

PHOTOS = {
    # Henderson — Rothstein, Cimarron County OK, Apr 1936; Lange TX panhandle 1938
    "hen_storm_family": T + "ppmsc/00200/00241v.jpg",
    "hen_buried": T + "fsa/8b27000/8b27500/8b27548v.jpg",
    "hen_boise": T + "fsa/8b27000/8b27500/8b27561v.jpg",
    "hen_abandoned": T + "fsa/8b38000/8b38300/8b38302v.jpg",
    "hen_erosion": T + "fsa/8b38000/8b38300/8b38346v.jpg",
    "hen_contour": T + "fsa/8b32000/8b32400/8b32420v.jpg",
    "hen_implements": T + "fsa/8b38000/8b38200/8b38294v.jpg",
    # Thompson — Lange, Nipomo Mar 1936 and California 1936-37
    "tho_mm": T + "fsa/8b29000/8b29500/8b29516v.jpg",
    "tho_mm_thumb": T + "ppmsca/12800/12883v.jpg",
    "tho_tent": T + "fsa/8b29000/8b29500/8b29523v.jpg",
    "tho_nursing": T + "fsa/8b29000/8b29500/8b29525v.jpg",
    "tho_teen": T + "fsa/8b29000/8b29500/8b29527v.jpg",
    "tho_fileprint": T + "ppmsca/03000/03054v.jpg",
    "tho_peahome1": T + "fsa/8b27000/8b27000/8b27077v.jpg",
    "tho_peahome2": T + "fsa/8b27000/8b27000/8b27080v.jpg",
    "tho_blythe": T + "fsa/8b38000/8b38400/8b38481v.jpg",
    "tho_towardla": T + "fsa/8b31000/8b31700/8b31799v.jpg",
    # Waters — Bonus Army 1932
    "wat_capitolsteps": T + "cph/3a30000/3a31000/3a31600/3a31675r.jpg",
    "wat_lawn_night": T + "ppmsca/53100/53145v.jpg",
    "wat_shacks": T + "npcc/31000/31013v.jpg",
    "wat_shacks2": T + "npcc/31000/31012v.jpg",
    "wat_tomb": T + "hec/36800/36888v.jpg",
    "wat_camp2": T + "hec/36800/36887v.jpg",
    "wat_downtown": T + "cph/3a20000/3a23000/3a23700/3a23786r.jpg",
    "wat_burned": T + "hec/36900/36936v.jpg",
    "wat_march": T + "cph/3a50000/3a52000/3a52200/3a52296r.jpg",
    # Perkins — Harris & Ewing, FSA/OWI, posters
    "per_testify": T + "hec/38200/38273v.jpg",
    "per_portrait": T + "hec/21800/21834v.jpg",
    "per_cabinet": T + "hec/25000/25045v.jpg",
    "per_breadline": T + "fsa/8e01000/8e01500/8e01560v.jpg",
    "per_court": T + "hec/33900/33915v.jpg",
    "per_court_ext": T + "hec/29200/29261v.jpg",
    "per_poster": T + "ppmsca/07200/07216v.jpg",
    "per_ssb_office": T + "hec/29000/29042v.jpg",
    # Dollinger — Sheldon Dick, Flint, Jan–Feb 1937; Palmer, Detroit 1942
    "dol_window": T + "fsa/8c28000/8c28600/8c28670v.jpg",
    "dol_inside": T + "fsa/8c28000/8c28600/8c28669v.jpg",
    "dol_sleeping": T + "fsa/8c28000/8c28600/8c28672v.jpg",
    "dol_auxiliary": T + "fsa/8c28000/8c28600/8c28667v.jpg",
    "dol_kitchen": T + "fsa/8c28000/8c28600/8c28660v.jpg",
    "dol_guard": T + "fsa/8c28000/8c28600/8c28663v.jpg",
    "dol_machinegun": T + "fsa/8c28000/8c28600/8c28664v.jpg",
    "dol_assembly": T + "fsa/8b01000/8b01800/8b01819v.jpg",
    # Cobb — Rothstein Alabama Apr 1937; Evans Alabama 1936; Lange 1936
    "cob_plowing": T + "fsa/8b36000/8b36000/8b36026v.jpg",
    "cob_coop": T + "fsa/8b36000/8b36000/8b36021v.jpg",
    "cob_dogrun": T + "fsa/8b36000/8b36000/8b36019v.jpg",
    "cob_cabin": T + "fsa/8b36000/8b36000/8b36025v.jpg",
    "cob_picking": T + "fsa/8a44000/8a44600/8a44695v.jpg",
    "cob_hoe": T + "fsa/8b29000/8b29500/8b29581v.jpg",
    "cob_store": T + "fsa/8c52000/8c52400/8c52410v.jpg",
    "cob_courthouse": T + "fsa/8c52000/8c52900/8c52931v.jpg",
    # Social Security Administration history archive (U.S. government work)
    "per_signing": "https://www.ssa.gov/history/pics/FinalFDR%20Signing3.jpg",
}

def trim(im, thresh=60, maxfrac=0.08):
    """Crop the dark film-edge border that LOC negative scans carry (handwritten IDs on the margin)."""
    g = im.convert("L"); w, h = g.size; px = g.load()
    def row_mean(y): return sum(px[x, y] for x in range(0, w, 4)) / len(range(0, w, 4))
    def col_mean(x): return sum(px[x, y] for y in range(0, h, 4)) / len(range(0, h, 4))
    top = 0
    while top < h * maxfrac and row_mean(top) < thresh: top += 1
    bot = h
    while bot > h * (1 - maxfrac) and row_mean(bot - 1) < thresh: bot -= 1
    left = 0
    while left < w * maxfrac and col_mean(left) < thresh: left += 1
    right = w
    while right > w * (1 - maxfrac) and col_mean(right - 1) < thresh: right -= 1
    pad = 6  # eat a little further in: the border fades
    return im.crop((min(left + pad, w // 4), min(top + pad, h // 4), max(right - pad, w * 3 // 4), max(bot - pad, h * 3 // 4)))

def fetch(name, url, maxw=1280, q=78):
    dst = os.path.join(OUT, name + ".jpg")
    if os.path.exists(dst):
        print("skip", name); return
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120 Safari/537.36"})
    try:
        data = urllib.request.urlopen(req, timeout=60).read()
    except Exception as e:
        print("FAIL", name, e); return
    tmp = dst + ".orig"
    open(tmp, "wb").write(data)
    try:
        im = trim(Image.open(tmp).convert("RGB"))
        if im.width > maxw:
            im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
        im.save(dst, "JPEG", quality=q, optimize=True, progressive=True)
        print("ok", name, im.size, os.path.getsize(dst)//1024, "KB")
    except Exception as e:
        print("BAD IMAGE", name, e)
    finally:
        if os.path.exists(tmp): os.remove(tmp)

if __name__ == "__main__":
    want = sys.argv[1:] or list(PHOTOS)
    for n in want:
        fetch(n, PHOTOS[n])
