## Des jours mélangés {#S1}

:::mission ref=K01 kp=QUANT-407.C4:blocs retour=S3 titre="Des jours mélangés"
Il lance dix mille mélanges, et annonce un risque très faible.
--- apres ---
**On rejoue le passé avec ses propres jours, sans casser les périodes.** On les tire par blocs, on choisit la longueur d'après la mémoire de la série, et l'on obtient un intervalle au lieu d'un seul nombre.
:::

:::predire ref=K02 kp=QUANT-407.C4:intervalle titre="Entre −0,1 et 1,9"
Le même Sharpe. Avec son doute, cette fois.
--- apres ---
**Un résultat sans intervalle ne dit pas s'il faut y croire.** Dix ans de données laissent encore une marge de plus d'un demi-point.
:::

## Retirer dans ses données {#S2}

:::exemple ref=K03/3 kp=QUANT-407.C4:tirer pourquoi_apres=1 titre="Le jour à 20 % n'est pas sorti"
Trois rendements : 5, 20 et −1 %. On tire le troisième, le premier, puis le troisième.
--- etape but="Le tirage" ---
−1, puis 5, puis −1.
--- etape but="La moyenne" ---
$3 / 3 = 1$ %. Au départ, elle valait 8 %. Sans ton meilleur jour, l'histoire était tout autre : voilà ce que l'on cherche à voir.
:::

:::carte ref=K04 kp=QUANT-407.C4:tirer titre="Pourquoi remettre ?"
Une urne, un papier par jour.
:::

:::carte ref=K05 kp=QUANT-407.C4:tirer titre="Un tirage, en Python"
Des positions d'un côté, des rendements de l'autre.
:::

:::carte ref=K06 kp=QUANT-407.C4:tirer titre="Le jour oublié"
Il était dans l'urne à chaque fois. Il n'est jamais sorti.
:::

:::carte ref=K08 kp=QUANT-407.C4:tirer titre="Deux mille moyennes"
Un nuage de résultats, pour une seule série.
:::

:::piege ref=K07 kp=QUANT-407.C4:tirer confiance=oui titre="« 10 000 fois plus de données ! »"
L'ordinateur a tourné toute la nuit.
--- apres ---
Que se passe-t-il si une crise manque dans tes données ? **Elle manquera dans tous les tirages.** Le bootstrap ne connaît que ce que tu lui donnes.
:::

:::recap refs=P1,K03/1 kp=QUANT-407.C4:tirer titre="Le tirage"
:::

## Garder les séries {#S3}

:::exemple ref=K09/3 kp=QUANT-407.C4:blocs pourquoi_apres=1 titre="Des blocs de trois mois"
1 200 jours, des blocs de 60 jours.
--- etape but="Le nombre" ---
$1\,200 / 60 = 20$ blocs par tirage.
--- etape but="Le contenu" ---
Chaque bloc est un vrai trimestre, avec ses hausses et ses paniques dans leur ordre. Seule la place des trimestres change.
:::

:::carte ref=K10 kp=QUANT-407.C4:blocs figure=series titre="Deux faux historiques"
Vers le haut, un gain. Vers le bas, une perte.
:::

:::estompe ref=K11 kp=QUANT-407.C4:blocs montrer=2 titre="Coller des blocs"
**L'idée** : un départ au hasard, puis des jours qui se suivent.
--- etape but="Les départs" ---
Un par bloc.
--- etape but="La coupe" ---
On ne garde que la longueur voulue.
--- etape but="Le bloc" ---
Quels jours vont avec ce départ ?
:::

:::carte ref=K12 kp=QUANT-407.C4:blocs titre="Où commencer ?"
N'importe où, ou presque.
:::

:::carte ref=K13 kp=QUANT-407.C4:blocs titre="Le dernier jour"
Il a moins de chances que les autres. Ce n'est pas sa faute.
:::

:::piege ref=K14 kp=QUANT-407.C4:blocs confiance=oui titre="« Pas besoin de blocs »"
Il a mesuré la corrélation d'un jour à l'autre : 0,01.
--- apres ---
Comment vérifier ? **Mesure aussi la corrélation des rendements au carré.** Elle est souvent nette pendant des semaines : les tempêtes ne durent pas un jour.
:::

:::recap refs=P2,K09/1 kp=QUANT-407.C4:blocs titre="Les blocs"
:::

## Choisir la longueur {#S4}

:::exemple ref=K15/3 kp=QUANT-407.C4:taille pourquoi_apres=1 titre="1 000 jours, ou 250 ?"
Chaque jour ressemble à la veille : corrélation de 0,6.
--- etape but="Le facteur" ---
$1{,}6 / 0{,}4 = 4$.
--- etape but="Les jours utiles" ---
$1\,000 / 4 = 250$. Quatre ans de données en valent une. La formule convient quand la mémoire s'éteint vite, toujours dans le même rapport.
:::

