## Un quai, deux navires {#S1}

:::mission ref=K01 kp=PROB-201.C4:region retour=S6 titre="Faut-il un second quai ?"
Le quai est neuf, il coûte cher, et la capitaine se plaint des files d'attente. Le comptable veut un chiffre avant de signer.
--- apres ---
Deux hasards se dessinent dans un carré, et une question devient une surface. La bande autour de la diagonale vaut $\frac{7}{16}$ : assez pour agacer la capitaine, pas assez pour convaincre le comptable.
:::

:::manipuler modele=frequence famille=piece p=0.4375 graine=2 n=0 n_min=0 n_max=1000 n_pas=50 nom_a="attente" nom_b="pas d'attente" experience="journées à deux cargos" masquer=probabilite ref=K02 kp=PROB-201.C4:region confiance=oui titre="Mille journées au port"
Parie d'abord sur la part des jours où un cargo attend. Puis lance.
--- apres ---
Ni $25$ %, ni $50$ %. Pour trouver le nombre exact, il faut voir les deux heures **en même temps**.
:::

## Le hasard sur une feuille {#S2}

:::predire ref=K03 kp=PROB-201.C4:carte confiance=oui titre="Avant midi, tous les deux"
Place l'heure du premier cargo en bas, celle du second sur le côté. Une journée devient un point dans un carré.
--- apres ---
Un quart de la surface, un quart des journées. Quand aucun point n'est préféré, une probabilité est une **aire sur une aire**.
:::

:::carte ref=K04/1 kp=PROB-201.C4:carte lire=def-couple titre="Le mot : densité d'un couple"
Un **couple** $(X \,; Y)$ a une densité $f(x \,; y)$, positive, de volume total $1$. La probabilité d'une région est le volume au-dessus d'elle :
$$P((X \,; Y) \in A) = \int\!\!\!\int_A f(x \,; y)\,\mathrm{d}x\,\mathrm{d}y$$
Densité constante : l'aire suffit.
:::

:::exemple ref=K05 kp=PROB-201.C4:carte pourquoi_apres=1 titre="Quand la surface ne suffit plus"
Densité $x + y$ sur le carré de côté $1$ jour. Probabilité que les deux arrivent dans la première moitié ?
--- etape but="Regarder où la densité est haute" ---
Elle vaut $0$ en bas à gauche, et $2$ en haut à droite.
--- etape but="Additionner en y, à x fixé" ---
$\int_0^{1/2}(x + y)\,\mathrm{d}y = \frac{x}{2} + \frac18$.
--- etape but="Additionner en x" ---
$\int_0^{1/2}\left(\frac{x}{2} + \frac18\right)\mathrm{d}x = \frac{1}{16} + \frac{1}{16} = \frac18$.
:::

:::classer ref=K06 kp=PROB-201.C4:region figure=regions titre="Une phrase, une région"
Quatre carrés, quatre zones colorées. Prends un point au hasard dans la zone, et vérifie si la phrase est vraie pour lui.
--- apres ---
Le réflexe : tracer la **frontière**, puis tester **un** point. C'est tout ce qu'il faut pour écrire les bornes.
:::

:::estompe ref=K07 kp=PROB-201.C4:region montrer=0 figure=bande titre="La bande du port"
**L'idée** : la bande est compliquée, les deux coins sont simples. On enlève les coins.
--- etape but="Mesurer un coin" ---
Il commence à $6$ h et finit à $24$ h : côté $18$.
--- etape but="Enlever les deux" ---
$1 - \frac{18 \times 18}{24 \times 24} = 1 - \frac{9}{16} = \frac{7}{16}$.
:::

:::piege ref=K09 kp=PROB-201.C4:region confiance=oui titre="Presque trois jours sur quatre ?"
Un stagiaire annonce $71{,}9$ % à la capitaine, ravie.
--- apres ---
Deux ordres d'arrivée, deux coins. Dès qu'une phrase dit « l'un des deux », demande-toi si tu as compté **les deux sens**.
:::

:::estompe ref=K08 kp=PROB-201.C4:region montrer=0 titre="Des bornes qui bougent"
**L'idée** : fixer $x$, regarder jusqu'où $y$ peut monter, puis faire varier $x$.
--- etape but="La frontière" ---
$x + y < 1$ veut dire $y < 1 - x$.
--- etape but="Additionner dans l'ordre" ---
$\int_0^{1 - x}(x + y)\,\mathrm{d}y = \frac{1 - x^2}{2}$, puis $\int_0^1 \frac{1 - x^2}{2}\,\mathrm{d}x = \frac13$.
:::

