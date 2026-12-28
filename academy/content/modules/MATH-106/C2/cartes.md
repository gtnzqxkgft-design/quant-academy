## Additionner sans fin {#S1}

:::mission ref=K01 kp=MATH-106.C2:terme-nul retour=S6 figure=pile titre="Au-dessus du vide"
L'atelier prépare le décor d'une exposition : un escalier de planches qui s'avance dans le vide. Ni colle, ni clou. La cheffe d'atelier veut savoir jusqu'où il peut aller. Réponds au jugé. (L'atelier et ses commandes sont fictifs.)
--- apres ---
Garde ton pari, tu retrouveras cette pile. Avant, il faut régler une question plus gênante : que veut dire « additionner sans fin » ?
:::

:::predire ref=K02 kp=MATH-106.C2:somme-partielle titre="L'enseigne têtue"
L'apprenti teste l'enseigne de l'entrée. Il allume, il éteint, il allume… et ne s'arrête plus.
--- apres ---
Avec un nombre fini de termes, on groupe comme on veut. Sans fin, deux façons de grouper donnent deux réponses. Il faut une règle qui dise quand un total existe, et lequel.
:::

:::carte ref=K03 kp=MATH-106.C2:somme-partielle lire=def-serie titre="S'arrêter, puis regarder"
On s'arrête au rang $N$ : la **somme partielle** $S_N$ additionne tous les termes jusqu'au rang $N$ **inclus**. Puis on fait grandir $N$. Si $S_N$ tend vers un nombre $S$, la série **converge** et sa **somme** est $S$. Sinon, elle **diverge**. L'enseigne donne $1, 0, 1, 0, \dots$ : elle diverge.
:::

:::carte ref=K04 kp=MATH-106.C2:somme-partielle titre="Le signe qui raccourcit"
$\displaystyle\sum_{n=1}^{3} \dfrac{1}{n}$ se lit « somme des $\dfrac{1}{n}$, pour $n$ de $1$ à $3$ » : c'est $1 + \dfrac{1}{2} + \dfrac{1}{3}$. Pour une somme sans fin, on écrit $+\infty$ en haut. Et $\sum a_n$ tout court désigne la série.
:::

:::estompe ref=K05 kp=MATH-106.C2:somme-partielle montrer=1 titre="Un seul pot de dorure"
L'apprenti a un seul pot. Le jour $n$, il en utilise une part $\dfrac{1}{n(n+1)}$ : la moitié, puis un sixième, puis un douzième… Il compte travailler pour toujours.
--- etape but="Couper chaque terme en deux" ---
$\dfrac{1}{n(n+1)} = \dfrac{1}{n} - \dfrac{1}{n+1}$. Vérifie avec $n = 1$ : $\dfrac{1}{2} = 1 - \dfrac{1}{2}$.
--- etape but="Additionner jusqu'au jour N" ---
Chaque $-\dfrac{1}{n+1}$ est annulé par le terme suivant. Il reste $S_N = 1 - \dfrac{1}{N+1}$.
--- etape but="Faire grandir N" ---
$\dfrac{1}{N+1}$ tend vers $0$ : $S_N$ tend vers $1$. Un pot, pour toujours.
:::

:::piege ref=K06 kp=MATH-106.C2:somme-partielle confiance=oui titre="Le total, ou ce qu'on ajoute ?"
--- apres ---
Si le total $S_n$ se fixe, ce qu'on ajoute, $a_n = S_n - S_{n-1}$, tend vers $0$. C'est vrai pour **toute** série qui converge. Et dans l'autre sens ? Garde la question : la pile de planches y répondra.
:::

:::recap refs=P1,K04/2 titre="Sans regarder"
:::

## Multiplier toujours par le même nombre {#S2}

:::predire ref=K07 kp=MATH-106.C2:geometrique titre="Deux vitres devant l'affiche"
La cheffe protège une affiche avec deux vitres, l'une devant l'autre. Chacune laisse passer $90$ % de la lumière et renvoie les $10$ % restants. Elle calcule $0{,}9 \times 0{,}9$ et note : $81$ %.
--- apres ---
La lumière renvoyée fait des aller-retour entre les vitres, et à chaque passage un peu s'échappe du bon côté. Combien en tout ? Il faut additionner une infinité de miettes.
:::

