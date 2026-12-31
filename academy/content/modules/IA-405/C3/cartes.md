## Le panneau sur la route {#S1}

:::mission ref=K01 kp=IA-405.C3:surprise retour=S2 titre="Le panneau sur la route"
Quelqu'un t'attend. Tu lui as donné une heure d'arrivée, et la file de voitures ralentit.
--- apres ---
**Une prévision peut se corriger avec une autre prévision.** Le temps vécu, plus le temps annoncé, donne une cible. L'écart avec l'ancienne prévision suffit pour apprendre, sans attendre l'arrivée et sans connaître les règles de la circulation.
:::

:::predire ref=K02 kp=IA-405.C3:essais titre="Le couloir de droite"
Personne ne lui a donné le plan du bâtiment.
--- apres ---
**Une table ne se corrige que là où l'on passe.** Une mauvaise note de départ peut donc durer très longtemps, sans qu'aucun calcul soit faux.
:::

## Se corriger par la surprise {#S2}

:::exemple ref=K03/3 kp=IA-405.C3:surprise pourquoi_apres=1 titre="Moins bien que prévu"
Tu prévoyais 12. Tu reçois 3, la suite est estimée à 10, le facteur vaut 0,8.
--- etape but="La cible" ---
$3 + 0{,}8 \times 10 = 11$.
--- etape but="La surprise" ---
$11 - 12 = -1$. Le gain est positif, et pourtant la surprise est négative : tu attendais un peu mieux.
:::

:::carte ref=K04 kp=IA-405.C3:surprise titre="Une part de l'écart"
Une seule observation peut être un coup de chance. On ne la croit qu'en partie.
:::

:::carte ref=K05 kp=IA-405.C3:surprise titre="Sans attendre la fin"
Cinq gestes, répétés à chaque pas.
:::

:::carte ref=K06 kp=IA-405.C3:surprise lire=def-surprise titre="La correction, en code"
Trois nombres entrent, une nouvelle prévision sort.
:::

:::classer ref=K07 kp=IA-405.C3:surprise titre="La porte et la friandise"
Une porte s'ouvre. Il y a parfois une friandise derrière.
:::

:::piege ref=K08 kp=IA-405.C3:surprise confiance=oui titre="« Le signal du plaisir »"
La phrase se lit souvent. Compare-la à l'expérience.
--- apres ---
Ces neurones **causent**-ils l'apprentissage ? C'est une autre question. Schultz lui-même a reconnu que la plupart des données montraient une corrélation, pas une cause.
:::

:::recap refs=P1,K03/1 kp=IA-405.C3:surprise titre="La surprise"
:::

## Une valeur par action {#S3}

:::predire ref=K09 kp=IA-405.C3:table titre="Deux rues sans panneau"
Il faut tourner, à gauche ou à droite.
--- apres ---
**On note une valeur par action et par endroit.** C'est la table Q : une ligne par état, une colonne par action. Pour choisir, on lit la plus grande valeur de la ligne. Aucun plan n'est nécessaire.
:::

:::exemple ref=K10/3 kp=IA-405.C3:table pourquoi_apres=1 titre="Une case se corrige"
La case vaut 2. Gain 3. À l'arrivée : 5 et 10. Facteur 0,8, pas 0,1.
--- etape but="La cible, avec la meilleure action" ---
$3 + 0{,}8 \times 10 = 11$.
--- etape but="La surprise" ---
$11 - 2 = 9$.
--- etape but="La nouvelle case" ---
$2 + 0{,}1 \times 9 = 2{,}9$. Une seule case de la table a changé.
:::

:::estompe ref=K12 kp=IA-405.C3:table montrer=0 titre="Cinq mises à jour"
**L'idée** : suis le gain, qui remonte vers le départ.
--- etape but="A, premier passage" ---
Que sait la case de B à ce moment-là ?
--- etape but="B, premier passage" ---
La sortie n'a pas de suite.
--- etape but="A, deuxième passage" ---
B a changé entre-temps.
--- etape but="B, deuxième passage" ---
L'écart est plus petit qu'avant.
--- etape but="A, troisième passage" ---
Pars de la dernière valeur de A.
:::

:::carte ref=K11 kp=IA-405.C3:table lire=def-table titre="La table, en code"
Deux endroits, deux actions, quatre cases.
:::

:::carte ref=K13 kp=IA-405.C3:table titre="Le couloir, autant de fois que tu veux"
Le calcul fait à la main, confié à une boucle.
:::

:::piege ref=K14 kp=IA-405.C3:table confiance=oui titre="Il va attendre"
Le tirage au sort a parlé, et ce n'est pas le meilleur choix.
--- apres ---
Une autre méthode met dans la cible l'action **réellement faite**. Elle mesure alors la conduite avec son hasard. Près d'un danger, elle devient plus prudente. Les deux répondent à deux questions différentes.
:::

:::carte ref=K15 kp=IA-405.C3:table titre="La taille du cahier"
Une ligne par situation possible du plateau.
:::

:::recap refs=P2,K10/1 kp=IA-405.C3:table titre="La table"
:::

## De combien corriger {#S4}

