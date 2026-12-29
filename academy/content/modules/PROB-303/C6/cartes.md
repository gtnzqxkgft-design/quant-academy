## Qui bouge en premier ? {#S1}

:::mission ref=K01 kp=PROB-303.C6:granger retour=S7 figure=avance titre="Deux courbes, un décalage"
Suis un sommet de A, puis cherche le même dans B.
--- apres ---
Une série peut annoncer une autre. Ce chapitre apprend à le mesurer, à le tester, et à ne pas en dire trop.
:::

:::predire ref=K02 kp=PROB-303.C6:granger titre="Le coq et l'aube"
Tous les matins, depuis toujours.
--- apres ---
Venir avant n'est pas provoquer. Garde ce coq en tête jusqu'à la fin du chapitre.
:::

## Deux séries à la fois {#S2}

:::exemple ref=K03/1 kp=PROB-303.C6:var pourquoi_apres=1 titre="Prévoir avec deux passés"
$x_t = 0{,}7\,x_{t-1} + 0{,}3\,y_{t-1} + e_t$. Hier : $x = 20$ et $y = 10$.
--- etape but="Le passé de x" ---
$0{,}7 \times 20 = 14$.
--- etape but="Le passé de y" ---
$0{,}3 \times 10 = 3$.
--- etape but="La prévision" ---
$14 + 3 = 17$. Sans $y$, on aurait dit 14.
:::

:::estompe ref=K04 kp=PROB-303.C6:var montrer=0 titre="Deux jours d'avance"
**L'idée** : on avance les deux séries ensemble, un jour à la fois.
--- etape but="x demain" ---
$0{,}5 \times 10 + 0{,}2 \times 20 = 9$.
--- etape but="y demain" ---
$0{,}1 \times 10 + 0{,}6 \times 20 = 13$.
--- etape but="x après-demain" ---
$0{,}5 \times 9 + 0{,}2 \times 13 = 7{,}1$.
:::

:::carte ref=K05 kp=PROB-303.C6:var lire=def-var titre="Deux équations, une matrice"
On range les quatre coefficients dans un tableau.
:::

:::carte ref=K06 kp=PROB-303.C6:var titre="Avancer d'un jour"
La première équation est écrite, à toi la seconde.
:::

:::manipuler modele=fonction famille=affine m=0.4 p=3 x=0 x_min=-20 x_max=20 x_pas=1 y_min=-6 y_max=12 niveau=7 masquer=antecedent sans=formule ref=K07 kp=PROB-303.C6:var nom_x="x d'hier" nom_y="y prévu" titre="L'influence de x"
Déplace le $x$ d'hier, et lis la prévision de $y$.
--- apres ---
La pente, 0,4, est l'influence de $x$ sur $y$. Une droite plate voudrait dire : aucune.
:::

:::carte ref=K08/1 kp=PROB-303.C6:var titre="Le prix d'une série de plus"
Le compte monte bien plus vite que l'on ne croit.
:::

:::recap refs=P1,K03/2 kp=PROB-303.C6:var titre="Prévoir avec un VAR"
:::

## Aider à prévoir {#S3}

:::carte ref=K09 kp=PROB-303.C6:granger lire=def-granger titre="Le sens exact"
Chaque mot compte.
:::

:::classer ref=K10 kp=PROB-303.C6:granger titre="Lire les flèches"
Cherche qui apparaît dans l'équation de l'autre.
:::

:::piege ref=K11 kp=PROB-303.C6:granger confiance=oui titre="Glaces et noyades"
La prévision marche vraiment, chaque été.
--- apres ---
Avant de croire à une cause, on cherche une troisième variable qui mènerait les deux.
:::

:::carte ref=K12/1 kp=PROB-303.C6:granger titre="Combien gagne-t-on ?"
On compare deux prévisions de la même série.
:::

:::carte ref=K13 kp=PROB-303.C6:granger titre="Le passé et l'avenir"
Deux erreurs, deux histoires.
:::

:::recap refs=P2,K12/2 kp=PROB-303.C6:granger titre="Erreur gagnée"
:::

## Le test {#S4}

:::carte ref=K16 kp=PROB-303.C6:tester lire=met-granger titre="Cinq étapes"
Deux prévisions, puis une comparaison.
:::

