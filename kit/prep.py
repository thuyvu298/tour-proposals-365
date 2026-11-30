"""Prepare a tour folder: python3 -I kit/prep.py tours/<key>

- converts src/media/imageN.* -> img/imgN.jpg (max 1100px) and keeps PNGs (map) as img/imgN.png
- prints, in document order, which images sit under which day heading (with alt text)
- flags look-alike photos (perceptual hash) WITHIN a day and ACROSS the tour
"""
import re, sys
from pathlib import Path
from PIL import Image

T = Path(sys.argv[1]).resolve()
md = (T / "src/orig.md").read_text()
out = T / "img"
out.mkdir(exist_ok=True)


def num(p):
    return int(re.findall(r"\d+", p.stem)[0])


def dhash(im, n=12):
    g = im.convert("L").resize((n + 1, n))
    px = list(g.tobytes())
    return [px[r * (n + 1) + c] > px[r * (n + 1) + c + 1] for r in range(n) for c in range(n)]


hashes = {}
for f in sorted((T / "src/media").iterdir(), key=num):
    n, im = num(f), Image.open(f)
    if f.suffix.lower() == ".png" and im.mode in ("RGBA", "LA", "P"):
        im.thumbnail((900, 1400)); im.save(out / f"img{n}.png", optimize=True)
    rgb = im.convert("RGB"); rgb.thumbnail((1100, 1100)); rgb.save(out / f"img{n}.jpg", quality=80, optimize=True)
    hashes[n] = dhash(rgb)

# document order: image refs grouped under the latest "Day NN" heading
section, by_sec = "front", {}
for line in re.split(r"(?=\*\*Day\s*\d+)|(?=!\[)", md):
    m = re.match(r"\*\*Day\s*(\d+)", line)
    if m:
        section = f"Day {int(m.group(1)):02d}"
    for alt, ref in re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", line):
        by_sec.setdefault(section, []).append((num(Path(ref)), " ".join(alt.split())[:70]))

seen = {}
for sec, imgs in by_sec.items():
    print(f"\n{sec}:")
    for n, alt in imgs:
        tag = "  (repeat ref)" if n in seen else ""
        seen.setdefault(n, sec)
        print(f"   img{n:<3} {Image.open(out / f'img{n}.jpg').size}  {alt}{tag}")


def dist(a, b):
    return sum(x != y for x, y in zip(hashes[a], hashes[b]))


print("\nLook-alike pairs (hash distance <= 30 of 144; 0 = identical):")
items = [(s, n) for s, imgs in by_sec.items() for n, _ in imgs if n in hashes]
found = False
for i, (s1, a) in enumerate(items):
    for s2, b in items[i + 1:]:
        if a != b and dist(a, b) <= 30:
            found = True
            print(f"   img{a} ({s1})  ~  img{b} ({s2})  d={dist(a, b)}  {'SAME DAY' if s1 == s2 else 'different days'}")
        elif a == b:
            found = True
            print(f"   img{a} used in {s1} and {s2} (same file)  {'SAME DAY' if s1 == s2 else 'different days'}")
print("   none" if not found else "")
