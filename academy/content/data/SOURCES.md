# Sources des données gelées

Ce dossier contient les seules données de marché et de comptes que le contenu de Quant Academy
peut utiliser. Les fichiers CSV ont été extraits le **2026-12-15** par
`python -m academy.tools.freeze_data`, l'outil de l'auteur, à partir de données téléchargées depuis
Yahoo Finance et lues **en lecture seule**. Ils sont ensuite versionnés tels quels : relancer la
commande ne remplace pas un fichier existant différent (option `--verifier` pour comparer,
`--force` pour remplacer volontairement).

`faits.toml` liste chaque nombre que le contenu peut citer, avec sa date ; chaque valeur est
recalculée à partir de ces CSV par `academy/tools/facts.py` et vérifiée par
`tests/academy/test_faits.py`. Tout autre nombre du contenu est un « exemple fictif », sauf les comptes
publiés de `comptes_loreal.csv` (FIN-103), copiés du document officiel et contrôlés par
`tests/academy/test_comptes_loreal.py`.

## Origine

- Cours et indices : téléchargés depuis Yahoo Finance avec la bibliothèque Python `yfinance`
  (option `auto_adjust=True`, colonne `Close`). Dernière date téléchargée : 2026-04-24 ; seules les
  années complètes jusqu'à 2025 sont gelées.
- Comptes annuels de `comptes_exemples.csv` : lus sur Yahoo Finance avec la même bibliothèque.

## Données non publiées

`spy_2025.csv` et `sp500_2007_2013.csv`, les deux séries jour par jour, ne sont pas dans le dépôt
public : le projet n'a pas l'autorisation de les redistribuer (`non_publiees.toml` dit pourquoi). Les
chiffres qui en sont tirés restent dans `faits.toml` : ce sont des faits isolés, datés et sourcés.
Pour refaire les calculs chez toi, à titre personnel :

```
python -m pip install yfinance
python -m academy.tools.donnees
```

La commande télécharge les deux séries, les compare aux cours de fin d'année de ce dossier et n'écrit
rien si elles diffèrent. Les cours de SPY sont ramenés au cours ajusté du 2025-12-31 de
`spy_fin_annee.csv` : chaque nouveau dividende abaisse tous les cours ajustés passés dans la même
proportion, donc un téléchargement plus tardif donnerait d'autres niveaux, avec les mêmes rendements.
Le fichier téléchargé garde 6 décimales au lieu de 4.

## Fichiers

| Fichier | Source | Ticker | Colonnes | Période | Lignes | Décimales |
|---|---|---|---|---|---|---|
| `spy_2025.csv` | Yahoo Finance | `SPY` | `date,SPY` | 2024-12-31 au 2025-12-31, chaque séance | 251 | 4 |
| `spy_fin_annee.csv` | Yahoo Finance | `SPY` | `date,SPY` | dernière séance de chaque année, 1999 à 2025 | 27 | 4 |
| `sp500_fin_annee.csv` | Yahoo Finance | `^GSPC` | `date,SP500` | dernière séance de chaque année, 1999 à 2025 | 27 | 2 |
| `cac40_fin_annee.csv` | Yahoo Finance | `^FCHI` | `date,CAC40` | dernière séance de chaque année, 2000 à 2025 | 26 | 2 |
| `eurusd_fin_annee.csv` | Yahoo Finance | `EURUSD=X` | `date,EURUSD` | dernière valeur de chaque année, 2003 à 2025 | 23 | 4 |
| `sp500_2007_2013.csv` | Yahoo Finance | `^GSPC` | `date,SP500` | 2007-01-03 au 2013-12-31, chaque séance | 1762 | 2 |
| `comptes_exemples.csv` | Yahoo Finance | `MC.PA`, `CA.PA`, `AI.PA` | `ticker,exercice,poste,valeur` | exercices 2022 à 2025 | 132 | au plus 1 |
| `comptes_loreal.csv` | document d'enregistrement universel 2025 de L'Oréal | aucun | `etat,poste,libelle,unite,2023,2024,2025,page` | exercices 2023 à 2025 | 136 | au plus 2 |

