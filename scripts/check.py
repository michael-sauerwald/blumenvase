"""Prüft das Repo, ohne etwas darin zu ändern.

1. Alle Generatoren laufen in einen temporären Ordner, das Ergebnis muss den
   STLs in models/ entsprechen (keine STL ohne Generator, keine vergessene).
2. Jede STL ist wasserdicht und passt in den Bauraum des Bambu Lab A1.
3. STL-Pfade und Bilder, die README und docs/ nennen, gibt es wirklich.

Aufruf: python scripts/check.py      (Exit-Code 0 = alles in Ordnung)
"""
import re, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, trimesh

ROOT = Path(__file__).resolve().parent.parent
MODELS, SCRIPTS = ROOT / "models", ROOT / "scripts"
BED = 256.0                         # A1: 256 x 256 x 256 mm
errors, notes = [], []


def generate(out):
    """Startet alle Generatoren parallel, Ausgabe nach out/<Ordner wie in models/>."""
    for d in ("set", "toepfe", "varianten", "moosstab", "testplatte"):
        (out / d).mkdir()
    jobs = [
        ["set_generator.py", out / "set", out / "toepfe", out / "varianten"],
        ["topf_generator.py", 60, 50, 3, out / "toepfe/testzylinder_D60_H50.stl"],
        ["moosstab_generator.py", out / "moosstab"],
        ["testplatte_generator.py", out / "testplatte"],
    ]
    procs = [(j[0], subprocess.Popen([sys.executable, str(SCRIPTS / j[0]), *map(str, j[1:])],
                                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True))
             for j in jobs]
    for name, p in procs:
        log = p.communicate()[0]
        if p.returncode:
            errors.append(f"{name} bricht ab:\n{log}")


def same_shape(a, b):
    """Gleiche Eckpunkte, egal in welcher Reihenfolge sie in der Datei stehen."""
    va, vb = (np.unique(np.round(m.vertices, 3), axis=0) for m in (a, b))
    return len(a.faces) == len(b.faces) and va.shape == vb.shape and np.allclose(va, vb, atol=2e-3)


def check_models(out):
    committed = {p.relative_to(MODELS) for p in MODELS.glob("*/*.stl")}
    generated = {p.relative_to(out) for p in out.glob("*/*.stl")}
    for p in sorted(committed - generated):
        errors.append(f"models/{p}: kein Generator erzeugt diese Datei")
    for p in sorted(generated - committed):
        errors.append(f"models/{p}: wird erzeugt, fehlt aber im Repo")
    for p in sorted(committed):
        m = trimesh.load(MODELS / p)
        if not m.is_watertight:
            errors.append(f"models/{p}: nicht wasserdicht")
        if max(m.extents) > BED:
            errors.append(f"models/{p}: {np.round(m.extents, 1)} mm passt nicht in den A1")
        if p in generated and (MODELS / p).read_bytes() != (out / p).read_bytes():
            if same_shape(m, trimesh.load(out / p)):
                notes.append(f"models/{p}: gleiche Form, andere Reihenfolge (Versionen wie in requirements.txt?)")
            else:
                errors.append(f"models/{p}: weicht vom Generator ab, neu erzeugen oder Versionen prüfen")
    return len(committed)


def check_links():
    pages = [ROOT / "README.md", *sorted((ROOT / "docs").rglob("*.md"))]
    for page in pages:
        text, rel = page.read_text(encoding="utf-8"), page.relative_to(ROOT)
        for stl in sorted(set(re.findall(r"models/[\w./-]+\.stl", text))):
            if not (ROOT / stl).is_file():
                errors.append(f"{rel}: {stl} gibt es nicht")
        for img in sorted(set(re.findall(r"!\[[^\]]*\]\(([^)\s]+)", text) + re.findall(r'<img[^>]+src="([^"]+)"', text))):
            if not re.match(r"https?:|data:|/|\{", img) and not (page.parent / img).is_file():
                errors.append(f"{rel}: Bild {img} gibt es nicht")
    viewer = (ROOT / "docs/modelle.md").read_text(encoding="utf-8")
    for p in sorted(MODELS.glob("*/*.stl")):
        if p.name not in viewer:
            notes.append(f"{p.relative_to(ROOT)}: nicht im 3D-Viewer (docs/modelle.md)")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        generate(Path(tmp))
        n = check_models(Path(tmp))
    check_links()
    for x in notes:
        print("Hinweis:", x)
    for x in errors:
        print("FEHLER: ", x)
    print(f"{n} Modelle geprüft, {len(errors)} Fehler, {len(notes)} Hinweise")
    sys.exit(bool(errors))
