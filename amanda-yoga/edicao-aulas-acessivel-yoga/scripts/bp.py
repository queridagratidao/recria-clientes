"""Blank wall plate placed over the hole, hand stays in front."""
import cv2, numpy as np


def build(plate, outlet_poly, hole_center, pad=6):
    """plate: BGR uint8 frame. outlet_poly: 4 corners of the real outlet. hole_center: (x,y)."""
    out_poly = np.array(outlet_poly, np.float32)
    H, W = plate.shape[:2]
    c = out_poly.mean(0)
    x0, y0 = np.floor(out_poly.min(0)).astype(int) - pad
    x1, y1 = np.ceil(out_poly.max(0)).astype(int) + pad
    # antialiased mask: draw at 8x inside the bbox, then area-downsample
    S = 8
    bw, bh = x1 - x0, y1 - y0
    big = np.zeros((bh * S, bw * S), np.uint8)
    cv2.fillPoly(big, [np.round((out_poly - np.float32([x0, y0]) + 0.5) * S - 0.5).astype(np.int32)], 255, lineType=cv2.LINE_AA)
    m = np.zeros((H, W), np.uint8)
    m[y0:y1, x0:x1] = cv2.resize(big, (bw, bh), interpolation=cv2.INTER_AREA)
    inner = (c + (out_poly - c) * 0.85).astype(np.int32)
    mi = np.zeros((H, W), np.uint8); cv2.fillPoly(mi, [inner], 255)
    ys, xs = np.nonzero(mi)
    vals = plate[ys, xs].astype(np.float32)
    lum = vals.mean(1)
    sel = lum >= np.percentile(lum, 45)          # drop the darker socket holes
    A = np.stack([np.ones(sel.sum()), xs[sel], ys[sel]], 1).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    blank = np.zeros_like(plate, dtype=np.float32)
    for ch in range(3):
        coef, *_ = np.linalg.lstsq(A, vals[sel, ch], rcond=None)
        blank[..., ch] = coef[0] + coef[1] * xx + coef[2] * yy
    blank = np.clip(blank, 0, 255).astype(np.uint8)
    dx, dy = hole_center[0] - c[0], hole_center[1] - c[1]
    M = np.float32([[1, 0, dx], [0, 1, dy]])
    tex = cv2.warpAffine(blank, M, (W, H), flags=cv2.INTER_LINEAR)
    msk = cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_LINEAR)
    msk = cv2.GaussianBlur(msk, (0, 0), max(0.6, (x1 - x0) * 0.012))
    bx0, by0 = int(x0 + dx) - pad, int(y0 + dy) - pad
    bx1, by1 = int(x1 + dx) + pad, int(y1 + dy) + pad
    return dict(box=(bx0, by0, bx1, by1), rbox=(x0, y0, x1, y1),
                tex=tex[by0:by1, bx0:bx1].astype(np.float32),
                msk=msk[by0:by1, bx0:bx1].astype(np.float32) / 255.0,
                bg=plate[by0:by1, bx0:bx1].astype(np.float32),
                ref=plate[y0:y1, x0:x1].astype(np.float32),
                core=cv2.dilate((msk[by0:by1, bx0:bx1] > 128).astype(np.uint8), np.ones((3, 3), np.uint8),
                                iterations=max(3, int((x1 - x0) * 0.15))) > 0, g=None)


def skin_from_outside(src, bg, core, g=1.0, dthr=28):
    B, G, R = src[..., 0], src[..., 1], src[..., 2]
    d = np.abs(src - bg * g).max(2)
    skin = (((G > 70) & (R - B > 15) & (R > G)) | (np.maximum(np.maximum(B, G), R) < 45)) & (d > dthr)
    n, lab = cv2.connectedComponents(skin.astype(np.uint8))
    keep = np.unique(lab[skin & ~core])
    skin = np.isin(lab, keep[keep > 0])
    k = max(2, int(src.shape[1] / 40))
    skin = cv2.dilate(skin.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=k)
    return cv2.GaussianBlur(skin.astype(np.float32), (0, 0), max(1.0, k * 0.6))


def overlay(out, src_full, P, text=False):
    x0, y0, x1, y1 = P['rbox']
    ref = src_full[y0:y1, x0:x1].astype(np.float32)
    d = np.abs(ref - P['ref']).max(2)
    ok = d < 30
    if ok.sum() > 0.6 * ok.size:
        gs = float(np.clip((np.median(ref.mean(2)[ok]) + 1) / (np.median(P['ref'].mean(2)[ok]) + 1), 0.7, 1.4))
        P['g'] = gs if P['g'] is None else 0.85 * P['g'] + 0.15 * gs
    g = np.float32(P['g'] if P['g'] is not None else 1.0)
    bx0, by0, bx1, by1 = P['box']
    src = src_full[by0:by1, bx0:bx1].astype(np.float32)
    occ = skin_from_outside(src, P['bg'], P['core'], g)
    if text:
        tx = ((src.min(2) > 225) & (np.abs(src - P['bg'] * g).max(2) > 30)).astype(np.uint8)
        k = max(1, int(src.shape[1] / 60))
        tx = cv2.dilate(tx, np.ones((3, 3), np.uint8), iterations=k)
        occ = np.maximum(occ, cv2.GaussianBlur(tx.astype(np.float32), (0, 0), 1.0))
    a = P['msk'] * np.clip(1 - occ * 1.5, 0, 1)
    roi = out[by0:by1, bx0:bx1].astype(np.float32)
    out[by0:by1, bx0:bx1] = np.clip(roi * (1 - a[..., None]) + P['tex'] * g * a[..., None], 0, 255).astype(np.uint8)
    return out


def detect_outlet(plate, box):
    """Find the white outlet plate inside box=(x0,y0,x1,y1); returns 4 corners."""
    x0, y0, x1, y1 = box
    c = plate[y0:y1, x0:x1]
    hsv = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)
    m = ((hsv[..., 2] > 140) & (hsv[..., 1] < 90)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    i = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
    cnt, _ = cv2.findContours((lab == i).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    hull = cv2.convexHull(cnt[0])
    pts = None
    for eps in np.linspace(0.01, 0.1, 30):
        ap = cv2.approxPolyDP(hull, eps * cv2.arcLength(hull, True), True)
        if len(ap) == 4:
            pts = ap.reshape(4, 2).astype(np.float32); break
    if pts is None:
        pts = cv2.boxPoints(cv2.minAreaRect(cnt[0]))
    pts = pts + np.float32([x0, y0])
    # order TL, TR, BR, BL
    s = pts.sum(1); dd = np.diff(pts, axis=1).ravel()
    return np.float32([pts[np.argmin(s)], pts[np.argmin(dd)], pts[np.argmax(s)], pts[np.argmax(dd)]])