Les dates sont au format `AAAA-MM-JJ`. Lecture avec pandas :
`pd.read_csv('spy_2025.csv', parse_dates=['date'], index_col='date')` (sans `parse_dates`,
l'index contient des chaînes et `.loc['2025-12']` échoue).

## Ce que sont ces nombres

- **SPY** (ETF qui réplique le S&P 500) : **cours de clôture ajustés, pas les cours cotés**.
  Avec `auto_adjust=True`, chaque cours passé est corrigé des dividendes versés ensuite et des
  divisions d'actions : une variation calculée sur ces cours suppose les dividendes réinvestis
  (rendement total, avant impôts). Le cours ajusté d'une date ancienne est donc inférieur au cours
  qui s'affichait ce jour-là.
- **S&P 500 (`^GSPC`) et CAC 40 (`^FCHI`)** : niveaux de clôture des **indices de prix**, en
  points. Aucun ajustement ne s'applique à un indice : la valeur gelée est la clôture publiée, et
  les dividendes ne sont pas réinvestis. C'est pourquoi la variation annuelle de SPY dépasse celle
  du S&P 500 chaque année : l'écart vient surtout des dividendes, diminués des frais de l'ETF.
- **EUR/USD (`EURUSD=X`)** : nombre de dollars pour 1 euro, valeur quotidienne fournie par Yahoo
  Finance. L'heure du relevé n'est pas précisée par la source ; un autre fournisseur (le cours de
  référence de la BCE, par exemple) peut donner une valeur légèrement différente le même jour.
- **« Fin d'année »** : dernière date présente dans les données pour l'année. Pour le CAC 40, cette
  date précède le dernier jour ouvré de l'année en 2001, 2010, 2012 et 2015 (séance absente des
  données ou marché fermé ce jour-là) ; les faits n'utilisent pas ces années.

## Arrondis

- SPY : 4 décimales. Le cours ajusté est un nombre calculé, pas un prix coté au centime. Avec
  4 décimales, les 250 rendements journaliers de 2025 arrondis au centième de % sont identiques à
  ceux de la source ; avec un arrondi au centime, 22 d'entre eux changeraient, dont le plus faible
  de l'année. Les faits citent les cours de SPY arrondis au centime.
- Indices : 2 décimales, la précision à laquelle leurs niveaux sont publiés.
- EUR/USD : 4 décimales, la précision usuelle d'une cotation.

## Comptes (`comptes_exemples.csv`)

Trois sociétés françaises dont les comptes sont publiés en euros : `MC.PA` (LVMH, luxe),
`CA.PA` (Carrefour, distribution), `AI.PA` (Air Liquide, gaz industriels). Exercices 2022 à 2025,
tous clos le 31 décembre. `valeur` est en **millions d'euros** (valeur téléchargée divisée par
1 000 000).

| Poste | Nom dans les données téléchargées | État financier |
|---|---|---|
| `chiffre_affaires` | `Revenues` | compte de résultat |
| `marge_brute` | `GrossProfit` | compte de résultat |
| `resultat_operationnel` | `OperatingIncomeLoss` | compte de résultat |
| `resultat_net` | `NetIncomeLoss` (part du groupe) | compte de résultat |
| `total_actif` | `Assets` | bilan |
| `total_dettes` | `Liabilities` | bilan |
| `capitaux_propres_groupe` | `StockholdersEquity` (part du groupe) | bilan |
| `interets_minoritaires` | **calculé** : `total_actif - total_dettes - capitaux_propres_groupe` | bilan |
| `tresorerie` | `CashAndCashEquivalentsAtCarryingValue` | bilan |
| `dette_long_terme` | `LongTermDebt` | bilan |
| `flux_tresorerie_exploitation` | `NetCashProvidedByUsedInOperatingActivities` | tableau des flux de trésorerie |

Limites, à dire à l'étudiant quand il utilise ce fichier :

