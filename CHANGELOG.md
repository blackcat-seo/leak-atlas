# Journal des versions

## v1.2.0 - 2026-12-05

- Correction : `KeywordStuffingScore` et `GibberishScore` existent bien dans `PerDocData` (avec une majuscule initiale). Ils étaient à tort classés parmi les noms absents du leak. Ils rejoignent l'atlas dans la famille « Qualité et démotions ». L'atlas passe à 71 attributs.
- Mythe `dwellTime` précisé : des compteurs `dwells` existent, limités au Knowledge Panel, aux WebAnswers et au Local Universal.
- Nouveau script [`scripts/verify_source.py`](scripts/verify_source.py) : contrôle chaque attribut et chaque mythe contre le code source publié du leak.
- Explorateur : export CSV de la sélection en cours, en français ou en anglais ([#3](https://github.com/blackcat-seo/leak-atlas/issues/3)).

## v1.1.0 - 2026-12-01

- Version anglaise complète : `lecture_en`, `action_en`, familles et mythes traduits, [ATLAS.en.md](ATLAS.en.md), bouton FR / EN dans l'[explorateur](https://blackcat-seo.github.io/leak-atlas/?lang=en) ([#1](https://github.com/blackcat-seo/leak-atlas/issues/1)).
- Nouveau champ « Mesurer » (`mesure`, `mesure_en`) : le signal public le plus proche pour chaque attribut ([#2](https://github.com/blackcat-seo/leak-atlas/issues/2)).
- CLI : option `--en`.

## v1.0.0 - 2026-12-01

Première version publique.

- 69 attributs de GoogleApi.ContentWarehouse.V1 v0.4.0, répartis en 11 familles, chacun vérifié sur la page de son module.
- Pour chaque attribut : ce que dit la doc, la lecture BlackCat, l'action en mandat, et les preuves externes quand elles existent.
- [Explorateur en ligne](https://blackcat-seo.github.io/leak-atlas/) : recherche, filtres, lien direct par attribut.
- [Checklist d'audit en 25 points](CHECKLIST.md).
- Tableau des noms souvent cités mais absents du leak (`bounceRate`, `dwellTime`, `domainAuthority`...).
- Données en YAML et JSON, CLI `scripts/atlas.py`, validation automatique à chaque modification.