:::classer ref=K16 kp=QUANT-407.C4:taille titre="Trop court, trop long"
Une même série, trois découpes.
:::

:::carte ref=K19 kp=QUANT-407.C4:taille titre="Un point de départ"
Une règle simple, que l'on vérifie ensuite.
:::

:::manipuler modele=fonction famille=trinome ref=K18 kp=QUANT-407.C4:taille a=0.02 b=-1.2 c=24 x=0 x_min=0 x_max=60 x_pas=5 y_min=0 y_max=25 nom_x="longueur des blocs" nom_y="erreur, en %" sans=racines,delta,formule masquer=sommet titre="Ni trop, ni trop peu"
Allonge les blocs. Quand l'erreur est-elle la plus petite ?
--- apres ---
**Le creux est large.** Entre 20 et 40 jours, l'erreur change à peine : inutile de chercher la longueur au jour près.
:::

:::carte ref=K17 kp=QUANT-407.C4:taille titre="Mesurer la mémoire"
Chaque jour, comparé à celui d'il y a `k` jours.
:::

:::piege ref=K20 kp=QUANT-407.C4:taille confiance=oui titre="« Le plus étroit »"
Six essais, six intervalles. Il a entouré le plus petit.
--- apres ---
Que montrer, si les longueurs ne sont pas d'accord ? **L'intervalle le plus large, et la raison.** On préfère annoncer trop de doute que d'en cacher.
:::

:::recap refs=P3,K15/1 kp=QUANT-407.C4:taille titre="La longueur"
:::

## Lire l'intervalle {#S5}

:::exemple ref=K21/3 kp=QUANT-407.C4:intervalle pourquoi_apres=1 titre="99 % de dix mille"
10 000 résultats rangés, un intervalle à 99 %.
--- etape but="Ce que l'on laisse" ---
1 % de 10 000 : 100 résultats.
--- etape but="De chaque côté" ---
50 en bas, 50 en haut. L'intervalle va du 51e au 9 950e. Plus il doit être sûr, plus il s'élargit.
:::

:::estompe ref=K23 kp=QUANT-407.C4:intervalle montrer=0 titre="Couper les deux bouts"
**L'idée** : on range, puis on retire les plus extrêmes, autant en bas qu'en haut.
--- etape but="Combien ?" ---
La part laissée, partagée en deux.
--- etape but="En bas" ---
Le premier que l'on garde.
--- etape but="En haut" ---
Le dernier que l'on garde.
:::

:::carte ref=K24 kp=QUANT-407.C4:intervalle titre="La même chose, en Python"
Deux lignes suffisent, une fois la liste rangée.
:::

:::carte ref=K25 kp=QUANT-407.C4:intervalle titre="Zéro est dedans"
Deux ans de travail. Une phrase à écrire.
:::

:::carte ref=K22 kp=QUANT-407.C4:intervalle titre="A, ou B ?"
On regarde leur différence, pas leurs deux intervalles.
:::

:::piege ref=K26 kp=QUANT-407.C4:intervalle confiance=oui titre="« L'an prochain »"
Il a déjà réservé ses vacances.
--- apres ---
Et si le monde change ? **L'intervalle suppose que l'avenir ressemble au passé.** Il mesure la chance, pas les surprises. Dis-le toujours à côté du chiffre.
:::

:::recap refs=P4,K21/1 kp=QUANT-407.C4:intervalle titre="L'intervalle"
:::

## Comme un quant {#S6}

:::predire ref=K28 kp=QUANT-407.C4:blocs titre="« Pourquoi des blocs ? »"
Une question courte, qui trie les candidats.
--- apres ---
Donne **le nombre de jours de baisse à la suite**, avant et après le mélange. L'image parle plus vite qu'une formule.
:::

:::predire ref=K30 kp=QUANT-407.C4:intervalle titre="« En une phrase »"
L'ascenseur arrive au dernier étage.
--- apres ---
Garde ce modèle : **la mesure, l'intervalle, un mot sur la confiance**. Il marche pour un Sharpe, une perte, ou une note de crédit.
:::

:::carte ref=K27 kp=QUANT-407.C4:tirer titre="« Pourquoi pas une formule ? »"
Il aime les formules. Rassure-le.
:::

:::carte ref=K29 kp=QUANT-407.C4:taille titre="« Quelle longueur ? »"
Un choix que tu dois pouvoir défendre.
:::

:::recap refs=K09/2,K21/2 kp=QUANT-407.C4:blocs titre="Avant de partir"
:::