- les définitions sont celles du fournisseur de données (Yahoo Finance) ; un poste peut différer
  légèrement de la ligne du rapport annuel qui porte un nom voisin (par exemple résultat
  opérationnel et résultat opérationnel courant). Ces chiffres n'ont pas été rapprochés ligne à
  ligne des rapports annuels ;
- `interets_minoritaires` n'est pas fourni par la source : il est déduit de l'égalité
  actif = dettes + capitaux propres, la source ne donnant que les capitaux propres part du groupe ;
- la devise réelle des comptes n'est pas enregistrée avec les données téléchargées : c'est pourquoi
  seules des sociétés qui publient en euros ont été retenues (TotalEnergies, qui publie en dollars,
  est exclue).

## Constantes physiques (`constantes_physiques.csv`)

Fichier écrit à la main le **2026-12-16** pour PHYS-101 (il ne vient pas de `freeze_data`) :
colonnes `date,constante,valeur,unite,source`, où `date` est le jour où la valeur a été lue dans
sa source et `source` l'identifiant de la source dans `references.toml`. Les valeurs sont exactes
par définition (vitesse de la lumière, fréquence du césium, jour de 86 400 s de la table 8 de la
brochure du SI, unité astronomique, année julienne, livre et pesanteur normale) ou nominales, c'est-à-dire fixées par convention (rayons nominaux de
l'Union astronomique internationale, 2015), sauf le demi-grand axe de l'orbite de la Lune, valeur
arrondie de la fiche de la NASA. Les recettes de `facts.py` les lisent en chaînes et calculent
les faits dérivés (année-lumière, temps de trajet de la lumière) en fractions exactes.

Lignes ajoutées le **2026-12-18** pour PHYS-101 C3 « Conversions et analyse dimensionnelle » et
C4 « Les échelles de l'Univers » (date 2026-12-18) : ce sont des **mesures**, pas des valeurs
exactes. Vitesse et altitude de la Station spatiale internationale (bornes de la fiche de l'ESA),
rayon de Bohr et rayon de charge du proton (CODATA 2022), distance de Voyager 1 au jour-lumière
(NASA), distance arrondie de Proxima du Centaure (NASA) et sa parallaxe Gaia EDR3 avec son
incertitude (Reylé et al., 2021), diamètre de la Voie lactée en ordre de grandeur (NASA) et rayon
minimal du disque mesuré par López-Corredoira et al. (2018), distance d'Andromède et son
incertitude (Li, Riess et al., 2021), rayon de l'Univers observable (Gott et al., 2005, valeur qui
dépend du modèle cosmologique). Les lignes `*_incertitude` donnent un écart type ; les lignes
`*_ordre` et `*_min` ne sont pas des valeurs précises et le cours les présente comme telles.

Lignes ajoutées le **2026-12-18** pour PHYS-101 C5 « Estimations de Fermi » (date 2026-12-18),
lues dans les extraits d'une recherche web, pages non ouvertes : pression au niveau de la mer de
l'atmosphère type internationale (ISO 2533, valeur conventionnelle, identique à l'atmosphère
normale de 1954) ; masse moyenne totale de l'atmosphère terrestre et pression moyenne à la surface
(Trenberth et Smith, 2005, mesures) ; hauteur, diamètre et masse au décollage du lanceur Falcon 9
(fiche de SpaceX) ; satellites actifs à la fin de 2024 et charges utiles lancées en 2025 (rapports
de l'ESA sur l'environnement spatial de 2025 et de 2026, ordres de grandeur arrondis par l'ESA,
« environ » et « plus de ») ; jetons d'entraînement de Llama 3 (Meta, « plus de 15T ») ; rayon
moyen de Mars, pression à sa surface et ses bornes saisonnières, pesanteur moyenne et masse de son
atmosphère (fiche de la NASA, version du 19 mai 2025 ; la masse est donnée « environ »). Ces
lignes ne sont lues par aucune recette de `facts.py` : le chapitre les cite telles quelles et
recalcule les valeurs dérivées.

