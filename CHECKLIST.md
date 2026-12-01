# CHECKLIST - auditer un site à la lumière du leak

```
  /\_/\
 ( o.o )   25 contrôles. Des outils publics. Une heure.
  > ^ <
```

Chaque point renvoie aux attributs du leak qui le justifient. Cliquez un attribut pour voir ce que dit la doc et notre lecture dans l'[explorateur](https://blackcat-seo.github.io/leak-atlas/).

Outils utilisés : [Google Search Console](https://search.google.com/search-console), un crawler (Screaming Frog ou équivalent), le navigateur. Rien de payant n'est indispensable.

> Rappel : le leak documente l'existence de champs, pas leur poids. Ces contrôles sont des priorités de praticien, pas une formule de classement.

## 1. Autorité et liens

| # | Contrôle | Attributs | Comment vérifier |
|---|---|---|---|
| 1 | La page d'accueil reçoit une part des liens externes et redistribue vers les pages stratégiques | [`homepagePagerankNs`](https://blackcat-seo.github.io/leak-atlas/#homepagePagerankNs) | Rapport « Liens » de la GSC : pages les plus liées en externe. Crawl : liens sortants de la home vers les pages services. |
| 2 | Les liens acquis viennent de pages indexées, maillées et visitées, pas de pages enterrées | [`sourceType`](https://blackcat-seo.github.io/leak-atlas/#sourceType), [`AnchorsAnchorSource.nsr`](https://blackcat-seo.github.io/leak-atlas/#AnchorsAnchorSource.nsr) | `site:` sur l'URL de l'article source. Vérifier qu'elle est liée depuis la home ou une catégorie du média. |
| 3 | Pas de pages sources qui lient vers des dizaines de sites | [`AnchorsAnchorSource.outsites`](https://blackcat-seo.github.io/leak-atlas/#AnchorsAnchorSource.outsites) | Compter les liens sortants externes de chaque page source. Au-delà d'une dizaine de marques, déprioriser. |
| 4 | Les liens viennent surtout du marché ciblé | [`AnchorsAnchorSource.localCountryCodes`](https://blackcat-seo.github.io/leak-atlas/#AnchorsAnchorSource.localCountryCodes) | GSC, rapport « Liens » : domaines référents. Part de domaines du pays visé. |
| 5 | Les ancres décrivent fidèlement la page cible | [`anchorMismatchDemotion`](https://blackcat-seo.github.io/leak-atlas/#anchorMismatchDemotion) | GSC, « Texte d'ancrage le plus fréquent ». Comparer avec le sujet réel des pages ciblées. |
| 6 | Aucun pic d'ancres identiques sur quelques jours | [`phraseAnchorSpamDays`](https://blackcat-seo.github.io/leak-atlas/#phraseAnchorSpamDays), [`phraseAnchorSpamPenalty`](https://blackcat-seo.github.io/leak-atlas/#phraseAnchorSpamPenalty) | Historique des campagnes de liens : dates de mise en ligne et ancres utilisées. Étaler si nécessaire. |
| 7 | Les pages services reçoivent elles-mêmes des liens externes | [`numOffdomainAnchors`](https://blackcat-seo.github.io/leak-atlas/#numOffdomainAnchors) | GSC, « Pages les plus liées » : les pages de conversion y figurent-elles ? |

## 2. Clics et satisfaction

| # | Contrôle | Attributs | Comment vérifier |
|---|---|---|---|
| 8 | Les balises title reprennent les mots réels des requêtes | [`titlematchScore`](https://blackcat-seo.github.io/leak-atlas/#titlematchScore) | GSC, Performances, filtre par page : comparer les requêtes principales et le title. |
| 9 | Le CTR est cohérent avec la position sur les requêtes clés | [`goodClicks`](https://blackcat-seo.github.io/leak-atlas/#goodClicks), [`impressions`](https://blackcat-seo.github.io/leak-atlas/#impressions) | GSC : requêtes en position 1 à 5 avec un CTR anormalement bas. Réécrire title et meta. |
| 10 | La page clôt la recherche : réponse, preuve, prochaine étape | [`lastLongestClicks`](https://blackcat-seo.github.io/leak-atlas/#lastLongestClicks) | Test manuel : après lecture, a-t-on besoin de revenir à Google ? Si oui, ce qui manque est la prochaine section. |
| 11 | Les performances sont suivies par pays et par appareil | [`country`](https://blackcat-seo.github.io/leak-atlas/#country), [`device`](https://blackcat-seo.github.io/leak-atlas/#device) | GSC, onglets « Pays » et « Appareils ». Un écart mobile / ordinateur est un chantier en soi. |
| 12 | Le site a du trafic hors Google (direct, marque, social, courriel) | [`chromeInTotal`](https://blackcat-seo.github.io/leak-atlas/#chromeInTotal) | Analytics : part du direct et des recherches de marque. GSC : volume des requêtes de marque. |

## 3. Qualité du site

| # | Contrôle | Attributs | Comment vérifier |
|---|---|---|---|
| 13 | Pas de masse de pages minces qui tirent la moyenne vers le bas | [`pandaDemotion`](https://blackcat-seo.github.io/leak-atlas/#pandaDemotion), [`siteQualityStddev`](https://blackcat-seo.github.io/leak-atlas/#siteQualityStddev) | Crawl : pages indexables sous 300 mots. Croiser avec leurs impressions GSC avant toute décision. |
| 14 | Pas de pop-ups empilés ni de scripts publicitaires envahissants | [`clutterScore`](https://blackcat-seo.github.io/leak-atlas/#clutterScore) | Ouvrir les pages clés sur mobile : compter ce qui s'affiche avant le contenu. |
| 15 | Coordonnées complètes, identité de l'entreprise, conditions claires | [`scamness`](https://blackcat-seo.github.io/leak-atlas/#scamness) | Pied de page et page Contact : adresse, téléphone, numéro d'entreprise, politiques. |
| 16 | Domaine à mot-clé exact compensé par une vraie marque | [`exactMatchDomainDemotion`](https://blackcat-seo.github.io/leak-atlas/#exactMatchDomainDemotion) | Le nom de domaine reprend-il une requête mot pour mot ? Si oui, vérifier les recherches de marque. |
| 17 | Navigation sans cul-de-sac | [`navDemotion`](https://blackcat-seo.github.io/leak-atlas/#navDemotion) | Crawl : pages sans lien sortant interne, profondeur supérieure à 3 clics. |

## 4. Contenu et sujet

| # | Contrôle | Attributs | Comment vérifier |
|---|---|---|---|
| 18 | Le site est centré sur un sujet clair | [`siteFocusScore`](https://blackcat-seo.github.io/leak-atlas/#siteFocusScore) | Lister les rubriques. Celles qui sortent du sujet central sont isolées ou retirées (après vérification GSC). |
| 19 | Les nouveaux contenus restent dans le rayon du site | [`siteRadius`](https://blackcat-seo.github.io/leak-atlas/#siteRadius) | Avant publication : l'article renforce-t-il une page service existante ? |
| 20 | Les articles contiennent ce qui coûte à produire | [`contentEffort`](https://blackcat-seo.github.io/leak-atlas/#contentEffort) | Chaque article : données propres, captures, tableau, cas réel ou avis signé. Au moins deux sur cinq. |
| 21 | Les pages courtes (fiches, catégories) ont un texte original | [`OriginalContentScore`](https://blackcat-seo.github.io/leak-atlas/#OriginalContentScore) | Recherche entre guillemets d'une phrase de la page : apparaît-elle ailleurs ? |
| 22 | Pages informatives et pages de vente séparées | [`commercialScore`](https://blackcat-seo.github.io/leak-atlas/#commercialScore) | Un guide qui pousse un produit à chaque paragraphe : séparer et relier par le maillage. |
| 23 | Les sujets santé ou actualité ont auteur qualifié, sources et date | [`ymylHealthScore`](https://blackcat-seo.github.io/leak-atlas/#ymylHealthScore), [`ymylNewsScore`](https://blackcat-seo.github.io/leak-atlas/#ymylNewsScore) | Vérifier signature, révision, sources citées et date de mise à jour visibles. |

## 5. Dates, auteurs, index

| # | Contrôle | Attributs | Comment vérifier |
|---|---|---|---|
| 24 | Dates affichées cohérentes avec le contenu réel et le schema | [`semanticDate`](https://blackcat-seo.github.io/leak-atlas/#semanticDate), [`bylineDate`](https://blackcat-seo.github.io/leak-atlas/#bylineDate), [`lastSignificantUpdate`](https://blackcat-seo.github.io/leak-atlas/#lastSignificantUpdate) | Comparer date visible, `datePublished`, `dateModified` et ce qui a réellement changé. |
| 25 | Les pages indexées génèrent des impressions | [`scaledSelectionTierRank`](https://blackcat-seo.github.io/leak-atlas/#scaledSelectionTierRank) | GSC : pages indexées avec zéro impression sur 3 mois. Indexé ne veut pas dire éligible. |

---

Une version vérifiée, appliquée à votre site, avec priorisation ? C'est notre métier : [blackcatseo.ca](https://blackcatseo.ca/).

Licence [CC BY 4.0](LICENSE) - réutilisable avec attribution à BlackCatSEO et lien vers ce dépôt.
