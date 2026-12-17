#!/usr/bin/env python3
"""Automated full-corpus glyph QA verifier for Fu Shan SeLu Fonts V8.1."""
import glob, os, sys
import numpy as np
from fontTools.ttLib import TTFont

def contour_stats(pts):
    if len(pts) < 3:
        return 0.0, 0.0, 0.0
    xs = np.array([p[0] for p in pts], dtype=np.float64)
    ys = np.array([p[1] for p in pts], dtype=np.float64)
    area = 0.5 * float(np.sum(xs * np.roll(ys, -1) - np.roll(xs, -1) * ys))
    return area, float(np.max(xs) - np.min(xs)), float(np.max(ys) - np.min(ys))

def verify_font(path):
    tt = TTFont(path)
    glyf = tt["glyf"]
    empty, specks, pinholes, y_out = 0, 0, 0, 0
    for gname in tt.getGlyphOrder():
        if gname in (".notdef", "space", "uni00A0", "uni3000"):
            continue
        g = glyf[gname]
        is_cjk = gname.startswith("uni") and len(gname) >= 7 and int(gname[3:7], 16) >= 0x4E00
        if g.numberOfContours <= 0:
            if is_cjk:
                empty += 1
            continue
        if g.yMax > 870 or g.yMin < -115:
            y_out += 1
        coords, endPts, _ = g.getCoordinates(glyf)
        st = 0
        n_c = len(endPts)
        for end in endPts:
            area, w, h = contour_stats(coords[st:end + 1])
            st = end + 1
            if n_c > 1 and abs(area) < 240.0:
                if area < 0 and max(w, h) < 40.0:
                    specks += 1
                elif area > 0 and max(w, h) < 46.0:
                    pinholes += 1
    colon_y = glyf["uniFF1A.vert"].yMax
    semi_y = glyf["uniFF1B.vert"].yMax
    ok = (empty == 0 and specks == 0 and pinholes == 0 and y_out == 0 and colon_y <= 760 and semi_y <= 760)
    print(f"{os.path.basename(path)}: glyphs={len(tt.getGlyphOrder())} empty={empty} specks={specks} pinholes={pinholes} y_out={y_out} vert_colon_yMax={colon_y} -> {'PASS' if ok else 'FAIL'}")
    return ok

if __name__ == "__main__":
    fonts = sorted(glob.glob(os.path.join(os.path.dirname(__file__), "..", "fonts", "ttf", "*.ttf")))
    assert fonts, "No TTF files found"
    all_ok = all(verify_font(p) for p in fonts)
    sys.exit(0 if all_ok else 1)
