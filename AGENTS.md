# Anleitung für KI-Agenten

3D-gedruckte Pflanzgefäße: Python-Generatoren erzeugen STL-Dateien, `docs/` ist die öffentliche Doku (GitHub Pages). Der Besitzer druckt die Teile wirklich. Ein falsches Maß kostet Stunden Druckzeit und Filament.

## Schnellstart

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python scripts/check.py        # ca. 10 s, ändert nichts im Repo
```

`check.py` vergleicht alle STLs mit den Generatoren, prüft Wasserdichtheit und Bauraum und sucht tote STL- und Bildpfade in README und `docs/`. Vor jedem Commit ausführen. Es prüft **nicht**, ob Teile zusammenpassen (siehe [Passmaße](#passmaße)).

## Was wo liegt

| Pfad | Inhalt | Von Hand ändern? |
|---|---|---|
| `scripts/*_generator.py` | Quelle aller Modelle | ja |
| `models/` | erzeugte STLs | nein, immer über den Generator |
| `docs/*.md`, `docs/_layouts/`, `docs/assets/` | Doku-Seiten, Menü und Design | ja |
| `docs/img/<STL-Name>.png` | Vorschaubilder aus `scripts/render_previews.py` | nein |
| `docs/img/pflanzen/` | echte Fotos von Wikimedia Commons für `docs/pflanzen.md`. Nur freie Lizenzen (CC0, CC BY, CC BY-SA, gemeinfrei), Urheber und Lizenz stehen unter jedem Bild | ja |
| `docs/renders/`, `docs/story/` | Blender-Bilder aus `scripts/blender/` | nein |
| `docs/img/`: `innenringe`, `varianten_versteifung`, `testplatte_wandstaerken`, `uebersicht` | Einzelbilder, die `render_previews.py` nicht erzeugt | nein |

## Modelle erzeugen

| Ausgabe | Befehl |
|---|---|
| `models/set`, `models/toepfe/topf_*`, `models/varianten` | `python scripts/set_generator.py models/set models/toepfe models/varianten` |
| `models/toepfe/testzylinder_D60_H50.stl` | `python scripts/topf_generator.py 60 50 3 models/toepfe/testzylinder_D60_H50.stl` |
| `models/moosstab` (Teile 16 bis 20) | `python scripts/moosstab_generator.py models/moosstab` |
| `models/testplatte` | `python scripts/testplatte_generator.py models/testplatte` |

- Mit den Versionen aus `requirements.txt` entstehen die STLs Byte für Byte gleich. Danach darf `git status` nur die Teile zeigen, die du ändern wolltest.
- Ist zusätzlich `scipy` installiert, sortiert trimesh die Dreiecke der Teile 16 bis 18 anders. Die Form bleibt gleich, die Datei ändert sich trotzdem. Solche Änderungen nicht committen.
- Das Muster des Moosstabs hängt am Seed (Standard 7). Ein anderer Seed ergibt andere Rinde und Löcher.
- Vorschaubilder gezielt erneuern: `python scripts/render_previews.py . 07_ 19_`. Ohne Namensteil werden alle neu geschrieben, auch für Modelle, die in der Doku kein Bild haben.

## Modellregeln

- Einheit ist Millimeter, z = 0 ist das Druckbett. Drucker: Bambu Lab A1 (256 × 256 × 256 mm), nur 0,6-mm-Düse.
- **Gefäße sind absichtlich Vollkörper.** Der Vasenmodus im Slicer macht daraus eine einzelne Wand. Nicht aushöhlen. Ausnahme sind die Proben mit 2 und 3 Wänden in `models/testplatte`.
- Dateinamen: `NN_name_Maße[_vase|_PLAwood].stl`. `D` ist der Nenndurchmesser, der Randwulst steht 3 mm pro Seite über (Topf Ø180 ist also 186 mm breit). `PLAwood` im Namen färbt das Vorschaubild braun.
- Alle Teile sollen ohne Stützen druckbar sein.
- Umbenannte STLs brechen Links in der Doku und den 3D-Viewer.

### Passmaße

Wer eine Seite ändert, muss die andere mitziehen:

| Verbindung | Maße | Definiert in |
|---|---|---|
| Moosstab-Zapfen in Fuß 07, Fuß 19 oder Adapter 20 | Zapfen Ø40 × 40, Bohrung Ø41,2 | `stabfuss()` in `set_generator.py` **und** `moosstab_generator.py`, `SPIG_*`, `adapter()` |
| Moosstab-Zapfen in das nächste Stammteil | Zapfen Ø40, Bohrung Ø41 | `SPIG_R`, `BORE_R` |
| Fuß 07 (Ø140) | erst ab Topf Ø180 | `stabfuss(140, 40)` |
| Fuß 19 (Ø110) | für Topf Ø140 | `stabfuss(110, 40)` |
| Knollengitter 10 (Ø146) in Knollenbox 01 (Ø150) | Box **ohne** Sicken, sonst geht das Gitter nicht hinein | `knollengitter()`, `pot(150,100,4)` |
| Gitterfuß 11 und Gießrohr 12 im Gitter 10 | Zapfen Ø5,8 in Loch Ø6,3, Rohr Ø16,4 in Loch Ø17,6 | `gitterfuss()`, `giessrohr()`, `knollengitter()` |
| Deckel 02 und 04 auf Box und Becher | Innenmaß = Gefäß + 1 mm, Gefäß ohne Randwulst | `lid()` |
| Stopfen 05 in den Deckellöchern | Loch Ø5 | `plug()`, `lid()` |
| Sockel 14 und Randring 15 am Topf Ø240 | Innenmaß = Topf + 0,8 mm. Der Sockel ist 250,8 mm breit, fast das Maximum | `sockel()`, `randring()` |

### Entschieden, nicht wieder vorschlagen

- Versteifung über Sicken (umlaufende Rillen). 12-Eck, Kanneluren und Innenringe bleiben nur als Vergleich in `models/varianten`.
- Keine Milchglas- oder Rippenoptik, möglichst klar durchsichtig. `pot_grip()` ist deshalb ungenutzt.
- Keine Doppelwand bei den Töpfen und kein eigener G-Code mit verdickten Zonen.
- Der stabile Boden kommt aus 15 bzw. 20 Bodenschichten im Slicer, nicht aus der Geometrie.

## Neues Teil hinzufügen

1. Funktion und `save(...)`-Zeile im passenden Generator ergänzen, nächste freie Nummer nehmen (zuletzt 20).
2. STL und Vorschaubild erzeugen.
3. Doku ergänzen: Teileliste, Bild und Materialtabelle in `docs/set.md`, Viewer-Liste in `docs/modelle.md`, Druckprofil in `docs/einstellungen.md`.
4. `python scripts/check.py` ausführen.

Druckwerte stehen doppelt: ausführlich in `docs/einstellungen.md`, als Kurzfassung in `docs/druck.md`. Immer beide ändern.

## Doku

- Jekyll-Seiten mit eigenem Layout. Eine neue Seite braucht Frontmatter (`layout: default`, `title`) und einen Eintrag in der Menüliste in `docs/_layouts/default.html`.
- Lokal bauen (Ruby nötig): `bundle install`, dann `LANG=C.UTF-8 bundle exec jekyll build -s docs -d _site`. Ohne UTF-8-Locale kann der Build an den Umlauten scheitern.
- GitHub baut die Seite nach jedem Merge auf `main` neu.
- Der 3D-Viewer lädt STLs von `raw.githubusercontent.com` aus `main`. Neue Modelle erscheinen dort erst nach dem Merge.
- Die Seite wird viel am Smartphone gelesen, also auch schmale Bildschirme prüfen.

## Blender-Bilder

`pip install -r requirements-render.txt` (Blender als Python-Modul, Python 3.13).

```bash
python scripts/blender/r2.py /tmp/test.png 16                                   # schnelle Probe
python scripts/blender/r2.py docs/renders/knollenbox_mit_gitter.png 96          # endgültig
python scripts/blender/story.py 1a /tmp/1a.png 96                               # Fotostory, Bilder 1a bis 5b
python scripts/blender/varianten.py ORDNER docs/img/varianten_versteifung.png 96  # braucht topf_D180_H220_{sicken,12eck,kanneluren}.stl
python scripts/blender/innenring.py models/varianten docs/img/innenringe.png 96
```

- `r1` ist `grosser_topf_alocasia`, `r2` `knollenbox_mit_gitter`, `r3` `set_aufstellung`, `r4` `groesster_topf_mit_sockel`. Fotostory-Bilder als JPG (Qualität 88) nach `docs/story/`.
- Die Argumente werden vom Ende her gelesen, die Sample-Zahl am Schluss ist Pflicht. Mit 96 Samples dauert ein Bild auf 4 Kernen etwa 2 bis 5 Minuten.
- `scene.py` enthält Materialien, Pflanzen und Kamera, `room.py` den Wohnraum.
- Die meisten Töpfe in den Bildern zeichnet `hollow_pot()` vereinfacht nach, ohne Sicken. Geänderte Topfmaße dort von Hand nachziehen.
- Töpfe mit `smooth=False` schattieren, sonst werden sie zu schwarzen Spiegeln.

## Fachliches und Sprache

- Texte, Kommentare und Commits auf Deutsch, in einfachen, ganzen Sätzen.
- **Alocasia** wächst aus Knollen und klettert nicht. Zu ihr gehören Knollenbox, Einzelbecher, Zwischentopf und bei schweren Blättern die Blattstütze. Sie braucht **keinen Moosstab**.
- Der **Moosstab** ist für kletternde Pflanzen mit Luftwurzeln, etwa Monstera, Efeutute oder kletternde Philodendren. Die Töpfe passen für beide Gruppen.
- Die Gefäße haben keine Abflusslöcher: unten Steine als Reservoir, darüber Moos.
- Renderings immer als Visualisierung kennzeichnen, nie als Foto ausgeben.
- Schätzwerte und nicht getestete Druckwerte als solche benennen. Neue Maße oder Druckergebnisse nicht erfinden, sondern nachfragen.