Lignes ajoutées le **2026-12-18** pour MATH-101 C4 « Équations du premier degré et équations
produit » et C5 « Inéquations et intervalles » (date 2026-12-18) : zéro de l'échelle Celsius en
kelvins (273,15), facteur 1,8 entre un écart d'un degré Celsius et un écart en degrés Fahrenheit, et
32 degrés Fahrenheit pour 0 degré Celsius (page « SI Units – Temperature » du NIST, lue dans les
extraits d'une recherche web, page non ouverte). Ces valeurs sont **exactes par définition**. Aucune
recette de `facts.py` ne les lit : les cartes les citent telles quelles et recalculent le reste
(−40 degrés, où les deux échelles coïncident).

Lignes ajoutées le **2026-12-22** pour PHYS-102 « Mouvement et vecteurs avec les maths du lycée »
(date 2026-12-22), toutes lues dans les extraits d'une recherche web, pages non ouvertes, et
recoupées avec au moins une seconde source (nommée dans la note de chaque référence) : record du
monde du 100 m ; trajet Calais-Marseille d'un TGV en 2001 (la durée, 3 h 29 min, est écrite en
minutes), vitesse maximale en service et distance d'arrêt minimale à 300 km/h (« plus de 3 km ») ;
croisière de l'A350 en nombre de Mach et vitesse du son à 15 °C ; vol New York-Londres de février
2020 (4 h 56 min, écrites en minutes ; vitesse par rapport au sol « plus de » 1 287 km/h ;
courant-jet converti de 200 milles par heure) ; gain de vitesse dû à la rotation de la Terre à
Kourou ; vitesses de Voyager 1 et de New Horizons (à 100 unités astronomiques) par rapport au
Soleil ; recul de la Lune ; approche finale du cargo ATV ; distances de réaction et de freinage du
dépliant de la Sécurité routière (route sèche, 1 s de réaction) ; accélération maximale de la
navette ; entrée de Perseverance dans l'atmosphère de Mars ; tour de chute de Brême et sa
catapulte ; pesanteur à la surface de la Lune ; marteau et plume d'Apollo 15 (hauteur approchée) ;
saut de Felix Baumgartner (trois records homologués par la FAI ; les durées viennent des données de
l'équipe, 260 s pour 4 min 20 s, et d'autres sources s'en écartent de quelques secondes) ; vitesse
limite d'un parachutiste à plat ; durée d'impesanteur d'un vol parabolique. Huit faits de
`faits.toml` en sont dérivés et recalculés par `facts.py` : vitesses moyennes du 100 m et du TGV,
vitesse d'un point de l'équateur, durée d'un jour-lumière à la vitesse de Voyager 1, pesanteur de la
Lune, durée et vitesse d'arrivée d'une chute de 110 m, durée de chute du marteau d'Apollo 15.

Écartés faute de source sûre : masse de la plume d'Apollo 15, vent et temps intermédiaires du record
du 100 m, vitesse de la navette au passage de la tour et après 20 s (une seule fiche pédagogique,
valeurs lues sur un graphe), distances de freinage du TGV plus précises que « plus de 3 km », avant-dernier
arrêt de l'ATV (19 ou 25 m selon les pages).

## Finance et jeux (`constantes_finance.csv`)

Lignes ajoutées le **2026-12-22** pour MATH-102 « Fonctions, polynômes et logarithmes » et PROB-101
« Probabilités élémentaires ». Colonnes `date,constante,valeur,unite,source` : `date` est la date de
vérification, `source` un identifiant de `academy/content/references.toml`. Toutes les valeurs ont été
lues dans les extraits d'une recherche web, pages non ouvertes, et recoupées avec au moins une seconde
source (nommée dans la note de chaque référence).

- MATH-102 : taux du Livret A depuis le 1er août 2026 (1,7 %, annonce du gouvernement ; ce taux change,
  le cours écrit toujours la date) ; hausse des prix à la consommation en France en moyenne annuelle de
  2022 à 2025 (Insee, taux arrondis au dixième par l'Insee ; le cumul de 13,6 % est calculé à partir de
  ces taux arrondis).
- PROB-101 : règle du Loto (5 numéros parmi 49, 1 numéro Chance parmi 10) et de la roulette à un seul
  zéro (37 cases dont 18 rouges, numéro plein payé 35 fois la mise, sans partage de la mise quand le
  zéro sort). Les probabilités et l'espérance sont calculées à partir de ces règles par `facts.py`.

La période de l'iode 131 (8,02 jours, une mesure) est dans `constantes_physiques.csv` avec la même date
et la même méthode ; une fiche de l'IRSN de 2001 écrit 8,04 jours.

Faits ajoutés le même jour **sans nouvelle source**, calculés à partir des séries déjà gelées :
rendement logarithmique de SPY en 2025 et nombre de séances de hausse (`spy_2025.csv`) ; séance du
2008-10-13, fréquence des hausses et des variations de plus de 2 % du S&P 500 de 2007 à 2013, seules et
sachant la séance précédente (`sp500_2007_2013.csv`). Ce sont des fréquences observées sur une période
qui contient la crise de 2008 : elles décrivent le passé, elles ne donnent pas la probabilité d'une
séance future.

Écartés faute de source sûre ou d'utilité : part des garçons à la naissance (dans les extraits, l'Insee
n'apparaît qu'arrondi à 49 % de filles ; le cours prend une chance sur deux comme hypothèse), remise
de la moitié de la mise à la roulette quand le zéro sort (les sources divergent selon les tables),
règles futures du Loto et de l'EuroMillions (réforme annoncée pour 2027, règlement complet non publié),
définition de la magnitude stellaire (sources concordantes, mais seule la définition moderne est utile et
PHYS-101 traite déjà cette échelle). Non cherchés, donc à annoncer « exemple fictif » : performances
d'un test médical ou d'un signal de trading, probabilité de défaut d'un prêt, prix d'une option, cotes
d'un site de paris.

