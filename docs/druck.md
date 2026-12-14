---
layout: default
title: Druckeinstellungen
---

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
| Boden (massiver Fuß) | 15 Schichten = 4,5 mm, Muster Monotonic | 20 Schichten = 6 mm, Muster Monotonic (auch Ø240) |

- Das Filament vorher trocknen (65 °C, 4–6 h), sonst wird es milchig.
- Zuerst den **Testzylinder** drucken. Wird er milchig, Temperatur oder Flow leicht erhöhen. Wird die Wand wellig, den Lüfter etwas hochdrehen.
- Deckel, Stopfen, Fuß und Etiketten werden normal gedruckt (nicht im Vasenmodus), die Deckel mit der Platte auf dem Bett und ohne Stützen.

## Massiver Fuß

Der Boden muss nicht klar sein, deshalb wird er bewusst dick gedruckt. Bambu Studio druckt die Bodenschichten auch im Vasenmodus immer vollflächig. Mit **15 Bodenschichten (4,5 mm)** bei den kleinen Gefäßen und **20 Bodenschichten (6 mm)** ab Ø180 bekommt jeder Topf einen massiven Fuß. Erst darüber geht es einwandig und klar weiter.

Einstellung in Bambu Studio: Strength → Bottom shell layers = 15 bzw. 20, Bottom surface pattern = Monotonic. Das ist steifer als konzentrisch und wird leicht milchig, was am Boden nicht stört.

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
