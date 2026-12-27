## La pente, un prix par unité {#S1}

:::presentation
Une droite est la fonction la plus simple, et la plus utilisée en finance. Combien le portefeuille gagne-t-il quand l'indice monte d'un point ? Combien l'option gagne-t-elle quand l'action gagne un euro ? À chaque fois, la réponse est une pente. Même quand la vraie courbe est tordue, un quant la remplace par une droite sur un petit intervalle, et il calcule. Ce chapitre va vite sur l'équation d'une droite, que tu connais, et s'arrête sur ce qu'on en fait : trouver un taux qui n'est affiché nulle part, comparer deux offres, annuler le risque d'une position.
:::

:::objectifs
- Calculer une pente, donner son unité, interpréter son signe.
- Reconnaître une fonction affine dans un tableau, et écrire l'équation d'une droite passant par deux points.
- Interpoler entre deux valeurs connues, et savoir quand il ne faut pas prolonger.
- Trouver où deux droites se coupent, et lire l'exposition d'un portefeuille comme une pente.
:::

Tous les taux, prix, options et portefeuilles de ce chapitre sont des exemples fictifs. Rien ici n'est un conseil d'investissement.

:::definition id=def-pente titre="Pente"
La **pente** d'une droite est la variation de $y$ divisée par la variation de $x$ entre deux de ses points :
$$m = \dfrac{y_2 - y_1}{x_2 - x_1}.$$
Elle dit de combien $y$ change quand $x$ avance de $1$. Son unité est celle de $y$ par unité de $x$ : des euros par heure, des tonnes par heure, des euros par point d'indice.
:::

:::exemple titre="Une pente négative"
Exemple fictif. Il reste $18$ tonnes de carburant après $1$ h de vol, $11$ tonnes après $3$ h. Quelle est la pente, et que dit-elle ?

--- solution ---

1. $\dfrac{11 - 18}{3 - 1} = \dfrac{-7}{2} = -3{,}5$ tonnes par heure.
2. Le signe moins dit que la quantité diminue. L'ordre des points ne compte pas : $\dfrac{18 - 11}{1 - 3} = -3{,}5$ aussi.
3. Ce qui compte, c'est de garder le **même** ordre en haut et en bas.
:::

:::definition id=def-affine titre="Fonction affine"
Une fonction **affine** s'écrit $f(x) = mx + p$. Le nombre $m$ est la pente, $p$ est l'**ordonnée à l'origine** : la hauteur en $x = 0$. Si $p = 0$, la fonction est dite linéaire, et $y$ est proportionnel à $x$.
:::

:::propriete id=prop-affine titre="La pente ne dépend pas des points choisis"
Pour une fonction affine $f(x) = mx + p$, le quotient $\dfrac{f(x_2) - f(x_1)}{x_2 - x_1}$ vaut $m$ pour tous les nombres $x_1 \neq x_2$. À l'inverse, si ce quotient change d'un couple de points à l'autre, la fonction n'est pas affine.
:::

:::demonstration de=prop-affine
**Idée.** La partie fixe $p$ disparaît dans une différence.

1. $f(x_2) - f(x_1) = (mx_2 + p) - (mx_1 + p) = mx_2 - mx_1$ : $p$ s'annule.
2. On factorise : $f(x_2) - f(x_1) = m(x_2 - x_1)$.
3. On divise par $x_2 - x_1$, qui n'est pas nul : il reste $m$.
:::

:::attention
Affine ne veut pas dire proportionnel. Un abonnement fixe plus un prix par heure est affine : doubler les heures ne double pas la facture. Et dans un tableau, vérifie les pas : « $+4$, puis $+4$ » n'est régulier que si $x$ avance chaque fois du même nombre.
:::

:::exemple titre="La pente d'une option"
Exemple fictif. Quand une action passe de $80$ à $83$ €, une option sur cette action passe de $4{,}10$ à $5{,}90$ €. De combien l'option bouge-t-elle, à peu près, pour un euro de l'action ?

--- solution ---

