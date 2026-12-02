#!/usr/bin/env python3
"""Assemble chaque widget : widgets/<id>/design.json + widgets/<id>/<id>.bcs -> <id>.widget.json.

  tools/build.py            # tous les widgets
  tools/build.py luck       # un seul
"""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent / "widgets"
for d in sorted(p for p in root.iterdir() if p.is_dir()):
    if sys.argv[1:] and d.name not in sys.argv[1:]:
        continue
    design = json.loads((d / "design.json").read_text())
    assert design["meta"]["id"] == d.name, f"{d.name}: meta.id doit valoir le nom du dossier"
    design = {"format": 1, **design, "script": (d / f"{d.name}.bcs").read_text()}
    (d / f"{d.name}.widget.json").write_text(json.dumps(design, indent=2) + "\n")
    print("design ->", d / f"{d.name}.widget.json")