### Banque, vague 1 (FIN-102, PRO-104, PRO-107, REC-101)

Lignes ajoutées le **2026-12-23**. Sauf mention contraire, la page ou le document a été **ouvert** et lu, puis
recoupé avec une seconde source.

- Impôt sur les sociétés : taux normal 25 %, taux réduit 15 % jusqu'à 42 500 € de bénéfice (Service Public, page
  vérifiée par l'administration le 17 février 2026). La loi de finances pour 2026, promulguée le 19 février 2026, est
  postérieure de deux jours ; un cabinet d'expertise comptable relu le même jour confirme que le plafond n'a pas
  changé. Une page d'éditeur de logiciel qui annonçait un plafond plus haut décrivait le projet de loi : écartée.
- TVA normale 20 % : Bpifrance Création (page publiée en mars 2026, ouverte) ; le site du ministère de l'Économie,
  qui refuse la lecture automatique, dit la même chose en extrait.
- Délais de paiement entre professionnels : 30 jours sans clause, 60 jours date de facture ou 45 jours fin de mois au
  plus (Service Public, page vérifiée le 7 août 2026).
- Thermador Groupe, comptes 2025 : document officiel déposé sur la plateforme des informations réglementées, relu page
  par page. Les marges et la variation des ventes sont calculées par `facts.py`. Le document parle de résultat
  opérationnel : c'est ce que le cours appelle résultat d'exploitation. Société choisie pour apprendre à lire (négoce,
  peu de dette), jamais pour recommander l'action.
- Test numérique, 18 questions en 25 minutes : un seul site, qui vend des entraînements ; la banque ne publie pas le
  format. À annoncer comme un ordre de grandeur.
- Offres d'alternance : comptage fait sur douze offres lues en entier. Un point est compté quand l'offre l'écrit.
  Petit échantillon non aléatoire, surtout de grandes banques, la plupart closes. À citer avec « 9 offres sur les 12
  lues », jamais en pourcentage ni comme une mesure du marché.

