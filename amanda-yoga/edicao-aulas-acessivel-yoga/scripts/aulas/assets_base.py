import cv2, numpy as np, glob, pickle
W, H = 1920, 1080
z = 0.6
plate = cv2.imread('plate.png').astype(np.float32)

def poly(pts):
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.array(pts, np.int32)], 255); return m > 0
def dil(m, k): return cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=k) > 0

fs = sorted(glob.glob('pf/g_*.jpg'))
sm = np.stack([cv2.resize(cv2.imread(f), (960, 540)).astype(np.float32) for f in fs])
person = cv2.dilate((sm.std(0).max(2) > 14).astype(np.uint8), np.ones((5, 5), np.uint8))
person = cv2.resize(person, (W, H), interpolation=cv2.INTER_NEAREST) > 0
# also exclude the static body region (dark / skin in the middle)
body = poly([(800, 300), (1060, 300), (1060, 1080), (800, 1080)])

WALL = poly([(805, 160), (1055, 120), (1055, 590), (1225, 600), (1225, 790), (760, 760), (760, 330), (805, 330)])
SOCKP = dil(poly([(914, 697), (939, 695), (940, 731), (915, 733)]), 2)
PEEL = poly([(910, 688), (958, 690), (960, 750), (910, 750)])
HOLE = poly([(628, 731), (648, 731), (648, 769), (628, 769)])
ml = np.zeros((H, W), np.uint8); cv2.line(ml, (614, 768), (630, 763), 255, 3); HOLE |= ml > 0
OUTLET = dil(poly([(594, 757), (613, 750), (614, 791), (596, 797)]), 2)
HOLE = dil(HOLE, 4) & ~OUTLET
MAG = poly([(540, 680), (735, 680), (735, 760), (540, 830)])

L = cv2.cvtColor(plate.astype(np.uint8), cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32)
valid0 = WALL & ~SOCKP & ~person & ~body
v0 = valid0.astype(np.float32)
bg = cv2.GaussianBlur(L * v0, (0, 0), 12 * z) / np.maximum(cv2.GaussianBlur(v0, (0, 0), 12 * z), 1e-3)
speck = (bg - L > 5) & (L > bg * 0.6) & (L > 110) & valid0
speck = dil(speck, int(1.5 * z))
wall_def = speck | (PEEL & ~SOCKP)


f = 4
wvalid = WALL & ~wall_def & ~SOCKP & ~body & ~poly([(880, 680), (914, 680), (914, 760), (880, 760)])
sp = cv2.resize(plate, (W // f, H // f), interpolation=cv2.INTER_AREA)
unk = (cv2.resize(wvalid.astype(np.float32), (W // f, H // f), interpolation=cv2.INTER_AREA) < 0.95).astype(np.uint8)
inp = cv2.inpaint(np.clip(sp, 0, 255).astype(np.uint8), unk, 3, cv2.INPAINT_TELEA).astype(np.float32)
fill = cv2.resize(cv2.GaussianBlur(inp, (0, 0), 1.0 * z), (W, H), interpolation=cv2.INTER_CUBIC)

mvalid = MAG & ~HOLE & ~OUTLET
unk = (cv2.resize(mvalid.astype(np.float32), (W // f, H // f), interpolation=cv2.INTER_AREA) < 0.95).astype(np.uint8)
inp = cv2.inpaint(np.clip(sp, 0, 255).astype(np.uint8), unk, 3, cv2.INPAINT_TELEA).astype(np.float32)
mfill = cv2.resize(cv2.GaussianBlur(inp, (0, 0), 1.0 * z), (W, H), interpolation=cv2.INTER_CUBIC)

defect = wall_def | HOLE
target = np.where(HOLE[..., None], mfill, fill)
ratio = np.ones_like(plate)
ratio[defect] = np.clip(target[defect] / np.maximum(plate[defect], 6), 0.04, 12)
alpha = np.maximum(cv2.GaussianBlur(dil(wall_def, int(1 + z)).astype(np.float32), (0, 0), 1.5 * z), cv2.GaussianBlur(dil(HOLE, 3).astype(np.float32), (0, 0), 3))

coarse = cv2.dilate((cv2.resize(alpha, (W // 16, H // 16), interpolation=cv2.INTER_AREA) > 0.0005).astype(np.uint8), np.ones((5, 5), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(coarse)
boxes = []
for i in range(1, n):
    x, y, w, h = st[i, :4]
    x0, y0, x1, y1 = x * 16, y * 16, min(W, (x + w) * 16), min(H, (y + h) * 16)
    pb = plate[y0:y1, x0:x1].max(2)
    gm = cv2.dilate(pb, np.ones((7, 7), np.uint8)) - cv2.erode(pb, np.ones((7, 7), np.uint8))
    gms = cv2.resize(gm, (max(1, (x1 - x0) // 4), max(1, (y1 - y0) // 4)), interpolation=cv2.INTER_AREA)
    thr = 18 + 0.8 * cv2.dilate(gms, np.ones((3, 3), np.uint8))
    boxes.append(dict(box=(x0, y0, x1, y1), peel=bool(PEEL[y0:y1, x0:x1].any()), dm=dil(wall_def, 1)[y0:y1, x0:x1], wall=(WALL & ~SOCKP)[y0:y1, x0:x1], hole=bool(HOLE[y0:y1, x0:x1].any()), fill=mfill[y0:y1, x0:x1].astype(np.float32), thr=thr.astype(np.float32),
                      ratio=ratio[y0:y1, x0:x1].astype(np.float16), alpha=alpha[y0:y1, x0:x1].astype(np.float16),
                      plate=plate[y0:y1, x0:x1].astype(np.uint8)))
print(len(boxes), 'boxes')
segs = {'A': {'z': z, 'boxes': boxes, 'tv': poly([(172, 106), (624, 280), (612, 497), (163, 474)]).astype(np.uint8) * 255, 'glass': poly([(1112, 218), (1476, 212), (1476, 542), (1112, 546)]).astype(np.uint8) * 255}}
small = {'A': cv2.resize(plate, (240, 135), interpolation=cv2.INTER_AREA)}
pickle.dump({'segs': segs, 'small': small}, open('assets.pkl', 'wb'))
dbg = plate.copy(); dbg[defect] = dbg[defect] * 0.3 + np.array([0, 255, 0]) * 0.7
cv2.imwrite('dbg.jpg', cv2.resize(dbg.astype(np.uint8), (1920, 1080)))
