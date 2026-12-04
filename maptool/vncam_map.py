"""Route map for the Vietnam & Cambodia tour, built from the Indochina Discovery map base:
wipe its teal route layer (dots, dashes, labels) except the Paracel/Spratly labels, then draw this route."""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

SRC, OUT = "../tours/vncam/img/base_map.png", "../tours/vncam/img/route_map.png"
TEAL = (0, 147, 171, 255)
a = np.array(Image.open(SRC).convert("RGBA"))
r, g, b, al = [a[..., i].astype(int) for i in range(4)]
teal = (al > 60) & (b > 100) & (g > 80) & (r < 140) & (b - r > 40)
white_txt = (r > 200) & (g > 200) & (b > 200)
keep = np.zeros_like(teal)
keep[478:514, 595:845] = True      # PARACEL ISLANDS label
keep[1075:1125, 630:885] = True    # SPRATLY ISLANDS label
# label boxes contain white text: wipe the whole box area of each teal label
mask = (teal & ~keep).astype(np.uint8)
k = cv2.getStructuringElement(cv2.MORPH_RECT, (25, 9))
closed = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, k)
mask = (cv2.dilate(closed, np.ones((5, 5), np.uint8)) > 0) & ~keep
rgb = cv2.cvtColor(a[..., :3], cv2.COLOR_RGB2BGR)
alpha = a[..., 3].copy()
# transparent background -> paint white first so inpaint has a defined value
rgb[alpha < 10] = 255
fixed = cv2.inpaint(rgb, mask.astype(np.uint8) * 255, 6, cv2.INPAINT_TELEA)
out = cv2.cvtColor(fixed, cv2.COLOR_BGR2RGB)
# snap wiped pixels to the map's two flat colours: land grey (opaque) or sea (transparent)
lum = out.mean(axis=2)
new_alpha = alpha.copy()
land_px = mask & (lum < 240)
out[land_px] = (213, 214, 213); new_alpha[land_px] = 255
new_alpha[mask & ~land_px] = 0
new_alpha[514:536, 585:625] = 0   # leftover of the old HUE label over the sea
base = Image.fromarray(np.dstack([out, new_alpha]))

S = 4
W, Hh = base.size
lay = Image.new("RGBA", (W * S, Hh * S), (0, 0, 0, 0))
d = ImageDraw.Draw(lay)
P = {  # pixel positions (lat/lon converted with the base map's own scale)
    "Hanoi": (381, 279), "Ninh Binh": (388, 329), "Lan Ha Bay": (455, 296),
    "Da Nang": (522, 591), "Hoi An": (536, 610), "Ho Chi Minh City": (433, 930),
    "Mekong Delta": (412, 960), "Siem Reap": (260, 766),
}
DASH, GAP, WIDTH, DOT_R = 13, 8, 3.6, 12


def leg(p, q, bow=0):
    p, q = np.array(P[p], float), np.array(P[q], float)
    n = np.array([-(q - p)[1], (q - p)[0]]); n /= np.linalg.norm(n)
    c = (p + q) / 2 + n * bow
    t = np.linspace(0, 1, 4000)[:, None]
    pts = (1 - t) ** 2 * p + 2 * (1 - t) * t * c + t ** 2 * q
    seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
    s = DOT_R
    while s + DASH < seg[-1] - DOT_R:
        part = pts[(seg >= s) & (seg <= s + DASH)] * S
        d.line([tuple(x) for x in part], fill=TEAL, width=int(WIDTH * S))
        s += DASH + GAP


leg("Hanoi", "Ninh Binh", -6)
leg("Hanoi", "Lan Ha Bay", -12)
leg("Hanoi", "Da Nang", -40)          # cruise returns to Hanoi, flight leaves from Noi Bai
leg("Da Nang", "Hoi An", 0)
leg("Da Nang", "Ho Chi Minh City", -40)
leg("Ho Chi Minh City", "Mekong Delta", 6)
leg("Ho Chi Minh City", "Siem Reap", 40)
for x, y in P.values():
    d.ellipse([(x - DOT_R) * S, (y - DOT_R) * S, (x + DOT_R) * S, (y + DOT_R) * S], fill=TEAL)

font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 22 * S)
LAB = {  # label box anchor (left, top) and connector elbow
    "Hanoi": ((195, 215), "left"), "Lan Ha Bay": ((520, 245), "right"), "Ninh Binh": ((175, 345), "left"),
    "Da Nang": ((585, 548), "right"), "Hoi An": ((590, 615), "right"),
    "Ho Chi Minh City": ((490, 878), "right"), "Mekong Delta": ((475, 985), "right"),
    "Siem Reap": ((70, 690), "left"),
}
for name, ((lx, ly), side) in LAB.items():
    txt = name.upper()
    tw = d.textlength(txt, font=font) / S
    bw, bh = tw + 24, 34
    d.rectangle([lx * S, ly * S, (lx + bw) * S, (ly + bh) * S], fill=TEAL)
    d.text(((lx + 12) * S, (ly + 6) * S), txt, font=font, fill="white")
    px, py = P[name]
    ex = lx + bw if side == "left" else lx
    ey = ly + bh / 2
    d.line([(ex * S, ey * S), (px * S, ey * S), (px * S, py * S)], fill=TEAL, width=3 * S)

lay = lay.resize((W, Hh), Image.LANCZOS)
base.alpha_composite(lay)
base.save(OUT, optimize=True)
print("ok", OUT)