Écartés : offres de 2016 à 2019, offres expirées ou lues seulement en extrait ; comptes d'une seconde société cotée,
plus endettée (inutiles à ces chapitres) ; premier semestre 2026 de Thermador Groupe (enregistré dans
`references.toml`, à relire pour FIN-103 et FIN-107) ; salaires, taux d'embauche et nombre d'offres du marché (aucune
source sûre et durable). Tout le reste des chapitres est « exemple fictif ».

### Comptes consolidés d'un groupe coté (`comptes_loreal.csv`, FIN-103)

Copiés le **2026-12-23** depuis les pages du document d'enregistrement universel 2025 de la société (référence
`loreal-urd-2025`), en français, comptes consolidés en normes IFRS. La colonne `page` donne le numéro de page affiché
par le document en ligne. Montants en millions d'euros, sauf les résultats par action (en euros) et les nombres d'actions.

- `etat` vaut `resultat`, `actif`, `passif`, `flux`, `capitaux` (variation des capitaux propres, 2025 seulement), `sociaux`
  (compte de résultat de la société mère seule, 2024 et 2025, page 358) ou `note` ; `libelle` reprend les mots de la société,
  `poste` est un nom court pour les programmes. Une charge ou une sortie d'argent porte le signe moins, comme dans le document.
- Une case vide veut dire « non relevé », le nombre 0 remplace le tiret du document.
- Contrôles faits par le test, pour les trois exercices : somme de l'actif, somme du passif, actif = passif, cascade du
  compte de résultat, partage entre groupe et minoritaires, trois familles de flux, trésorerie du tableau des flux =
  trésorerie du bilan, détail du BFR, passage au résultat hors éléments non récurrents, résultat par action de base et dilué.
  Les écarts sont d'au plus 0,3 million d'euros : ce sont des arrondis de la société.
- Un seul document, mais officiel et audité ; aucune valeur ne vient d'un site de données financières.
- La variation du BFR du tableau des flux n'est pas la différence de deux bilans : les changes et les sociétés achetées
  bougent aussi les stocks et les créances. L'écart est voulu, il est enseigné dans FIN-103.
- Opinion des commissaires aux comptes (page 352) : ils certifient que les comptes consolidés sont « réguliers et sincères et
  donnent une image fidèle ». Page 353 : les écarts d'acquisition et les marques, 28 % du total de l'actif, sont un point clé
  de l'audit.
- Les dividendes de l'état des capitaux propres (3 781,6) et du tableau des flux (3 917,0) diffèrent ; le document ne donne pas
  la raison dans les pages relevées : ne pas l'inventer.
- Les lignes `acquisitions_…` décrivent trois sociétés achetées en 2025, dont Medik8, détenue à 77,4 % (page 297).

Société choisie parce que ses comptes montrent tout ce que le module enseigne. Elle sert à apprendre à lire, jamais à
recommander l'action. Écartés : communiqués de résultats d'autres sociétés cotées (postes du bilan regroupés, tableau des
flux absent ou partiel) ; données de Yahoo Finance pour ce chapitre, parce que les intérêts minoritaires y sont calculés,
pas publiés.

### Mathématiques de première année (MATH-103, MATH-105)

Aucune nouvelle valeur dans `faits.toml`. Deux faits sont cités avec leur référence, vérifiés le **2026-12-23** dans la page :
le radar de vitesse moyenne calcule la vitesse moyenne sur une portion de route (`securite-routiere-vitesse-moyenne`,
MATH-103.C6) ; la luminance d'une couleur vaut 0,2126 R + 0,7152 G + 0,0722 B (`w3c-wcag-22`, MATH-105.C2).
Écartés : la tolérance appliquée par les radars (sources commerciales) ; les prix d'obligations réelles, qui changent
chaque jour (tous les prix du module sont des exemples fictifs).
- PORT-302 (lignes ajoutées le 2026-12-29) : règles du test de Bâle pour une VaR à 99 % (250 jours, zone
  verte jusqu'à 4 dépassements, zone rouge à partir de 10), niveau de 97,5 % de la perte moyenne au-delà,
  chute du Dow Jones le 19 octobre 1987 (−22,6 %). Références `bale-mar32`, `bale-note-risque-marche` et
  `fed-histoire-1987`.
