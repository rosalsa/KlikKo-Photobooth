"""Proses frame K-Pop per grup -> public/templates/kpop (WebP + thumbnail + cover + manifest.json).

Struktur input:
    <folder kpop>/AESPA/*.png, <folder kpop>/bts/*.png, ...   (satu folder per grup)
    <folder cover>/<grup>.jpeg                                (opsional, foto sampul tiap grup; nama file = nama folder grup, huruf besar/kecil bebas)

Pakai: python3 scripts/build-kpop.py "<folder kpop>" public/templates/kpop ["<folder cover>"]

Pada frame K-Pop sosok idol adalah bagian TIDAK transparan di dalam jendela foto; foto user ditaruh
di belakang frame. Posisi jendela = gabungan semua frame grup itu yang layout-nya sama, supaya tidak
menyempit saat tangan/rambut idol menyentuh tepi jendela.
Edit LABELS untuk mengatur nama tampil grup dan ORDER untuk urutannya."""
import sys, os, re, glob, json
import numpy as np
from PIL import Image
from scipy import ndimage

src, out = sys.argv[1], sys.argv[2]
covers = sys.argv[3] if len(sys.argv) > 3 else None
os.makedirs(out, exist_ok=True)
for f in glob.glob(f"{out}/*.webp"): os.remove(f)

LABELS = {"aespa": "aespa", "bts": "BTS", "cortis": "CORTIS", "enhypen": "ENHYPEN", "ive": "IVE", "nct": "NCT"}
ORDER = ["bts", "nct", "enhypen", "aespa", "ive", "cortis"]
PAD = 3
MAX_H = 2400

def holes(im):
    a = np.array(im.split()[3]); H, W = a.shape
    lab, _ = ndimage.label(a < 40); boxes = []
    for i, sl in enumerate(ndimage.find_objects(lab), 1):
        cnt = (lab[sl] == i).sum(); h = sl[0].stop - sl[0].start; w = sl[1].stop - sl[1].start
        if cnt >= W * H * 0.012 and w * h < W * H * 0.85:
            boxes.append([sl[1].start, sl[0].start, sl[1].stop, sl[0].stop])
    boxes.sort(key=lambda b: (b[1] + b[3]) / 2)
    return boxes

def num(p):
    m = re.search(r"(\d+)", os.path.basename(p)); return int(m.group(1)) if m else 0

dirs = sorted([d for d in glob.glob(f"{src}/*/") ], key=lambda d: (ORDER.index(os.path.basename(d.rstrip('/')).lower()) if os.path.basename(d.rstrip('/')).lower() in ORDER else 99, d))
groups, entries = [], []
for d in dirs:
    gname = os.path.basename(d.rstrip("/")); gid = gname.lower()
    files = sorted(glob.glob(f"{d}/*.png"), key=num)
    frames = [(p, Image.open(p).convert("RGBA")) for p in files]
    frames = [(p, im, holes(im)) for p, im in frames]
    union = {}
    for p, im, b in frames:
        key = (len(b), im.size)
        if key not in union: union[key] = [list(x) for x in b]
        else:
            for i, x in enumerate(b):
                u = union[key][i]; u[0] = min(u[0], x[0]); u[1] = min(u[1], x[1]); u[2] = max(u[2], x[2]); u[3] = max(u[3], x[3])
    count = 0
    for idx, (p, im, b) in enumerate(frames, 1):
        n = len(b); W, H = im.size
        if n not in (1, 2, 3, 4, 6): print(f"SKIP {gid}/{os.path.basename(p)}: {n} lubang"); continue
        rects = []
        for u in union[(n, im.size)]:
            x0, y0 = max(0, u[0] - PAD), max(0, u[1] - PAD)
            rects.append({"x": x0, "y": y0, "w": min(W, u[2] + PAD) - x0, "h": min(H, u[3] + PAD) - y0})
        k = min(1.0, MAX_H / H)
        if k < 1:
            im = im.resize((round(W * k), round(H * k)), Image.LANCZOS)
            rects = [{kk: round(v * k) for kk, v in r.items()} for r in rects]; W, H = im.size
        fid = f"{gid}-{num(p):02d}"
        im.save(f"{out}/{fid}.webp", "WEBP", quality=95, alpha_quality=100, method=6)
        th = im.copy(); th.thumbnail((300, 900)); th.save(f"{out}/{fid}-thumb.webp", "WEBP", quality=88, alpha_quality=100)
        count += 1
        entries.append({"id": fid, "name": f"{LABELS.get(gid, gname)} {idx:02d}", "group": gid, "slots": n, "src": f"{fid}.webp",
                        "thumb": f"{fid}-thumb.webp", "width": W, "height": H, "photoSlots": rects})
    cover = None
    if covers:
        for c in glob.glob(f"{covers}/*"):
            if os.path.splitext(os.path.basename(c))[0].lower() == gid:
                im = Image.open(c).convert("RGB"); im.thumbnail((640, 640)); im.save(f"{out}/cover-{gid}.webp", "WEBP", quality=85); cover = f"cover-{gid}.webp"
    groups.append({"id": gid, "name": LABELS.get(gid, gname), "cover": cover, "count": count})
    print(f"OK {gid}: {count} frame, cover={cover}")
json.dump({"groups": groups, "templates": entries}, open(f"{out}/manifest.json", "w"), indent=1, ensure_ascii=False)
