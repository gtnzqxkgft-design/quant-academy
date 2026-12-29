## La laisse {#S1}

:::mission ref=K01 kp=PROB-303.C4:lien retour=S7 figure=laisse titre="Le promeneur et son chien"
Suis les deux courbes du regard.
--- apres ---
Deux séries peuvent errer ensemble, sans jamais s'éloigner l'une de l'autre. Leur écart, lui, se prévoit.
:::

:::predire ref=K02 kp=PROB-303.C4:lien titre="Qui tire sur la laisse ?"
Un camion suffit pour aller d'un port à l'autre.
--- apres ---
Derrière un vrai lien, il y a toujours une force : un transport, un échange, une règle. Sans elle, méfiance.
:::

## Un écart qui revient {#S2}

:::exemple ref=K03/1 kp=PROB-303.C4:lien pourquoi_apres=1 titre="Mesurer l'écart"
A cote 60, B cote 100. On suit $B - 1{,}5A$.
--- etape but="La part de A" ---
$1{,}5 \times 60 = 90$.
--- etape but="L'écart" ---
$100 - 90 = 10$. B est 10 au-dessus de ce que A laisse attendre.
:::

:::classer ref=K04 kp=PROB-303.C4:lien titre="Liés, ou pas ?"
Cherche la force qui les relie.
:::

:::carte ref=K05 kp=PROB-303.C4:lien lire=def-coint titre="Le mot juste"
Trois phrases, une définition.
:::

:::carte ref=K06 kp=PROB-303.C4:lien titre="La liste des écarts"
Une ligne à compléter.
:::

:::manipuler modele=fonction famille=affine m=1.5 p=5 x=10 x_min=0 x_max=60 x_pas=1 y_min=0 y_max=100 niveau=50 masquer=antecedent sans=formule ref=K24 kp=PROB-303.C4:lien nom_x="prix de A" nom_y="prix attendu de B" titre="Le prix qui justifie"
Déplace A, et lis le prix attendu de B.
--- apres ---
Chaque prix de A donne un prix attendu de B. Le reste, c'est l'écart que l'on surveille.
:::

:::predire ref=K07 kp=PROB-303.C4:lien titre="Les mêmes jours"
0,02 %, cela paraît minuscule.
--- apres ---
Bouger ensemble et rester ensemble sont deux choses différentes.
:::

:::carte ref=K08/1 kp=PROB-303.C4:lien lire=prop-commune titre="La marche cachée"
Les deux séries contiennent le même hasard.
:::

:::recap refs=P1,K03/2,K08/2 kp=PROB-303.C4:lien titre="Calculer un écart"
:::

## La méthode en deux temps {#S3}

:::carte ref=K09 kp=PROB-303.C4:engle lire=met-engle titre="Cinq étapes"
Une régression, puis un test.
:::

:::estompe ref=K14 kp=PROB-303.C4:engle montrer=0 titre="Trouver l'équilibre"
**L'idée** : la droite passe par le point moyen.
--- etape but="La pente" ---
$30 \div 20 = 1{,}5$.
--- etape but="La constante" ---
$18 - 1{,}5 \times 10 = 3$.
--- etape but="Le reste" ---
$22 - (3 + 1{,}5 \times 12) = 1$.
:::

:::carte ref=K10/1 kp=PROB-303.C4:engle titre="Observé moins attendu"
Un reste positif : B est plus cher que prévu.
:::

:::estompe ref=K11 kp=PROB-303.C4:engle montrer=0 titre="Tester les restes"
**L'idée** : si l'écart revient, la relation est réelle.
--- etape but="La statistique" ---
$-0{,}15 \div 0{,}04 = -3{,}75$.
--- etape but="Le verdict" ---
$-3{,}75 < -3{,}34$ : l'écart revient.
--- etape but="Le coefficient" ---
$1 + (-0{,}15) = 0{,}85$.
:::

:::carte ref=K12 kp=PROB-303.C4:engle titre="Encore un autre seuil"
Un tailleur ajuste le costume avant la photo.
:::

:::piege ref=K13 kp=PROB-303.C4:engle confiance=oui titre="Une victoire trop facile"
Relis la phrase, puis cherche l'erreur.
--- apres ---
C'est l'erreur la plus fréquente : prendre le seuil des séries ordinaires pour tester des restes.
:::

:::recap refs=P2,K10/2 kp=PROB-303.C4:engle titre="Restes et test"
:::

## Le rappel {#S4}

:::predire ref=K15 kp=PROB-303.C4:ecm titre="Qui fait le chemin ?"
La laisse a deux bouts.
--- apres ---
Un modèle dit quelle part chacun fait. On la mesure avec une régression par prix.
:::

