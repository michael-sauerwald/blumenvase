"""Moosstab im Totholz-Stil (PLA Wood).

Hohler, verrotteter Stamm: Borkenleisten mit gitterartigen Schlitzen in den
Furchen, große Faulfenster und Astlöcher (für Luftwurzeln und Moos).
Unten ein Zapfen Ø40, der in den Moosstab-Fuß (Teil 07) passt und auch in
die Bohrung eines zweiten Stücks (Verlängerung). Oben offen zum Befüllen.

Modular: Fuß 07 -> beliebig viele Verlängerungen 18 -> Kopfstück 16 (kurz,
für den Topf Ø140) oder 17 (lang). Jedes Teil passt stehend auf den A1.

Aufruf: python moosstab_generator.py AUSGABEORDNER [seed]
"""
import math, sys
import numpy as np, trimesh
from manifold3d import Manifold, CrossSection

OUT = sys.argv[1]
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 7

# --- Maße (mm) ---
SPIG_R, SPIG_RI, SPIG_H = 20.0, 17.0, 40.0   # Zapfen: passt in Fuß (Bohrung 41,2) und Bohrung r20,5
BORE_R = 20.5          # Innenbohrung des Stamms (Moosraum Ø41)
R0 = 27.0              # mittlerer Außenradius (Ø54)
LOG_H = 195.0          # Stammhöhe über dem Zapfen
NT = 400               # Umfangsauflösung
DZ = 0.8               # Höhenauflösung


def smooth_noise(rng, theta, z, terms):
    """Periodisch in theta: Summe von Sinuswellen mit Zufallsphasen."""
    out = np.zeros(np.broadcast(theta, z).shape)
    for k, lz, amp in terms:
        p1, p2 = rng.uniform(0, 2 * np.pi, 2)
        out += amp * np.sin(k * theta + p1 + np.sin(z / lz + p2) * 1.3)
    return out


