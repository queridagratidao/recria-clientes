import sys; sys.path.insert(0, '/home/claude')
from didatico import *
import typetext as _tt
def fade(t, a, b, r=0.5):
    if t < a or t > b: return 0.0
    return min(1.0, (t - a) / r, (b - t) / r)
def title(lines, t0=30.0, size=59):
    return _tt.Title(lines, cx=390, y_first=538, size=size, gap=82, t0=t0, type_dur=3.0, hold=20.0)
def ben(title_, items, t0, hold=25.0):
    return Bullets(title_, items, x=40, y=512, t0=t0, hold=hold, size=34, type_dur=4.0)
def make_post(scenes, BEN):
    """scenes: list of (Zoom, [(a, b, drawfn(d, m, t))...])"""
    def post(frame, t):
        for Z, parts in scenes:
            if Z.k(t) > 0:
                frame = Z.apply(frame, t)
                for a, b, fn in parts:
                    al = fade(t, a, b)
                    if al > 0:
                        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
                        fn(d, lambda p, Z=Z: Z.map(p, t), t)
                        frame = composite(frame, lay, al)
        return BEN.apply(frame, t)
    return post
def lab_arrow(d, m, target, txt, off, lab_off=None, size=32, anchor='ma'):
    """arrow from target+off to target (mapped), label near arrow tail"""
    p = m(target); q = p + np.float32(off)
    arrow(d, q, p)
    lo = np.float32(lab_off) if lab_off is not None else np.float32([0, -20 if off[1] < 0 else 20])
    lines = txt.count('\n') + 1
    y = q[1] + lo[1] - (size * 1.25 * lines + 24 if off[1] <= 0 else 0)
    label(d, (q[0] + lo[0], y), txt, size, anchor)