:::estompe ref=K08 kp=MATH-106.C2:geometrique montrer=1 titre="La formule, poussée à l'infini"
Chaque miette est la précédente multipliée par un même nombre $q$, la **raison**. C'est une série **géométrique**.
--- etape but="Repartir de la somme finie" ---
Tu connais déjà : $S_N = 1 + q + \dots + q^N = \dfrac{1 - q^{N+1}}{1 - q}$, pour $q \neq 1$.
--- etape but="Regarder ce qui bouge" ---
Seul $q^{N+1}$ dépend de $N$. Si $-1 < q < 1$, il tend vers $0$.
--- etape but="Conclure" ---
$1 + q + q^2 + \dots = \dfrac{1}{1 - q}$. Avec un premier terme $a$ : $\dfrac{a}{1 - q}$.
:::

:::pont ref=K09 kp=MATH-106.C2:geometrique domaine=physique figure=vitres titre="Suis la lumière"
$0{,}9 \times 0{,}9 = 0{,}81$ passe tout de suite. Un aller-retour entre les vitres garde $0{,}1 \times 0{,}1 = 0{,}01$ de la lumière. Puis encore un, et encore un…
--- apres ---
Ici, les reflets n'ajoutent presque rien. Mais remplace les vitres par deux miroirs qui ne laissent passer que $1$ % chacun : le même calcul donne cinquante fois plus que le seul passage direct.
:::

:::exemple ref=K10 kp=MATH-106.C2:geometrique pourquoi_apres=2 titre="Le chariot qui hésite"
Un chariot de décor avance de $12$ m, recule de $6$ m, avance de $3$ m, recule de $1{,}5$ m… Où finit-il ?
--- etape but="Lire le premier terme et la raison" ---
$a = 12$. On passe de $12$ à $-6$ : $q = -\dfrac{1}{2}$.
--- etape but="Vérifier la condition" ---
$-1 < -\dfrac{1}{2} < 1$ : la série converge.
--- etape but="Appliquer" ---
$\dfrac{12}{1 - \left(-\frac{1}{2}\right)} = \dfrac{12}{1{,}5} = 8$ m.
--- etape but="Contrôler" ---
Positions : $12$ ; $6$ ; $9$ ; $7{,}5$ ; $8{,}25$. Elles serrent bien $8$.
:::

:::carte ref=K11 kp=MATH-106.C2:geometrique lire=prop-geometrique titre="À toi : elle ne commence pas à zéro"
Pour $-1 < q < 1$, une série géométrique vaut $\dfrac{\text{premier terme}}{1 - q}$. « Premier terme » veut dire : le premier que tu additionnes vraiment. Regarde sous le $\Sigma$.
:::

:::manipuler modele=limite u="5 - 5*0.8^n" limite=5 epsilon=1 epsilon_crans=0.1,0.5,1 rang=1 rang_min=1 rang_max=30 rang_pas=1 n_max=40 y_min=0 y_max=6 unite_y=m ref=K12 kp=MATH-106.C2:geometrique titre="La guirlande qui n'en finit pas"
Premier morceau : $1$ m. Chaque morceau mesure $80$ % du précédent. Un point donne la longueur après $n$ morceaux ; la bande est la marge acceptée. Règle la marge d'abord.
--- apres ---
Après $11$ morceaux, le suivant fait moins de $9$ cm. Pourtant il manque encore $43$ cm : **tous** les suivants comptent. C'est le **reste**, vrai moins gardé : $\dfrac{\text{premier terme oublié}}{1 - q}$. Ici, cinq fois le prochain morceau.
:::

:::piege ref=K13 kp=MATH-106.C2:geometrique confiance=oui titre="Que des plus, et un total négatif"
--- apres ---
Une formule sans sa condition est un piège. Si $q$ n'est pas entre $-1$ et $1$, la série diverge (sauf si $a = 0$). Regarde $q$ **avant** de calculer.
:::

