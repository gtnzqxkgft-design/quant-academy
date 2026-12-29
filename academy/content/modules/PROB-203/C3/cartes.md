## Le dé de ton ami {#S1}

:::mission ref=K01 kp=PROB-203.C3:attendu retour=S4 titre="Le dé de ton ami"
Seize six en soixante lancers. Truqué ?
--- apres ---
On compare ce que l'on observe à ce que le hasard donnerait. Un seul nombre, le khi-deux, résume tous les écarts.
:::

:::predire ref=K02 kp=PROB-203.C3:attendu titre="À quoi ressemble le hasard ?"
Trois séries. Une seule vient d'un vrai dé.
--- apres ---
Le hasard n'est pas régulier. Toute la question est de savoir **jusqu'où** il peut s'écarter.
:::

## Ce que l'on attend {#S2}

:::carte ref=K03/1 kp=PROB-203.C3:attendu lire=def-attendu titre="Avant de regarder"
L'annonce est vraie, pour l'instant. Que verrait-on ?
:::

:::exemple ref=K04/1 kp=PROB-203.C3:attendu pourquoi_apres=1 titre="Des parts inégales"
Deux couleurs, dans les proportions 4 et 1. On tire 100 boules.
--- etape but="Compter les parts" ---
$4 + 1 = 5$ parts.
--- etape but="Une part" ---
$100 \div 5 = 20$ boules.
--- etape but="Chaque couleur" ---
80 de la première, 20 de la seconde.
:::

:::recap refs=P1,K03/2 kp=PROB-203.C3:attendu titre="Les effectifs attendus"
:::

## Un seul nombre pour tous les écarts {#S3}

:::predire ref=K05 kp=PROB-203.C3:mesurer figure=deux-ecarts-cases titre="Dix de trop"
Le même écart, dans deux cases très différentes.
--- apres ---
On ne regarde pas l'écart seul : on le compare à la taille de la case.
:::

:::estompe ref=K06 kp=PROB-203.C3:mesurer montrer=0 titre="Trois boutons"
**L'idée** : pour chaque case, l'écart au carré, divisé par l'attendu. Puis on additionne.
--- etape but="L'attendu" ---
$90 \div 3 = 30$ par couleur.
--- etape but="Le rouge" ---
$12^2 \div 30 = 4{,}8$.
--- etape but="Le total" ---
$4{,}8 + 0{,}3 + 2{,}7 = 7{,}8$.
:::

:::carte ref=K07/1 kp=PROB-203.C3:mesurer lire=def-khideux titre="La contribution d'une case"
Écart, carré, division.
:::

:::piege ref=K08 kp=PROB-203.C3:mesurer confiance=oui titre="Pourquoi un carré ?"
On pourrait simplement additionner les écarts…
--- apres ---
C'est la même astuce que pour la variance : le carré empêche les plus et les moins de se cacher.
:::

:::recap refs=P2,K07/2 kp=PROB-203.C3:mesurer titre="Écart au carré, sur l'attendu"
:::

## Est-ce beaucoup ? {#S4}

:::piege ref=K09 kp=PROB-203.C3:decider confiance=oui titre="La sixième face"
Cinq nombres suffisent-ils pour en connaître six ?
--- apres ---
On appelle **degrés de liberté** le nombre de cases vraiment libres.
:::

:::carte ref=K10/1 kp=PROB-203.C3:decider lire=prop-degres titre="Compter les cases libres"
C'est ce nombre qui choisit la ligne de la table.
:::

:::classer ref=K11 kp=PROB-203.C3:decider titre="Rejeter, ou pas ?"
Lis d'abord la bonne ligne.
:::

:::manipuler modele=fonction famille=trinome a=0.05 b=-2 c=20 x=20 x_min=5 x_max=36 x_pas=1 y_min=0 y_max=14 nom_x="observé" nom_y="contribution" niveau=5 sans=racines,delta,sommet,formule masquer=antecedent ref=K12 kp=PROB-203.C3:decider titre="La vallée des écarts"
Pars de 20, et éloigne-toi.
--- apres ---
La contribution grandit de plus en plus vite : un seul grand écart pèse plus que beaucoup de petits.
:::

