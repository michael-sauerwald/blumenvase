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

Verwendetes Harz: **SANAAA Epoxidharz transparent, 1:1, 500 g** (Beschichtungsharz). Ein Datenblatt mit Topfzeit, Aushärtezeit und UV-Angaben war online nicht zu finden. Die Zeiten unten sind übliche Werte für 1:1-Beschichtungsharze. **Die Angaben auf der Packung haben Vorrang.**

### Material
- Nitril-Handschuhe, Schutzbrille, gut gelüfteter Raum
- Digitale Küchenwaage (0,1 g genau), Mischbecher, Holzspatel
- Zum Auftragen außen: **Schaumstoffpinsel oder weicher Synthetik-Flachpinsel** (2–3 cm). Keine Borstenpinsel, die verlieren Haare.
- Isopropanol und fusselfreies Tuch
- Etwas zum Drehen: z. B. eine Dose als Halter (Topf kopfüber) oder ein Grillspieß-Motor
- Optional: Heißluftföhn oder Stabfeuerzeug gegen Blasen

### Vorbereitung
1. Den Druck mit Isopropanol entfetten und nicht mehr mit bloßen Fingern anfassen.
2. Optional mit 400er-Papier leicht anschleifen. Das verbessert die Haftung, und das Harz macht die Fläche wieder klar.
3. Raum und Harz auf 20–25 °C bringen. Die Flaschen 10 Minuten in warmes Wasser (ca. 35 °C) stellen, dann wird das Harz dünnflüssiger und bildet weniger Blasen.

### Mischen
- Harz und Härter 1:1 **nach Gewicht oder Volumen** abmessen, so wie die Packung es angibt.
- Pro Durchgang mindestens 30 g mischen, sonst wird das Verhältnis ungenau.
- 3 Minuten langsam rühren, dabei Wände und Boden abstreifen. In einen zweiten Becher umfüllen und noch 1 Minute rühren. Dieser „Zwei-Becher-Trick“ verhindert klebrige Stellen.
- 5 Minuten stehen lassen, damit Blasen aufsteigen.
- Die Topfzeit liegt typischerweise bei **ca. 30–40 Minuten**. Im Becher wird es schneller heiß als auf der Fläche, deshalb zügig verarbeiten.

### Innen (zuerst): Schwenkmethode
- Ca. 20 g (14er Topf) bzw. 30 g (18er Topf) einfüllen. Den Topf langsam kippen und drehen, bis Boden und Wand benetzt sind, und den Rest in den Becher zurückgießen.
- Den Topf kopfüber auf zwei Leisten abtropfen lassen und die Tropfnase am Rand nach 20–30 Minuten abstreifen.

### Außen: dünn streichen und drehen
- Den Topf kopfüber auf einen Halter stellen und das Harz **hauchdünn** mit dem Schaumpinsel auftragen, von oben (Boden) nach unten (Rand).
- Eine dünne Schicht ist besser als eine dicke, denn eine dicke Schicht läuft und bildet Tränen.
- In der ersten Stunde etwa alle 10 Minuten den Pinsel ohne neues Harz glättend über die Fläche ziehen oder den Topf ständig drehen. Tropfen am Rand abstreifen.
- **Blasen:** Kurz und mit Abstand mit Heißluft (niedrige Stufe) oder dem Feuerzeug darüberstreichen. **Vorsicht:** PETG wird schon ab ca. 75 °C weich, und die Wand ist nur 1 mm dick. Nie auf einer Stelle verweilen.
- Staubschutz: einen umgedrehten Karton darüberstülpen.

### Zweite Schicht und Zwischenschliff
- Solange die erste Schicht noch leicht klebrig ist (meist nach 4–8 Stunden, Fingernagel-Test am Rand), kommt die zweite Schicht direkt darauf, ohne Schleifen.
- Wenn die erste Schicht schon ganz hart ist, mit 400–600er-Papier matt schleifen, mit Isopropanol abwischen und dann die zweite Schicht auftragen. Sie macht die Fläche wieder klar.
- Beim großen Topf den Randwulst und die untersten 2 cm zusätzlich einmal streichen.

### Aushärten und Pflanzenverträglichkeit
- Nach 24–48 Stunden ist die Oberfläche grifffest. Voll ausgehärtet ist das Harz bei 20–25 °C nach **ca. 7 Tagen**. Unter 18 °C dauert es länger, und das Harz kann klebrig bleiben.
- Erst dann bepflanzen, vorher einmal mit lauwarmem Wasser ausspülen. Ausgehärtetes Epoxid ist inert. Klebrige Stellen bedeuten ein falsches Mischverhältnis, solche Töpfe nicht bepflanzen.
- **UV:** Das Produkt nennt keine UV-Stabilisierung. Die meisten Epoxide vergilben langsam im Sonnenlicht, deshalb hell, aber ohne pralle Sonne aufstellen. Alocasien mögen das ohnehin.

### Verbrauch (grob, inkl. Verlust)
| Gefäß | innen (1×) | außen (2×) | gesamt |
|---|---|---|---|
| Einzelbecher Ø75 | ~5 g | ~8 g | **~15 g** |
| Zwischentopf Ø110 | ~10 g | ~15 g | **~30 g** |
| Topf Ø140 | ~12 g | ~18 g | **~35 g** |
| Topf Ø180 × 220 | ~25 g | ~40 g | **~70 g** |
| Knollenbox Ø150 × 100 | ~15 g | ~20 g | **~40 g** |

Mit 500 g kommst du gut durch das ganze Set. Am besten mischst du für mehrere kleine Teile einen gemeinsamen Ansatz.

### Für die PLA-Wood-Blattstütze
Die Stütze komplett, also auch die Spitze, 2× dünn einstreichen und zum Trocknen hängend an einem Draht befestigen.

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