:::python kp=PROB-201.C4:region titre="Dix mille journées sans calcul"
```python
from random import random, seed
seed(2)
attentes = 0
for jour in range(10000):
    x = 24 * random()
    y = 24 * random()
    if abs(x - y) < 6:
        attentes = attentes + 1
print(attentes / 10000)
```
```sortie
0.4433
```
--- apres ---
Tout près de $0{,}4375$. Remplace la condition par `x + y < 24`, ou par ce que tu veux : une simulation vérifie n'importe quelle région en cinq lignes.
:::

:::recap refs=P1 titre="Sans regarder"
:::

## Effacer une variable {#S3}

:::predire ref=K10 kp=PROB-201.C4:marginale confiance=oui titre="L'ombre d'un triangle"
On éclaire le triangle par la droite, et on regarde son ombre sur l'axe vertical.
--- apres ---
Une densité constante sur un triangle ne donne pas des lois constantes. Il faut mesurer chaque **tranche**.
:::

:::estompe ref=K11 kp=PROB-201.C4:marginale montrer=0 figure=tranches titre="Tranche par tranche"
**L'idée** : pour la loi de $X$, additionner sur une verticale. Pour celle de $Y$, sur une horizontale.
--- etape but="La verticale en x" ---
Longueur $x$, densité $2$ : $f_X(x) = 2x$.
--- etape but="L'horizontale en y" ---
Longueur $1 - y$, densité $2$ : $f_Y(y) = 2(1 - y)$.
--- etape but="Utiliser la loi de Y" ---
$P\left(Y < \frac12\right) = \left[2y - y^2\right]_0^{1/2} = \frac34$.
:::

:::carte ref=K12 kp=PROB-201.C4:marginale lire=def-marginale titre="Le mot : loi marginale"
La densité de $X$ seule s'appelle sa densité **marginale** :
$$f_X(x) = \int_{-\infty}^{+\infty} f(x \,; y)\,\mathrm{d}y$$
On intègre la variable qu'on veut **effacer**.
:::

:::piege ref=K13 kp=PROB-201.C4:marginale confiance=oui titre="Le contrôle de dix secondes"
Les bornes du carré, sur un triangle : l'erreur la plus fréquente du chapitre.
--- apres ---
Après chaque marginale, calcule son aire. Si ce n'est pas $1$, les bornes sont fausses.
:::

:::recap refs=P2,K04/2 titre="Sans regarder"
:::

## Se renseigner sur l'autre {#S4}

:::classer ref=K14 kp=PROB-201.C4:independance figure=domaines titre="L'un renseigne-t-il sur l'autre ?"
Imagine qu'on te souffle la valeur de $X$. Est-ce que cela change ce que tu penses de $Y$ ?
--- apres ---
**Deux** contrôles, toujours : le domaine est un rectangle, et la densité se sépare en un produit.
:::

:::carte ref=K15/1 kp=PROB-201.C4:independance lire=def-independance titre="Le mot : indépendantes"
$X$ et $Y$ sont **indépendantes** si, partout,
$$f(x \,; y) = f_X(x) \times f_Y(y).$$
Alors $P(X \in A \text{ et } Y \in B) = P(X \in A) \times P(Y \in B)$, et rien de ce qu'on apprend sur l'une ne change l'autre.
:::

:::piege ref=K16 kp=PROB-201.C4:independance confiance=oui titre="Un produit trompeur"
$8xy$ a tout l'air d'un produit. Reprends le triangle du dessin précédent.
--- apres ---
Chacun est possible, jamais ensemble. Un seul cas de ce genre suffit à prouver la **dépendance**.
:::

:::carte ref=K17 kp=PROB-201.C4:marginales-seules figure=deux-ports titre="Mêmes fiches, deux mondes"
Le comptable connaît la loi de chaque cargo, séparément. Il pense tout savoir. Voici deux ports qui ont exactement les mêmes fiches.
--- apres ---
La loi du couple donne les marginales. L'inverse est faux : deux fiches ne disent rien du **lien**.
:::

:::pont ref=K18 kp=PROB-201.C4:marginales-seules domaine=finance titre="Deux faillites le même jour"
Un fonds détient les dettes de deux entreprises. L'analyste connaît le risque de chacune.
--- apres ---
Tomber **ensemble** est un risque à part, qui n'est écrit dans aucune des deux fiches. Le multiplier « comme si c'était indépendant » le fait presque toujours paraître trop petit.
:::

:::recap refs=P3,K15/2 titre="Sans regarder"
:::

## Le premier, le dernier, le total {#S5}

:::predire ref=K19 kp=PROB-201.C4:extremes confiance=oui titre="Le premier de la journée"
La capitaine veut savoir à quelle heure se lever.
--- apres ---
$8$ h, pas midi. Choisir **le premier**, ce n'est pas choisir un cargo : c'est regarder les deux. Le premier et le dernier se partagent les $24$ h : $8$ h et $16$ h.
:::