:::carte ref=K16/1 kp=PROB-303.C4:ecm titre="Une part de l'écart"
Plus l'écart est grand, plus le rappel est fort.
:::

:::estompe ref=K17 kp=PROB-303.C4:ecm montrer=0 titre="Deux forces en même temps"
**L'idée** : le mouvement du jour, plus le rappel d'hier.
--- etape but="Le mouvement de A" ---
$0{,}8 \times 2 = 1{,}6$.
--- etape but="Le rappel" ---
$-0{,}25 \times (104 - 100) = -1$.
--- etape but="La somme" ---
$1{,}6 + (-1) = 0{,}6$.
:::

:::classer ref=K18 kp=PROB-303.C4:ecm titre="Lire le modèle"
Trois morceaux, trois rôles.
:::

:::piege ref=K19 kp=PROB-303.C4:ecm confiance=oui titre="Le bon signe"
Teste avec un nombre avant de répondre.
--- apres ---
Un rappel va dans le sens contraire de l'écart. Si le logiciel donne l'autre signe, l'écart s'ouvre.
:::

:::carte ref=K20/1 kp=PROB-303.C4:ecm lire=prop-ecm titre="Chacun sa part"
Deux corrections, un seul écart.
:::

:::recap refs=P3,K16/2 kp=PROB-303.C4:ecm titre="Correction d'un jour"
:::

## À quelle vitesse ? {#S5}

:::carte ref=K23/1 kp=PROB-303.C4:vitesse titre="L'écart de la semaine"
Chaque jour, on garde la même part de ce qui reste.
:::

:::carte ref=K22/1 kp=PROB-303.C4:vitesse lire=def-demivie titre="Du test à la durée"
Le même nombre $g$ sert deux fois.
:::

:::predire ref=K25 kp=PROB-303.C4:vitesse titre="Trop tard"
Une bonne idée peut arriver au mauvais moment.
--- apres ---
On compare toujours la demi-vie au temps dont on dispose.
:::

:::carte ref=K33/1 kp=PROB-303.C4:vitesse titre="Presque tout le chemin"
La moitié, puis la moitié du reste, puis encore.
:::

:::recap refs=P4,K22/2 kp=PROB-303.C4:vitesse titre="Prévoir un écart"
:::

## Avant de s'en servir {#S6}

:::carte ref=K26/1 kp=PROB-303.C4:usage lire=def-score titre="Rare, ou banal ?"
Un écart de 9 ne veut rien dire tout seul.
:::

:::carte ref=K27 kp=PROB-303.C4:usage titre="Repérer un écart rare"
Une seule condition à écrire.
:::

:::estompe ref=K28 kp=PROB-303.C4:usage montrer=0 titre="Ce qu'il reste après les frais"
**L'idée** : un écart qui revient peut coûter plus qu'il ne rapporte.
--- etape but="Le gain" ---
$5 \div 2 = 2{,}5$ €.
--- etape but="Les frais" ---
$4 \times 0{,}15 = 0{,}6$ €.
--- etape but="Le reste" ---
$2{,}5 - 0{,}6 = 1{,}9$ €.
:::

:::piege ref=K31 kp=PROB-303.C4:usage confiance=oui titre="Un vieux modèle"
Le rapport de l'époque est très convaincant.
--- apres ---
Une relation se surveille : elle peut s'affaiblir, puis disparaître.
:::

:::recap refs=P5,K26/2 kp=PROB-303.C4:usage titre="Distance à la moyenne"
:::

## Comme un quant {#S7}

:::piege ref=K29 kp=PROB-303.C4:usage confiance=oui figure=cassure titre="Du jamais vu"
L'écart, compté en écarts-types.
--- apres ---
Quand la relation a cassé, doubler la mise double la perte. La nouvelle d'abord, le calcul ensuite.
:::

:::piege ref=K21 kp=PROB-303.C4:ecm confiance=oui titre="Le remède de trop"
Au chapitre 3, on différenciait pour éviter les faux liens.
--- apres ---
Faux lien : on différencie. Vrai lien : on différencie, et l'on garde l'écart d'hier.
:::

:::carte ref=K30/1 kp=PROB-303.C4:usage titre="Toutes les paires"
Le nombre de paires grandit très vite.
:::

:::carte ref=K34 kp=PROB-303.C4:lien titre="Deux relations, ou une ?"
Regarde bien les coefficients.
:::

:::carte ref=K32 kp=PROB-303.C4:usage titre="La question de l'entretien"
Pense au promeneur et à son chien.
:::

:::recap refs=K30/2,K20/2 kp=PROB-303.C4:usage titre="Paires et rappel"
:::
