---
layout: default
title: Modelle anpassen
---

[Start](./) · [Set & Ablauf](set.html) · [Druckeinstellungen](druck.html) · [Epoxid](epoxid.html) · [Bilder](bilder.html) · [Modelle anpassen](anpassen.html)

---

## Modelle anpassen

```bash
pip install numpy manifold3d trimesh matplotlib bpy
python3 scripts/topf_generator.py 160 180 5 mein_topf.stl   # Durchmesser Höhe Bodenradius Ausgabe
python3 scripts/set_generator.py models/set                 # erzeugt das komplette Set neu
python3 scripts/render_previews.py .                        # Vorschaubilder neu rendern
```

Alle Maße stehen als Parameter am Ende von `scripts/set_generator.py`. Den Moosstab-Durchmesser bitte nachmessen und `stabfuss(140, 40)` anpassen.

## Renderings neu erzeugen

| | |
|---|---|
| ![](renders/knollenbox_mit_gitter.png) | ![](renders/set_aufstellung.png) |

Neu rendern (Blender als Python-Modul, `pip install bpy`):

```bash
python3 scripts/blender/r1.py docs/renders/grosser_topf_alocasia.png 96
python3 scripts/blender/r2.py docs/renders/knollenbox_mit_gitter.png 96
python3 scripts/blender/r3.py docs/renders/set_aufstellung.png 96
```