1. $\dfrac{5{,}90 - 4{,}10}{83 - 80} = \dfrac{1{,}8}{3} = 0{,}6$ € par euro.
2. L'option suit l'action, mais amortie : elle prend $60$ % du mouvement. Les praticiens appellent cette pente le **delta** de l'option.
3. « À peu près », parce que la vraie courbe du prix n'est pas une droite. Sur un petit intervalle, la différence est faible.
:::

:::point id=P1 type=nombre reponse="-1.5"
Une droite passe par les points $(-3 ; 8)$ et $(5 ; -4)$. Quelle est sa pente ?
:::

## Une droite par deux points {#S2}

:::propriete id=prop-equation titre="L'équation de la droite par deux points"
Par deux points $(x_1 ; y_1)$ et $(x_2 ; y_2)$, avec $x_1 \neq x_2$, passe une seule droite d'équation $y = mx + p$. On a $m = \dfrac{y_2 - y_1}{x_2 - x_1}$ et $p = y_1 - m x_1$.
:::

:::demonstration de=prop-equation
**Idée.** Deux points donnent deux conditions ; il y a deux inconnues, $m$ et $p$.

1. La pente est forcée par la propriété précédente : une seule valeur de $m$ convient.
2. Le premier point est sur la droite : $y_1 = mx_1 + p$, donc $p = y_1 - mx_1$. Une seule valeur de $p$ convient.
3. Cette droite passe aussi par le second point : $mx_2 + y_1 - mx_1 = y_1 + m(x_2 - x_1) = y_1 + (y_2 - y_1) = y_2$.
:::

:::exemple titre="De deux points à l'équation"
Trouve l'équation de la droite qui passe par $(-2 ; 9)$ et $(4 ; -3)$.

--- solution ---

1. Pente : $\dfrac{-3 - 9}{4 - (-2)} = \dfrac{-12}{6} = -2$.
2. Avec le premier point : $9 = -2 \times (-2) + p$, donc $p = 9 - 4 = 5$.
3. L'équation est $y = -2x + 5$. Contrôle avec l'**autre** point : $-2 \times 4 + 5 = -3$. Contrôler avec le premier ne prouverait rien, puisqu'il a servi à trouver $p$.
:::

:::attention
$p$ n'est pas la hauteur du premier point, sauf si ce point est en $x = 0$. Le nombre $9$ de l'exemple est la hauteur en $x = -2$.
:::

Trois usages, une seule méthode. Un **capteur** est étalonné avec deux mesures connues ; ensuite, sa tension donne la température. Le prix d'une **obligation** baisse quand le taux du marché monte : sur un petit intervalle, on le remplace par une droite de pente négative. Enfin, une **régression linéaire** cherche les nombres $m$ et $p$ de la droite qui passe au plus près d'un nuage de points ; l'écart entre une valeur réelle et la valeur prévue s'appelle un **résidu**.

:::point id=P2 type=expression reponse="-2x + 11" forme=reduite variables="x"
Une droite passe par les points $(2 ; 7)$ et $(6 ; -1)$. Donne son équation : tape seulement l'expression à droite du signe égal, réduite, en fonction de $x$.
:::

## Entre deux points {#S3}

Les marchés ne cotent que quelques durées. Entre deux d'entre elles, il faut construire la valeur manquante.

:::propriete id=prop-interpolation titre="Interpolation linéaire"
On connaît $y_1$ en $x_1$ et $y_2$ en $x_2$. Si $y$ varie régulièrement entre les deux, alors, pour $x$ entre $x_1$ et $x_2$,
$$y = y_1 + (x - x_1) \times \dfrac{y_2 - y_1}{x_2 - x_1}.$$
C'est aussi une moyenne pondérée : $y = (1 - w) y_1 + w y_2$, où $w = \dfrac{x - x_1}{x_2 - x_1}$ est la part du chemin déjà parcourue.
:::

:::demonstration de=prop-interpolation
**Idée.** Partir du premier point et avancer à vitesse constante.

1. La droite a pour pente $m = \dfrac{y_2 - y_1}{x_2 - x_1}$. En avançant de $x - x_1$, la hauteur change de $m(x - x_1)$ : c'est la première formule.
2. On remplace $m$ : $y = y_1 + \dfrac{x - x_1}{x_2 - x_1} (y_2 - y_1) = y_1 + w(y_2 - y_1)$.
3. On développe : $y = (1 - w) y_1 + w y_2$. En $x_1$, $w = 0$ ; en $x_2$, $w = 1$ ; plus $x$ est proche d'un point, plus ce point pèse.
:::

