## Choisir une cuve {#S1}

:::mission ref=K01 kp=MATH-207.C4:sommes retour=S6 titre="Une fuite à contenir"
Exemple inventé. Tu dois louer une cuve avant la nuit. Entre deux relevés, personne ne regarde le débit.
--- apres ---
Quelques relevés et le sens de variation suffisent à **garantir** un volume. Le calcul du dessus protège, celui du dessous dit combien on a pu surestimer. Des relevés plus serrés rapprochent les deux.
:::

:::predire ref=K02 kp=MATH-207.C4:sommes titre="Couper plus fin"
Dessine une courbe qui monte, un rectangle qui la couvre, puis coupe-le en deux.
--- apres ---
En dessous, c'est l'inverse : la somme monte ou reste sur place. Les deux sommes se rapprochent, ou gardent leur écart.
:::

## Au-dessus, en dessous {#S2}

:::carte ref=K03/1 kp=MATH-207.C4:sommes lire=def-sommes titre="Couvrir la courbe"
Un rectangle par morceau, assez haut pour couvrir la courbe.
:::

:::exemple ref=K04/3 kp=MATH-207.C4:sommes pourquoi_apres=1 titre="Deux rectangles sur une parabole"
La fonction $x^2$ entre 0 et 4.
--- etape but="Les morceaux" ---
$[0\,;\,2]$ et $[2\,;\,4]$, de largeur 2.
--- etape but="Les hauteurs" ---
La fonction monte : $2^2 = 4$, puis $4^2 = 16$.
--- etape but="Les aires" ---
$2 \times 4 + 2 \times 16 = 40$.
:::

:::estompe ref=K05 kp=MATH-207.C4:sommes montrer=0 titre="Une courbe qui descend"
**L'idée** : cherche d'abord le sens de variation, puis le bon bout de chaque morceau.
--- etape but="Le dessus" ---
Valeurs de gauche : $12 + 6 + 4 = 22$.
--- etape but="Le dessous" ---
Valeurs de droite : $6 + 4 + 3 = 13$.
--- etape but="L'écart" ---
$22 - 13 = 9$.
:::

:::piege ref=K06 kp=MATH-207.C4:sommes confiance=oui titre="Regarder les bouts"
Trace la courbe avant de répondre.
--- apres ---
Regarder les bouts ne marche que si la fonction monte, ou descend, sur tout le morceau. Sinon, il faut chercher à l'intérieur.
:::

:::carte ref=K07/1 kp=MATH-207.C4:sommes lire=prop-raff titre="Un point de plus"
Un seul coup de ciseaux dans un grand rectangle.
:::

:::carte ref=K08 kp=MATH-207.C4:sommes titre="Laisser la boucle additionner"
Un tour de boucle, un rectangle.
:::

:::recap refs=P1,K04/1 kp=MATH-207.C4:sommes titre="Deux sommes"
:::

## Quand les deux se rejoignent {#S3}

:::predire ref=K10 kp=MATH-207.C4:integrabilite titre="Une fonction en poussière"
Entre deux nombres différents, il y a un rationnel et un irrationnel.
--- apres ---
Aucun découpage ne rapproche ces deux sommes. Cette fonction est bornée, et pourtant on ne peut pas lui donner d'aire avec des rectangles.
:::

:::carte ref=K11 kp=MATH-207.C4:integrabilite lire=prop-ordre titre="Deux découpages sans rapport"
Les points de $P$ et de $Q$ n'ont rien en commun. Il faut un intermédiaire.
:::

:::estompe ref=K16 kp=MATH-207.C4:integrabilite montrer=0 titre="Coincer un nombre"
**L'idée** : si l'écart devient aussi petit que l'on veut, il ne reste de place que pour un nombre.
--- etape but="L'écart" ---
$\frac{8}{n} + \frac{8}{n} = \frac{16}{n}$, soit 0,16 pour 100 morceaux.
--- etape but="Assez de morceaux" ---
$\frac{16}{n} \leq 0{,}01$ dès que $n \geq 1\,600$.
--- etape but="La conclusion" ---
Un seul nombre reste entre toutes les sommes.
:::

:::carte ref=K13 kp=MATH-207.C4:integrabilite lire=def-integ titre="Retirer une hypothèse"
La définition demande une fonction bornée. Voici ce qui arrive sans cela.
:::

:::manipuler ref=K09 kp=MATH-207.C4:integrabilite modele=fonction famille=affine m=0.8 p=0 x=60 x_min=0 x_max=60 x_pas=5 y_min=0 y_max=48 niveau=12 nom_x="minutes entre relevés" nom_y="écart en litres" sans=formule masquer=antecedent titre="Relever plus souvent"
Rapproche les relevés, et regarde l'écart diminuer.
--- apres ---
Deux fois plus de relevés, deux fois moins d'écart. Pour une fonction qui monte ou descend sans changer de sens, l'écart suit la largeur des morceaux.
:::