:::estompe ref=K14 kp=PROB-303.C6:tester montrer=0 titre="Le gain vaut-il son prix ?"
**L'idée** : ce que chaque coefficient apporte, comparé au bruit qui reste.
--- etape but="Le gain" ---
$(120 - 100) \div 2 = 10$.
--- etape but="Le bruit" ---
$100 \div 50 = 2$.
--- etape but="Le rapport" ---
$10 \div 2 = 5$.
:::

:::carte ref=K15/1 kp=PROB-303.C6:tester titre="La statistique F"
La même que pour une régression ordinaire.
:::

:::piege ref=K17 kp=PROB-303.C6:tester confiance=oui titre="Rien trouvé"
Encore une phrase qui va trop loin.
--- apres ---
On écrit : « nous n'avons pas trouvé d'aide à la prévision, avec ces retards et ces données ».
:::

:::predire ref=K18 kp=PROB-303.C6:tester titre="Directement sur les prix ?"
Souviens-toi des deux courbes jumelles.
--- apres ---
D'abord stationnaire, ensuite le test. Cet ordre vaut pour tout ce module.
:::

:::recap refs=P3,K15/2 kp=PROB-303.C6:tester titre="Calculer F"
:::

## Suivre un choc {#S5}

:::estompe ref=K19 kp=PROB-303.C6:choc montrer=0 titre="La vague se propage"
**L'idée** : chaque jour, $x$ pousse $y$, et tous deux s'essoufflent.
--- etape but="Un jour après" ---
$0{,}4 \times 10 = 4$, et $x$ tombe à 5.
--- etape but="Deux jours après" ---
$0{,}4 \times 5 + 0{,}5 \times 4 = 4$, et $x$ tombe à 2,5.
--- etape but="Trois jours après" ---
$0{,}4 \times 2{,}5 + 0{,}5 \times 4 = 3$.
:::

:::carte ref=K22/1 kp=PROB-303.C6:choc lire=prop-choc titre="L'effet en tout"
Une somme infinie qui donne un nombre fini.
:::

:::classer ref=K20 kp=PROB-303.C6:choc titre="Que devient le choc ?"
Compare à 1.
:::

:::carte ref=K21/1 kp=PROB-303.C6:choc titre="Deux séries qui se soutiennent"
Chacune oublie, mais l'autre lui rappelle.
:::

:::recap refs=P4,K21/2 kp=PROB-303.C6:choc titre="Durée d'un choc"
:::

## Rester prudent {#S6}

:::predire ref=K26 kp=PROB-303.C6:usage titre="La grande et la petite"
Ce décalage existe, on l'observe souvent.
--- apres ---
Une avance dit parfois seulement qui est échangé le plus souvent.
:::

:::carte ref=K25/1 kp=PROB-303.C6:usage titre="Dans toutes les directions"
Chaque flèche est un test de plus.
:::

:::piege ref=K24 kp=PROB-303.C6:usage confiance=oui titre="Un passé très bien expliqué"
Compte les coefficients avant de répondre.
--- apres ---
Commence petit : deux ou trois séries, un ou deux retards.
:::

:::carte ref=K27 kp=PROB-303.C6:usage titre="Deux secondes d'avance"
Vrai et utile sont deux choses différentes.
:::

:::recap refs=P5,K25/2 kp=PROB-303.C6:usage titre="Fausses flèches"
:::

## Comme un quant {#S7}

:::carte ref=K23/1 kp=PROB-303.C6:choc titre="Deux chemins"
Le choc peut attendre avant, ou après le passage.
:::

:::piege ref=K29 kp=PROB-303.C6:choc confiance=oui titre="Choquer une seule série"
Sur le papier, c'est facile.
--- apres ---
Un graphique de réponse à un choc cache toujours une hypothèse d'ordre. Demande laquelle.
:::

:::carte ref=K30 kp=PROB-303.C6:usage titre="La laisse oubliée"
Le chapitre 4 et celui-ci se rejoignent.
:::

:::carte ref=K28 kp=PROB-303.C6:usage titre="La question de l'entretien"
Pense au coq.
:::

:::recap refs=K23/2,K08/2 kp=PROB-303.C6:choc titre="Chemins et coefficients"
:::
