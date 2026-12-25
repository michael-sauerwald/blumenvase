# Blumenvase: transparente Töpfe und Zubehör für Zimmerpflanzen

Durchsichtige Pflanzgefäße zum Selberdrucken, aus transluzentem PETG im Vasenmodus (Bambu Lab A1, 0,6-mm-Düse) und mit 2K-Epoxid beschichtet. Dazu gibt es passendes Zubehör für zwei Gruppen von Pflanzen:

- **Alocasia und andere Knollenpflanzen:** Knollenbox mit Gitter und Wasserreservoir, Einzelbecher und Zwischentopf, von der Knolle bis zur großen Pflanze. Einen Moosstab brauchen sie nicht, schwere Blätter hält die Blattstütze.
- **Kletterpflanzen mit Luftwurzeln**, zum Beispiel Monstera, Efeutute oder kletternde Philodendren: ein Moosstab im Totholz-Stil aus PLA Wood, der sich mit der Pflanze verlängern lässt.

**📖 Dokumentation mit 3D-Viewer und Druckeinstellungen: https://michael-sauerwald.github.io/blumenvase/**

![Drei transparente Töpfe in verschiedenen Größen](docs/renders/set_aufstellung.png)

*Die Bilder sind computergenerierte Visualisierungen, keine Fotos.*

## Was ist wo?

| Ordner | Inhalt |
|---|---|
| `models/toepfe/` | Töpfe Ø140 und Ø180, Testzylinder für den ersten Druck |
| `models/set/` | Knollenbox, Gitter, Deckel, Becher, Zwischentopf, Topf Ø240 mit Sockel, Moosstab-Fuß, Etiketten, Blattstütze |
| `models/moosstab/` | Moosstab (Kopfstück kurz und lang, Verlängerung), kleiner Fuß Ø110, Adapter zum Höhersetzen |
| `models/testplatte/` | Probebecher zum Vergleich von Vasenmodus, 2 und 3 Wänden |
| `models/varianten/` | Alternativen zur Versteifung der Töpfe |
| `scripts/` | Python-Generatoren für alle Modelle, Prüfskript, Blender-Szenen |
| `docs/` | Quelle der Doku-Seite |

## Modelle anpassen

```bash
pip install -r requirements.txt
python scripts/topf_generator.py 160 180 5 mein_topf.stl   # Durchmesser, Höhe, Bodenradius, Ausgabe
python scripts/check.py                                    # prüft alle Modelle und Links
```

Alle Generatoren, Passmaße und Regeln stehen in [AGENTS.md](AGENTS.md). Die Datei ist für KI-Agenten geschrieben, hilft aber auch Menschen beim Einstieg.
