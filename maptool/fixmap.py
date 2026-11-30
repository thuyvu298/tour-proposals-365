"""Redraw route legs on a teal route-map PNG.

erase(a, b): remove the dashed leg between dots a and b (small teal dash pieces inside their box)
draw(a, b, bow): add a dashed leg a -> b, matching the map's dash style (bow = sideways bend in px)
"""
import numpy as np
from collections import Counter
from PIL import Image, ImageDraw
from cc import components, teal_mask

TEAL = (0, 147, 171, 255)
DASH, GAP, WIDTH, DOT_R = 13, 8, 3.6, 14


class Map:
    def __init__(self, path):
        self.a = np.array(Image.open(path).convert("RGBA"))

    def erase(self, box):
        """box = (x0, y0, x1, y1): every small dash piece inside it is removed (dots/labels/connectors are too big)"""
        x0, y0, x1, y1 = box
        box = teal_mask(self.a)[y0:y1, x0:x1]
        kill = np.zeros(self.a.shape[:2], bool)
        for ys, xs in components(box):
            if len(ys) < 90 and np.ptp(ys) < 20 and np.ptp(xs) < 20:   # a dash piece, not a label or connector
                kill[ys + y0, xs + x0] = True
        grow = kill.copy()                                             # take in anti-aliased edges
        for dy in (-2, -1, 0, 1, 2):
            for dx in (-2, -1, 0, 1, 2):
                grow |= np.roll(np.roll(kill, dy, 0), dx, 1)
        src = self.a.copy()
        for y, x in zip(*np.nonzero(grow)):
            win = src[y - 5:y + 6, x - 5:x + 6].reshape(-1, 4)
            ok = ~grow[y - 5:y + 6, x - 5:x + 6].reshape(-1)
            self.a[y, x] = Counter(map(tuple, win[ok])).most_common(1)[0][0]
        return int(kill.sum())

    def draw(self, p, q, bow=0):
        S = 4
        p, q = np.array(p, float), np.array(q, float)
        n = np.array([-(q - p)[1], (q - p)[0]]); n /= np.linalg.norm(n)
        c = (p + q) / 2 + n * bow
        t = np.linspace(0, 1, 4000)[:, None]
        pts = (1 - t) ** 2 * p + 2 * (1 - t) * t * c + t ** 2 * q
        seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
        L = seg[-1]
        layer = Image.new("RGBA", (self.a.shape[1] * S, self.a.shape[0] * S), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        s = DOT_R
        while s + DASH < L - DOT_R:
            part = pts[(seg >= s) & (seg <= s + DASH)] * S
            d.line([tuple(x) for x in part], fill=TEAL, width=int(WIDTH * S))
            s += DASH + GAP
        layer = layer.resize((self.a.shape[1], self.a.shape[0]), Image.LANCZOS)
        base = Image.fromarray(self.a)
        base.alpha_composite(layer)
        self.a = np.array(base)

    def save(self, path):
        Image.fromarray(self.a).save(path, optimize=True)
