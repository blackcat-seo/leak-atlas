# Contribuer à leak-atlas

```
  /\_/\
 ( o.o )   une source, ou rien.
  > ^ <
```

Les contributions sont bienvenues, en français ou en anglais.

## La règle

Tout attribut ajouté ou corrigé doit pointer vers sa page de module dans la [documentation v0.4.0](https://google-api-content-warehouse.hexdocs.pm/0.4.0/api-reference.html). Pas de lien, pas de merge.

## Proposer un attribut

1. Ouvrez une [issue « Nouvel attribut »](https://github.com/blackcat-seo/leak-atlas/issues/new/choose) avec le nom exact, le module et le lien.
2. Ou directement une pull request qui modifie uniquement [`atlas/atlas.yaml`](atlas/atlas.yaml), puis :

```bash
pip install pyyaml
python scripts/atlas.py check
python scripts/atlas.py build
```

`ATLAS.md`, `ATLAS.en.md`, `atlas/atlas.json` et `docs/index.html` sont générés : ne les modifiez pas à la main.

## Champs d'une entrée

| Champ | Contenu |
|---|---|
| `id` | Nom exact de l'attribut (`Module.attribut` si le nom est ambigu) |
| `famille` | Une des clés de `familles` |
| `module` | Nom du module, sans le préfixe `GoogleApi.ContentWarehouse.V1.Model.` |
| `type` | Type indiqué dans la doc |
| `usage` | `explicite` si la doc décrit l'usage, `nomme` sinon |
| `doc` | Extrait court de la description d'origine, en anglais |
| `lecture` | Interprétation, présentée comme telle |
| `action` | Ce qu'on vérifie ou fait concrètement |
| `mesure` | Signal public le plus proche (Search Console, crawler...), présenté comme une approximation |
| `lecture_en`, `action_en`, `mesure_en` | Versions anglaises |
| `preuves` | Optionnel : sources externes (label + url) |

## Ce qui est refusé

- Les valeurs, poids ou seuils inventés : la doc n'en contient aucun.
- Les interprétations présentées comme des faits.
- Les liens promotionnels sans rapport avec l'attribut.

Une lecture à contester ? Ouvrez une [discussion](https://github.com/blackcat-seo/leak-atlas/discussions).
