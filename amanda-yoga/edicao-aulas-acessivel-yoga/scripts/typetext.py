"""Typewriter title on the wall, in the style of Amanda's Canva edits."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts', 'OpenSans-Regular.ttf')


class Title:
    def __init__(self, lines, cx, y_first, size=54, gap=85, t0=30.0, type_dur=2.5, hold=60.0, fade=0.5):
        self.font = ImageFont.truetype(FONT, size)
        self.lines, self.cx, self.y0, self.gap = lines, cx, y_first, gap
        self.t0, self.type_dur, self.hold, self.fade = t0, type_dur, hold, fade
        self.total_chars = sum(len(l) for l in lines)
        # pre-render each line as an alpha mask with a soft shadow
        self.imgs = []
        for i, l in enumerate(lines):
            w = int(self.font.getlength(l)) + 8
            h = size + 30
            im = Image.new('L', (w, h), 0)
            ImageDraw.Draw(im).text((4, 4), l, font=self.font, fill=255)
            a = np.asarray(im).astype(np.float32) / 255.0
            x = int(round(cx - (w - 8) / 2)) - 4
            y = int(round(y_first + i * gap)) - 4
            # character right edges, to reveal letter by letter
            edges = [4 + self.font.getlength(l[:k]) for k in range(len(l) + 1)]
            self.imgs.append((a, x, y, edges))
        self.char_times = []

    def char_times_list(self):
        """Times at which each character appears (for the typing sound)."""
        step = self.type_dur / max(1, self.total_chars)
        out, k = [], 0
        for l in self.lines:
            for ch in l:
                if ch != ' ':
                    out.append(self.t0 + k * step)
                k += 1
        return out

    def apply(self, frame, t):
        if t < self.t0 or t > self.t0 + self.hold:
            return frame
        shown = self.total_chars if self.type_dur <= 0 else int((t - self.t0) / self.type_dur * self.total_chars) + 1
        op = 1.0
        if t > self.t0 + self.hold - self.fade:
            op = max(0.0, (self.t0 + self.hold - t) / self.fade)
        used = 0
        H, W = frame.shape[:2]
        for (a, x, y, edges), l in zip(self.imgs, self.lines):
            n = min(len(l), max(0, shown - used))
            used += len(l)
            if n <= 0:
                continue
            cut = int(np.ceil(edges[n])) if n < len(l) else a.shape[1]
            aa = a[:, :cut] * op
            h, w = aa.shape
            x0, y0 = max(0, x), max(0, y)
            x1, y1 = min(W, x + w), min(H, y + h)
            if x1 <= x0 or y1 <= y0:
                continue
            sub = aa[y0 - y:y1 - y, x0 - x:x1 - x][..., None]
            roi = frame[y0:y1, x0:x1].astype(np.float32)
            frame[y0:y1, x0:x1] = (roi * (1 - sub) + 255 * sub).astype(np.uint8)
        return frame
