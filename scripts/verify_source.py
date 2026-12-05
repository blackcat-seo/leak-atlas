#!/usr/bin/env python3
"""Vérifie atlas.yaml contre le code source publié du leak.

Source : googleapis/elixir-google-api, commit e7e99f57 (27 mars 2024),
dossier clients/content_warehouse/lib/google_api/content_warehouse/v1/model.

  git init src && cd src
  git remote add origin https://github.com/googleapis/elixir-google-api
  git config core.sparseCheckout true
  echo "clients/content_warehouse/lib/google_api/content_warehouse/v1/model/" > .git/info/sparse-checkout
  git fetch --depth 1 --filter=blob:none origin e7e99f57fa01f56ea6cdb2e40fc2faa25c6351fb
  git checkout FETCH_HEAD
  cd .. && python scripts/verify_source.py src/clients/content_warehouse/lib/google_api/content_warehouse/v1/model

Contrôle pour chaque attribut : le module existe, le champ existe, et le texte
« doc » correspond à la description d'origine. Contrôle aussi que les noms de
la section « mythes » sont bien absents du source.
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def main(model_dir):
    files = list(Path(model_dir).glob("*.ex"))
    if not files:
        sys.exit(f"aucun fichier .ex dans {model_dir}")
    mods = {}
    for f in files:
        t = f.read_text(encoding="utf-8")
        m = re.search(r"defmodule GoogleApi\.ContentWarehouse\.V1\.Model\.(\w+)", t)
        if m:
            mods[m.group(1)] = t
    corpus = "\n".join(mods.values())
    data = yaml.safe_load((ROOT / "atlas" / "atlas.yaml").read_text(encoding="utf-8"))
    errors = []
    for e in data["attributs"]:
        name = e["id"].split(".")[-1]
        t = mods.get(e["module"])
        if t is None:
            errors.append(f"{e['id']}: module {e['module']} introuvable")
            continue
        m = re.search(r"\*\s+`" + re.escape(name) + r"` \(\*type:\* `[^`]*`, \*default:\* `[^`]*`\) - (.*)", t)
        if not m:
            errors.append(f"{e['id']}: champ absent de {e['module']}")
            continue
        src = " ".join(m.group(1).split()).lower()
        doc = " ".join(str(e.get("doc", "")).split()).lower()
        if src and not doc.startswith("(") and doc[:40] not in src:
            errors.append(f"{e['id']}: « doc » ne correspond pas au source")
    for myth in data.get("mythes", []):
        for n in [x.strip() for x in myth["nom"].split("/")]:
            if re.search(r"`" + re.escape(n) + r"` \(\*type", corpus, re.I):
                errors.append(f"mythe {n}: présent dans le source")
    print(f"{len(mods)} modules, {len(data['attributs'])} attributs, {len(data.get('mythes', []))} mythes contrôlés")
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    print("ok")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
