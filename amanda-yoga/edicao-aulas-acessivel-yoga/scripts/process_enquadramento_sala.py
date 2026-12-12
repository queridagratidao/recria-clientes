import cv2, numpy as np, pickle, subprocess, sys
W, H = 1920, 1080
D = pickle.load(open('assets.pkl', 'rb'))
segs, small = D['segs'], D['small']
ORDER = 'ABCD'
BOUND = []

def seg_for(t, fr):
    i = sum(t > b for b in BOUND)
    cands = {ORDER[i]}
    for b in BOUND:
        if abs(t - b) < 0.8:
            j = BOUND.index(b); cands |= {ORDER[j], ORDER[j + 1]}
    if len(cands) == 1:
        return ORDER[i]
    sm = cv2.resize(fr, (240, 135), interpolation=cv2.INTER_AREA).astype(np.float32)
    return min(cands, key=lambda s: np.median(np.abs(sm - small[s])))

TVM = segs['A']['tv']; GLM = segs['A']['glass']
tv_box = cv2.boundingRect(TVM); gl_box = cv2.boundingRect(GLM)
x, y, w, h = tv_box if tv_box[2] > 0 else (0, 0, 8, 8); tv_a = cv2.GaussianBlur(TVM[y:y+h, x:x+w].astype(np.float32) / 255, (0, 0), 3)[..., None]
x, y, w, h = gl_box if gl_box[2] > 0 else (0, 0, 8, 8); gl_a = cv2.GaussianBlur(GLM[y:y+h, x:x+w].astype(np.float32) / 255, (0, 0), 15)[..., None]
clahe = cv2.createCLAHE(clipLimit=1.6, tileGridSize=(6, 6))

import sys as _sys, os as _os; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import bp as _bp
_PL = cv2.imread('plate.png')
BPP = _bp.build(_PL, _bp.detect_outlet(_PL, (580, 735, 630, 810)), (638, 750.5), pad=4)

import typetext as _tt
import json as _json
_TC = _json.load(open('titulo.json', encoding='utf-8')) if _os.path.exists('titulo.json') else None
class _NoTitle:
    def apply(self, f, t): return f
TITLE = _tt.Title(_TC['linhas'], cx=390, y_first=538, size=_TC.get('tamanho', 59), gap=82, t0=_TC.get('inicio', 30.0), type_dur=3.0, hold=_TC.get('duracao', 60.0)) if _TC else _NoTitle()