def _hash(i, k):
    return (np.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1.0


N_RIDGE = 13
_PH = np.random.default_rng(12345).uniform(0, 2 * np.pi, 4)


def furrow_u(theta, z):
    """Leistenkoordinate: ganze Zahlen = Furchen zwischen den Borkenleisten."""
    wob = (1.0 * np.sin(theta + _PH[0] + 1.3 * np.sin(z / 23 + _PH[1]))
           + 0.7 * np.sin(2 * theta + _PH[2] + 1.3 * np.sin(z / 17 + _PH[3])))
    return N_RIDGE * theta / (2 * np.pi) + 0.35 * wob


def lens(dx, dz, w, h):
    """<1 innerhalb einer Linse: spitz oben/unten (Überhang <= ~35°)."""
    return np.abs(dx) / w + (dz / h) ** 2


def open_mask(theta, z, holes, rot, z_hi):
    """Wert < 1 = Öffnung. Furchenschlitze wie ein Gitter + Faulfenster + Astlöcher."""
    u = furrow_u(theta, z)
    k = np.round(u); dx = (u - k) * (2 * np.pi * R0 / N_RIDGE); k = np.mod(k, N_RIDGE)
    Ls = 15 + 11 * _hash(k, 5)                    # Schlitzlänge je Furche
    P = Ls + 6.5 + 2.5 * _hash(k, 6)              # + Steg 6,5..9 mm
    w = np.mod(z / P + _hash(k, 7), 1.0) * P
    hw = 2.6 + 0.9 * _hash(k, 8)                  # halbe Schlitzbreite
    v = np.where(w < Ls, lens(dx, w - Ls / 2, hw, Ls / 2), 9.0)
    for (tc, zc, wt, hz) in rot:                  # große Faulfenster
        dt = np.angle(np.exp(1j * (theta - tc))) * R0
        rag = 0.12 * np.sin(9 * theta + z / 4) + 0.08 * np.sin(23 * theta - z / 2.5)
        v = np.minimum(v, lens(dt, z - zc, 0.75 * wt, 0.8 * hz) + rag)
    for (tc, zc, a, b, kind) in holes:            # Astlöcher
        dt = np.angle(np.exp(1j * (theta - tc))) * R0
        v = np.minimum(v, lens(dt, z - zc, a, b + 0.5 * a))
    # massive Ringe unten (Fase/Anschlag) und oben (Bruchkante / Steckrand)
    v = np.where((z < 12) | (z > z_hi), 9.0, v)
    return v


def bark_radius(rng, theta, z, holes, rot):
    """Außenradius r(theta, z): Borkenplatten, Faulstellen, Astwülste."""
    zz = z / LOG_H
    r = R0 + 1.5 * (1 - zz)                       # leichte Verjüngung nach oben
    # unrunder, leicht knorriger Querschnitt
    r *= 1 + 0.05 * np.cos(2 * theta + 0.6 * np.sin(z / 37)) + 0.025 * np.cos(3 * theta + z / 25)
    r += smooth_noise(rng, theta, z, [(2, 30, 0.7), (3, 18, 0.5), (5, 11, 0.3)])
    # Borke: N Leisten, jede in Platten unterschiedlicher Länge zerbrochen
    N = N_RIDGE
    u = furrow_u(theta, z)
    i = np.floor(u); f = u - i; i = np.mod(i, N)
    prof = np.sin(np.pi * f) ** 0.45                    # Leistenquerschnitt
    L = 14 + 22 * _hash(i, 1)                           # Plattenlänge je Leiste
    w = np.mod(z / L + _hash(i, 2), 1.0)                # Position in der Platte
    gap = np.exp(-((np.minimum(w, 1 - w) * L) / 1.1) ** 2)   # Querbruch zwischen Platten
    hgt = 0.7 + 0.6 * _hash(i * 7 + np.floor(z / L + _hash(i, 2)), 3)  # Plattenhöhe variiert
    bark = 2.4 * prof * hgt * (1 - 0.7 * gap) - 1.5
    # Faulstellen: Borke abgefallen, darunter faseriges Holz
    m = np.zeros_like(r)
    for (tc, zc, wt, hz) in rot:
        dt = np.angle(np.exp(1j * (theta - tc))) * R0
        d = np.sqrt((dt / wt) ** 2 + ((z - zc) / hz) ** 2)
        d += 0.22 * np.sin(5 * theta + z / 6) + 0.12 * np.sin(13 * theta - z / 3)   # ausgefranster Rand
        m = np.maximum(m, 1 / (1 + np.exp((d - 1) / 0.06)))
    fibre = 0.35 * np.sin(70 * theta + 2 * np.sin(z / 13)) + 0.2 * np.sin(31 * theta - z / 21)
    r += bark * (1 - m) + (-2.6 + fibre) * m
    # Astwülste rund um die Astlöcher
    for (tc, zc, a, b, kind) in holes:
        if kind != 'ast':
            continue
        dt = np.angle(np.exp(1j * (theta - tc))) * R0
        d = np.sqrt((dt / (a + 7)) ** 2 + ((z - zc) / (b + 9)) ** 2)
        r += 3.0 * np.exp(-((d - 0.75) / 0.35) ** 2)
    r = np.maximum(r, BORE_R + 2.4)       # Mindestwand 2,4 mm (4 Bahnen à 0,6)
    # Fase unten (45°) -> keine Überhänge, liegt als Anschlag auf
    r = np.minimum(r, BORE_R + 0.3 + z)
    return r


def outer_solid(rng, holes, rot, top='bruch'):
    th = np.linspace(0, 2 * np.pi, NT, endpoint=False)
    nz = int(LOG_H / DZ) + 1
    v = np.linspace(0, 1, nz)
    if top == 'bruch':   # gezackte Bruchkante, bis +14 mm
        t0 = rng.uniform(0, 2 * np.pi)
        jag = 9 + 9 * np.cos(th - t0)                       # eine Seite höher abgebrochen
        jag += smooth_noise(rng, th, 0, [(3, 1e9, 2.0), (5, 1e9, 1.5), (9, 1e9, 1.0)])
        jag += 4 * np.abs(np.sin(4 * th + 0.7)) ** 6        # Splitter
        ztop = LOG_H - 10 + np.clip(jag, 0, 26)
    else:
        ztop = np.full(NT, LOG_H)
    Z = v[:, None] * ztop[None, :]
    T = np.broadcast_to(th[None, :], Z.shape)
    R = bark_radius(rng, T, Z, holes, rot)
    if top == 'bruch':   # Bruchkante oben dünner auslaufen lassen
        R = np.where(Z > ztop - 6, np.maximum(BORE_R + 2.0, R - 0.5 * (Z - ztop + 6)), R)
    P = np.stack([R * np.cos(T), R * np.sin(T), Z], -1).reshape(-1, 3)
    faces = []
    idx = np.arange(nz * NT).reshape(nz, NT)
    a = idx[:-1, :]; b = np.roll(idx[:-1, :], -1, 1); c = idx[1:, :]; d = np.roll(idx[1:, :], -1, 1)
    faces.append(np.stack([a, b, d], -1).reshape(-1, 3))
    faces.append(np.stack([a, d, c], -1).reshape(-1, 3))
    cb = len(P); ct = cb + 1
    P = np.vstack([P, [0, 0, 0], [0, 0, ztop.min() - 1]])
    r0 = idx[0]; r1 = idx[-1]
    faces.append(np.stack([np.full(NT, cb), np.roll(r0, -1), r0], -1))
    faces.append(np.stack([np.full(NT, ct), r1, np.roll(r1, -1)], -1))
    F = np.vstack(faces).astype(np.uint32)
    m = Manifold(trimesh_to_mesh(P, F))
    assert m.status().name == 'NoError', m.status()
    return m


def tube_mesh(R, Z, T, z0cap, z1cap):
    nz, nt = R.shape
    P = np.stack([R * np.cos(T), R * np.sin(T), Z], -1).reshape(-1, 3)
    idx = np.arange(nz * nt).reshape(nz, nt)
    a = idx[:-1]; b = np.roll(idx[:-1], -1, 1); c = idx[1:]; d = np.roll(idx[1:], -1, 1)
    F = [np.stack([a, b, d], -1).reshape(-1, 3), np.stack([a, d, c], -1).reshape(-1, 3)]
    cb = len(P); ct = cb + 1
    P = np.vstack([P, [0, 0, z0cap], [0, 0, z1cap]])
    F.append(np.stack([np.full(nt, cb), np.roll(idx[0], -1), idx[0]], -1))
    F.append(np.stack([np.full(nt, ct), idx[-1], np.roll(idx[-1], -1)], -1))
    m = Manifold(trimesh_to_mesh(P, np.vstack(F).astype(np.uint32)))
    assert m.status().name == 'NoError', m.status()
    return m


def inner_cutter(holes, rot, z_hi):
    """Bohrung, die an den Öffnungen nach außen durch die Wand stößt."""
    th = np.linspace(0, 2 * np.pi, NT, endpoint=False)
    z = np.arange(-1.0, LOG_H + 40, DZ / 2)
    T, Z = np.meshgrid(th, z)
    v = open_mask(T, Z, holes, rot, z_hi)
    s = np.clip((1 - v) * 6 + 0.5, 0, 1)          # weicher Rand der Öffnung
    R = BORE_R + 22 * s
    return tube_mesh(R, Z, T, -1.0, LOG_H + 40), v


def trimesh_to_mesh(P, F):
    from manifold3d import Mesh
    return Mesh(vert_properties=np.asarray(P, np.float32), tri_verts=F)


def crack_cutter(tc, zc, a, b, kind):
    """Öffnung als Prisma radial durch die Wand. Spitze Enden oben/unten
    (<=45° Überhang) -> druckbar ohne Stützen."""
    if kind == 'riss':     # schmaler Längsriss, rautenförmig, leicht gezackt
        pts = [(0, -b), (a * 0.6, -b * 0.45), (a, 0), (a * 0.5, b * 0.5), (0, b),
               (-a * 0.55, b * 0.4), (-a, 0.05 * b), (-a * 0.6, -b * 0.5)]
    else:                  # Astloch: Ellipse, oben/unten zugespitzt (Hülle mit Spitzen)
        pts = [(a * math.cos(2 * np.pi * k / 32), b * math.sin(2 * np.pi * k / 32)) for k in range(32)]
        pts += [(0, b + 0.8 * a), (0, -b - 0.8 * a)]
        cs = CrossSection([pts]).hull()
        pts = None
    cs = CrossSection([pts]) if pts else cs
    pr = Manifold.extrude(cs, 30).translate((0, 0, BORE_R - 3))   # radial: lokale z = radial
    # lokales (x=Umfang, y=Höhe, z=radial) -> Welt
    pr = pr.rotate((-90, 0, 0))   # y->z (Höhe), z->-y (radial)
    pr = pr.rotate((0, 0, -90))   # radial auf +x
    pr = pr.rotate((0, 0, math.degrees(tc)))
    return pr.translate((0, 0, zc))


def make_holes(rng, n_ast=3, n_riss=0):
    holes = []
    ts = rng.permutation(np.linspace(0, 2 * np.pi, n_ast + n_riss, endpoint=False))
    ts = ts + rng.uniform(-0.2, 0.2, len(ts))
    for i, t in enumerate(ts):
        if i < n_ast:
            holes.append((t, rng.uniform(55, LOG_H - 45), rng.uniform(6.5, 8), rng.uniform(10, 13), 'ast'))
        else:
            holes.append((t, rng.uniform(40, LOG_H - 30), rng.uniform(3.0, 4.2), rng.uniform(16, 28), 'riss'))
    return holes


def build(top, seed, log_h=195.0):
    global LOG_H
    LOG_H = log_h
    rng = np.random.default_rng(seed)
    holes = make_holes(rng)
    rot = [(rng.uniform(0, 2 * np.pi), rng.uniform(40, LOG_H - 40), rng.uniform(9, 16), rng.uniform(22, 45))
           for _ in range(3)]
    for h in holes:   # Astlöcher sitzen gern in Faulstellen
        if h[4] == 'ast':
            rot.append((h[0], h[1], 14, 26))
    z_hi = LOG_H - (22 if top == 'bruch' else 10)
    cut, v = inner_cutter(holes, rot, z_hi)
    band = (np.arange(-1.0, LOG_H + 40, DZ / 2) > 12) & (np.arange(-1.0, LOG_H + 40, DZ / 2) < z_hi)
    print('  offene Fläche im Gitterbereich: %.0f %%' % (100 * (v[band] < 1).mean()))
    log = outer_solid(rng, holes, rot, top) - cut
    log = log.translate((0, 0, SPIG_H))
    spig = Manifold.cylinder(SPIG_H + 0.5, SPIG_R, SPIG_R, 120)
    spig += Manifold.cylinder(7, BORE_R + 1.5, BORE_R + 1.5, 120).translate((0, 0, SPIG_H - 0.5))  # Kragen verbindet Zapfen und Stamm
    spig -= Manifold.cylinder(SPIG_H + 10, SPIG_RI, SPIG_RI, 120).translate((0, 0, 2.4))
    for i in range(7):  # Drainagelöcher im Zapfenboden
        x, y = (0, 0) if i == 0 else (9 * math.cos(i * math.pi / 3), 9 * math.sin(i * math.pi / 3))
        spig -= Manifold.cylinder(5, 2.5, 2.5, 24).translate((x, y, -1))
    # Fasen-Übergang Zapfen->Stamm innen offen halten
    return log + spig


def stabfuss(plate_d, pole_d, h=45, wall=2.5):
    """Wie Teil 07 (set_generator.py), hier als kleinere Variante für den Topf Ø140."""
    cyl = lambda hh, r: Manifold.cylinder(hh, r, r, 120)
    m = cyl(3, plate_d / 2)
    for i in range(8):
        a = 2 * math.pi * i / 8; r = plate_d * 0.33
        m -= Manifold.cylinder(5, 7, 7, 48).translate((r * math.cos(a), r * math.sin(a), -1))
    ri = pole_d / 2 + 0.6
    m += cyl(h, ri + wall)
    for i in range(4):
        g = Manifold.cube((plate_d / 2 - ri - 2, wall, h * 0.6)).translate((ri, -wall / 2, 0))
        m += g.rotate((0, 0, 90 * i + 45))
    return m - cyl(h + 2, ri).translate((0, 0, 3))


def adapter(lift, r_out=23.5, clr=0.6):
    """PETG-Zwischenstück zwischen Fuß und Moosstab: hebt den Stab um `lift` mm.
    Unten Zapfen Ø40 (wie die Stammteile), oben Muffe Ø41,2 für den Zapfen des
    Kopfstücks (wie im Fuß). Das Kopfstück liegt mit seiner Fase auf dem Rand auf."""
    cyl = lambda hh, r, r2=None: Manifold.cylinder(hh, r, r if r2 is None else r2, 120)
    ri = SPIG_R + clr                                   # Muffenbohrung r20,6
    assert lift >= SPIG_H + 5, 'Muffe braucht mindestens 45 mm'
    m = cyl(SPIG_H, SPIG_R)                             # Zapfen unten
    m += cyl(3.5, SPIG_R, r_out).translate((0, 0, SPIG_H))   # 45°-Fase statt Überhang
    m += cyl(lift - 3.5, r_out).translate((0, 0, SPIG_H + 3.5))
    top = SPIG_H + lift
    m -= cyl(SPIG_H + 2, ri).translate((0, 0, top - SPIG_H))   # Muffe, 40 mm tief
    m -= cyl(top, SPIG_RI).translate((0, 0, 2.4))       # durchgehender Moos-/Wasserkanal
    for i in range(7):                                  # Drainage im Boden
        x, y = (0, 0) if i == 0 else (9 * math.cos(i * math.pi / 3), 9 * math.sin(i * math.pi / 3))
        m -= Manifold.cylinder(5, 2.5, 2.5, 24).translate((x, y, -1))
    z0, z1 = SPIG_H + 6, top - SPIG_H - 4               # Schlitze unterhalb der Muffe
    if z1 - z0 >= 14:
        hgt = z1 - z0; w = 5.0
        lensp = CrossSection([[(0, -hgt / 2), (w / 2, -hgt / 2 + w), (w / 2, hgt / 2 - w), (0, hgt / 2),
                               (-w / 2, hgt / 2 - w), (-w / 2, -hgt / 2 + w)]])
        sl = Manifold.extrude(lensp, 30).rotate((-90, 0, 0)).translate((0, 0, (z0 + z1) / 2))
        for k in range(6):
            m -= sl.rotate((0, 0, 60 * k + 30))
    return m


def save(m, name):
    m = m.simplify(0.06)   # Dateigröße begrenzen: Abweichung max. 0,06 mm
    me = m.to_mesh(); t = trimesh.Trimesh(me.vert_properties[:, :3], me.tri_verts)
    parts = t.split(only_watertight=False)      # lose Borkenstückchen entfernen
    if len(parts) > 1:
        print('  entfernt:', len(parts) - 1, 'lose Teile,', [round(p.volume) for p in parts if p.volume < t.volume / 2], 'mm3')
        t = max(parts, key=lambda p: p.volume)
    t.export(f"{OUT}/{name}.stl"); b = t.bounds
    print(name, 'Maße mm:', np.round(b[1] - b[0], 1), 'watertight', t.is_watertight,
          'Volumen cm3', round(t.volume / 1000, 1))


if __name__ == '__main__':
    # modular: Fuß 07 -> [Verlängerung 18 ...] -> Kopfstück 16 oder 17
    save(build('bruch', SEED + 2, 140.0), '16_moosstab_kopfstueck_kurz_PLAwood')
    save(build('bruch', SEED, 195.0), '17_moosstab_kopfstueck_lang_PLAwood')
    save(build('flach', SEED + 1, 195.0), '18_moosstab_verlaengerung_PLAwood')
    save(stabfuss(110, 40), '19_moosstabfuss_D110_stab40')
    for lift in (50, 70, 90):   # PETG-Adapter: hebt den Stab um 5 / 7 / 9 cm
        save(adapter(lift), f'20_moosstab_adapter_plus{lift}')