:::predire ref=K16 kp=IA-405.C3:rythme titre="Croire chaque essai"
Le robot fait entièrement confiance à ce qu'il vient de voir.
--- apres ---
**Le pas règle la mémoire.** À 1, la case oublie tout. Près de 0, elle bouge à peine. Entre les deux, on choisit combien d'essais passés comptent encore.
:::

:::manipuler ref=K17 kp=IA-405.C3:rythme modele=fonction famille=exponentielle u0=80 taux=-0.5 x=0 x_min=0 x_max=8 x_pas=1 y_min=0 y_max=80 niveau=10 nom_x="corrections" nom_y="erreur restante" sans=formule masquer=antecedent titre="Ce qui reste de l'erreur"
Avance d'une correction à la fois. Quand l'erreur touche-t-elle la ligne ?
--- apres ---
**Chaque correction retire une part de ce qui reste.** Avec un pas $\alpha$ et une cible fixe, il reste $(1 - \alpha)^n$ de l'erreur après $n$ corrections.
:::

:::exemple ref=K18/3 kp=IA-405.C3:rythme pourquoi_apres=2 titre="Des pas qui rétrécissent"
Gains : 2, 8, 11. Pas : 1, 1/2, 1/3.
--- etape but="Premier gain" ---
La case saute sur 2.
--- etape but="Deuxième gain" ---
$2 + (8 - 2)/2 = 5$ : la moyenne de 2 et 8.
--- etape but="Troisième gain" ---
$5 + (11 - 5)/3 = 7$ : la moyenne des trois. Chaque gain pèse autant que les autres.
:::

:::carte ref=K20 kp=IA-405.C3:rythme lire=prop-moyenne titre="Une moyenne sans mémoire"
La liste peut être très longue : on ne garde que deux nombres.
:::

:::estompe ref=K19 kp=IA-405.C3:rythme montrer=0 titre="La preuve, pas à pas"
**L'idée** : suivre la pire erreur de la table.
--- etape but="Le maximum" ---
Il ne peut pas aggraver la pire erreur.
--- etape but="La cible" ---
Le gain observé est exact.
--- etape but="Encore un tour" ---
Le même raisonnement, à partir de la nouvelle erreur.
--- etape but="La limite de la preuve" ---
Quelle hypothèse a servi ?
:::

:::piege ref=K21 kp=IA-405.C3:rythme confiance=oui titre="Des pas trop pressés de rétrécir"
Chaque correction va dans le bon sens. Est-ce suffisant ?
--- apres ---
**Il faut des pas dont la somme est infinie**, sinon la case peut s'arrêter en route. Et il faut que la somme de leurs carrés soit finie, pour que le bruit s'éteigne. $1/n$ remplit les deux conditions.
:::

:::recap refs=P3,K18/1 kp=IA-405.C3:rythme titre="Le pas"
:::

## Continuer d'essayer {#S5}

:::exemple ref=K22/3 kp=IA-405.C3:essais pourquoi_apres=1 titre="La part des mal notées"
2 000 passages, 0,1 de hasard, 4 actions.
--- etape but="Les tours au hasard" ---
$2\,000 \times 0{,}1 = 200$.
--- etape but="Pour une seule action" ---
$200 / 4 = 50$. Voilà ce qui reste pour découvrir qu'une action mal notée était bonne.
:::

:::carte ref=K23 kp=IA-405.C3:essais titre="Tous les k tours"
Ici, pas de tirage : un calendrier d'essais, pour pouvoir vérifier.
:::

:::classer ref=K24 kp=IA-405.C3:essais titre="Trois tables malades"
Trois robots, trois tables fausses.
:::

:::carte ref=K25 kp=IA-405.C3:essais titre="La meilleure note est trop belle"
La cible prend un maximum. Regarde ce qu'il fait au bruit.
:::

:::piege ref=K26 kp=IA-405.C3:essais confiance=oui titre="« Un jeu sans aucune faute »"
Une version plus ancienne, après 300 000 parties, perdait 13 points en 51 parties contre des experts.
--- apres ---
Que montre le progrès ? **De 0,25 à 0,025 point perdu par partie.** L'ordre de grandeur est parlant, mais les adversaires et les matchs diffèrent, et 40 parties laissent une grande part au hasard des dés.
:::

:::recap refs=P4,K22/1 kp=IA-405.C3:essais titre="Les essais"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-405.C3:surprise titre="« Pourquoi si tôt ? »"
Elle dessine une longue partie au tableau, et pointe le milieu.
--- apres ---
En deux phrases : **« Je corrige dès que j'ai une meilleure estimation. Le prix est un biais au début, car cette estimation peut être fausse. »**
:::

:::predire ref=K28 kp=IA-405.C3:table titre="« Sans les règles ? »"
Il a écrit l'équation de Bellman, et entouré la moyenne.
--- apres ---
Montre la correspondance : **la moyenne sur les suites possibles devient une suite observée**, et le pas fait la moyenne au fil des essais.
:::

:::carte ref=K29 kp=IA-405.C3:rythme lire=prop-convergence titre="« C'est fini ? »"
La courbe est plate depuis ce matin.
:::

:::carte ref=K30 kp=IA-405.C3:essais titre="« Il joue mal »"
Le directeur a regardé une seule partie.
:::

:::recap refs=K10/2,K18/2 kp=IA-405.C3:table titre="Avant de partir"
:::
