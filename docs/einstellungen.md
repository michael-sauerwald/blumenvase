---
layout: default
title: Slicer-Einstellungen
---

# Slicer-Einstellungen für jedes Modell

Alle Werte gelten für **Bambu Studio** mit einem **Bambu Lab A1**, **0,6-mm-Düse** und **PETG Translucent**. Die Einstellungen sind so sortiert wie die Reiter in Bambu Studio: **Qualität, Stärke, Geschwindigkeit, Stützen, Sonstige**, dazu die Filament-Einstellungen (**Filament** und **Kühlung**). Was hier nicht steht, bleibt auf dem Standard des Profils „0.30mm Standard @BBL A1 0.6 nozzle“ bzw. „Generic PETG“.

Jedes Modell gehört zu einem von vier Profilen. In der Tabelle stehen das Profil und was davon abweicht.

## Welches Modell mit welchem Profil?

| Modell | Profil | Abweichungen und Hinweise |
|---|---|---|
| Testzylinder Ø60 | [A Vasenmodus](#a-vasenmodus) | Untere Schalenschichten 15 |
| Probe Vasenmodus Ø75 | [A Vasenmodus](#a-vasenmodus) | Untere Schalenschichten 15 |
| Testplatte 2W + 3W | [B Normale Teile](#b-normale-teile) | Wandlinien 3, Füllung 0 %, obere Schalen 0, untere Schalen 15, Außenwand 25–30 mm/s (siehe [Druck](druck.html#testplatte)) |
| Topf Ø140 × 130 | [A Vasenmodus](#a-vasenmodus) | Untere Schalenschichten 15 |
| Topf Ø180 × 220 (auch 12-Eck, Kanneluren) | [A Vasenmodus](#a-vasenmodus) | Untere Schalenschichten **20** |
| 01 Knollenbox Ø150 | [A Vasenmodus](#a-vasenmodus) | Untere Schalenschichten 15 |
| 02 Deckel Knollenbox | [B Normale Teile](#b-normale-teile) | Mit der Platte nach unten aufs Bett |
| 03 Einzelbecher Ø75 | [A Vasenmodus](#a-vasenmodus) | Untere Schalenschichten 15 |
| 04 Deckel Einzelbecher | [B Normale Teile](#b-normale-teile) | Mit der Platte nach unten aufs Bett |
| 05 Lüftungsstopfen | [B Normale Teile](#b-normale-teile) | Mehrere Stopfen auf eine Platte legen |
| 06 Zwischentopf Ø110 | [A Vasenmodus](#a-vasenmodus) | Untere Schalenschichten 15 |
| 07 Moosstab-Fuß | [B Normale Teile](#b-normale-teile) | – |
| 08 Steck-Etikett | [B Normale Teile](#b-normale-teile) | Flach liegend, mehrere auf eine Platte |
| 09 Blattstütze „Ast“ | [D PLA Wood](#d-pla-wood) | Flach liegend |
| 10 Knollengitter | [B Normale Teile](#b-normale-teile) | – |
| 11 Gitterfuß (6×) | [B Normale Teile](#b-normale-teile) | Alle sechs auf eine Platte; später mit Epoxid ins Gitter kleben |
| 12 Gießrohr | [C Gießrohr](#c-giessrohr) | **Kein** Vasenmodus, auf dem Kopf drucken |
| 13 Topf Ø240 × 240 | [A Vasenmodus](#a-vasenmodus) | Untere Schalenschichten **20** (10 reichen, weil der Sockel trägt) |
| 14 Sockel Ø240 | [D PLA Wood](#d-pla-wood) | Genau mittig platzieren, **kein** Rand (Ø251 mm, knapp am Bauraum) |
| 15 Randring Ø240 | [B Normale Teile](#b-normale-teile) | PETG; kein Rand, er ist fast so breit wie das Bett |
| 16–18 Totholz-Moosstab | [D PLA Wood](#d-pla-wood) | Stehend, ohne Stützen; Wandlinien 4, Rand 5 mm (schmal und hoch) |
| 19 Moosstab-Fuß klein | [B Normale Teile](#b-normale-teile) | – |
| 20 Moosstab-Adapter | [B Normale Teile](#b-normale-teile) | Stehend mit dem Zapfen nach unten, ohne Stützen (45°-Fase am Absatz) |
| Innenringe Ø180 / Ø240 (Variante) | [B Normale Teile](#b-normale-teile) | Alle drei Ringe auf eine Platte |

> **Wichtig:** Der Vasenmodus gilt in Bambu Studio immer für die ganze Platte. Gefäße aus Profil A deshalb **allein** drucken und nie zusammen mit Deckeln oder Kleinteilen auf eine Platte legen.

## A Vasenmodus
{: #a-vasenmodus}

Für alle Gefäße: Töpfe, Knollenbox, Einzelbecher, Zwischentopf, Testzylinder und Probe Vasenmodus. Die Wand wird als eine einzige Spirale gedruckt, das ergibt die beste Durchsicht.

| Reiter | Einstellung | Wert |
|---|---|---|
| Qualität | Schichthöhe | 0,3 mm |
| Qualität | Linienbreite erste Schicht | 0,9 mm |
| Qualität | Linienbreite Außenwand | **1,1 mm** |
| Qualität | Linienbreite innere massive Füllung | 0,9 mm |
| Stärke | Untere Schalenschichten | **15** (4,5 mm massiver Fuß), ab Ø180 **20** (6 mm) |
| Stärke | Unteres Oberflächenmuster | Monoton (Standard); optional Archimedische Akkorde oder Konzentrisch |
| Geschwindigkeit | Außenwand | **20 mm/s** |
| Stützen | Stützen aktivieren | aus |
| Sonstige | Spiralvase | **an** |

Wandlinien, obere Schalen und Füllung stellt Bambu Studio mit der Spiralvase selbst ein (1 Wand, oben offen, keine Füllung).

## B Normale Teile
{: #b-normale-teile}

Für Deckel, Stopfen, Knollengitter, Gitterfüße, Moosstab-Fuß, Etiketten, Randring und Innenringe, alles in PETG.

| Reiter | Einstellung | Wert |
|---|---|---|
| Qualität | Schichthöhe | 0,3 mm |
| Qualität | Linienbreite (alle) | 0,9 mm |
| Stärke | Wandlinien | 3 |
| Stärke | Obere Schalenschichten | 4 |
| Stärke | Untere Schalenschichten | 4 |
| Stärke | Füllungsdichte | 15 % |
| Geschwindigkeit | Außenwand | 30 mm/s |
| Stützen | Stützen aktivieren | aus |
| Sonstige | Spiralvase | aus |

Die Deckel liegen mit der Platte auf dem Bett und brauchen so keine Stützen. Die Gitterfüße werden nach dem Druck mit Epoxid ins Knollengitter geklebt.

## C Gießrohr
{: #c-giessrohr}

Das Gießrohr ist dünn, hoch und hat unten eine Kerbe, die die Spirale unterbrechen würde. Deshalb **kein Vasenmodus**, sondern ein normaler Druck mit zwei dünnen Wänden. Das Teil in Bambu Studio **auf den Kopf stellen**, damit die Kerbe oben liegt und das Rohr mit voller Fläche auf dem Bett steht.

| Reiter | Einstellung | Wert |
|---|---|---|
| Qualität | Schichthöhe | 0,3 mm |
| Qualität | Linienbreite Außenwand | 0,8 mm |
| Qualität | Linienbreite Innenwand | 0,8 mm |
| Stärke | Wandlinien | 2 |
| Stärke | Obere / untere Schalenschichten | 0 / 0 |
| Stärke | Füllungsdichte | 0 % |
| Geschwindigkeit | Außenwand / Innenwand | 20–30 mm/s |
| Geschwindigkeit | Brücken | 20 mm/s |
| Geschwindigkeit | Leerfahrt | ca. 150 mm/s |
| Geschwindigkeit | Beschleunigung (normal) | ca. 2000 mm/s² |
| Stützen | Stützen aktivieren | aus |
| Sonstige | Spiralvase | aus |
| Sonstige | Randtyp / Randbreite | Nur außen / 10 mm |
| Filament | Heizbett | **80 °C** |

Die langsame Beschleunigung und der Rand verhindern, dass das schmale Rohr wackelt oder sich vom Bett löst.

## D PLA Wood
{: #d-pla-wood}

Für die Blattstütze, den Sockel und den Totholz-Moosstab. **Diese Werte sind meine Vorschläge und noch nicht gedruckt.** Sie folgen den üblichen Werten für holzgefülltes PLA mit 0,6-mm-Düse. Die gröbere Düse ist hier sogar von Vorteil, weil die Holzfasern sie nicht so leicht verstopfen.

| Reiter | Einstellung | Wert |
|---|---|---|
| Qualität | Schichthöhe | 0,3 mm |
| Qualität | Linienbreite (alle) | 0,65 mm |
| Stärke | Wandlinien | 3 (Blattstütze und Moosstab 4) |
| Stärke | Obere / untere Schalenschichten | 4 / 4 |
| Stärke | Füllungsdichte / Muster | 15 % Gyroid (Blattstütze 25 %) |
| Geschwindigkeit | Außenwand | 40 mm/s |
| Geschwindigkeit | Innenwand | 60 mm/s |
| Stützen | Stützen aktivieren | aus |
| Sonstige | Rand | Blattstütze: automatisch; Moosstab: 5 mm; Sockel: **kein** Rand |
| Filament | Düse | 215 °C (erste Schicht 220 °C) |
| Filament | Heizbett | 60 °C |
| Filament | Max. Volumenstrom | 12 mm³/s |
| Kühlung | Bauteillüfter | 100 % (erste 3 Schichten aus) |

Nach dem Druck alle PLA-Wood-Teile mit Epoxid versiegeln, weil PLA Wood sonst Wasser zieht. Gibt es Fäden oder Kleckse, die Düse in 5-°C-Schritten kühler stellen.

## Filament-Einstellungen PETG

Gilt für die Profile A, B und C. In Bambu Studio sind das die Filament-Einstellungen (Stift-Symbol neben dem Filament).

| Reiter | Einstellung | Wert |
|---|---|---|
| Filament | Düse (erste und weitere Schichten) | 255 °C |
| Filament | Heizbett | 70 °C, bei schmalen hohen Teilen 80 °C |
| Filament | Max. Volumenstrom | 8 mm³/s |
| Kühlung | Lüfter min. / max. | 30 % / 50 % |
| Kühlung | Schichtdauer (Lüfter-Schwelle) | 8 s |
| Kühlung | Verlangsamen für bessere Schichtkühlung | an |

Das Filament vorher trocknen (65 °C, 4–6 Stunden), sonst wird es milchig.