:::recap refs=P3,K10/2 kp=PROB-203.C3:decider titre="Choisir la bonne ligne"
:::

## Deux questions croisées {#S5}

:::predire ref=K13 kp=PROB-203.C3:croiser titre="Paris, Lyon, et l'envie d'acheter"
Deux villes de tailles différentes. Quelle idée testes-tu ?
--- apres ---
« Aucun lien » veut dire : connaître la ville n'aide pas à deviner l'achat.
:::

:::estompe ref=K14 kp=PROB-203.C3:croiser montrer=0 titre="Remplir la case attendue"
**L'idée** : appliquer la même part d'acheteurs partout.
--- etape but="À Paris" ---
$120 \times 50 \div 200 = 30$.
--- etape but="À Lyon" ---
$50 - 30 = 20$.
--- etape but="La contribution" ---
$(36 - 30)^2 \div 30 = 1{,}2$.
:::

:::carte ref=K15/1 kp=PROB-203.C3:croiser lire=prop-croise titre="Ligne, colonne, total"
La même formule, pour toutes les cases.
:::

:::carte ref=K16/1 kp=PROB-203.C3:croiser titre="Les cases libres d'un tableau"
Tous les totaux sont connus.
:::

:::piege ref=K17 kp=PROB-203.C3:croiser confiance=oui titre="Parapluies dangereux"
Le test voit un lien très net.
--- apres ---
Un lien peut venir d'une cause commune, d'un sens inversé, ou du hasard.
:::

:::recap refs=P4,K16/2 kp=PROB-203.C3:croiser titre="Le tableau croisé"
:::

## Lire sans se tromper {#S6}

:::piege ref=K18 kp=PROB-203.C3:lire confiance=oui titre="Le calcul en pourcentages"
Tout a l'air propre, et pourtant…
--- apres ---
Un khi-deux sans la taille de l'échantillon ne veut rien dire.
:::

:::carte ref=K19 kp=PROB-203.C3:lire lire=prop-conditions titre="Des cases presque vides"
La table suppose qu'il y a assez de monde.
:::

:::carte ref=K20 kp=PROB-203.C3:lire titre="Qui est responsable ?"
Un total qui rejette, et quatre villes.
:::

:::carte ref=K21 kp=PROB-203.C3:lire titre="Cent personnes, un million"
La même enquête, à deux échelles.
:::

:::carte ref=K22/1 kp=PROB-203.C3:lire titre="Quatre fois plus de monde"
Les pourcentages, eux, ne changent pas.
:::

:::carte ref=K29 kp=PROB-203.C3:lire titre="Ce que dit un grand khi-deux"
Et surtout, ce qu'il ne dit pas.
:::

:::recap refs=P5,K22/2 kp=PROB-203.C3:lire titre="L'effet de la taille"
:::

## Comme un quant {#S7}

:::carte ref=K30 kp=PROB-203.C3:decider titre="Le test complet"
Cinq étapes, à savoir réciter en entretien.
:::

:::carte ref=K24 kp=PROB-203.C3:decider titre="Existe-t-il un bon jour ?"
Beaucoup de sites affirment que le lundi est spécial.
:::

:::carte ref=K28 kp=PROB-203.C3:decider titre="Le contrôle d'un modèle de risque"
Les banques comparent leurs prévisions à la réalité.
:::

:::carte ref=K26 kp=PROB-203.C3:mesurer titre="Deux tests en un"
Un nombre de la table cache un vieil ami.
:::

:::carte ref=K23 kp=PROB-203.C3:lire titre="Trop beau pour être vrai"
Un très petit khi-deux raconte aussi une histoire.
:::

:::carte ref=K25 kp=PROB-203.C3:croiser titre="Vingt liens, une découverte"
Un seul test sur vingt est significatif.
:::

:::recap refs=K27/1,K27/2,K15/2 kp=PROB-203.C3:mesurer titre="Trois calculs rapides"
:::