def fix(fr, t):
    src0 = fr.copy()
    s = seg_for(t, fr)
    it = segs[s]; z = it['z']
    out = fr
    for b in it['boxes']:
        x0, y0, x1, y1 = b['box']
        roi = fr[y0:y1, x0:x1].astype(np.float32)
        pl = b['plate'].astype(np.float32)
        # global gain match (lighting drift)
        g = (np.median(roi.reshape(-1, 3), 0) + 1) / (np.median(pl.reshape(-1, 3), 0) + 1)
        d0 = np.abs(roi - pl * g).max(2)
        bgm = d0 < 30
        if bgm.sum() > 50:
            g = (np.median(roi[bgm], 0) + 1) / (np.median(pl[bgm], 0) + 1)
        d = np.abs(roi - pl * g).max(2)
        f = 4
        ds = cv2.resize(d, (max(1, (x1 - x0) // f), max(1, (y1 - y0) // f)), interpolation=cv2.INTER_AREA)
        occ = (ds > b['thr']).astype(np.uint8)
        occ = cv2.dilate(occ, np.ones((3, 3), np.uint8), iterations=max(1, int(2 * z)))
        occ = cv2.GaussianBlur(occ.astype(np.float32), (0, 0), 1.5)
        occ = cv2.resize(occ, (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR)
        if b['hole']:
            B_, G_, R_ = roi[..., 0], roi[..., 1], roi[..., 2]
            skin = (((G_ > 70) & (R_ - B_ > 15) & (R_ > G_)) | (np.maximum(np.maximum(B_, G_), R_) < 45)) & (d > 28)
            core = b['alpha'].astype(np.float32) > 0.9
            n_, lab_ = cv2.connectedComponents(skin.astype(np.uint8))
            keep = np.unique(lab_[skin & ~core])
            skin = np.isin(lab_, keep[keep > 0])
            skin = cv2.dilate(skin.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=2)
            occ = cv2.GaussianBlur(skin.astype(np.float32), (0, 0), 1.2)
        a = b['alpha'].astype(np.float32) * np.clip(1 - occ * 1.5, 0, 1)
        if b['hole']:
            hp = roi - cv2.GaussianBlur(roi, (0, 0), 1.5)
            sd = np.median(np.abs(hp[a < 0.01]), 0) * 1.4 + 0.3
            fl = b['fill'] * g + np.random.randn(*roi.shape).astype(np.float32) * sd
            out[y0:y1, x0:x1] = np.clip(roi * (1 - a[..., None]) + fl * a[..., None], 0, 255).astype(np.uint8)
        elif b['peel']:
            hsv_ = cv2.cvtColor(roi.astype(np.uint8), cv2.COLOR_BGR2HSV)
            nonwall = ((hsv_[..., 1] > 60) | (hsv_[..., 2] < 95)).astype(np.uint8)
            nonwall = cv2.dilate(nonwall, np.ones((3, 3), np.uint8), iterations=3)
            occ = cv2.GaussianBlur(nonwall.astype(np.float32), (0, 0), 1.2)
            a = b['alpha'].astype(np.float32) * np.clip(1 - occ * 1.5, 0, 1)
            unk = (b['dm'] | (occ > 0.05) | ~b['wall']).astype(np.uint8)
            fl = cv2.inpaint(roi.astype(np.uint8), cv2.dilate(unk, np.ones((3, 3), np.uint8)), 4, cv2.INPAINT_TELEA).astype(np.float32)
            fl = cv2.GaussianBlur(fl, (0, 0), 1.0)
            hp = roi - cv2.GaussianBlur(roi, (0, 0), 1.5)
            sd = np.median(np.abs(hp[a < 0.01]), 0) * 1.4 + 0.3
            fl = fl + np.random.randn(*roi.shape).astype(np.float32) * sd
            out[y0:y1, x0:x1] = np.clip(roi * (1 - a[..., None]) + fl * a[..., None], 0, 255).astype(np.uint8)
        else:
            r = 1 + (b['ratio'].astype(np.float32) - 1) * a[..., None]
            out[y0:y1, x0:x1] = np.clip(roi * r, 0, 255).astype(np.uint8)
    if s == 'A' and tv_box[2] > 0:
        x, y, w, h = tv_box
        roi = out[y:y+h, x:x+w].astype(np.float32)
        sm = cv2.resize(roi, (w // 8, h // 8), interpolation=cv2.INTER_AREA)
        sm = cv2.GaussianBlur(sm, (0, 0), 4)
        bl = cv2.resize(sm, (w, h), interpolation=cv2.INTER_CUBIC)
        clean = bl * 0.32 + 5
        out[y:y+h, x:x+w] = (roi * (1 - tv_a) + clean * tv_a).astype(np.uint8)
        if gl_box[2] == 0: return TITLE.apply(_bp.overlay(out, src0, BPP, text=True), t), s
        x, y, w, h = gl_box
        roi = out[y:y+h, x:x+w]
        rf = roi.astype(np.float32)
        mns = cv2.erode(cv2.resize(rf.min(2), (w // 8, h // 8), interpolation=cv2.INTER_AREA), np.ones((3, 3), np.uint8))
        mn = cv2.resize(cv2.GaussianBlur(mns, (0, 0), 3), (w, h), interpolation=cv2.INTER_LINEAR)
        haze = np.clip((mn - 60) / 120, 0, 1)
        tt = (0.42 * haze)[..., None]
        enh = np.clip((rf - tt * 255) / (1 - tt), 0, 255)
        out[y:y+h, x:x+w] = (roi * (1 - gl_a * 0.9) + enh * gl_a * 0.9).astype(np.uint8)
    out = _bp.overlay(out, src0, BPP, text=True)
    out = TITLE.apply(out, t)
    return out, s

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'preview':
        for t in map(float, sys.argv[2:]):
            fr = cv2.imread(f'prev_{t}.png') if False else None
            subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', str(t), '-i', 'in.mp4', '-frames:v', '1', '-y', f'pv_in_{t}.png'])
            fr = cv2.imread(f'pv_in_{t}.png')
            o, s = fix(fr.copy(), t)
            cv2.imwrite(f'pv_out_{t}.png', o); print(t, s)
    else:
        start = float(sys.argv[2]); dur = float(sys.argv[3]); outp = sys.argv[4]
        dec = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-threads', '1', '-ss', str(start), '-i', 'in.mp4', '-frames:v', str(int(round(dur * 30))),
                                '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE, bufsize=10**8)
        enc = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30000/1001',
                                '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                                '-threads', '1', outp], stdin=subprocess.PIPE)
        n = 0; fs = W * H * 3
        while True:
            buf = dec.stdout.read(fs)
            if len(buf) < fs: break
            fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy()
            o, _ = fix(fr, start + n * 1001 / 30000.0)
            enc.stdin.write(o.tobytes()); n += 1
            if n % 150 == 0: print(n, flush=True)
        enc.stdin.close(); enc.wait(); print('done', n)
