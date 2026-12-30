## Deux courbes, un seul modèle {#S1}

:::mission ref=K01 kp=QUANT-603.C4:triche retour=S5 figure=deux titre="+180 %, ou +40 % ?"
Le même programme, à une ligne près.
--- apres ---
La version honnête s'appelle **filtrée**, l'autre **lissée**. Tu vas construire les deux.
:::

:::predire ref=K02 kp=QUANT-603.C4:nuit titre="Une nuit passe"
Tu t'endors avec une certitude.
--- apres ---
Une information sur le régime **vieillit**, même quand il ne se passe rien.
:::

## La nuit {#S2}

:::manipuler ref=K08 kp=QUANT-603.C4:nuit modele=fonction famille=exponentielle u0=80 taux=-0.2 x=0 x_min=0 x_max=20 x_pas=1 niveau=20 y_min=0 y_max=90 nom_x="nuits" nom_y="avance (points)" lettre=t sans=formule masquer=antecedent titre="Tu pars en vacances"
Chaque nuit, un cinquième de l'avance s'évapore.
:::

:::exemple ref=K22/3 kp=QUANT-603.C4:nuit pourquoi_apres=1 titre="Deux nuits"
Une avance de 40 points, multipliée par 0,7 chaque nuit.
--- etape but="Une nuit" ---
$40 \times 0{,}7 = 28$.
--- etape but="Deux nuits" ---
$28 \times 0{,}7 = 19{,}6$.
:::

:::carte ref=K21 kp=QUANT-603.C4:nuit titre="Sauter plusieurs nuits"
Une puissance remplace la boucle.
:::

:::carte ref=K23 kp=QUANT-603.C4:nuit titre="Un an sans nouvelles"
Que reste-t-il de ton dernier soir ?
:::

:::recap refs=P1,K06/1 kp=QUANT-603.C4:nuit titre="Du soir au matin"
:::

## Le soir {#S3}

:::estompe ref=K03 kp=QUANT-603.C4:soir montrer=0 titre="La journée parle"
**L'idée** : la chance du matin, fois ce que le régime explique.
--- etape but="Côté calme" ---
Très probable ce matin, mais il explique mal.
--- etape but="Côté agité" ---
Peu probable ce matin, mais il explique bien.
--- etape but="Le verdict" ---
La part agitée du total.
:::

:::carte ref=K04 kp=QUANT-603.C4:soir titre="Un jour en code"
La nuit est déjà écrite. À toi le soir.
:::

:::carte ref=K24 kp=QUANT-603.C4:soir titre="Une nuit, une journée"
Pars d'une certitude.
:::

:::carte ref=K05 kp=QUANT-603.C4:soir titre="Le filtre entier"
Le même jour, en boucle.
:::

:::piege ref=K20 kp=QUANT-603.C4:soir confiance=oui titre="Le calme au milieu"
Dix jours de tempête, puis presque rien.
--- apres ---
Un jour calme suffit-il à sortir de la tempête ? Non : le filtre se **souvient** des dix précédents.
:::

:::recap refs=P2,K07/1 kp=QUANT-603.C4:soir titre="Corriger"
:::

## Relire avec la suite {#S4}

:::predire ref=K09 kp=QUANT-603.C4:lisse figure=relire titre="Le mardi suspect"
Regarde-le seul. Puis avec ses voisins.
--- apres ---
**Lisser**, c'est juger un jour avec tout ce qui l'entoure, y compris la suite.
:::

:::estompe ref=K10 kp=QUANT-603.C4:lisse montrer=0 titre="Mercredi éclaire mardi"
**L'idée** : quelle version de mardi rend mercredi plausible ?
--- etape but="Mardi agité" ---
Rester agité, puis chuter.
--- etape but="Mardi calme" ---
S'agiter d'abord, puis chuter.
--- etape but="Le nouvel avis" ---
9 contre 1.
:::

:::carte ref=K13 kp=QUANT-603.C4:lisse titre="Revoir la veille"
Les densités sont celles du lendemain.
:::

:::classer ref=K11 kp=QUANT-603.C4:lisse titre="Que savait-on ?"
Trois calculs, trois moments.
:::

:::piege ref=K29 kp=QUANT-603.C4:lisse confiance=oui titre="Le dernier jour"
Le seul qui compte pour ton prochain ordre.
--- apres ---
Lisser aide-t-il à décider aujourd'hui ? Non : pour le jour présent, les deux versions sont **identiques**.
:::

:::recap refs=P3,K28/1 kp=QUANT-603.C4:lisse titre="Réviser son avis"
:::

## Le modèle qui savait tout {#S5}

:::predire ref=K15 kp=QUANT-603.C4:triche titre="Neuf points de rêve"
Deux tests, un seul est possible.
--- apres ---
Utiliser la suite sans le savoir, c'est le **biais d'anticipation**. Il se cache partout.
:::

:::carte ref=K16 kp=QUANT-603.C4:triche titre="Un jour de décalage"
Tu décides le matin, avec ce que tu savais hier soir.
:::

:::piege ref=K18 kp=QUANT-603.C4:triche confiance=oui titre="Une triche mieux cachée"
Cette fois, le filtre est honnête.
--- apres ---
Suffit-il que la probabilité soit honnête ? Non : les **réglages** doivent l'être aussi.
:::

:::carte ref=K27 kp=QUANT-603.C4:triche titre="Le détecteur"
Le passé ne doit pas bouger.
:::

:::recap refs=P4,K17/1 kp=QUANT-603.C4:triche titre="La part du rêve"
:::

## Comme un quant {#S6}

:::carte ref=K19 kp=QUANT-603.C4:soir lire=def-filtre titre="Un soir, quatre gestes"
Tu pourrais le faire à la main.
:::

:::piege ref=K14 kp=QUANT-603.C4:triche confiance=oui titre="Trois jours avant le krach"
Ton graphique impressionne tout le monde.
--- apres ---
Un signal en avance est-il un bon signal ? Demande d'abord **quand** il a été calculé.
:::

:::carte ref=K12 kp=QUANT-603.C4:lisse titre="Utile, mais pas pour cela"
Chaque outil a son métier.
:::

:::carte ref=K25 kp=QUANT-603.C4:triche titre="« Prouvez-le »"
La réponse tient en un test.
:::

:::recap refs=K30/1,K30/2 kp=QUANT-603.C4:triche titre="Le prix du retard"
:::
