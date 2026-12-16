"""Testplatte Wandstärken: Vasenmodus vs. 2 Wände vs. 3 Wände.

Drei Probebecher in Größe des Einzelbechers aus dem Set (Ø75 x H90, ohne
Randwulst, damit der Deckel 04 passt), mit 3 Sicken (3 mm tief), also
später als Einzelbecher nutzbar. Beschriftung (V / 2 / 3) ist spiegelverkehrt
in die Unterseite graviert, liest sich also von unten und durch den Boden.

- Vase-Probe: massiver Körper, wird im Vasenmodus gedruckt (eigener Druckjob).
- 2W / 3W: Wand als echte Geometrie (n Bahnen x Linienbreite), normaler Druck.

Aufruf: python testplatte_generator.py <ausgabeordner> [linienbreite=0.9]
"""
import math, sys
import numpy as np, trimesh
from manifold3d import Manifold, CrossSection

OUT = sys.argv[1]
LW = float(sys.argv[2]) if len(sys.argv) > 2 else 0.9
LAYER = 0.3
SEG = 180
D, H, FILLET = 75.0, 90.0, 3.0    # wie 03_einzelbecher
LIP, BAND = 0.0, 6.0               # kein Randwulst: Deckel 04 passt
SICKEN_N, SICKEN_T, SICKEN_W = 3, 3.0, 10.0
FLOOR = 15 * LAYER                 # 4,5 mm massiver Fuß (15 Schichten, wie Set)
ENGRAVE = 2 * LAYER                # Gravur 0,6 mm tief


def wall_thickness(n):
    # Bambu/Orca: Bahnabstand = Breite - Schicht*(1-pi/4)
    return LW + (n - 1) * (LW - LAYER * (1 - math.pi / 4))


def outer_profile():
    """Halbprofil (r,z) der Außenkontur, als geschlossenes Polygon mit Achse."""
    R = D / 2
    zc = [H * (i + 1) / (SICKEN_N + 1) for i in range(SICKEN_N)]
    p = [(0.0, 0.0)]
    for k in range(11):
        a = -math.pi / 2 + k * (math.pi / 2) / 10
        p.append((R - FILLET + FILLET * math.cos(a), FILLET + FILLET * math.sin(a)))
    zs = sorted(c + k * SICKEN_W / 24 for c in zc for k in range(-12, 13))
    for z in zs:
        d = sum(SICKEN_T * 0.5 * (1 + math.cos(math.pi * (z - c) / (SICKEN_W / 2)))
                for c in zc if abs(z - c) < SICKEN_W / 2)
        p.append((R - d, float(z)))
    if LIP:
        p += [(R, H - BAND - LIP), (R + LIP, H - BAND), (R + LIP, H)]
    else:
        p += [(R, H)]
    p += [(0.0, H)]
    return p


def full_section(prof):
    """Spiegelt das Halbprofil an der Achse -> symmetrischer 2D-Querschnitt."""
    right = prof[1:-1]
    left = [(-r, z) for r, z in reversed(right)]
    return CrossSection([[(0.0, 0.0)] + right + [(0.0, prof[-1][1])] + left])


def half(cs):
    big = CrossSection.square((1000, 1000)).translate((0, -500))
    return cs ^ big


def body_solid():
    return Manifold.revolve(half(full_section(outer_profile())), SEG)


def body_walls(n):
    t = wall_thickness(n)
    outer = full_section(outer_profile())
    # Hohlraum: Außenkontur nach oben verlängert, um t nach innen versetzt,
    # unterhalb der Bodenoberkante abgeschnitten
    prof = outer_profile()
    ext = prof[:-1] + [(prof[-2][0], H + 20), (0.0, H + 20)]
    cav = full_section(ext).offset(-t)
    cav = cav ^ CrossSection.square((1000, 1000)).translate((-500, FLOOR))
    wall = (outer - cav).simplify(0.02)
    return Manifold.revolve(half(wall), SEG)


# --- Beschriftung: einfache Strichschrift --------------------------------
def stroke(x1, y1, x2, y2, w=2.2):
    L = math.hypot(x2 - x1, y2 - y1)
    a = math.degrees(math.atan2(y2 - y1, x2 - x1))
    return (CrossSection.square((L + w, w), center=True)
            .rotate(a).translate(((x1 + x2) / 2, (y1 + y2) / 2)))


GLYPHS = {  # Zeichen ca. 12 x 18 mm
    "V": [(-6, 9, 0, -9), (0, -9, 6, 9)],
    "2": [(-6, 9, 6, 9), (6, 9, 6, 0), (6, 0, -6, 0), (-6, 0, -6, -9), (-6, -9, 6, -9)],
    "3": [(-6, 9, 6, 9), (6, 9, 6, -9), (-4, 0, 6, 0), (-6, -9, 6, -9)],
}


def label(ch):
    cs = CrossSection()
    for s in GLYPHS[ch]:
        cs = cs + stroke(*s)
    cs = cs.mirror((1, 0))  # spiegeln: von unten richtig lesbar
    return Manifold.extrude(cs, ENGRAVE + 0.01).translate((0, 0, -0.01))


def save(m, name):
    me = m.to_mesh()
    t = trimesh.Trimesh(me.vert_properties[:, :3], me.tri_verts)
    t.export(f"{OUT}/{name}.stl")
    print(name, "Maße mm:", np.round(t.bounds[1] - t.bounds[0], 1),
          "watertight", t.is_watertight)
    return t


if __name__ == "__main__":
    vase = body_solid() - label("V")
    w2 = body_walls(2) - label("2")
    w3 = body_walls(3) - label("3")
    print(f"Linienbreite {LW} mm -> 2 Wände {wall_thickness(2):.2f} mm, "
          f"3 Wände {wall_thickness(3):.2f} mm")
    save(vase, "probe_vasenmodus_D75_H90")
    save(w2, "probe_2waende_D75_H90")
    save(w3, "probe_3waende_D75_H90")
    dx = D + 2 * LIP + 12
    save(w2.translate((-dx / 2, 0, 0)) + w3.translate((dx / 2, 0, 0)),
         "testplatte_2W_3W")