:::estompe ref=K20 kp=PROB-201.C4:extremes montrer=0 titre="Le plus grand des deux"
**L'idée** : « le plus grand est sous $t$ » veut dire « tous sont sous $t$ ».
--- etape but="Traduire en « tous »" ---
$P(M \leq t) = t \times t = t^2$.
--- etape but="Passer à la moyenne" ---
$E(M) = \int_0^1 (1 - t^2)\,\mathrm{d}t = \frac23$, soit $16$ h.
--- etape but="Passer à quatre cargos" ---
$P(M \leq t) = t^4$, donc $24 \times \left(1 - \frac15\right) = 19{,}2$ h.
:::

:::carte ref=K21/1 kp=PROB-201.C4:extremes lire=prop-extremes titre="Tous sous t, tous au-dessus"
Pour $n$ variables indépendantes de même répartition $F$ :
$$P(\max \leq t) = F(t)^n \qquad P(\min > t) = (1 - F(t))^n$$
Le maximum se lit avec « tous sous », le minimum avec « tous au-dessus ».
:::

:::predire ref=K22 kp=PROB-201.C4:somme titre="Le total de deux hasards"
Deux cargaisons, un seul entrepôt. La capitaine regarde le **total**.
--- apres ---
Comme deux dés : $7$ sort bien plus souvent que $2$. Le total préfère le milieu.
:::

:::estompe ref=K23 kp=PROB-201.C4:somme montrer=0 figure=total titre="L'entrepôt déborde"
**L'idée** : « même total » est une droite penchée. Au-dessus de $x + y = 1{,}5$, ça déborde.
--- etape but="Mesurer le coin" ---
Sur le bord $x = 1$, $y$ va de $0{,}5$ à $1$ : côté $0{,}5$.
--- etape but="Son aire" ---
$\frac{0{,}5 \times 0{,}5}{2} = 0{,}125$.
:::

:::carte ref=K24/1 kp=PROB-201.C4:somme lire=prop-somme titre="La loi du total : un triangle"
Pour deux uniformes indépendantes sur $[0 \,; 1]$ et $s \leq 1$ : $P(X + Y \leq s) = \frac{s^2}{2}$. En dérivant, la densité vaut $s$ : elle monte jusqu'à $1$, puis redescend jusqu'à $2$.
:::

:::carte ref=K25/1 kp=PROB-201.C4:somme lire=prop-esperance-somme titre="La moyenne d'un total"
La **loi** d'un total dépend du lien entre les deux. Sa **moyenne**, non :
$$E(X + Y) = E(X) + E(Y)$$
C'est ce qui rend tant de calculs faciles.
:::

:::manipuler modele=secante f="100*(1-(1-x/24)^2)" a=6 a_min=0 a_max=12 a_pas=0.5 h=1 h_crans=0.5,1 x_min=0 x_max=24 nom_x="déchargement (h)" nom_y="attente" unite_y=% sans=derivee,formule ref=K26 kp=PROB-201.C4:region titre="À partir de quand payer ?"
Les cargos grossissent, les déchargements s'allongent. Déplace le point, et cherche la durée qui fait changer d'avis le comptable.
--- apres ---
À $7$ h, tout tient encore. Une demi-heure de plus, et le second quai est signé. Une bonne réponse dit aussi **quand elle changera**.
:::

:::recap refs=P4,P5,K21/2,K24/2 titre="Sans regarder"
:::

## Comme un quant {#S6}

:::carte ref=K32 kp=PROB-201.C4:region confiance=oui titre="À toi : la ligne fausse"
Un candidat explique la bande du port. Il est sûr de lui jusqu'au bout. Un peu trop.
:::

:::carte ref=K29 kp=PROB-201.C4:extremes titre="À toi : deux guichets"
**Par où attaquer** : que faut-il pour que **personne** n'ait fini à l'instant $t$ ?
:::

:::carte ref=K30 kp=PROB-201.C4:region titre="À toi : moins de la moitié"
**Dessine** le carré avant de parler. Deux droites suffisent, et il y a deux ordres.
:::

:::carte ref=K28 kp=PROB-201.C4:region titre="À toi : une équation au hasard"
**Par où attaquer** : la condition sur le discriminant est une région du carré, sous une courbe.
:::

:::carte ref=K27 kp=PROB-201.C4:region titre="À toi : la tige et le triangle"
**Nomme** les deux points. **Encadre**. **Dessine** la région. **Contrôle** les deux ordres.
:::

:::carte ref=K31 kp=PROB-201.C4:extremes titre="À toi : les records du port"
**Par où attaquer** : ne cherche pas la loi du nombre de records. Additionne des moyennes.
:::
