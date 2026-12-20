"""Proses frame biasa (semua ukuran jadi satu folder) -> public/templates (WebP + thumbnail + manifest.json).

Struktur input: satu folder berisi PNG (nama bebas, mis. "biasa (16).png"). Jumlah foto per frame
dibaca otomatis dari jumlah lubang transparan, jadi frame 2/3/4/6 foto boleh dicampur.

Pakai: python3 scripts/build-biasa.py "<folder biasa>" public/templates
Edit NAMES untuk memberi nama (kunci = nomor di nama file)."""
import sys, json, os, re, glob
import numpy as np
from PIL import Image
from scipy import ndimage

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
for f in glob.glob(f"{out}/frame-*.webp"): os.remove(f)

NAMES = {}  # contoh: {"16": "Golden Hearts"}; default "Frame 16"
MAX_H = 2400
PAD = 3

def key_of(p):
    m = re.search(r"(\d+)", os.path.basename(p)); return int(m.group(1)) if m else 0

entries = []
for p in sorted(glob.glob(f"{src}/*.png"), key=key_of):
    key = key_of(p)
    im = Image.open(p).convert("RGBA")
    k = min(1.0, MAX_H / im.height)
    if k < 1: im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    W, H = im.size
    lab, _ = ndimage.label(np.array(im.split()[3]) < 40)
    boxes = []
    for i, sl in enumerate(ndimage.find_objects(lab), 1):
        cnt = (lab[sl] == i).sum(); h = sl[0].stop - sl[0].start; w = sl[1].stop - sl[1].start
        if cnt >= W * H * 0.012 and w * h < W * H * 0.85:
            x0, y0 = max(0, sl[1].start - PAD), max(0, sl[0].start - PAD)
            boxes.append({"x": x0, "y": y0, "w": min(W, sl[1].stop + PAD) - x0, "h": min(H, sl[0].stop + PAD) - y0})
    boxes.sort(key=lambda b: b["y"] + b["h"] / 2)
    rows = []
    for b in boxes:
        for r in rows:
            if abs(r[0]["y"] + r[0]["h"] / 2 - (b["y"] + b["h"] / 2)) < r[0]["h"] * 0.5: r.append(b); break
        else: rows.append([b])
    rects = [b for r in rows for b in sorted(r, key=lambda b: b["x"])]
    n = len(rects)
    if n not in (1, 2, 3, 4, 6):
        print(f"SKIP {os.path.basename(p)}: terdeteksi {n} lubang (harus 1/2/3/4/6)"); continue
    fid = f"frame-{key:02d}"
    im.save(f"{out}/{fid}.webp", "WEBP", quality=90, alpha_quality=100, method=6)
    th = im.copy(); th.thumbnail((360, 540)); th.save(f"{out}/{fid}-thumb.webp", "WEBP", quality=85, alpha_quality=100)
    entries.append({"id": fid, "name": NAMES.get(str(key), f"Frame {key:02d}"), "slots": n, "src": f"{fid}.webp",
                    "thumb": f"{fid}-thumb.webp", "width": W, "height": H, "photoSlots": rects})
    print(f"OK {n} foto  {os.path.basename(p)}  {W}x{H}")
json.dump({"replaceBuiltin": True, "templates": entries}, open(f"{out}/manifest.json", "w"), indent=1)