:::finance sans_donnees="exemple fictif : courbe des taux"
Exemple fictif. La **courbe des taux** donne le taux d'un prêt selon sa durée. On connaît $2{,}6$ % à $3$ ans et $3{,}4$ % à $7$ ans. Pour $4$ ans, on a parcouru $\dfrac{4 - 3}{7 - 3} = 0{,}25$ du chemin : le taux est $0{,}75 \times 2{,}6 + 0{,}25 \times 3{,}4 = 1{,}95 + 0{,}85 = 2{,}8$ %. Un écart de $0{,}01$ point de pourcentage s'appelle un **point de base** : de $2{,}6$ % à $2{,}8$ %, il y a $20$ points de base.
:::

:::python
```python
def interpole(x, x1, y1, x2, y2):
    pente = (y2 - y1) / (x2 - x1)
    return y1 + (x - x1) * pente


print(round(interpole(2.5, 2, 1.8, 5, 3.0), 2))
```
```sortie
2.0
```
:::

On interpole aussi à l'envers. Si un modèle donne le prix d'une option pour deux volatilités, et si le marché affiche un prix entre les deux, on cherche la volatilité qui donne ce prix : c'est la **volatilité implicite**. Le prix est connu, l'hypothèse est l'inconnue.

:::attention
Interpoler n'est pas prolonger. Avec $2{,}4$ % à un an et $2{,}8$ % à deux ans, la droite donne $2{,}4 + 29 \times 0{,}4 = 14$ % à trente ans. Le calcul est juste, l'hypothèse est absurde. Entre deux points connus, l'erreur reste contenue ; au-delà, elle grandit avec la distance.
:::

:::point id=P3 type=nombre reponse="3.5" unite="ans"
Exemple fictif. Un prêt coûte $3{,}1$ % sur $2$ ans et $3{,}9$ % sur $6$ ans. En supposant une variation régulière, pour quelle durée, en années, le taux est-il de $3{,}4$ % ?
:::

## Deux droites se croisent, plusieurs positions s'ajoutent {#S4}

