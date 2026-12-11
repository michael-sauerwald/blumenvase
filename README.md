# Blumenvase – transparente Töpfe & Alocasia-Set

Möglichst durchsichtige Pflanzgefäße aus **transluzentem PETG**, gedruckt im **Vasenmodus** auf einem **Bambu Lab A1** mit **0,6-mm-Düse** und nachbehandelt mit **2K-Epoxidharz**. Dazu kommt ein Set, das eine Alocasia von der Knolle bis zur großen Pflanze begleitet.

![Visualisierung großer Topf](docs/renders/grosser_topf_alocasia.png)

> **Hinweis:** Die Bilder unter `docs/renders/` sind **computergenerierte Visualisierungen** (Blender/Cycles) und keine Fotos echter Drucke. Pflanzen, Moos und Knollen sind vereinfacht nachgebildet. Szene und Farben (Holzboden, schwarze Matte mit oranger Kante, blaue Wand) sind an die eigenen Pflanzenfotos angelehnt.

![Übersicht](docs/img/uebersicht.png)

## Inhalt

| Teil | Datei | Maße (mm) | Druckart |
|---|---|---|---|
| Testzylinder | `models/toepfe/testzylinder_D60_H50.stl` | Ø60 × 50 | Vasenmodus |
| Topf klein | `models/toepfe/topf_D140_H130.stl` | Ø140 × 130 | Vasenmodus |
| Topf groß (mit Randwulst) | `models/toepfe/topf_D180_H220.stl` | Ø186 × 220 | Vasenmodus |
| 01 Knollenbox | `models/set/01_knollenbox_D150_H100_vase.stl` | Ø150 × 100 | Vasenmodus |
| 02 Deckel Knollenbox (8 Lüftungslöcher) | `models/set/02_deckel_knollenbox.stl` | Ø154 × 12 | normal |
| 03 Einzelbecher | `models/set/03_einzelbecher_D75_H90_vase.stl` | Ø75 × 90 | Vasenmodus |
| 04 Deckel Einzelbecher (4 Löcher) | `models/set/04_deckel_einzelbecher.stl` | Ø79 × 12 | normal |
| 05 Stopfen für Lüftungslöcher | `models/set/05_stopfen_lueftung.stl` | Ø9 × 4 | normal, mehrfach |
| 06 Zwischentopf | `models/set/06_zwischentopf_D110_H120_vase.stl` | Ø110 × 120 | Vasenmodus |
| 07 Moosstab-Fuß (Stab Ø40) | `models/set/07_moosstabfuss_D140_stab40.stl` | Ø140 × 45 | normal |
| 08 Steck-Etikett | `models/set/08_steckeetikett.stl` | 40 × 154 × 1,6 | normal |
| 09 Blattstütze „Ast“ | `models/set/09_blattstuetze_ast_PLAwood.stl` | 50 × 245 × 7 | normal, PLA Wood |
| 10 Knollengitter (7 Ringmulden, Lochraster) | `models/set/10_knollengitter_D148.stl` | Ø146 × 14,5 | normal |
| 11 Gitterfuß (6× drucken) | `models/set/11_gitterfuss_25mm_6x.stl` | Ø12 × 27 | normal |
| 12 Gießrohr zum Reservoir | `models/set/12_giessrohr_D17_H95.stl` | Ø16 × 95 | normal |

## Ablauf: Knolle → Pflanze

1. **Knollenbox + Gitter + Deckel:** Unten in der Box steht 1–2 cm Wasser als Reservoir. Darüber liegt auf 6 Füßen (25 mm) das **Knollengitter** mit 7 Ringmulden. Die Knollen liegen in den Ringen auf einer dünnen Schicht Moos oder Perlite, also über dem Wasser und nicht darin, so faulen sie nicht. Die Luftfeuchte steigt aus dem Reservoir auf. Nachgefüllt wird durch das **Gießrohr** am Rand, ohne die Knollen zu stören. Temperatur 22–26 °C. Am Anfang alle Lüftungslöcher mit Stopfen schließen und sie nach und nach öffnen, sobald Blätter kommen.
2. **Einzelbecher + Deckel:** Wenn Wurzeln und das erste Blatt da sind, kommt jede Knolle einzeln in einen Becher. Durch die Wand sieht man die Wurzeln.
3. **Zwischentopf Ø110** und danach **Topf Ø140** oder **Ø180**.
4. **Moosstab-Fuß** unter die Steine am Topfboden legen. Er hält den Moosstab aufrecht, die Löcher lassen das Wasser durch.
5. **Etiketten** für Sorte und Datum. Die **Blattstütze** ist für schwere Blätter, denn Alocasia rankt nicht.