:::carte ref=K12/1 kp=MATH-207.C4:integrabilite lire=prop-mono titre="Empiler les écarts"
Fais glisser tous les petits rectangles d'écart dans une même colonne.
:::

:::carte ref=K14/1 kp=MATH-207.C4:integrabilite titre="Un seul point rebelle"
La fonction est nulle, à un point près. Ce point change-t-il l'aire ?
:::

:::recap refs=P2,K12/2 kp=MATH-207.C4:integrabilite titre="Mesurer l'écart"
:::

## Continue, donc intégrable {#S4}

:::carte ref=K18/1 kp=MATH-207.C4:continue titre="Répartir l'écart"
On fixe l'écart total, puis on cherche ce que chaque morceau a le droit de faire.
:::

:::estompe ref=K19 kp=MATH-207.C4:continue montrer=0 titre="De l'écart au nombre de morceaux"
**L'idée** : on part du but, et l'on remonte jusqu'au découpage.
--- etape but="Par morceau" ---
$0{,}9 \div 3 = 0{,}3$.
--- etape but="La largeur" ---
$0{,}3 \div 6 = 0{,}05$.
--- etape but="Le nombre" ---
$3 \div 0{,}05 = 60$.
:::

:::carte ref=K17 kp=MATH-207.C4:continue lire=prop-continue titre="La preuve générale"
Le même chemin que pour la parabole, sans nombres.
:::

:::predire ref=K21 kp=MATH-207.C4:continue titre="Sans le bord gauche"
Relis chaque étape de la preuve en pensant à cette courbe.
--- apres ---
Le segment fermé sert ici : il donne la continuité uniforme. Sans lui, la preuve s'arrête, et pour cette fonction les sommes du dessus sont infinies.
:::

:::carte ref=K20/1 kp=MATH-207.C4:continue titre="Une garantie chiffrée"
La fonction n'est pas donnée. Tu connais seulement une borne sur ses variations.
:::

:::carte ref=K23 kp=MATH-207.C4:continue titre="Chercher le bon découpage"
Le programme ajoute un morceau tant que la garantie ne suffit pas.
:::

:::recap refs=P3,K20/2 kp=MATH-207.C4:continue titre="Écart permis"
:::

## L'aire qui avance {#S5}

:::predire ref=K24 kp=MATH-207.C4:fondamental titre="Une cuve qui se remplit"
Le débit est une hauteur, le volume est une aire.
--- apres ---
Dériver l'aire redonne la hauteur, là où celle-ci est continue. Ce lien évite de calculer des sommes de rectangles.
:::

:::estompe ref=K26 kp=MATH-207.C4:fondamental montrer=0 titre="Une bande très fine"
**L'idée** : une bande d'aire est coincée entre un rectangle du dessous et un rectangle du dessus.
--- etape but="Le bas" ---
$2^2 = 4$.
--- etape but="Le haut" ---
$2{,}1^2 = 4{,}41$.
--- etape but="La limite" ---
Les deux bornes se rejoignent en $f(2)$.
:::

:::carte ref=K27 kp=MATH-207.C4:fondamental lire=prop-calcul titre="Pourquoi une primitive suffit"
Une primitive de $f$ est une fonction dont la dérivée est $f$. Il y en a plusieurs.
:::

:::carte ref=K25/1 kp=MATH-207.C4:fondamental titre="Une aire sans rectangles"
Le théorème remplace toutes les sommes par une soustraction.
:::

:::piege ref=K28 kp=MATH-207.C4:fondamental confiance=oui titre="Retirer la continuité"
Calcule $F$ avant 1, puis après 1.
--- apres ---
L'intégrale adoucit : d'un saut, elle fait un angle. Pour obtenir une dérivée, il faut la continuité de $f$ au point étudié.
:::

:::recap refs=P4,K25/2 kp=MATH-207.C4:fondamental titre="Primitive et aire"
:::

## Comme en entretien {#S6}

:::carte ref=K29 kp=MATH-207.C4:sommes titre="Retour à la cuve"
On a relevé le débit deux fois plus souvent. Une cuve plus petite suffit-elle ?
:::

:::carte ref=K15 kp=MATH-207.C4:integrabilite titre="La ligne à refuser"
Une preuve à relire.
:::

:::piege ref=K22 kp=MATH-207.C4:continue confiance=oui titre="La question à l'envers"
Avant de répondre, essaie une fonction très simple.
--- apres ---
Devant une réciproque, cherche d'abord un contre-exemple. Un seul suffit pour répondre.
:::

:::carte ref=K30/1 kp=MATH-207.C4:fondamental titre="Une borne qui accélère"
Ici, la borne du haut n'est pas $x$.
:::

:::recap refs=K30/2,K25/3 kp=MATH-207.C4:fondamental titre="Dériver et intégrer"
:::
