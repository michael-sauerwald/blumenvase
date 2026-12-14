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
| Boden | 5 Schichten = 1,5 mm, konzentrisch | 6 Schichten = 1,8 mm, konzentrisch (auch Ø240) |

- Das Filament vorher trocknen (65 °C, 4–6 h), sonst wird es milchig.
- Zuerst den **Testzylinder** drucken. Wird er milchig, Temperatur oder Flow leicht erhöhen. Wird die Wand wellig, den Lüfter etwas hochdrehen.
- Deckel, Stopfen, Fuß und Etiketten werden normal gedruckt (nicht im Vasenmodus), die Deckel mit der Platte auf dem Bett und ohne Stützen.

## Boden und Griffzone

**Ist der Boden stabil genug?** Ja, wenn du die Bodenschichten wie oben erhöhst. Im Vasenmodus ist der Boden der einzige massive Teil, und er liegt beim Gebrauch vollflächig auf. Die eigentliche Belastung entsteht beim Hochheben am Übergang von der Wand zum Boden. Dafür sorgen:
- die **gerundete Bodenkante** (Radius 3–7 mm) statt einer scharfen Ecke,
- **5–6 Bodenschichten** (1,5–1,8 mm) statt 4,
- die **Innenbeschichtung mit Epoxid**, die Boden und Wandfuß zusätzlich verklebt und versteift,
- beim Ø240 der **Sockel**, der das Gewicht ganz übernimmt.

Da der Boden nicht klar sein muss, darfst du ihn auch mit einem stabileren Muster drucken: In Bambu Studio „Bottom surface pattern“ auf *Monotonic* stellen. Das ist steifer und wird leicht milchig.

**Milchglas-Griffzone:** Alle Gefäße haben jetzt unten einen geriffelten Streifen (feine senkrechte Rippen im Abstand von 2 mm, 0,5 mm tief, nach innen, damit das Außenmaß gleich bleibt). Er ist 15–30 mm hoch, je nach Topf. Die Rippen streuen das Licht, deshalb wirkt der Streifen wie Milchglas. Außerdem rutscht die Hand nicht ab, und die Rippen versteifen den Fuß wie Wellblech. Der Vasenmodus druckt sie ohne Zusatzeinstellung mit.

![Griffzone](img/griffzone.png)
