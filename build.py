#!/usr/bin/env python3
"""Rifà index.json da mods/*/mod.json e dall'impronta di ogni mod.js.

    python3 build.py           scrive index.json
    python3 build.py --check   controlla soltanto che sia aggiornato
"""
import hashlib, json, pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent
mods = []
for folder in sorted(p for p in (root / "mods").iterdir() if p.is_dir()):
    if not re.fullmatch(r"[a-z0-9-]+", folder.name):
        sys.exit(f"{folder.name}: solo lettere minuscole, numeri e trattini")
    mod = json.loads((folder / "mod.json").read_text("utf-8"))
    is_service = "service" in mod
    for key in ("name", "summary", "author", "version", "api"):
        if key not in mod:
            sys.exit(f"{folder.name}: manca {key}")
    if not is_service:
        if "options" not in mod:
            sys.exit(f"{folder.name}: manca options")
        for option in mod["options"]:
            if option.get("type") not in ("slider", "toggle") or not {"id", "name", "default"} <= option.keys():
                sys.exit(f"{folder.name}: opzione non valida: {option}")
    script = (folder / "mod.js").read_bytes()
    entry = {"id": folder.name, **mod}
    if not is_service:
        entry.setdefault("options", [])
    entry["sha256"] = hashlib.sha256(script).hexdigest()
    mods.append(entry)

text = json.dumps({"mods": mods}, ensure_ascii=False, indent=2) + "\n"
index = root / "index.json"
if "--check" in sys.argv:
    if not index.exists() or index.read_text("utf-8") != text:
        sys.exit("index.json non è aggiornato: lancia python3 build.py")
else:
    index.write_text(text, "utf-8")
print(f"{len(mods)} mod")