:::pont ref=K14 kp=MATH-106.C2:geometrique domaine=finance titre="Un euro qui tourne en ville"
L'exposition attire des visiteurs. L'un d'eux dépense $1$ € chez un commerçant. Supposons que chacun redépense en ville $80$ % de ce qu'il reçoit, et garde le reste. (Modèle simplifié, nombres fictifs.)
--- apres ---
C'est l'argument de toutes les villes qui financent un festival. Demande toujours le $q$ : si chacun ne redépense que $50$ % sur place, le total tombe à $2$ €.
:::

:::recap refs=P2,K11/2 titre="Sans regarder"
:::

## Des morceaux qui fondent, un total qui monte {#S3}

:::predire ref=K15 kp=MATH-106.C2:terme-nul titre="Un cheveu de plus"
Retour à la pile. « À la centième planche, on ne voit même plus le débord, dit le menuisier. C'est fini, elle n'avancera plus. »
--- apres ---
Chaque débord est minuscule, mais ils sont neuf cents. Et avec dix mille planches ? Un million ? Le menuisier dit que ça finira par s'arrêter. Vérifions.
:::

:::estompe ref=K16 kp=MATH-106.C2:terme-nul montrer=1 titre="Des paquets qui ne maigrissent pas"
Le débord est la moitié de $1 + \dfrac{1}{2} + \dfrac{1}{3} + \dfrac{1}{4} + \dots$, la série **harmonique**. Fais des paquets.
--- etape but="Le premier paquet" ---
$\dfrac{1}{3} + \dfrac{1}{4}$ dépasse $\dfrac{1}{4} + \dfrac{1}{4} = \dfrac{1}{2}$.
--- etape but="Doubler la longueur des paquets" ---
De $\dfrac{1}{5}$ à $\dfrac{1}{8}$, puis de $\dfrac{1}{9}$ à $\dfrac{1}{16}$ : chaque paquet vaut encore au moins $\dfrac{1}{2}$.
--- etape but="Conclure" ---
On ajoute $\dfrac{1}{2}$ autant de fois qu'on veut. Le total dépasse n'importe quel nombre : la série diverge.
:::

:::manipuler modele=fonction famille=logarithme k=0.5 x_min=0 x_max=410 niveau=2 niveau_min=1.5 niveau_max=3 niveau_pas=0.5 nom_x="planches empilées" nom_y="débord garanti" ref=K18 kp=MATH-106.C2:terme-nul titre="Le prix d'une longueur de plus"
Aucune limite, donc. Mais à quel prix ? L'aire sous $\dfrac{1}{x}$ garantit qu'avec $n$ planches, la pile dépasse de plus de $\dfrac{1}{2}\ln n$ longueurs. Change le niveau et lis le nombre de planches.
--- apres ---
Pas de plafond, mais une lenteur extrême : dix longueurs demanderaient environ $272$ millions de planches. Le menuisier avait tort sur le principe, et raison sur le chantier.
:::

:::python kp=MATH-106.C2:terme-nul titre="Compter les planches"
```python
pile = 0
for n in range(1, 5):
    pile = pile + 1 / (2 * n)
    print(n, pile > 1)
```
```sortie
1 False
2 False
3 False
4 True
```
--- apres ---
Quatre planches suffisent pour dépasser d'une longueur : la planche du haut est **tout entière** au-dessus du vide. Écris `pile > 2` et laisse tourner plus longtemps : `True` arrive à la planche $31$. Pour trois longueurs, à la planche $227$.
:::

:::classer ref=K17 kp=MATH-106.C2:terme-nul titre="Un test à sens unique"
Si les termes ne tendent **pas** vers $0$, la série diverge. S'ils tendent vers $0$, on n'a rien prouvé : la série du pot de dorure converge, celle de la pile diverge.
:::

:::predire ref=K19 kp=MATH-106.C2:riemann figure=frise titre="La frise sans fin"
Des carrés dorés de côté $1$ m, $\dfrac{1}{2}$ m, $\dfrac{1}{3}$ m, $\dfrac{1}{4}$ m… côte à côte, sans fin. La frise est infiniment longue : tu viens de le prouver.
--- apres ---
Une longueur infinie, une aire finie. Les $\dfrac{1}{n^2}$ fondent assez vite, les $\dfrac{1}{n}$ non. Où passe la frontière ? Une courbe va le dire.
:::

