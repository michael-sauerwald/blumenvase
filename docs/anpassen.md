---
layout: default
title: Modelle anpassen
---

## Modelle anpassen

```bash
pip install numpy manifold3d trimesh networkx matplotlib bpy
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
python3 scripts/blender/r4.py docs/renders/groesster_topf_mit_sockel.png 96
python3 scripts/blender/story.py 1a /tmp/1a.png 96   # Fotostory-Bilder 1a … 5b, danach als JPG nach docs/story/
```

Die Szenen stehen in einem Wohnraum (`scripts/blender/room.py`): Eichentisch mit Leinenläufer, Fenster mit Nachmittagssonne und Vorhang, Sideboard, Regal und eine große Zimmerpflanze im Hintergrund. Mit `scene_common(..., room=False)` gibt es wieder den alten Studio-Hintergrund.
