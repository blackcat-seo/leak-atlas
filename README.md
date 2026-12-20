<div align="center">

```
   /\_/\     leak-atlas
  ( o.o )    GoogleApi.ContentWarehouse.V1 - v0.4.0
   > ^ <     71 attributs vérifiés. Zéro valeur inventée.
```

**L'atlas du leak Google, lu par un praticien. En français.**

[![Attributs](https://img.shields.io/badge/attributs-71-000000?style=flat-square)](ATLAS.md)
[![Vérifié](https://img.shields.io/badge/v%C3%A9rifi%C3%A9-doc%20v0.4.0-000000?style=flat-square)](https://google-api-content-warehouse.hexdocs.pm/0.4.0/api-reference.html)
[![Licence](https://img.shields.io/badge/licence-CC%20BY%204.0-000000?style=flat-square)](LICENSE)
[![Lang](https://img.shields.io/badge/lang-FR%20%7C%20EN-000000?style=flat-square)](#english)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24734663.svg)](https://doi.org/10.5281/zenodo.24734663)

**[Explorer l'atlas en ligne](https://blackcat-seo.github.io/leak-atlas/)** · [Checklist d'audit en 25 points](CHECKLIST.md) · [Atlas complet](ATLAS.md) · [Full atlas (EN)](ATLAS.en.md) · [JSON](atlas/atlas.json) · [English](#english)

</div>

---

## `$ whoami`

En mai 2024, la communauté SEO découvre que la documentation interne de l'API **Content Warehouse** de Google a été publiée par erreur sur [hexdocs](https://google-api-content-warehouse.hexdocs.pm/0.4.0/api-reference.html) : plus de 2 600 modules, des milliers d'attributs, des noms que Google n'avait jamais prononcés en public.

Depuis, beaucoup de choses ont été écrites sur le leak. Une partie est solide. Une autre cite des champs qui n'existent pas, ou leur prête des valeurs que la doc ne contient pas : **la doc décrit des structures, elle ne contient aucun poids ni aucune valeur**.

`leak-atlas` fait le tri :

- chaque attribut listé a été **vérifié dans la doc v0.4.0**, avec le lien vers son module ;
- ce que dit la doc est séparé de ce qu'on en **interprète** ;
- chaque entrée dit ce qu'on **fait en mandat**, concrètement, et **comment le mesurer** avec des outils publics (Search Console, crawler).

Maintenu par [BlackCatSEO](https://blackcatseo.ca/), agence SEO / GEO à Montréal depuis plus de 15 ans.

## `$ open explorer`

[![leak-atlas](docs/social.png)](https://blackcat-seo.github.io/leak-atlas/)

**[blackcat-seo.github.io/leak-atlas](https://blackcat-seo.github.io/leak-atlas/)** : recherche instantanée, filtres par famille et par niveau de preuve, lien direct vers chaque attribut (pratique pour citer `#hostAge` dans un audit ou un fil LinkedIn).

## `$ cat CHECKLIST.md`

[**25 contrôles d'audit**](CHECKLIST.md) tirés du leak, chacun relié à ses attributs, avec la façon de le vérifier dans la Search Console ou un crawler. Une heure, des outils gratuits.

## `$ grep -c "" ATLAS.md`

| Famille | Ce qu'on y trouve |
|---|---|
| [Autorité du site](ATLAS.md#autorite) | `siteAuthority`, `homepagePagerankNs`, `smallPersonalSite` |
| [Liens et ancres](ATLAS.md#liens) | `pagerankWeight`, `sourceType`, `phraseAnchorSpamDays`, `outsites` |
| [Clics et NavBoost](ATLAS.md#clics) | `goodClicks`, `lastLongestClicks`, `voterTokenCount`, `chromeInTotal` |
| [Qualité et démotions](ATLAS.md#demotions) | `pandaDemotion`, `exactMatchDomainDemotion`, `scamness`, `clutterScore` |
| [Contenu et effort](ATLAS.md#contenu) | `contentEffort`, `OriginalContentScore`, `ymylHealthScore` |
| [Focus thématique](ATLAS.md#topique) | `siteFocusScore`, `siteRadius`, `titlematchScore` |
| [Âge, dates et fraîcheur](ATLAS.md#temps) | `hostAge`, `semanticDate`, `lastSignificantUpdate` |
| [Entités et auteurs](ATLAS.md#entites) | `isAuthor`, `RepositoryWebrefEntityJoin.cdoc` |
| [Vidéo](ATLAS.md#video) | `anchorScore`, `labelScore`, `contextText` |
| [Abus et restrictions](ATLAS.md#abus) | `AbuseiamVerdict.region`, `isLegalIssued` |
| [Index et snippets](ATLAS.md#index) | `scaledSelectionTierRank`, `leadingtext` |

## `$ cat top5.txt`

Les cinq lignes du leak qui ont le plus changé notre façon de travailler.

```text
hostAge                  "used in twiddler to sandbox fresh spam"     -> la sandbox est écrite noir sur blanc
siteAuthority            "applied in Qstar"                           -> l'autorité de site existe, ce n'est pas le DA de Moz
lastLongestClicks        "last and longest in related user queries"   -> la page doit clore la recherche
siteFocusScore           "how much a site is focused on one topic"    -> la spécialisation est mesurée
scaledSelectionTierRank  "Base, Zeppelins, Landfills"                 -> indexé ne veut pas dire éligible
```

## `$ ./atlas.py`

```bash
pip install pyyaml

python scripts/atlas.py grep sandbox      # cherche partout
python scripts/atlas.py famille clics     # une famille entière
python scripts/atlas.py check             # valide atlas.yaml
python scripts/atlas.py build             # régénère ATLAS.md et atlas.json
```

```text
[doc] hostAge  <PerDocData>  (temps)
  doc     : The earliest firstseen date of all pages in this host/domain. These data are used
            in twiddler to sandbox fresh spam in serving time.
  lecture : La sandbox existe, et c'est écrit en toutes lettres.
  action  : Nouveau domaine : prévoir des mois de montée, éviter les pics de liens.
```

Les données sont aussi disponibles en JSON brut dans [`atlas/atlas.json`](atlas/atlas.json), pour vos outils, vos audits ou vos agents IA.

## Ce que le leak ne contient pas

| Nom souvent cité | Réalité dans la doc v0.4.0 |
|---|---|
| `bounceRate` | Absent. Les clics passent par NavBoost (`goodClicks`, `badClicks`, `lastLongestClicks`). |
| `dwellTime` | Absent. Des compteurs `dwells` existent, mais seulement pour le Knowledge Panel, les WebAnswers et le Local Universal. Pour les pages web, le plus proche est `lastLongestClicks`. |
| `domainAuthority` | Absent sous ce nom. L'équivalent interne s'appelle `siteAuthority`. |
| `timeOnPage`, `sessionDuration` | Absents. |

## Méthode

1. **Source unique** : la doc publique [GoogleApi.ContentWarehouse.V1 v0.4.0](https://google-api-content-warehouse.hexdocs.pm/0.4.0/api-reference.html). Les versions suivantes du paquet ont retiré les modèles internes.
2. **Vérification** : chaque couple module / attribut est contrôlé sur la page du module. Un attribut introuvable n'entre pas dans l'atlas. Depuis la v1.2.0, [`scripts/verify_source.py`](scripts/verify_source.py) refait ce contrôle automatiquement contre le code source publié du leak ([elixir-google-api, commit e7e99f57](https://github.com/googleapis/elixir-google-api/tree/e7e99f57fa01f56ea6cdb2e40fc2faa25c6351fb/clients/content_warehouse)) : module, champ, texte de la doc, et absence des noms classés comme mythes.
3. **Deux niveaux** : 🟢 la doc décrit l'usage du champ, 🟡 le champ existe mais son usage n'est pas décrit.
4. **Séparation stricte** : `doc` est la doc. `lecture` est notre interprétation. `action` est notre pratique. `mesure` est le signal public le plus proche (une approximation). `preuves` liste les sources externes quand il y en a.

### Limites, à lire avant de citer

- Exister dans la doc ne veut pas dire peser dans le classement. Aucun poids n'est documenté.
- La doc date de 2024. Des champs ont pu être retirés, renommés ou ajoutés depuis.
- Google a confirmé l'authenticité des documents tout en appelant à la prudence dans leur interprétation, et n'a jamais confirmé le rôle de chaque attribut dans le classement.
- Quand une source externe confirme une lecture (témoignages du procès antitrust américain sur NavBoost, par exemple), elle est citée dans le champ `preuves`.

Contexte général : [2024 Google Search documentation leak (Wikipédia)](https://en.wikipedia.org/wiki/2024_Google_Search_documentation_leak).

## Contribuer

Une erreur, un attribut à ajouter, une meilleure lecture ? Ouvrez une issue avec le **nom exact du module** et le **lien hexdocs**. Pas de lien, pas de merge.

- Pour commencer : les [bons premiers tickets](https://github.com/blackcat-seo/leak-atlas/issues?q=is%3Aopen+label%3A%22good+first+issue%22), chacun avec l'attribut, son module et la citation de la doc.
- Pour orienter la suite : le [vote sur la prochaine famille à approfondir](https://github.com/blackcat-seo/leak-atlas/discussions/10).
- New contributors welcome: see the [good first issues](https://github.com/blackcat-seo/leak-atlas/issues?q=is%3Aopen+label%3A%22good+first+issue%22) (FR and EN instructions).

## Aller plus loin

- [google-dit-vs-leak](https://github.com/blackcat-seo/google-dit-vs-leak) : ce que Google a dit publiquement, face à ce que la doc montre (clics, sandbox, autorité, Chrome).
- [seo-humanizer](https://github.com/blackcat-seo/seo-humanizer) : repérer les marques d'écriture IA d'un texte sans casser son SEO, avec un score calibré sur corpus publics ([playground](https://blackcat-seo.github.io/seo-humanizer/)).
- [Série LEAK sur blackcatseo.ca](https://blackcatseo.ca/category/leaks/) : les analyses longues, famille par famille.
- [Agence GEO Montréal](https://blackcatseo.ca/geo-montreal/) : comment ces signaux se traduisent pour la visibilité dans les IA.

## Citer

```text
BlackCatSEO (2026). leak-atlas : l'atlas vérifié du leak GoogleApi.ContentWarehouse.V1.
https://doi.org/10.5281/zenodo.24734663
```

DOI permanent archivé sur [Zenodo](https://doi.org/10.5281/zenodo.24734663) (CERN). Le bouton « Cite this repository » de GitHub donne aussi les formats APA et BibTeX.

Licence [CC BY 4.0](LICENSE) : réutilisation libre, y compris commerciale, avec attribution à BlackCatSEO et lien vers ce dépôt.

---

<a id="english"></a>

## English

**leak-atlas** is a verified, practitioner-grade map of the May 2024 Google Content Warehouse API documentation leak (v0.4.0), maintained by [BlackCatSEO](https://blackcatseo.ca/), a Montreal SEO / GEO agency.

- 71 attributes across 11 families, each **checked against the original hexdocs module page**, fully translated: [ATLAS.en.md](ATLAS.en.md) and the [English explorer](https://blackcat-seo.github.io/leak-atlas/?lang=en).
- Every entry separates what the **doc says** (`doc`), our **interpretation** (`lecture_en`), what we **do for clients** (`action_en`) and **how to measure it** with public tools (`mesure_en`).
- A "not in the leak" table debunks frequently cited fields (`bounceRate`, `dwellTime`, `domainAuthority`...).
- [Live explorer](https://blackcat-seo.github.io/leak-atlas/) with instant search and deep links, a [25-point audit checklist](CHECKLIST.md), machine-readable data in [`atlas/atlas.json`](atlas/atlas.json) and a small CLI in [`scripts/atlas.py`](scripts/atlas.py).

Licensed [CC BY 4.0](LICENSE).

<div align="center">

```
  /\_/\
 ( -.- )  ce que Google ne dit pas, le chat l'a lu.
```

</div>