:::estompe ref=K20 kp=MATH-106.C2:riemann figure=barres montrer=1 titre="Des barres sous une courbe"
Dessine chaque carré comme une barre de largeur $1$ et de hauteur $\dfrac{1}{n^2}$ : même aire, mais tout s'aligne.
--- etape but="Loger les barres" ---
La courbe $\dfrac{1}{x^2}$ descend et touche le coin droit de chaque barre. Dès la deuxième, les barres tiennent dessous.
--- etape but="Borner le total" ---
$S_N$ est au plus $1$ (première barre) plus $1$ (toute l'aire sous la courbe depuis $1$).
--- etape but="Conclure" ---
$S_N$ monte et reste sous $2$ : la série converge. Après le rang $N$, il manque au plus $\dfrac{1}{N}$.
:::

:::carte ref=K21 kp=MATH-106.C2:riemann lire=prop-riemann titre="La frontière est à 1"
Le même dessin marche pour chaque puissance : la série $\sum \dfrac{1}{n^p}$ a le même sort que l'aire sous $\dfrac{1}{x^p}$. Elle **converge si $p > 1$**, elle **diverge si $p \leq 1$**. À $1$ tout juste, c'est l'harmonique : du mauvais côté.
:::

:::recap refs=P3,K03/2 titre="Sans regarder"
:::

## Comparer à une série connue {#S4}

:::predire ref=K22 kp=MATH-106.C2:comparaison titre="La scie mange un peu"
Le menuisier rogne les carrés de la frise : leur aire passe de $\dfrac{1}{n^2}$ à $\dfrac{1}{n^2 + 1}$. Cette fois rien ne s'efface, et aucune formule simple ne donne le total.
--- apres ---
Pas besoin de calculer un total pour savoir qu'il est fini : il suffit de le coincer sous un autre. C'est l'idée la plus utile du chapitre.
:::

:::carte ref=K23 kp=MATH-106.C2:comparaison lire=prop-comparaison titre="Deux phrases, et un raccourci"
Termes **positifs**, avec $a_n \leq b_n$. La grande converge ? La petite aussi. La petite diverge ? La grande aussi. Raccourci : si $\dfrac{a_n}{b_n}$ tend vers un nombre **strictement positif**, les deux séries ont le même sort. Garde donc le plus gros morceau, en haut et en bas.
:::

:::piege ref=K24 kp=MATH-106.C2:comparaison confiance=oui titre="Plus petite que l'infini"
--- apres ---
Être sous un total infini n'apprend rien : un total fini y tient, et un autre total infini, deux fois plus lent, y tient aussi. Pour prouver qu'une série converge, passe **sous** une série qui converge. Pour prouver qu'elle diverge, passe **au-dessus** d'une série qui diverge.
:::

:::estompe ref=K25 kp=MATH-106.C2:comparaison montrer=1 titre="Prouver une divergence"
Que fait $\displaystyle\sum \dfrac{1}{\sqrt{n} + 1}$ ?
--- etape but="Deviner" ---
Pour $n$ très grand, le $+1$ ne pèse rien : elle ressemble à $\dfrac{1}{\sqrt{n}}$, d'exposant $0{,}5$. Elle doit diverger.
--- etape but="Passer au-dessus" ---
$\sqrt{n} + 1 \leq 2\sqrt{n}$, donc $\dfrac{1}{\sqrt{n} + 1} \geq \dfrac{1}{2\sqrt{n}}$.
--- etape but="Conclure" ---
$\sum \dfrac{1}{2\sqrt{n}}$ diverge et la nôtre est au-dessus : elle diverge.
:::

:::classer ref=K26 kp=MATH-106.C2:comparaison titre="Quatre commandes à trier"
L'atelier n'accepte que les décors dont le total est fini. Trie, sans rien additionner.
:::

:::carte ref=K27 kp=MATH-106.C2:comparaison lire=prop-absolue titre="Quand les signes se mélangent"
La comparaison veut des termes positifs. Sinon, regarde $\sum \lvert a_n \rvert$, sans les signes. Si elle converge, on dit que $\sum a_n$ converge **absolument**, et alors elle converge. Exemple : $\sum \dfrac{(-1)^n}{n^2}$. Voici pourquoi, en désordre.
:::

## Le quotient décide {#S5}

:::predire ref=K28 kp=MATH-106.C2:dalembert titre="La sculpture qui se multiplie"
Un artiste part d'un bloc de $1$ kg. À l'étape $n$, chaque pièce de l'étape précédente reçoit $10$ copies, $n$ fois plus légères qu'elle. On garde tout. La cheffe regarde le plancher : « Ça va s'effondrer. »
--- apres ---
Le sommet est aux étapes $9$ et $10$ : $2\,756$ kg chacune. L'étape $20$ n'ajoute plus que $41$ kg, l'étape $30$ moins de $4$ grammes. Le début ment. Ce qui décide, c'est par combien on multiplie d'une étape à la suivante.
:::

:::carte ref=K29 kp=MATH-106.C2:dalembert lire=prop-dalembert titre="La règle de d'Alembert"
Termes non nuls. Cherche la limite $L$ de $\left\lvert \dfrac{a_{n+1}}{a_n} \right\rvert$. Si $L < 1$, la série converge. Si $L > 1$, elle diverge. Si $L = 1$, la règle **se tait**. Elle sert surtout quand tu vois des puissances $q^n$, ou $n! = n \times \dots \times 1$.
:::

:::estompe ref=K30 kp=MATH-106.C2:dalembert montrer=1 titre="Pourquoi ça marche"
Reprends la sculpture. L'idée : à partir d'une étape, elle fond plus vite qu'une série géométrique.
--- etape but="Écrire le quotient" ---
$\dfrac{a_{n+1}}{a_n} = \dfrac{10}{n+1}$, qui tend vers $0$.
--- etape but="Attendre qu'il soit petit" ---
Dès $n = 19$, il est au plus $\dfrac{1}{2}$.
--- etape but="Glisser sous une géométrique" ---
Après l'étape $19$, les poids sont sous $\dfrac{a_{19}}{2}$, $\dfrac{a_{19}}{4}$, $\dfrac{a_{19}}{8}$… : une géométrique, donc un total fini.
:::

:::classer ref=K31 kp=MATH-106.C2:dalembert titre="Que dit d'Alembert ?"
Attention à la question : on te demande ce que dit **cette règle**, pas ce que tu sais par ailleurs.
:::

:::piege ref=K32 kp=MATH-106.C2:dalembert confiance=oui titre="Un tiers de quoi ?"
--- apres ---
$L$ est une vitesse de fonte, pas un total. La règle dit **si** la série s'arrête, pas **où**. La formule géométrique, elle, demande un quotient égal à $q$ à **chaque** rang.
:::

:::recap refs=P4,P5,K29/2 titre="Sans regarder"
:::

## Comme un quant {#S6}

:::pont ref=K33 kp=MATH-106.C2:terme-nul domaine=finance titre="Le contrat qui paie sans limite"
Un vendeur te promet un total infini, et chaque mot est vrai. C'est justement ce qui doit t'alerter. (Exemple fictif.)
:::

:::pont ref=K34 kp=MATH-106.C2:terme-nul domaine=info titre="La dernière figurine"
Tu l'as vécu : au début, chaque boîte est une nouveauté. À la fin, rien que des doublons. Combien coûte une collection complète ?
:::

:::carte ref=K35 kp=MATH-106.C2:comparaison titre="Sans les neuf"
La somme harmonique est infinie. On en retire un peu. Que reste-t-il ?
:::

:::carte ref=K36 kp=MATH-106.C2:riemann titre="Un exposant plus grand que 1, vraiment ?"
La règle dit : « converge si l'exposant dépasse $1$ ». Voici de quoi la prendre en défaut.
:::

:::carte ref=K37 kp=MATH-106.C2:terme-nul titre="Le bon de commande"
La cheffe a compris qu'il n'y avait pas de limite. Elle en veut plus, et elle veut un chiffre.
:::
