"""Zoom suave + esquemas com setas e textos + lista de benefícios digitando."""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

FONT = '/home/claude/fonts/OpenSans-Regular.ttf'
W, H = 1920, 1080
ACC = (255, 209, 102)      # amarelo quente das setas
LBL_BG = (40, 28, 30, 170) # caixa escura translúcida


def ease(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)


class Zoom:
    def __init__(self, t_in, t_out, center, scale, ramp=1.0):
        self.t_in, self.t_out, self.c, self.s, self.r = t_in, t_out, np.float32(center), scale, ramp

    def k(self, t):
        if t < self.t_in or t > self.t_out + self.r: return 0.0
        if t < self.t_in + self.r: return ease((t - self.t_in) / self.r)
        if t > self.t_out: return 1 - ease((t - self.t_out) / self.r)
        return 1.0

    def params(self, t):
        k = self.k(t)
        s = 1 + (self.s - 1) * k
        c = np.float32([W / 2, H / 2]) * (1 - k) + self.c * k
        return s, c, k

    def apply(self, frame, t):
        s, c, k = self.params(t)
        if k <= 0: return frame
        M = np.float32([[s, 0, W / 2 - s * c[0]], [0, s, H / 2 - s * c[1]]])
        return cv2.warpAffine(frame, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

    def map(self, p, t):
        s, c, _ = self.params(t)
        return (np.float32(p) - c) * s + np.float32([W / 2, H / 2])


def _font(sz): return ImageFont.truetype(FONT, sz)


def arrow(d, p0, p1, w=7, col=ACC, head=26):
    p0, p1 = np.float32(p0), np.float32(p1)
    v = p1 - p0; L = np.linalg.norm(v) + 1e-6; u = v / L; n = np.float32([-u[1], u[0]])
    base = p1 - u * head
    d.line([tuple(p0), tuple(base)], fill=(255, 255, 255, 255), width=w + 4)
    d.line([tuple(p0), tuple(base)], fill=col + (255,), width=w)
    tri = [tuple(p1 + u * 3), tuple(base + n * head * 0.62), tuple(base - n * head * 0.62)]
    d.polygon(tri, fill=(255, 255, 255, 255))
    tri2 = [tuple(p1), tuple(base + n * head * 0.48 + u * 2), tuple(base - n * head * 0.48 + u * 2)]
    d.polygon(tri2, fill=col + (255,))


def curved_arrow(d, pts, w=7, col=ACC):
    pts = [tuple(map(float, p)) for p in pts]
    d.line(pts[:-1], fill=(255, 255, 255, 255), width=w + 4, joint='curve')
    d.line(pts[:-1], fill=col + (255,), width=w, joint='curve')
    arrow(d, pts[-2], pts[-1], w, col)


def dashed(d, p0, p1, col=(255, 255, 255), w=4, dash=14):
    p0, p1 = np.float32(p0), np.float32(p1)
    L = np.linalg.norm(p1 - p0); u = (p1 - p0) / (L + 1e-6)
    x = 0.0
    while x < L:
        a = p0 + u * x; b = p0 + u * min(L, x + dash)
        d.line([tuple(a), tuple(b)], fill=col + (255,), width=w)
        x += dash * 1.8


def label(d, xy, text, size=34, anchor='la', pad=12):
    f = _font(size)
    lines = text.split('\n')
    wmax = max(f.getlength(l) for l in lines); lh = size * 1.25
    x, y = xy
    if anchor[0] == 'm': x -= wmax / 2 + pad
    if anchor[0] == 'r': x -= wmax + 2 * pad
    d.rounded_rectangle([x, y, x + wmax + 2 * pad, y + lh * len(lines) + 2 * pad - size * 0.2], radius=14, fill=LBL_BG)
    for i, l in enumerate(lines):
        d.text((x + pad, y + pad + i * lh - size * 0.12), l, font=f, fill=(255, 255, 255, 255))


def books(d, cx, by, wbook=150, n=3):
    cols = [(196, 120, 90), (122, 158, 114), (200, 169, 110)]
    for i in range(n):
        y1 = by - i * 34; y0 = y1 - 30
        off = (-8, 6, -3)[i % 3]
        d.rounded_rectangle([cx - wbook / 2 + off, y0, cx + wbook / 2 + off, y1], radius=5,
                            fill=cols[i % 3] + (255,), outline=(255, 255, 255, 255), width=3)


def composite(frame, layer, alpha=1.0):
    a = np.asarray(layer).astype(np.float32)
    if alpha <= 0: return frame
    rgb = a[..., :3][..., ::-1]; al = a[..., 3:4] / 255.0 * alpha
    return (frame.astype(np.float32) * (1 - al) + rgb * al).astype(np.uint8)


class Bullets:
    """Lista digitando na parede (mesmo estilo do título)."""
    def __init__(self, title, items, x, y, t0, hold=20.0, size=38, type_dur=4.0, fade=0.5):
        self.lines = [title] + ['• ' + i for i in items]
        self.sizes = [size + 6] + [size] * len(items)
        self.x, self.y, self.t0, self.hold, self.type_dur, self.fade = x, y, t0, hold, type_dur, fade
        self.total = sum(len(l) for l in self.lines)

    def apply(self, frame, t):
        if t < self.t0 or t > self.t0 + self.hold: return frame
        shown = int((t - self.t0) / self.type_dur * self.total) + 1
        op = 1.0 if t < self.t0 + self.hold - self.fade else max(0.0, (self.t0 + self.hold - t) / self.fade)
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        y, used = self.y, 0
        for l, sz in zip(self.lines, self.sizes):
            n = min(len(l), max(0, shown - used)); used += len(l)
            if n > 0:
                d.text((self.x + 2, y + 2), l[:n], font=_font(sz), fill=(40, 10, 25, 110))
                d.text((self.x, y), l[:n], font=_font(sz), fill=(255, 255, 255, 255))
            y += int(sz * 1.45)
        return composite(frame, lay, op)
