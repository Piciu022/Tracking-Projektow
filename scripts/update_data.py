#!/usr/bin/env python3
"""
Buduje data/projects.json z projects.yaml - wyłącznie PUBLICZNE metadane kafelków
(id, nazwa, opis, status, tech).

projects.yaml jest lokalny (jest w .gitignore) i zawiera m.in. nazwy prywatnych repo oraz
ścieżki do lokalnych klonów - nic z tego nie może trafić do publicznego repo, więc ten
skrypt przepisuje tylko pola, które strona faktycznie wyświetla.
"""

import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
PROJECTS_FILE = ROOT / "projects.yaml"
OUTPUT_FILE = ROOT / "data" / "projects.json"

PUBLIC_FIELDS = ("id", "name", "status", "tech")


def main():
    with open(PROJECTS_FILE, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    projects = []
    for p in config["projects"]:
        entry = {k: p[k] for k in PUBLIC_FIELDS}
        entry["description"] = p["description"].strip()
        projects.append(entry)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump({"projects": projects}, f, ensure_ascii=False, indent=2)

    print(f"Zapisano {OUTPUT_FILE} ({len(projects)} projektów)")


if __name__ == "__main__":
    main()