:::propriete id=prop-croisement titre="Deux droites : se croiser ou non"
Les droites $y = mx + p$ et $y = m'x + p'$ se coupent en un seul point si $m \neq m'$ ; son abscisse vérifie $mx + p = m'x + p'$, donc $x = \dfrac{p' - p}{m - m'}$. Si $m = m'$, elles sont parallèles : elles ne se coupent jamais, ou elles sont confondues.
:::

:::demonstration de=prop-croisement
**Idée.** Au point commun, les deux hauteurs sont égales.

1. $mx + p = m'x + p'$ équivaut à $(m - m')x = p' - p$.
2. Si $m \neq m'$, on divise par $m - m'$ : une seule solution.
3. Si $m = m'$, il reste $0 = p' - p$ : vrai pour tout $x$ si $p = p'$, jamais sinon.
:::

:::exemple titre="Louer ou acheter"
Exemple fictif. Louer un serveur coûte $2$ € par heure. L'acheter coûte $900$ €, puis $0{,}20$ € par heure. À partir de combien d'heures vaut-il mieux acheter ?

--- solution ---

1. Louer : $2x$. Acheter : $900 + 0{,}2x$.
2. Égalité : $2x = 900 + 0{,}2x$, donc $1{,}8x = 900$ et $x = 500$ h.
3. Avant $500$ h, louer est moins cher : pas de coût fixe. Après, acheter gagne : la droite la moins pentue finit toujours en dessous.
:::

La même idée sert à lire un portefeuille. Détenir $n$ titres achetés au prix $a$, c'est gagner $n(S - a)$ quand le cours est $S$ : une fonction affine de $S$, dont la pente est $n$. **Vendre à découvert** (*short*), c'est emprunter des titres, les vendre, puis les racheter pour les rendre : on gagne si le cours baisse. C'est la même formule avec $n$ négatif.

:::propriete id=prop-exposition titre="Les pentes s'ajoutent"
Le gain d'un portefeuille formé de plusieurs positions affines sur une même action est une fonction affine du cours. Sa pente, appelée **exposition**, est la somme des pentes de chaque position, comptées avec leur signe.
:::

:::demonstration de=prop-exposition
**Idée.** La somme de deux fonctions affines est affine.

1. Deux positions ont pour gains $m_1 S + p_1$ et $m_2 S + p_2$.
2. Leur somme est $(m_1 + m_2) S + (p_1 + p_2)$ : une fonction affine, de pente $m_1 + m_2$.
3. On recommence en ajoutant une position à la fois.
:::

:::exemple titre="Se couvrir, c'est annuler la pente"
Exemple fictif. Tu détiens $50$ options, chacune de pente $0{,}4$. Combien d'actions faut-il vendre pour que ton gain ne dépende plus du cours ?

--- solution ---

1. Pente des options : $50 \times 0{,}4 = 20$ € par euro.
2. Une action vendue à découvert a une pente de $-1$. Il en faut $20$.
3. Pente totale : $20 - 20 = 0$. Si l'action perd $2$ €, les options perdent environ $40$ € et les actions vendues gagnent $40$ €. Cela s'appelle une **couverture** (*hedge*). Elle ne tient que tant que la pente de l'option ne change pas : il faut la refaire souvent.
:::

Le rendement d'un fonds se lit de la même façon face à celui de son indice : la pente s'appelle le **bêta** du fonds, l'ordonnée à l'origine son **alpha**. Un bêta de $1{,}2$ veut dire que le fonds amplifie de $20$ % les mouvements de l'indice. L'alpha est ce qu'il gagne quand l'indice ne bouge pas ; deux jours ne suffisent pas à le mesurer, il faut des centaines de points et des statistiques.

:::point id=P4 type=nombre reponse="3"
Les droites $y = 3x - 4$ et $y = -x + 8$ se coupent en un point. Quelle est la valeur de $x$ en ce point ?
:::

## Comme un quant {#S5}

Trois réflexes reviennent dans presque toutes les questions d'entretien sur les droites :

- regarder **l'écart** entre deux quantités qui bougent, au lieu de les suivre toutes les deux ;
- traduire « ne dépend plus de » par « **pente nulle** » ;
- voir une moyenne pondérée comme une **balance** : les distances d'un côté compensent celles de l'autre.

:::exemple titre="Le lièvre et l'ordre d'achat"
Exemple fictif. Un robot envoie $40$ ordres par minute depuis $9$ h. Un second, plus rapide, démarre à $9$ h $10$ et en envoie $60$ par minute. À quelle heure ont-ils envoyé le même nombre d'ordres ?

--- solution ---

1. **Comment y penser.** Ne suis pas les deux compteurs : suis leur écart.
2. À $9$ h $10$, le premier a $40 \times 10 = 400$ ordres d'avance.
3. Le second reprend $60 - 40 = 20$ ordres par minute : il lui faut $\dfrac{400}{20} = 20$ minutes. Réponse : $9$ h $30$.
4. Contrôle : $40 \times 30 = 1\,200$ et $60 \times 20 = 1\,200$.
:::

:::resume
- Pente : $m = \dfrac{y_2 - y_1}{x_2 - x_1}$, avec une unité et un signe. Même pente entre tous les points : la fonction est affine.
- Équation : trouve $m$ avec les deux points, puis $p$ avec l'un, et contrôle avec l'autre.
- Interpoler : pars du premier point et avance de la pente. Le plus proche pèse le plus. Prolonger n'est pas interpoler.
- Croisement : égale les deux expressions. Pentes égales, pas de croisement. Une solution impossible dans la situation veut dire « jamais ».
- Exposition : la pente du gain selon le cours. Les titres vendus comptent en négatif, les pentes s'ajoutent, et se couvrir, c'est ramener la somme à zéro.
:::

:::references
- [openstax-college-algebra] couvre : les fonctions affines, la pente et les systèmes de deux droites ; en anglais.
- [openstax-finance] couvre : les taux, les obligations et la mesure du risque d'un portefeuille face à son marché ; en anglais.
- [hull-options] couvre : la pente du prix d'une option, la couverture et l'arbre à une étape ; en anglais.
:::
