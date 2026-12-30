## Le vestiaire en panne {#S1}

:::mission ref=K01 kp=REC-301.C2:lineaire retour=S2 figure=vestiaire titre="Cent manteaux"
Une vraie question d'entretien. Elle a l'air impossible.
--- apres ---
Ces énigmes se résolvent avec **quatre outils**. Pas besoin de formules compliquées.
:::

:::predire ref=K02 kp=REC-301.C2:symetrie titre="La toute dernière carte"
Personne n'a rien retourné.
--- apres ---
Quand rien ne distingue deux situations, elles ont la **même chance**. C'est la symétrie.
:::

## Additionner sans tout compter {#S2}

:::estompe ref=K03 kp=REC-301.C2:lineaire montrer=0 titre="Une personne à la fois"
**L'idée** : oublier la foule, regarder une seule personne.
--- etape but="Une personne" ---
Un seul bon manteau.
--- etape but="Tout le monde" ---
Combien sont dans ce cas ?
--- etape but="On additionne" ---
Autant de petites moyennes que de personnes.
:::

:::carte ref=K04 kp=REC-301.C2:lineaire titre="Compter les contents"
Le numéro de la personne, le numéro du manteau.
:::

:::exemple ref=K05/3 kp=REC-301.C2:lineaire pourquoi_apres=1 titre="Des voisins identiques"
41 lancers. Combien de voisins identiques, en moyenne ?
--- etape but="Les paires" ---
40 paires de voisins.
--- etape but="Une paire" ---
Identique une fois sur deux.
--- etape but="On additionne" ---
$40 \times 0{,}5 = 20$.
:::

:::carte ref=K07 kp=REC-301.C2:lineaire titre="Une main de cartes"
Chaque carte, l'une après l'autre.
:::

:::piege ref=K06 kp=REC-301.C2:lineaire confiance=oui titre="Mais ils sont liés !"
L'intervieweur fronce les sourcils.
--- apres ---
Faut-il des événements sans lien pour additionner des moyennes ? Non : la **linéarité** marche toujours.
:::

:::recap refs=P1,K05/1 kp=REC-301.C2:lineaire titre="Compter des paires"
:::

## Toutes les places se valent {#S3}

:::predire ref=K08 kp=REC-301.C2:symetrie titre="Tirer en dernier"
Les autres sourient déjà.
--- apres ---
L'ordre de tirage ne compte pas, tant que personne ne **révèle** rien.
:::

:::estompe ref=K09 kp=REC-301.C2:symetrie montrer=0 titre="Compter, ou regarder ?"
**L'idée** : fais-le une fois à la main, pour y croire.
--- etape but="Tous les ordres" ---
Quatre choix, puis trois, puis deux.
--- etape but="Toi devant" ---
Il reste trois places à remplir.
--- etape but="La part" ---
Divise.
:::

:::carte ref=K12 kp=REC-301.C2:symetrie figure=records titre="De plus en plus rares"
Chaque point plein est un record.
:::

:::carte ref=K11 kp=REC-301.C2:symetrie titre="Compter les records"
Le plus haut depuis le début.
:::

:::piege ref=K13 kp=REC-301.C2:symetrie confiance=oui titre="Dix cartes retournées"
Cette fois, tu as vu quelque chose.
--- apres ---
La symétrie tient-elle encore ? Non : une information **casse** l'égalité entre les places.
:::

:::recap refs=P2,K10/1 kp=REC-301.C2:symetrie titre="Le jour du record"
:::

## Un pas, puis on recommence {#S4}

:::predire ref=K14 kp=REC-301.C2:pas titre="Attendre un six"
Il peut sortir tout de suite. Ou jamais, on dirait.
--- apres ---
Pour une attente, on regarde **un seul coup**, puis on recommence.
:::

:::estompe ref=K15 kp=REC-301.C2:pas montrer=0 titre="Deux piles de suite"
**L'idée** : un nom pour chaque situation, une ligne pour chaque lancer.
--- etape but="Depuis le début" ---
Pile une fois sur deux, sinon rien n'a changé.
--- etape but="Remplacer" ---
Mets la deuxième ligne dans la première.
--- etape but="Et après un pile" ---
Reprends $E$.
:::

:::carte ref=K16 kp=REC-301.C2:pas titre="Une pièce truquée"
La même méthode donne une formule.
:::

:::carte ref=K19 kp=REC-301.C2:pas lire=def-pas titre="La méthode en cinq gestes"
Elle marche pour presque toutes les attentes.
:::

:::carte ref=K30 kp=REC-301.C2:pas titre="La dernière figurine"
Tu as déjà vécu ça.
:::

:::manipuler ref=K17 kp=REC-301.C2:pas modele=fonction famille=exponentielle u0=100 taux=-0.2 x=0 x_min=0 x_max=20 x_pas=1 niveau=50 y_min=0 y_max=110 nom_x="essais" nom_y="pas encore (%)" lettre=t sans=formule masquer=antecedent titre="Toujours pas réussi"
La courbe montre ceux qui attendent encore.
:::

:::recap refs=P3,K18/1 kp=REC-301.C2:pas titre="Une chance sur combien ?"
:::

## Ce que le résultat t'apprend {#S5}

:::predire ref=K20 kp=REC-301.C2:bayes titre="Pile. Et alors ?"
Une pièce dans la main, tu ne la retournes pas.
--- apres ---
Un résultat fait monter les explications qui le **prédisaient** le mieux.
:::

:::estompe ref=K21 kp=REC-301.C2:bayes montrer=0 titre="Imaginer 72 parties"
**L'idée** : compter des parties, c'est plus simple que des fractions.
--- etape but="La truquée" ---
Toujours pile.
--- etape but="Les normales" ---
Trois piles une fois sur huit.
--- etape but="Le verdict" ---
La part de la truquée.
:::

:::carte ref=K23 kp=REC-301.C2:bayes titre="Changer d'avis, en code"
Un poids pour chaque explication.
:::

:::piege ref=K24 kp=REC-301.C2:bayes confiance=oui titre="Enfin certain ?"
Encore un pile. Et encore un.
--- apres ---
Peut-on arriver à 100 % ? Non : on s'en **approche**, sans jamais l'atteindre.
:::

:::recap refs=P4,K22/1 kp=REC-301.C2:bayes titre="Le poids des piles"
:::

## Comme en entretien {#S6}

:::classer ref=K29 kp=REC-301.C2:symetrie titre="Quel outil ?"
Ne résous rien. Choisis.
:::

:::carte ref=K26 kp=REC-301.C2:lineaire titre="Le trou noir"
Vingt secondes de silence.
:::

:::carte ref=K25 kp=REC-301.C2:pas titre="Vérifier par simulation"
Un petit écart est normal. Mais petit comment ?
:::

:::carte ref=K28 kp=REC-301.C2:symetrie titre="Des points sur une règle"
Combien de morceaux ?
:::

:::recap refs=K27/1,K27/2 kp=REC-301.C2:lineaire titre="Le meilleur de deux dés"
:::