Die Gefäße haben keine Löcher. Unten kommt eine Schicht Steine als Wasserreservoir hinein, darüber Moos. Der Wasserstand ist durch die Wand sichtbar und sollte unter dem Moos bleiben.

## Druckeinstellungen (Bambu Studio, 0,6-mm-Düse)

| Einstellung | Kleine Teile / Ø140 | Großer Topf Ø180 |
|---|---|---|
| Spiral vase | an | an |
| Schichthöhe | 0,3 mm | 0,3 mm |
| Linienbreite | 0,9 mm | 1,1 mm (Fallback 1,0) |
| Düse / Bett | 255 °C / 70 °C | 255–260 °C / 70 °C |
| Flow-Ratio | ~1,03 | ~1,03 |
| Geschwindigkeit Außenwand | 25–30 mm/s | 20 mm/s |
| Max. Volumenstrom | ~9 mm³/s | 8 mm³/s |
| Lüfter | 10–30 % | 10–20 % |
| Boden | 4 Schichten, konzentrisch | 4 Schichten, konzentrisch |

- Das Filament vorher trocknen (65 °C, 4–6 h), sonst wird es milchig.
- Zuerst den **Testzylinder** drucken. Wird er milchig, Temperatur oder Flow leicht erhöhen. Wird die Wand wellig, den Lüfter etwas hochdrehen.
- Deckel, Stopfen, Fuß und Etiketten werden normal gedruckt (nicht im Vasenmodus), die Deckel mit der Platte auf dem Bett und ohne Stützen.

## Epoxid-Nachbehandlung

- Außen 2 dünne Schichten mit dem Pinsel auftragen und den Topf dabei langsam drehen (z. B. Grillspieß-Motor), damit keine Läufer entstehen.
- Innen eine Schicht, die macht den Topf wasserdicht.
- Beim großen Topf den Randwulst und die untersten 2 cm zusätzlich streichen.
- Ein **UV-stabilisiertes** Harz verwenden und ca. **7 Tage** voll aushärten lassen. Erst dann ist es inert und pflanzenverträglich.
- Die PLA-Wood-Blattstütze komplett versiegeln, sonst quillt sie im nassen Moos.
- Den großen Topf von unten tragen, nicht am Rand.

## Fotorealistische Visualisierungen

| | |
|---|---|
| ![](docs/renders/knollenbox_mit_gitter.png) | ![](docs/renders/set_aufstellung.png) |

Neu rendern (Blender als Python-Modul, `pip install bpy`):

```bash
python3 scripts/blender/r1.py docs/renders/grosser_topf_alocasia.png 96
python3 scripts/blender/r2.py docs/renders/knollenbox_mit_gitter.png 96
python3 scripts/blender/r3.py docs/renders/set_aufstellung.png 96
```

## Modelle anpassen

```bash
pip install numpy manifold3d trimesh matplotlib bpy
python3 scripts/topf_generator.py 160 180 5 mein_topf.stl   # Durchmesser Höhe Bodenradius Ausgabe
python3 scripts/set_generator.py models/set                 # erzeugt das komplette Set neu
python3 scripts/render_previews.py .                        # Vorschaubilder neu rendern
```

Alle Maße stehen als Parameter am Ende von `scripts/set_generator.py`. Den Moosstab-Durchmesser bitte nachmessen und `stabfuss(140, 40)` anpassen.

## Vorschaubilder

| | | |
|---|---|---|
| ![](docs/img/testzylinder_D60_H50.png) | ![](docs/img/topf_D140_H130.png) | ![](docs/img/topf_D180_H220.png) |
| ![](docs/img/01_knollenbox_D150_H100_vase.png) | ![](docs/img/02_deckel_knollenbox.png) | ![](docs/img/03_einzelbecher_D75_H90_vase.png) |
| ![](docs/img/04_deckel_einzelbecher.png) | ![](docs/img/05_stopfen_lueftung.png) | ![](docs/img/06_zwischentopf_D110_H120_vase.png) |
| ![](docs/img/07_moosstabfuss_D140_stab40.png) | ![](docs/img/08_steckeetikett.png) | ![](docs/img/09_blattstuetze_ast_PLAwood.png) |
| ![](docs/img/10_knollengitter_D148.png) | ![](docs/img/11_gitterfuss_25mm_6x.png) | ![](docs/img/12_giessrohr_D17_H95.png) |
