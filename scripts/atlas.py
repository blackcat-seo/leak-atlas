#!/usr/bin/env python3
"""leak-atlas CLI - BlackCatSEO

  python scripts/atlas.py check            # valide atlas.yaml
  python scripts/atlas.py build            # génère ATLAS.md + atlas/atlas.json
  python scripts/atlas.py grep <motif>     # cherche dans les attributs
  python scripts/atlas.py famille <cle>    # liste une famille (ex. clics)
"""
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "atlas" / "atlas.yaml"
REQUIRED = ("id", "famille", "module", "type", "usage", "doc", "lecture", "action")
USAGE = {"explicite": "usage décrit dans la doc", "nomme": "champ nommé, usage non décrit"}


def load():
    return yaml.safe_load(SRC.read_text(encoding="utf-8"))


def attr_name(entry):
    return entry["id"].split(".")[-1]


def url(meta, entry):
    return f"{meta['base_url']}{entry['module']}.html"


def check(data):
    errors, seen = [], set()
    fams = data["familles"]
    for i, e in enumerate(data["attributs"]):
        for k in REQUIRED:
            if not e.get(k):
                errors.append(f"#{i} {e.get('id', '?')}: champ manquant '{k}'")
        if e.get("famille") not in fams:
            errors.append(f"{e.get('id')}: famille inconnue '{e.get('famille')}'")
        if e.get("usage") not in USAGE:
            errors.append(f"{e.get('id')}: usage invalide '{e.get('usage')}'")
        if not re.fullmatch(r"[A-Za-z0-9.]+", e.get("id", "")):
            errors.append(f"{e.get('id')}: id invalide")
        if e.get("id") in seen:
            errors.append(f"{e.get('id')}: doublon")
        seen.add(e.get("id"))
    return errors


def build(data):
    meta, fams, attrs = data["meta"], data["familles"], data["attributs"]
    out = [
        "# ATLAS - GoogleApi.ContentWarehouse.V1 v0.4.0",
        "",
        "> Fichier généré par `scripts/atlas.py build` depuis [`atlas/atlas.yaml`](atlas/atlas.yaml). Ne pas éditer à la main.",
        "",
        f"`{len(attrs)}` attributs, `{len(fams)}` familles. Vérifié contre la doc v{meta['version']} le {meta['verifie_le']}.",
        "",
        "Légende : 🟢 usage décrit dans la doc - 🟡 champ nommé, usage non décrit. "
        "La ligne **Lecture BlackCat** est une interprétation, pas une preuve.",
        "",
        "## Familles",
        "",
    ]
    for key, label in fams.items():
        n = sum(1 for a in attrs if a["famille"] == key)
        out.append(f"- [{label}](#{key}) - {n}")
    out.append("")
    for key, label in fams.items():
        out += [f'<a id="{key}"></a>', "", f"## {label}", ""]
        for e in [a for a in attrs if a["famille"] == key]:
            badge = "🟢" if e["usage"] == "explicite" else "🟡"
            out += [
                f"### {badge} `{attr_name(e)}`",
                "",
                f"Module : [`{e['module']}`]({url(meta, e)}) - type `{e['type']}`",
                "",
                f"> {e['doc']}",
                "",
                f"**Lecture BlackCat** - {e['lecture'].strip()}",
                "",
                f"**En mandat** - {e['action'].strip()}",
                "",
            ]
            if e.get("preuves"):
                out += ["**Preuve externe** - " + " · ".join(f"[{p['label']}]({p['url']})" for p in e["preuves"]), ""]
    out += ["## Ce que le leak ne contient pas", "", "| Nom souvent cité | Verdict |", "|---|---|"]
    for m in data.get("mythes", []):
        out.append(f"| `{m['nom']}` | {m['verdict']} |")
    out.append("")
    (ROOT / "ATLAS.md").write_text("\n".join(out), encoding="utf-8")

    flat = [{**e, "attribut": attr_name(e), "url": url(meta, e), "famille_label": fams[e["famille"]]} for e in attrs]
    (ROOT / "atlas" / "atlas.json").write_text(
        json.dumps({"meta": meta, "attributs": flat, "mythes": data.get("mythes", [])}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    tpl = ROOT / "scripts" / "explorer.html"
    if tpl.exists():
        payload = json.dumps({"meta": meta, "familles": fams, "attributs": flat, "mythes": data.get("mythes", [])}, ensure_ascii=False)
        (ROOT / "docs").mkdir(exist_ok=True)
        (ROOT / "docs" / "index.html").write_text(tpl.read_text(encoding="utf-8").replace("/*__DATA__*/null", payload.replace("</", "<\\/")), encoding="utf-8")
    print(f"ok - {len(attrs)} attributs -> ATLAS.md, atlas/atlas.json, docs/index.html")


def show(meta, e):
    badge = "[doc]" if e["usage"] == "explicite" else "[nom]"
    print(f"\n{badge} {attr_name(e)}  <{e['module']}>  ({e['famille']})")
    print(f"  doc     : {e['doc']}")
    print(f"  lecture : {' '.join(e['lecture'].split())}")
    print(f"  action  : {' '.join(e['action'].split())}")
    print(f"  source  : {url(meta, e)}")
    for p in e.get("preuves", []):
        print(f"  preuve  : {p['label']} - {p['url']}")


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    data = load()
    cmd = argv[1]
    if cmd == "check":
        errors = check(data)
        for err in errors:
            print("ERREUR", err)
        print("ok" if not errors else f"{len(errors)} erreur(s)")
        return 1 if errors else 0
    if cmd == "build":
        errors = check(data)
        if errors:
            print("\n".join(errors))
            return 1
        build(data)
        return 0
    if cmd in ("grep", "famille") and len(argv) > 2:
        term = argv[2].lower()
        hits = [
            e for e in data["attributs"]
            if (cmd == "famille" and e["famille"] == term)
            or (cmd == "grep" and term in json.dumps(e, ensure_ascii=False).lower())
        ]
        for e in hits:
            show(data["meta"], e)
        print(f"\n{len(hits)} résultat(s)")
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
