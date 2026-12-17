---
layout: default
title: Druckeinstellungen
---

## Druckeinstellungen (Bambu Studio, 0,6-mm-Düse)

Alle Einstellungen für jedes einzelne Modell, sortiert nach den Reitern in Bambu Studio, stehen auf der Seite **[Slicer-Einstellungen](einstellungen.html)**. Hier die Kurzfassung für die Gefäße im Vasenmodus:

| Einstellung | Kleine Gefäße / Ø140 | Ab Ø180 |
|---|---|---|
| Spiralvase | an | an |
| Schichthöhe | 0,3 mm | 0,3 mm |
| Linienbreite Außenwand | 1,1 mm | 1,1 mm |
| Linienbreite erste Schicht / innere massive Füllung | 0,9 mm | 0,9 mm |
| Düse / Bett | 255 °C / 70 °C | 255 °C / 70 °C |
| Geschwindigkeit Außenwand | 20 mm/s | 20 mm/s |
| Lüfter min. / max. | 30 % / 50 % | 30 % / 50 % |
| Boden (massiver Fuß) | 15 Schichten = 4,5 mm | 20 Schichten = 6 mm |

- Das Filament vorher trocknen (65 °C, 4–6 h), sonst wird es milchig.
- Zuerst den **Testzylinder** drucken. Wird er milchig, Temperatur oder Flow leicht erhöhen. Wird die Wand wellig, den Lüfter etwas hochdrehen.
- Deckel, Stopfen, Fuß und Etiketten werden normal gedruckt (nicht im Vasenmodus), die Deckel mit der Platte auf dem Bett und ohne Stützen.

## Massiver Fuß

Der Boden muss nicht klar sein, deshalb wird er bewusst dick gedruckt. Bambu Studio druckt die Bodenschichten auch im Vasenmodus immer vollflächig. Mit **15 Bodenschichten (4,5 mm)** bei den kleinen Gefäßen und **20 Bodenschichten (6 mm)** ab Ø180 bekommt jeder Topf einen massiven Fuß. Erst darüber geht es einwandig und klar weiter.

Einstellung in Bambu Studio: Strength → Bottom shell layers = 15 bzw. 20, Bottom surface pattern = Monotonic (optional Archimedische Akkorde oder Konzentrisch). Monoton ist am steifsten und wird leicht milchig, was am Boden nicht stört.

Zusätzlich stabilisieren:
- die **gerundete Bodenkante** (Radius 3–7 mm) statt einer scharfen Ecke,
- **Epoxid überall**, innen und außen, unten am besten mit einer Extraschicht,
- beim Ø240 der **Sockel**, der das Gewicht ganz übernimmt.

## Sicken: Versteifung der Wand

Die Töpfe haben nach innen eingeformte, umlaufende Rillen, sogenannte Sicken. Sie wirken wie die Ringe an einer Konservendose und verhindern, dass sich die einwandige Wand beim Anfassen oval drückt. Außen bleibt der Durchmesser gleich, Sockel, Randring und Deckel passen also weiterhin. Der Vasenmodus druckt die Sicken ohne Zusatzeinstellung mit, und das Epoxid kommt wie überall darauf.

| Gefäß | Sicken | Tiefe |
|---|---|---|
| Einzelbecher Ø75 | 1 | 1,5 mm |
| Zwischentopf Ø110 | 2 | 2 mm |
| Topf Ø140 | 2 | 2,5 mm |
| Topf Ø180 | 3 | 3 mm |
| Topf Ø240 | 3 | 3,5 mm |
| Knollenbox Ø150 | keine, damit das Gitter von oben hineinpasst | – |

![Vergleich der Versteifungen](img/varianten_versteifung.png)

*Links Sicken (gewählt), Mitte 12-Eck, rechts Kanneluren.* Die beiden anderen Formen und separate Innenringe zum Einkleben liegen als Alternativen im Ordner `models/varianten`.

## Testplatte: Vasenmodus, 2 oder 3 Wände?
{: #testplatte}

Um Stabilität und Durchsicht direkt zu vergleichen, gibt es drei gleiche Probebecher in Größe des Einzelbechers (Ø75 × 90 mm, 3 Sicken à 3 mm, massiver Fuß 4,5 mm, ohne Randwulst). Sie lassen sich danach als Einzelbecher weiterverwenden, der Deckel `04_deckel_einzelbecher` passt auf alle drei. Die Kennung **V**, **2** oder **3** ist spiegelverkehrt in die Unterseite graviert und liest sich von unten richtig.

![Querschnitt der drei Proben](img/testplatte_wandstaerken.png)

Der Vasenmodus gilt in Bambu Studio immer für die ganze Platte. Deshalb sind es zwei Druckjobs:

1. **Testplatte 2W + 3W** (`models/testplatte/testplatte_2W_3W.stl`), normaler Druck. Die Wandstärke ist als echte Geometrie modelliert (1,74 mm und 2,57 mm), der Slicer kann also gar nicht anders als 2 bzw. 3 Bahnen legen.
   - Wall loops 3, Sparse infill 0 %, Top shell layers 0, Bottom shell layers 15
   - Linienbreite Außen- und Innenwand 0,9 mm, 0,3 mm Schicht, 255 °C, Außenwand 25–30 mm/s
2. **Probe Vasenmodus** (`models/testplatte/probe_vasenmodus_D75_H90.stl`), allein auf der Platte.
   - Spiral vase an, Bottom shell layers 15, Linienbreite 1,1 mm bei 20 mm/s (wie der große Topf)

Danach alle drei gleich mit Epoxid behandeln, dann erst vergleichen: gegen Licht halten, Text dahinter lesen, seitlich zusammendrücken. Für eine Variante mit 1,1-mm-Bahnen auch bei 2W/3W: `python scripts/testplatte_generator.py <ordner> 1.1`.
