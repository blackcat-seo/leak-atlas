# ATLAS - GoogleApi.ContentWarehouse.V1 v0.4.0

> Fichier généré par `scripts/atlas.py build` depuis [`atlas/atlas.yaml`](atlas/atlas.yaml). Ne pas éditer à la main.

[English version](ATLAS.en.md)

`71` attributs, `11` familles. Vérifié contre la doc v0.4.0 le 2026-12-05.

Légende : 🟢 usage décrit dans la doc - 🟡 champ nommé, usage non décrit. La ligne **Lecture BlackCat** est une interprétation, pas une preuve. **Mesurer** donne le signal public le plus proche : c'est une approximation.

## Familles

- [Autorité du site](#autorite) - 6
- [Liens et ancres](#liens) - 11
- [Clics et NavBoost](#clics) - 9
- [Qualité et démotions](#demotions) - 12
- [Contenu et effort](#contenu) - 9
- [Focus thématique et embeddings](#topique) - 4
- [Âge, dates et fraîcheur](#temps) - 6
- [Entités et auteurs](#entites) - 3
- [Vidéo et ancres temporelles](#video) - 5
- [Abus, restrictions et verdicts](#abus) - 4
- [Index et snippets](#index) - 2

<a id="autorite"></a>

## Autorité du site

### 🟢 `siteAuthority`

Module : [`CompressedQualitySignals`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.CompressedQualitySignals.html) - type `integer`

> converted from quality_nsr.SiteAuthority, applied in Qstar.

**Lecture BlackCat** - Google a publiquement nié pendant des années utiliser une « autorité de domaine ». Le champ existe, il est calculé au niveau du site et il est appliqué dans Qstar. Ce n'est pas le DA de Moz ni le DR d'Ahrefs : personne à l'extérieur ne le mesure.

**En mandat** - Arrêter de vendre ou d'acheter des liens sur la base d'un DA tiers seul. Juger un média sur ce qui alimente vraisemblablement un score de site : trafic réel, ancienneté, liens qu'il reçoit lui-même, cohérence thématique.

**Mesurer** - Aucun équivalent public. Indices : nombre de domaines référents (rapport Liens de la Search Console), recherches de marque, ancienneté du domaine.

**Preuve externe** - [Wikipédia - 2024 Google Search documentation leak](https://en.wikipedia.org/wiki/2024_Google_Search_documentation_leak)

### 🟢 `authorityPromotion`

Module : [`CompressedQualitySignals`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.CompressedQualitySignals.html) - type `integer`

> authority promotion: converted from QualityBoost.authority.boost

**Lecture BlackCat** - Une promotion (boost) distincte de siteAuthority. La doc ne dit pas ce qui la déclenche. Toute affirmation précise sur sa formule relève de l'hypothèse.

**En mandat** - Ne rien promettre dessus. Le travailler indirectement via les signaux d'autorité documentés.

**Mesurer** - Aucun équivalent public.

### 🟢 `unauthoritativeScore`

Module : [`CompressedQualitySignals`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.CompressedQualitySignals.html) - type `integer`

> Unauthoritative score. Used as one of the web page quality qstar signals.

**Lecture BlackCat** - Le pendant négatif : Google ne mesure pas seulement l'autorité, il mesure aussi son absence. C'est un signal au niveau de la page.

**En mandat** - Sur les pages YMYL ou d'expertise : auteur identifié, sources citées, données datées, mentions vérifiables. Une page « orpheline d'expertise » est une cible.

**Mesurer** - Audit manuel des pages clés : auteur, sources, date, mentions vérifiables présentes ou non.

### 🟢 `homepagePagerankNs`

Module : [`PerDocData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.PerDocData.html) - type `integer`

> The page-rank of the homepage of the site. Copied from the cdoc.doc().pagerank_ns() of the homepage.

**Lecture BlackCat** - Chaque document transporte le PageRank de la page d'accueil de son site. La home est le réservoir : sa force est recopiée sur toutes les pages.

**En mandat** - Envoyer une part des liens acquis vers la home, pas seulement vers les pages profondes. Vérifier que la home relaie bien vers les pages stratégiques.

**Mesurer** - Rapport Liens de la Search Console : part des liens externes qui pointent vers la page d'accueil.

### 🟢 `smallPersonalSite`

Module : [`QualityNsrNsrData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrNsrData.html) - type `number`

> Score of small personal site promotion go/promoting-personal-blogs-v1

**Lecture BlackCat** - Il existe une promotion dédiée aux petits sites personnels et blogues. Pour une PME ou un expert solo, avoir l'air d'une vraie personne peut être un avantage, pas un défaut.

**En mandat** - Pour les consultants et indépendants : assumer la voix personnelle, signer, montrer la personne.

**Mesurer** - Aucun équivalent public.

### 🟢 `isElectionAuthority`

Module : [`QualityNsrNsrData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrNsrData.html) - type `boolean`

> Bit to determine whether the site has the election authority signal

**Lecture BlackCat** - Preuve que Google tient des listes blanches thématiques au niveau du site. La logique « whitelist par sujet sensible » ne se limite probablement pas aux élections ; c'est une hypothèse.

**En mandat** - Sur les sujets sensibles, se faire citer par les sources institutionnelles plutôt que de les concurrencer.

**Mesurer** - Aucun équivalent public.

<a id="liens"></a>

## Liens et ancres

### 🟢 `pagerankWeight`

Module : [`AnchorsAnchor`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.AnchorsAnchor.html) - type `number`

> Weight to be stored in linkmaps for pageranker

**Lecture BlackCat** - Chaque ancre porte son propre poids pour le calcul du PageRank : tous les liens ne transmettent pas la même chose. La doc ne donne pas la formule.

**En mandat** - Un lien se juge à la page source et à sa place dans la page, pas au domaine seul.

**Mesurer** - Aucun équivalent public. Vérifier à la main la page source : indexée, maillée, lien dans le corps du texte.

### 🟢 `isLocal`

Module : [`AnchorsAnchor`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.AnchorsAnchor.html) - type `boolean`

> The bit ~roughly~ indicates whether an anchor's source and target pages are on the same domain.

**Lecture BlackCat** - Lien interne et lien externe sont marqués différemment dès l'ancre.

**En mandat** - Traiter le maillage interne comme un levier à part entière, avec ses propres règles d'ancres.

**Mesurer** - Crawler : liens internes entrants par page et texte d'ancrage interne.

### 🟢 `sourceType`

Module : [`AnchorsAnchor`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.AnchorsAnchor.html) - type `integer`

> is to record the quality of the anchor's source page and is correlated with but not identical to the index tier of the source page.

**Lecture BlackCat** - La qualité de la page source est encodée sur le lien, en lien avec le tier d'index de cette page. Un lien depuis une page reléguée dans un tier bas vaut moins, c'est cohérent avec la doc.

**En mandat** - Avant de placer un article : vérifier que la page cible du média est indexée, maillée et reçoit du trafic. Un article enterré en page 40 d'un blogue ne vaut presque rien.

**Mesurer** - Requête site: sur l'URL source ; présence de la page dans le maillage du média (accueil, catégorie).

### 🟢 `nsr`

Module : [`AnchorsAnchorSource`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.AnchorsAnchorSource.html) - type `integer`

> This NSR value has range [0,1000] and is the original value [0.0,1.0] multiplied by 1000

**Lecture BlackCat** - Le score de qualité du site source (NSR) voyage avec le lien.

**En mandat** - Choisir les médias sur leur qualité éditoriale réelle, pas sur leur prix ni leur DA.

**Mesurer** - Aucun équivalent public. Indices : trafic estimé du média, signature des articles, fréquence de publication.

### 🟡 `spamrank`

Module : [`AnchorsAnchorSource`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.AnchorsAnchorSource.html) - type `integer`

> uint16 scale

**Lecture BlackCat** - Un spamrank est attaché à la source de chaque lien. Le réseau de sites poubelles laisse une trace.

**En mandat** - Auditer les profils de liens entrants des médias avant d'y publier.

**Mesurer** - Outil de backlinks tiers : profil de liens entrants du média (ancres, domaines).

### 🟢 `outsites`

Module : [`AnchorsAnchorSource`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.AnchorsAnchorSource.html) - type `integer`

> approx num of pointed-to sites

**Lecture BlackCat** - Google compte vers combien de sites une page source pointe. La ferme d'articles sponsorisés à 40 liens sortants est mesurable.

**En mandat** - Éviter les pages « roundup » qui lient 30 marques. Préférer un article où le client est le sujet.

**Mesurer** - Compter les liens externes sortants de la page source.

### 🟢 `localCountryCodes`

Module : [`AnchorsAnchorSource`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.AnchorsAnchorSource.html) - type `list`

> Countries to which the source page is local/most relevant

**Lecture BlackCat** - La pertinence géographique de la source est notée sur le lien. Pour un client québécois, un lien de média québécois et un lien de média français ne racontent pas la même chose.

**En mandat** - Prioriser les médias du marché ciblé. Pour le Québec : médias québécois et canadiens d'abord.

**Mesurer** - Rapport Liens de la Search Console : pays des domaines référents.

### 🟢 `anchorMismatchDemotion`

Module : [`CompressedQualitySignals`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.CompressedQualitySignals.html) - type `integer`

> anchor_mismatch_demotion: converted from QualityBoost.mismatched.boost.

**Lecture BlackCat** - Une démotion existe quand les ancres ne correspondent pas à la page cible. L'ancre exacte forcée vers une page qui ne parle pas du sujet est sanctionnable.

**En mandat** - Ancres descriptives et variées, toujours cohérentes avec le contenu réel de la page cible.

**Mesurer** - Rapport Liens de la Search Console : textes d'ancrage les plus fréquents, comparés au sujet des pages ciblées.

### 🟢 `phraseAnchorSpamDays`

Module : [`IndexingDocjoinerAnchorPhraseSpamInfo`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.IndexingDocjoinerAnchorPhraseSpamInfo.html) - type `number`

> Over how many days 80% of these phrases were discovered.

**Lecture BlackCat** - Google mesure la vitesse d'apparition des ancres. Un pic d'ancres spammy en quelques jours est détecté et les ancres créées pendant le pic sont étiquetées LINK_SPAM_PHRASE_SPIKE.

**En mandat** - Étaler les campagnes de liens dans le temps. Jamais 20 ancres identiques en une semaine.

**Mesurer** - Historique des campagnes de liens : dates de mise en ligne et ancres utilisées.

### 🟢 `phraseAnchorSpamPenalty`

Module : [`IndexingDocjoinerAnchorPhraseSpamInfo`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.IndexingDocjoinerAnchorPhraseSpamInfo.html) - type `number`

> Combined penalty for anchor demotion.

**Lecture BlackCat** - Le pic d'ancres débouche sur une pénalité chiffrée, pas seulement sur une neutralisation.

**En mandat** - Surveiller les attaques de negative SEO par ancres et documenter les dates de pic.

**Mesurer** - Rapport Liens de la Search Console : apparition soudaine de domaines référents avec la même ancre.

### 🟢 `numOffdomainAnchors`

Module : [`QualityNsrPQData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrPQData.html) - type `number`

> The total number of offdomain anchors seen by the NSR pipeline for this page.

**Lecture BlackCat** - Le volume de liens externes vers une page entre dans le pipeline de qualité NSR, pas seulement dans le PageRank.

**En mandat** - Faire recevoir des liens externes aux pages de service, pas uniquement à la home.

**Mesurer** - Rapport Liens de la Search Console : pages les plus liées en externe.

<a id="clics"></a>

## Clics et NavBoost

### 🟡 `goodClicks`

Module : [`QualityNavboostCrapsCrapsData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNavboostCrapsCrapsData.html) - type `float`

> (pas de description dans la doc)

**Lecture BlackCat** - NavBoost compte des « bons » clics. Le témoignage de Google au procès antitrust américain a confirmé l'existence de NavBoost ; le leak en montre la structure.

**En mandat** - Optimiser le couple title + meta pour l'intention, puis tenir la promesse dès l'écran d'arrivée.

**Mesurer** - Search Console : CTR par requête et par page.

**Preuve externe** - [DOJ - notes d'appel avec Pandu Nayak (PXR0357, 2025) : NavBoost, 13 mois de données, découpage par lieu et appareil](https://www.justice.gov/atr/media/1398866/dl)

### 🟡 `badClicks`

Module : [`QualityNavboostCrapsCrapsData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNavboostCrapsCrapsData.html) - type `float`

> (pas de description dans la doc)

**Lecture BlackCat** - Les « mauvais » clics sont comptés à part. La doc ne les définit pas ; le retour rapide à la SERP est l'interprétation la plus répandue, pas une certitude.

**En mandat** - Traquer les pages au CTR correct mais à la conversion nulle : promesse de SERP non tenue.

**Mesurer** - Search Console (CTR) croisée avec les conversions ou le taux d'engagement dans l'outil d'analytique.

### 🟢 `lastLongestClicks`

Module : [`QualityNavboostCrapsCrapsData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNavboostCrapsCrapsData.html) - type `float`

> The number of clicks that were last and longest in related user queries.

**Lecture BlackCat** - Le signal le plus important de la famille : être le dernier clic, celui après lequel l'utilisateur arrête de chercher. C'est la définition opérationnelle de « répondre à la requête ».

**En mandat** - Une page doit clore la recherche : réponse, preuve, prix, prochaine étape. Pas de cliffhanger.

**Mesurer** - Aucun équivalent public direct. Test manuel : après lecture, faut-il revenir à Google ? Si oui, ce qui manque est la prochaine section.

**Preuve externe** - [DOJ - notes d'appel avec Pandu Nayak (PXR0357, 2025) : NavBoost, 13 mois de données, découpage par lieu et appareil](https://www.justice.gov/atr/media/1398866/dl)

### 🟡 `impressions`

Module : [`QualityNavboostCrapsCrapsData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNavboostCrapsCrapsData.html) - type `float`

> These fields may become legacy fields; we may retire them and use the squashed field (below) instead

**Lecture BlackCat** - Clics et impressions sont stockés côte à côte : un ratio est calculable. Les valeurs « squashed » indiquent un écrasement des extrêmes pour limiter la manipulation.

**En mandat** - Le CTR par requête dans la Search Console est l'approximation publique la plus proche. L'exploiter.

**Mesurer** - Search Console : impressions et CTR par requête.

### 🟢 `voterTokenCount`

Module : [`QualityNavboostCrapsCrapsData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNavboostCrapsCrapsData.html) - type `integer`

> The number of distinct voter tokens (a lower bound on the number of distinct users that contributed to the entry)

**Lecture BlackCat** - Google compte les utilisateurs distincts derrière les clics. Les bots de CTR qui recyclent peu d'identités ne gonflent pas ce compteur.

**En mandat** - Ne pas acheter de « CTR manipulation ». Ce compteur est là pour ça.

**Mesurer** - Aucun équivalent public.

### 🟢 `unscaledIpPriorBadFraction`

Module : [`QualityNavboostCrapsCrapsData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNavboostCrapsCrapsData.html) - type `number`

> Used to assign a prior based on IP address. See quality/navboost/craps/craps-ip-prior.h.

**Lecture BlackCat** - Un a priori basé sur l'adresse IP pondère les clics. Les fermes de clics sur plages IP connues partent avec un handicap.

**En mandat** - Même conclusion : la manipulation de clics est anticipée par le système.

**Mesurer** - Aucun équivalent public.

### 🟢 `country`

Module : [`QualityNavboostCrapsCrapsData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNavboostCrapsCrapsData.html) - type `string`

> The two-letter uppercase country slice of the CrapsData.

**Lecture BlackCat** - Les données de clics sont découpées par pays (et par langue, appareil). Les signaux d'utilisateurs français ne servent pas forcément les résultats québécois.

**En mandat** - Mesurer la performance par pays dans la Search Console. Le Canada se travaille comme un marché à part.

**Mesurer** - Search Console, onglet Pays : clics, impressions, CTR et position par pays.

**Preuve externe** - [DOJ - notes d'appel avec Pandu Nayak (PXR0357, 2025) : NavBoost, 13 mois de données, découpage par lieu et appareil](https://www.justice.gov/atr/media/1398866/dl)

### 🟢 `device`

Module : [`QualityNavboostCrapsCrapsData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNavboostCrapsCrapsData.html) - type `string`

> The device interface and os slice of the CrapsData.

**Lecture BlackCat** - Découpage par appareil : une page peut gagner sur ordinateur et perdre sur mobile.

**En mandat** - Analyser le CTR et les positions par appareil séparément.

**Mesurer** - Search Console, onglet Appareils.

**Preuve externe** - [DOJ - notes d'appel avec Pandu Nayak (PXR0357, 2025) : NavBoost, 13 mois de données, découpage par lieu et appareil](https://www.justice.gov/atr/media/1398866/dl)

### 🟢 `chromeInTotal`

Module : [`QualityNsrNsrData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrNsrData.html) - type `number`

> Site-level Chrome views.

**Lecture BlackCat** - Des vues issues de Chrome au niveau du site figurent dans les données de qualité. Google avait longtemps nié utiliser Chrome à ces fins.

**En mandat** - Le trafic hors Google (direct, social, courriel, marque) n'est pas du bruit : il alimente un signal de site.

**Mesurer** - Analytique : part du trafic direct et de marque. Search Console : volume des requêtes de marque.

**Preuve externe** - [Wikipédia - 2024 Google Search documentation leak](https://en.wikipedia.org/wiki/2024_Google_Search_documentation_leak)

<a id="demotions"></a>

## Qualité et démotions

### 🟢 `pandaDemotion`

Module : [`CompressedQualitySignals`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.CompressedQualitySignals.html) - type `integer`

> This is the encoding of Panda fields in the proto SiteQualityFeatures

**Lecture BlackCat** - Panda n'est pas mort en 2016 : il est encodé dans les signaux de qualité du site.

**En mandat** - Désindexer ou fusionner le contenu mince à l'échelle du site, après vérification GSC page par page.

**Mesurer** - Crawler : pages indexables à faible contenu, croisées avec leurs impressions dans la Search Console.

### 🟡 `KeywordStuffingScore`

Module : [`PerDocData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.PerDocData.html) - type `integer`

> The keyword stuffing score is represented in 7 bits, going from 0 to 127.

**Lecture BlackCat** - Le bourrage de mots-clés a son propre score, stocké au niveau du document. La doc ne dit pas comment il est utilisé.

**En mandat** - Relire les pages qui répètent le mot-clé dans chaque titre, ancre et paragraphe, et réécrire avec des variantes et des entités.

**Mesurer** - Crawler : densité du mot-clé principal et répétitions dans les balises title, H1 à H3 et ancres internes.

### 🟡 `GibberishScore`

Module : [`PerDocData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.PerDocData.html) - type `integer`

> The gibberish score is represented in 7 bits, going from 0 to 127.

**Lecture BlackCat** - Le texte incohérent (contenu assemblé, spinné ou généré sans relecture) est noté page par page. La doc ne décrit pas son usage.

**En mandat** - Repérer les pages produites en masse et les réécrire ou les retirer, après vérification de leurs impressions dans la Search Console.

**Mesurer** - Search Console : pages explorées mais non indexées, ou indexées sans impressions, sur les gabarits générés en masse.

### 🟢 `babyPandaV2Demotion`

Module : [`CompressedQualitySignals`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.CompressedQualitySignals.html) - type `integer`

> New BabyPanda demotion, applied on top of Panda. This is meant to replace |baby_panda_demotion|.

**Lecture BlackCat** - Une seconde couche de démotion de qualité s'applique par-dessus Panda.

**En mandat** - Même traitement : la qualité moyenne du site compte, pas seulement celle des meilleures pages.

**Mesurer** - Même mesure que pandaDemotion : part des pages faibles dans l'index.

### 🟢 `navDemotion`

Module : [`CompressedQualitySignals`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.CompressedQualitySignals.html) - type `integer`

> nav_demotion: converted from QualityBoost.nav_demoted.boost.

**Lecture BlackCat** - Une démotion liée à la navigation. Le nom suggère une mauvaise expérience de navigation ; la doc n'en dit pas plus.

**En mandat** - Menu lisible, fil d'Ariane, pas de pages cul-de-sac.

**Mesurer** - Crawler : pages sans lien interne sortant, profondeur de clic supérieure à 3.

### 🟢 `serpDemotion`

Module : [`CompressedQualitySignals`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.CompressedQualitySignals.html) - type `integer`

> serp demotion: applied in Qstar.

**Lecture BlackCat** - Démotion appliquée dans Qstar. Le nom évoque un retour issu du comportement en SERP ; c'est une interprétation.

**En mandat** - Croiser avec les signaux de clics : une page boudée en SERP est candidate.

**Mesurer** - Search Console : pages à fortes impressions et CTR anormalement bas pour leur position.

### 🟢 `exactMatchDomainDemotion`

Module : [`CompressedQualitySignals`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.CompressedQualitySignals.html) - type `integer`

> Page quality signals converted from fields in proto QualityBoost ... exact_match_domain_demotion

**Lecture BlackCat** - Les domaines à mot-clé exact (EMD) ont une démotion dédiée. Le nom de domaine « meilleur-plombier-montreal.com » ne suffit pas, il peut même coûter.

**En mandat** - Préférer un nom de marque. Sur un EMD existant : compenser par une vraie marque, des mentions et du contenu solide.

**Mesurer** - Search Console : volume de requêtes de marque par rapport aux requêtes génériques qui reprennent le nom de domaine.

### 🟢 `lowQuality`

Module : [`CompressedQualitySignals`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.CompressedQualitySignals.html) - type `integer`

> S2V low quality score: converted from quality_nsr.NsrData, applied in Qstar.

**Lecture BlackCat** - Score de basse qualité dérivé du NSR, appliqué dans Qstar.

**En mandat** - Audit de contenu régulier : pages faibles améliorées, fusionnées ou retirées (avec vérification GSC).

**Mesurer** - Search Console : pages indexées sans clic ni impression sur 3 mois.

### 🟢 `scamness`

Module : [`CompressedQualitySignals`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.CompressedQualitySignals.html) - type `integer`

> Scam model score. Used as one of the web page quality qstar signals. Value range from 0 to 1023.

**Lecture BlackCat** - Un modèle d'arnaque note chaque page. Fausses urgences, prix barrés bidon, coordonnées absentes : profil à risque.

**En mandat** - Coordonnées complètes, NEQ et adresse visibles, politique de retour claire, pas de faux compte à rebours.

**Mesurer** - Audit manuel : coordonnées, numéro d'entreprise, politiques, absence de fausses urgences.

### 🟢 `clutterScore`

Module : [`QualityNsrNsrData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrNsrData.html) - type `number`

> Delta site-level signal in Q* penalizing sites with a large number of distracting/annoying resources loaded by the site

**Lecture BlackCat** - Pop-ups, bannières empilées, scripts publicitaires : le « clutter » est pénalisé au niveau du site.

**En mandat** - Compter les éléments intrusifs au chargement mobile. Un seul pop-up, différé, ou aucun.

**Mesurer** - Test mobile manuel et rapport Core Web Vitals de la Search Console.

### 🟢 `siteQualityStddev`

Module : [`QualityNsrNsrData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrNsrData.html) - type `number`

> Estimate of site's PQ rating stddev--spread of the page-level PQ ratings of a site.

**Lecture BlackCat** - Google mesure l'écart de qualité entre les pages d'un site. Un site inégal se voit.

**En mandat** - Homogénéiser : mieux vaut 40 pages solides que 40 solides et 300 faibles.

**Mesurer** - Distribution des clics par page dans la Search Console : beaucoup de pages à zéro clic signale un site inégal.

### 🟢 `tofu`

Module : [`QualityNsrNsrData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrNsrData.html) - type `number`

> Site-level tofu score: site quality predictor based on content.

**Lecture BlackCat** - Prédicteur de qualité du site fondé sur le contenu lui-même.

**En mandat** - La qualité éditoriale globale se travaille comme un actif de site, pas page par page.

**Mesurer** - Aucun équivalent public.

<a id="contenu"></a>

## Contenu et effort

### 🟢 `contentEffort`

Module : [`QualityNsrPQData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrPQData.html) - type `list`

> LLM-based effort estimation for article pages

**Lecture BlackCat** - Google estime l'effort investi dans un article avec un LLM. Le contenu générique produit en série, sans donnée propre ni angle, est exactement ce que ce champ peut mesurer.

**En mandat** - Mettre dans chaque article ce qui coûte à produire : données propres, captures, tableau, cas réel, avis signé.

**Mesurer** - Grille manuelle par article : données propres, captures, tableau, cas réel, avis signé (au moins deux sur cinq).

### 🟢 `OriginalContentScore`

Module : [`PerDocData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.PerDocData.html) - type `integer`

> Only pages with little content have this field. The actual original content score ranges from 0 to 512.

**Lecture BlackCat** - Score d'originalité calculé pour les pages à faible contenu. Page courte et non originale : double peine probable.

**En mandat** - Les pages courtes (fiches, catégories) doivent contenir un texte qui n'existe nulle part ailleurs.

**Mesurer** - Recherche entre guillemets d'une phrase de la page : apparaît-elle ailleurs ?

### 🟢 `ugcDiscussionEffortScore`

Module : [`CompressedQualitySignals`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.CompressedQualitySignals.html) - type `integer`

> UGC page quality signals. (Times 1000 and floored)

**Lecture BlackCat** - L'effort des discussions générées par les utilisateurs est noté. Cohérent avec la montée de Reddit et des forums en SERP.

**En mandat** - Sur Reddit : des réponses longues, utiles et sourcées. Le one-liner promotionnel ne passe pas.

**Mesurer** - Aucun équivalent public. Indice : votes et réponses obtenus sur les discussions.

### 🟢 `productReviewPUhqPage`

Module : [`CompressedQualitySignals`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.CompressedQualitySignals.html) - type `integer`

> The possibility of a page being a high quality review page.

**Lecture BlackCat** - Les pages d'avis produits ont leurs propres classifieurs (promotion et démotion, page et site).

**En mandat** - Pour un comparatif : tests réels, photos propres, critères explicites, inconvénients assumés.

**Mesurer** - Search Console : évolution des pages d'avis après les mises à jour Google sur les avis.

### 🟢 `productReviewPDemoteSite`

Module : [`CompressedQualitySignals`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.CompressedQualitySignals.html) - type `integer`

> Product review demotion/promotion confidences. (Times 1000 and floored)

**Lecture BlackCat** - La démotion des avis produits existe aussi au niveau du site entier.

**En mandat** - Un site d'affiliation faible plombe l'ensemble du domaine, pas seulement ses pages d'avis.

**Mesurer** - Search Console : trafic du site entier comparé à celui de la section avis.

### 🟢 `ymylHealthScore`

Module : [`PerDocData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.PerDocData.html) - type `integer`

> Stores scores of ymyl health classifier as defined at go/ymyl-classifier-dd.

**Lecture BlackCat** - Le YMYL n'est pas qu'un concept des Quality Rater Guidelines : un classifieur santé note chaque document.

**En mandat** - Cliniques et santé : auteur qualifié, révision professionnelle, sources médicales, date de mise à jour.

**Mesurer** - Audit manuel : auteur qualifié, révision, sources, date visibles.

### 🟢 `ymylNewsScore`

Module : [`PerDocData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.PerDocData.html) - type `integer`

> Stores scores of ymyl news classifier as defined at go/ymyl-classifier-dd.

**Lecture BlackCat** - Classifieur YMYL dédié à l'actualité.

**En mandat** - Médias : signature, date, sources, correctifs visibles.

**Mesurer** - Audit manuel : signature, date, sources, politique de correction.

### 🟢 `commercialScore`

Module : [`PerDocData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.PerDocData.html) - type `number`

> A measure of commerciality of the document Score > 0 indicates document is commercial (i.e. sells something)

**Lecture BlackCat** - Chaque page est classée commerciale ou non. Une page informative trop vendeuse peut sortir du lot informationnel.

**En mandat** - Séparer l'intention : guides informatifs d'un côté, pages de vente de l'autre, reliés par le maillage.

**Mesurer** - Search Console : requêtes informationnelles (comment, pourquoi) qui atterrissent sur des pages de vente.

### 🟡 `chard`

Module : [`QualityNsrPQData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrPQData.html) - type `integer`

> URL-level chard prediction (encoded as an int).

**Lecture BlackCat** - Prédiction de qualité au niveau de l'URL. La doc ne détaille pas le modèle.

**En mandat** - Rien d'actionnable directement ; à suivre dans les futures analyses.

**Mesurer** - Aucun équivalent public.

<a id="topique"></a>

## Focus thématique et embeddings

### 🟢 `siteFocusScore`

Module : [`QualityAuthorityTopicEmbeddingsVersionedItem`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityAuthorityTopicEmbeddingsVersionedItem.html) - type `number`

> Number denoting how much a site is focused on one topic.

**Lecture BlackCat** - Google mesure à quel point un site est concentré sur un sujet. L'agence qui parle de tout ne l'est pas. C'est l'argument technique de la spécialisation.

**En mandat** - Définir le sujet central du site et couper ou isoler ce qui s'en éloigne.

**Mesurer** - Search Console : part des clics venant de requêtes liées au sujet central.

### 🟢 `siteRadius`

Module : [`QualityAuthorityTopicEmbeddingsVersionedItem`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityAuthorityTopicEmbeddingsVersionedItem.html) - type `number`

> The measure of how far page_embeddings deviate from the site_embedding.

**Lecture BlackCat** - Distance entre chaque page et le « centre » sémantique du site. L'article hors sujet pour attraper du trafic s'éloigne du rayon.

**En mandat** - Avant de publier : la page renforce-t-elle le sujet du site ou l'étire-t-elle ?

**Mesurer** - Search Console : pages dont les requêtes n'ont aucun lien avec le sujet du site.

### 🟢 `siteEmbedding`

Module : [`QualityAuthorityTopicEmbeddingsVersionedItem`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityAuthorityTopicEmbeddingsVersionedItem.html) - type `string`

> Compressed site/page embeddings.

**Lecture BlackCat** - Le site entier est représenté par un vecteur. Le SEO sémantique n'est pas une métaphore.

**En mandat** - Cartographier les clusters de contenu et combler les trous du sujet central.

**Mesurer** - Cartographie des requêtes de la Search Console par thème.

### 🟢 `titlematchScore`

Module : [`QualityNsrNsrData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.QualityNsrNsrData.html) - type `number`

> Titlematch score of the site, a signal that tells how well titles are matching user queries.

**Lecture BlackCat** - Un score de site mesure à quel point les titres correspondent aux requêtes réelles. Les titres « créatifs » qui ne reprennent pas les mots des internautes coûtent.

**En mandat** - Réécrire les balises title à partir des requêtes réelles de la Search Console.

**Mesurer** - Search Console, filtre par page : comparer les requêtes principales et la balise title.

<a id="temps"></a>

## Âge, dates et fraîcheur

### 🟢 `hostAge`

Module : [`PerDocData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.PerDocData.html) - type `integer`

> The earliest firstseen date of all pages in this host/domain. These data are used in twiddler to sandbox fresh spam in serving time.

**Lecture BlackCat** - La sandbox existe, et c'est écrit en toutes lettres : l'âge du host sert à « sandboxer » le spam frais.

**En mandat** - Nouveau domaine : prévoir des mois de montée, garder un rythme naturel, éviter les pics de liens.

**Mesurer** - Date de premier enregistrement du domaine et courbe d'impressions des premiers mois dans la Search Console.

### 🟡 `domainAge`

Module : [`PerDocData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.PerDocData.html) - type `integer`

> 16-bit

**Lecture BlackCat** - L'âge du domaine est stocké, en plus de hostAge.

**En mandat** - Ne pas changer de domaine à la légère lors d'une refonte.

**Mesurer** - Date d'enregistrement du domaine (WHOIS).

### 🟢 `registrationinfo`

Module : [`CompositeDoc`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.CompositeDoc.html) - type `object`

> Information about the most recent creation and expiration of this domain.

**Lecture BlackCat** - Les dates de création et d'expiration du domaine sont connues. Le domaine expiré racheté pour son jus a un historique visible.

**En mandat** - Méfiance sur les domaines expirés : leur passé est dans les données.

**Mesurer** - Historique WHOIS et archives du domaine avant rachat.

### 🟢 `semanticDate`

Module : [`PerDocData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.PerDocData.html) - type `integer`

> estimated date of the content of a document based on the contents of the document (via parsing), anchors and related documents.

**Lecture BlackCat** - Google estime la date réelle du contenu à partir du texte, des ancres et des documents liés. Changer la date affichée sans toucher le contenu ne trompe pas ce calcul.

**En mandat** - Une mise à jour doit être réelle : données, exemples et sections modifiés, pas seulement la date.

**Mesurer** - Comparer la date affichée et ce qui a réellement changé dans la page.

### 🟢 `bylineDate`

Module : [`NlpSaftDocument`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.NlpSaftDocument.html) - type `string`

> Document's byline date, if available: this is the date that will be shown in the snippets in web search results.

**Lecture BlackCat** - La date de signature affichée sert directement au snippet.

**En mandat** - Date visible, cohérente avec datePublished et dateModified du schema.

**Mesurer** - Date affichée dans les résultats Google comparée à la date visible et au balisage.

### 🟢 `lastSignificantUpdate`

Module : [`CompositeDocQualitySignals`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.CompositeDocQualitySignals.html) - type `object`

> Contains a date used for the "Date Last Modified" toolbelt restrict mode.

**Lecture BlackCat** - Google distingue une « mise à jour significative » d'une retouche.

**En mandat** - Regrouper les retouches en vraies mises à jour substantielles.

**Mesurer** - Journal des mises à jour éditoriales par page.

<a id="entites"></a>

## Entités et auteurs

### 🟢 `isAuthor`

Module : [`RepositoryWebrefDetailedEntityScores`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.RepositoryWebrefDetailedEntityScores.html) - type `boolean`

> True if the entity is the author of the document.

**Lecture BlackCat** - L'auteur est reconnu comme entité du graphe, relié au document.

**En mandat** - Auteurs réels, page auteur, sameAs vers LinkedIn et les profils publics, schema Person.

**Mesurer** - Test de résultats enrichis : balisage Person et page auteur détectés.

### 🟡 `authorObfuscatedGaiaStr`

Module : [`PerDocData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.PerDocData.html) - type `list`

> (liste d'identifiants obfusqués)

**Lecture BlackCat** - Le nom indique des identifiants d'auteurs (Gaia = comptes Google) liés au document. Interprétation fondée sur le nom.

**En mandat** - Cohérence d'identité de l'auteur partout où il publie.

**Mesurer** - Aucun équivalent public.

### 🟢 `cdoc`

Module : [`RepositoryWebrefEntityJoin`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.RepositoryWebrefEntityJoin.html) - type `list`

> This field contains reference pages for this entity. A reference page is a page that is highly topical for this entity.

**Lecture BlackCat** - Chaque entité a ses pages de référence. Être la page de référence d'une entité (sa marque, son service) est l'objectif.

**En mandat** - Une page « À propos » et des pages services qui décrivent l'entité sans ambiguïté, plus Wikidata si possible.

**Mesurer** - Recherche du nom de marque : panneau de connaissances présent, page du site en premier résultat.

<a id="video"></a>

## Vidéo et ancres temporelles

### 🟢 `anchorScore`

Module : [`VideoContentSearchVideoAnchor`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.VideoContentSearchVideoAnchor.html) - type `number`

> The score indicating anchor confidence.

**Lecture BlackCat** - Les « moments clés » d'une vidéo sont des ancres notées une par une.

**En mandat** - Chapitres YouTube explicites, horodatés, avec des libellés qui reprennent les requêtes.

**Mesurer** - Résultats Google de la vidéo : moments clés affichés ou non.

### 🟢 `labelScore`

Module : [`VideoContentSearchVideoAnchor`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.VideoContentSearchVideoAnchor.html) - type `number`

> The score indicating label confidence.

**Lecture BlackCat** - Le libellé de chaque chapitre a son propre score de confiance.

**En mandat** - Des libellés de chapitre courts et descriptifs, pas « Partie 2 ».

**Mesurer** - Moments clés affichés dans Google : libellés repris tels quels ou réécrits.

### 🟢 `contextText`

Module : [`VideoContentSearchVideoAnchor`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.VideoContentSearchVideoAnchor.html) - type `string`

> Context text from ASR of long duration, used for longT5 models.

**Lecture BlackCat** - La transcription automatique (ASR) alimente des modèles de langage. Ce qui est dit dans la vidéo est indexé.

**En mandat** - Prononcer les termes clés clairement. Fournir des sous-titres propres.

**Mesurer** - Transcription automatique YouTube : termes clés correctement reconnus.

### 🟢 `score`

Module : [`VideoContentSearchVideoAnchors`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.VideoContentSearchVideoAnchors.html) - type `number`

> The quality of the anchor set.

**Lecture BlackCat** - L'ensemble des chapitres est aussi noté globalement.

**En mandat** - Un découpage complet et cohérent plutôt que deux chapitres isolés.

**Mesurer** - Nombre de moments clés affichés par rapport aux chapitres déclarés.

### 🟢 `videoIntroduction`

Module : [`VideoContentSearchVideoAnchors`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.VideoContentSearchVideoAnchors.html) - type `object`

> Information about the video's introduction segment.

**Lecture BlackCat** - Le segment d'introduction est identifié à part.

**En mandat** - Intro courte. La réponse doit arriver vite.

**Mesurer** - YouTube Studio : rétention d'audience sur les 30 premières secondes.

<a id="abus"></a>

## Abus, restrictions et verdicts

### 🟢 `region`

Module : [`AbuseiamVerdict`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.AbuseiamVerdict.html) - type `list`

> The regions in which this verdict should be enforced.

**Lecture BlackCat** - Les verdicts d'abus peuvent être appliqués par région. Un contenu peut être visible ici et filtré ailleurs.

**En mandat** - Contenus sensibles ou réglementés : vérifier la visibilité par pays.

**Mesurer** - Search Console, onglet Pays : chute brutale dans un seul pays.

### 🟢 `durationMins`

Module : [`AbuseiamVerdict`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.AbuseiamVerdict.html) - type `integer`

> Time duration (in minutes) of the verdict.

**Lecture BlackCat** - Certains verdicts sont temporaires.

**En mandat** - Après un nettoyage (piratage, spam), documenter la date et suivre la reprise.

**Mesurer** - Search Console : rapports Actions manuelles et Problèmes de sécurité, puis courbe de reprise.

### 🟢 `isLegalIssued`

Module : [`AbuseiamVerdict`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.AbuseiamVerdict.html) - type `boolean`

> Is this verdict issued by legal?

**Lecture BlackCat** - Les verdicts d'origine juridique (retraits DMCA, décisions) sont distingués.

**En mandat** - Gestion d'e-réputation : connaître les voies légales de retrait et leur trace.

**Mesurer** - Base Lumen : demandes de retrait visant le domaine.

### 🟢 `ageYears`

Module : [`AbuseiamAgeRestriction`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.AbuseiamAgeRestriction.html) - type `integer`

> This restriction applies if the user is between [min_age_years, age_years) years old.

**Lecture BlackCat** - Restrictions par tranche d'âge.

**En mandat** - Sites de produits pour adultes : s'attendre à une visibilité filtrée pour une partie de l'audience.

**Mesurer** - Aucun équivalent public direct. Indice : écart d'impressions avec SafeSearch activé ou non.

<a id="index"></a>

## Index et snippets

### 🟢 `scaledSelectionTierRank`

Module : [`PerDocData`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.PerDocData.html) - type `integer`

> Selection tier rank is a language normalized score ranging from 0-32767 over the serving tier (Base, Zeppelins, Landfills)

**Lecture BlackCat** - L'index a des étages : Base, Zeppelins, Landfills. Littéralement, une décharge. Une page peut être indexée et pourtant reléguée.

**En mandat** - « Indexée » ne veut pas dire « éligible ». Suivre les impressions réelles par page, pas seulement le statut d'indexation.

**Mesurer** - Search Console : pages indexées avec zéro impression sur 3 mois.

### 🟢 `leadingtext`

Module : [`DocProperties`](https://google-api-content-warehouse.hexdocs.pm/0.4.0/GoogleApi.ContentWarehouse.V1.Model.DocProperties.html) - type `object`

> Leading text information generated by google3/quality/snippets/leadingtext/leadingtext-detector.cc

**Lecture BlackCat** - Un détecteur repère le texte d'ouverture de la page pour les snippets.

**En mandat** - Le premier paragraphe doit pouvoir servir d'extrait tel quel : il répond.

**Mesurer** - Comparer l'extrait affiché dans Google et le premier paragraphe de la page.

## Ce que le leak ne contient pas

| Nom souvent cité | Verdict |
|---|---|
| `bounceRate` | Absent de la doc v0.4.0. Le taux de rebond GA n'apparaît pas ; les signaux de clics sont dans NavBoost (goodClicks, badClicks, lastLongestClicks). |
| `dwellTime` | Absent. Des compteurs dwells existent, mais seulement pour le Knowledge Panel, les WebAnswers et le Local Universal (IndexingSignalAggregatorAgeWeightedCoverageData). Pour les pages web, le plus proche est lastLongestClicks. |
| `domainAuthority` | Absent sous ce nom. L'équivalent interne s'appelle siteAuthority et n'a rien à voir avec le DA de Moz. |
| `timeOnPage / sessionDuration` | Absents. |
