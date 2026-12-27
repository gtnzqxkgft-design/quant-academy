## Une parabole a un seul sommet {#S1}

:::presentation
Presque toutes les questions de réglage en finance ont la même forme : augmenter un peu rapporte, augmenter trop coûte. Taille d'un ordre, effet de levier, part d'un actif risqué : le gain monte, atteint un sommet, puis redescend. La courbe la plus simple qui fait cela est la parabole. Ce chapitre te donne trois outils : trouver le sommet, trouver où la courbe s'annule, dire où elle est positive. Une seule idée les fournit tous les trois, compléter un carré, et tu vas la démontrer toi-même. À la fin, tu sauras pourquoi emprunter deux fois trop peut effacer tout le gain d'une bonne idée.
:::

:::objectifs
- Trouver le sommet d'un trinôme, dire si c'est un maximum ou un minimum, et l'utiliser pour régler un gain ou un coût.
- Mettre un trinôme sous forme canonique, et démontrer la formule du discriminant.
- Résoudre une équation du second degré, factoriser, utiliser la somme et le produit des racines.
- Donner le signe d'un trinôme, résoudre une inéquation, et factoriser un polynôme de degré 3 à partir d'une racine évidente.
:::

Tous les placements, profits et mesures de ce chapitre sont des exemples fictifs. Rien ici n'est un conseil d'investissement.

:::definition id=def-trinome titre="Trinôme du second degré"
Un **trinôme du second degré** s'écrit $f(x) = ax^2 + bx + c$, avec $a \neq 0$. Sa courbe est une **parabole**. Si $a > 0$, elle s'ouvre vers le haut et possède un minimum ; si $a < 0$, elle s'ouvre vers le bas et possède un maximum. Ce point extrême s'appelle le **sommet**.
:::

:::attention
Loin de $0$, c'est $ax^2$ qui décide, même si $a$ est petit. Avec $100x - x^2$, le premier terme gagne tant que $x < 100$ ; pour $x = 10\,000$, le second est cent fois plus gros.
:::

:::propriete id=prop-sommet titre="La place du sommet"
Le sommet de la parabole de $f(x) = ax^2 + bx + c$ est en $\alpha = -\dfrac{b}{2a}$. L'extremum vaut $\beta = f(\alpha)$. La courbe est symétrique par rapport à la droite verticale $x = \alpha$ : deux nombres à égale distance de $\alpha$ ont la même image.
:::

:::demonstration de=prop-sommet
**Idée.** S'éloigner de $\alpha$ d'une distance $h$, à droite ou à gauche, et regarder de combien la hauteur change.

1. $f(\alpha + h) = a(\alpha + h)^2 + b(\alpha + h) + c = f(\alpha) + (2a\alpha + b)h + ah^2$.
2. Avec $\alpha = -\dfrac{b}{2a}$, on a $2a\alpha + b = 0$ : il reste $f(\alpha + h) = f(\alpha) + ah^2$.
3. Remplacer $h$ par $-h$ ne change rien : la courbe est symétrique.
4. $ah^2$ a le signe de $a$ et ne vaut $0$ que pour $h = 0$ : $f(\alpha)$ est le minimum si $a > 0$, le maximum si $a < 0$.
:::

:::exemple titre="La meilleure recette"
Exemple fictif. Au prix de $x$ €, une boutique vend $120 - 4x$ objets par jour. Quel prix donne la plus grande recette, et combien vaut-elle ?

--- solution ---

1. Recette : $f(x) = x(120 - 4x) = -4x^2 + 120x$. Ici, $a = -4$ : il y a un maximum.
2. Sommet : $-\dfrac{120}{2 \times (-4)} = 15$ €.
3. $f(15) = 15 \times 60 = 900$ €. Deux réponses différentes : **où**, $15$ € ; **combien**, $900$ €.
4. Contrôle par symétrie : $f(14) = 14 \times 64 = 896$ et $f(16) = 16 \times 56 = 896$.
:::

:::finance sans_donnees="exemple fictif : mélange de deux actifs"
Exemple fictif. Deux placements varient sans lien entre eux ; leurs risques annuels sont de $20$ % et de $10$ %. Si $w$ est la part du plus risqué, on montrera plus tard que le carré du risque du mélange vaut $R(w) = 500w^2 - 200w + 100$. Le sommet est en $w = \dfrac{200}{1\,000} = 0{,}2$, et $R(0{,}2) = 20 - 40 + 100 = 80$. Le risque est $\sqrt{80} \approx 8{,}9$ % : **moins** que le placement prudent seul. Ajouter un peu d'un actif plus risqué a réduit le risque total, parce que les deux ne tombent pas ensemble. C'est l'idée de la diversification, et c'est un sommet de parabole.
:::

:::point id=P1 type=nombre reponse="9"
Quel est le maximum de la fonction $f(x) = -2x^2 + 8x + 1$ ?
:::

## Compléter le carré {#S2}

Dans $ax^2 + bx + c$, l'inconnue apparaît deux fois. C'est ce qui bloque. L'idée est de la faire tenir dans un seul carré.

:::definition id=def-canonique titre="Forme canonique"
La **forme canonique** d'un trinôme est $f(x) = a(x - \alpha)^2 + \beta$. On y lit le sommet sans calcul : il est en $x = \alpha$, et l'extremum vaut $\beta$.
:::

:::exemple titre="Compléter le carré, avec des nombres"
Mets $x^2 - 10x + 7$ sous forme canonique.

--- solution ---

1. La moitié de $-10$ est $-5$. On développe : $(x - 5)^2 = x^2 - 10x + 25$.
2. Ce carré apporte $25$ de trop, donc $x^2 - 10x = (x - 5)^2 - 25$.
3. $x^2 - 10x + 7 = (x - 5)^2 - 25 + 7 = (x - 5)^2 - 18$. Le minimum vaut $-18$, atteint en $x = 5$.
:::

:::exemple titre="Quand le coefficient n'est pas 1"
Mets $4x^2 + 24x + 5$ sous forme canonique.

--- solution ---

1. On met $4$ en facteur dans les deux premiers termes : $4(x^2 + 6x) + 5$.
2. $x^2 + 6x = (x + 3)^2 - 9$.
3. $4\left((x + 3)^2 - 9\right) + 5 = 4(x + 3)^2 - 36 + 5 = 4(x + 3)^2 - 31$. Le $9$ sort de la parenthèse multiplié par $4$.
:::

:::propriete id=prop-canonique titre="Forme canonique d'un trinôme"
Pour tout trinôme, avec $a \neq 0$,
$$ax^2 + bx + c = a\left(x + \dfrac{b}{2a}\right)^2 - \dfrac{b^2 - 4ac}{4a}.$$
:::

:::demonstration de=prop-canonique
**Idée.** Faire avec des lettres exactement les gestes de l'exemple.

1. On met $a$ en facteur dans les deux premiers termes : $a\left(x^2 + \dfrac{b}{a}x\right) + c$.
2. La moitié de $\dfrac{b}{a}$ est $\dfrac{b}{2a}$, dont le carré est $\dfrac{b^2}{4a^2}$. Donc $x^2 + \dfrac{b}{a}x = \left(x + \dfrac{b}{2a}\right)^2 - \dfrac{b^2}{4a^2}$.
3. On multiplie par $a$ : $f(x) = a\left(x + \dfrac{b}{2a}\right)^2 - \dfrac{b^2}{4a} + c$.
4. On réunit les deux derniers termes : $-\dfrac{b^2}{4a} + \dfrac{4ac}{4a} = -\dfrac{b^2 - 4ac}{4a}$.
:::

Le sommet permet déjà un calcul que tu feras toute ta vie de quant : les **moindres carrés**. Trois mesures d'une même grandeur donnent $2$, $5$ et $11$. Quel nombre $x$ les résume le mieux ? Si l'on veut que la somme des carrés des écarts soit la plus petite possible, on développe : $(x - 2)^2 + (x - 5)^2 + (x - 11)^2 = 3x^2 - 36x + 150$. Le sommet est en $\dfrac{36}{6} = 6$, la moyenne des trois mesures. Une régression fait la même chose avec une droite.

:::python
```python
def f(x):
    return 12 * x - x * x - 20


meilleur = 0
for x in range(0, 11):
    if f(x) > f(meilleur):
        meilleur = x
print(meilleur, f(meilleur))
```
```sortie
6 16
```
:::

Le programme essaie onze valeurs et garde la meilleure. Il trouve $6$, le vrai sommet, parce que ce sommet est un entier. S'il était en $6{,}4$, la boucle passerait à côté : elle ne voit que ce qu'elle essaie.

:::point id=P2 type=nombre reponse="-13"
On écrit $x^2 - 8x + 3 = (x - 4)^2 + \beta$. Que vaut $\beta$ ?
:::

## Le discriminant décide {#S3}

:::definition id=def-discriminant titre="Racines et discriminant"
Une **racine** d'un trinôme est une solution de $ax^2 + bx + c = 0$. Le **discriminant** est le nombre $\Delta = b^2 - 4ac$.
:::

:::propriete id=prop-racines titre="Le discriminant et les racines"
Pour l'équation $ax^2 + bx + c = 0$, avec $a \neq 0$ :

- si $\Delta < 0$, il n'y a aucune solution réelle ;
- si $\Delta = 0$, il y a une seule solution, $-\dfrac{b}{2a}$ ;
- si $\Delta > 0$, il y a deux solutions, $x_1 = \dfrac{-b - \sqrt{\Delta}}{2a}$ et $x_2 = \dfrac{-b + \sqrt{\Delta}}{2a}$, et le trinôme se factorise : $a(x - x_1)(x - x_2)$.
:::

:::demonstration de=prop-racines
**Idée.** Dans la forme canonique, l'inconnue n'apparaît qu'une fois : on peut l'isoler.

1. $ax^2 + bx + c = 0$ équivaut à $a\left(x + \dfrac{b}{2a}\right)^2 = \dfrac{\Delta}{4a}$, puis, en divisant par $a$, à $\left(x + \dfrac{b}{2a}\right)^2 = \dfrac{\Delta}{4a^2}$.
2. À droite, $4a^2 > 0$ : le signe est celui de $\Delta$. Si $\Delta < 0$, un carré serait négatif : impossible.
3. Si $\Delta = 0$, le carré est nul : $x = -\dfrac{b}{2a}$.
4. Si $\Delta > 0$, deux nombres ont ce carré : $x + \dfrac{b}{2a} = \dfrac{\sqrt{\Delta}}{2a}$ ou $x + \dfrac{b}{2a} = -\dfrac{\sqrt{\Delta}}{2a}$. On retire $\dfrac{b}{2a}$.
5. Dans ce cas, $f(x) = a\left(\left(x + \dfrac{b}{2a}\right)^2 - \dfrac{\Delta}{4a^2}\right)$ est une différence de deux carrés : elle se factorise en $a(x - x_1)(x - x_2)$.
:::

:::exemple titre="Résoudre et factoriser"
Résous $3x^2 + 5x - 2 = 0$, puis factorise le trinôme.

--- solution ---

1. $\Delta = 5^2 - 4 \times 3 \times (-2) = 25 + 24 = 49$. Il est positif : deux solutions.
2. $\sqrt{49} = 7$ : $x_1 = \dfrac{-5 - 7}{6} = -2$ et $x_2 = \dfrac{-5 + 7}{6} = \dfrac{1}{3}$.
3. $3x^2 + 5x - 2 = 3(x + 2)\left(x - \dfrac{1}{3}\right) = (x + 2)(3x - 1)$. Sans le facteur $3$, le produit commencerait par $x^2$.
:::

:::attention
Trois erreurs coûtent la plupart des points. Le signe de $-4ac$ quand $c$ est négatif : $\Delta$ devient plus grand. Le carré de $b$ quand $b$ est négatif : $(-6)^2 = 36$. Et la division par $2a$, qui porte sur **tout** le numérateur : $\dfrac{2 + 2\sqrt{5}}{2} = 1 + \sqrt{5}$.
:::

:::propriete id=prop-somme-produit titre="Somme et produit des racines"
Si $ax^2 + bx + c$ a deux racines $x_1$ et $x_2$, alors $x_1 + x_2 = -\dfrac{b}{a}$ et $x_1 x_2 = \dfrac{c}{a}$.
:::

:::demonstration de=prop-somme-produit
**Idée.** Développer la forme factorisée et comparer.

1. $a(x - x_1)(x - x_2) = ax^2 - a(x_1 + x_2)x + a x_1 x_2$.
2. C'est le même trinôme que $ax^2 + bx + c$ : $-a(x_1 + x_2) = b$ et $a x_1 x_2 = c$.
3. On divise par $a$ : $x_1 + x_2 = -\dfrac{b}{a}$ et $x_1 x_2 = \dfrac{c}{a}$.
:::

Deux usages. D'abord contrôler : après un calcul de racines, additionne-les. Ensuite deviner : pour $x^2 - 8x + 15$, on cherche deux nombres de somme $8$ et de produit $15$ ; ce sont $3$ et $5$. Le sommet est au milieu des racines, à la moitié de leur somme.

:::point id=P3 type=ensemble reponse="{-1/5 ; 1}"
Résous $5x^2 - 4x - 1 = 0$. Écris les solutions entre accolades, avec « ; » entre les éléments.
:::

## Positif ou négatif ? {#S4}

:::propriete id=prop-signe titre="Le signe d'un trinôme"
Le trinôme $ax^2 + bx + c$ est du signe de $a$ partout, sauf entre ses racines quand il en a deux, où il est du signe contraire, et il est nul aux racines. S'il n'a pas de racine, il garde le signe de $a$ pour tous les nombres.
:::

:::demonstration de=prop-signe
**Idée.** Lire le signe sur la bonne forme : canonique s'il n'y a pas de racine, factorisée s'il y en a deux.

1. Si $\Delta < 0$ : $f(x) = a\left(\left(x + \dfrac{b}{2a}\right)^2 + \dfrac{-\Delta}{4a^2}\right)$. La grande parenthèse est strictement positive : $f(x)$ a le signe de $a$.
2. Si $\Delta > 0$, avec $x_1 < x_2$ : $f(x) = a(x - x_1)(x - x_2)$. À l'extérieur des racines, les deux facteurs ont le même signe, et leur produit est positif. Entre elles, un facteur est positif et l'autre négatif : le produit est négatif.
3. Si $\Delta = 0$ : $f(x) = a\left(x + \dfrac{b}{2a}\right)^2$, du signe de $a$, et nul en un seul point.
:::

:::methode titre="Résoudre une inéquation du second degré"
1. Mets tout du même côté : trinôme $\geq 0$, ou $> 0$, ou $\leq 0$, ou $< 0$.
2. Cherche les racines.
3. Regarde le signe de $a$, dessine la parabole en trois secondes, et lis la réponse.
4. Inégalité large : les racines comptent. Inégalité stricte : elles ne comptent pas.
:::

:::exemple titre="Une inéquation avec un coefficient négatif"
Résous $-x^2 + 8x - 12 \geq 0$.

--- solution ---

1. $\Delta = 64 - 48 = 16$. Racines : $\dfrac{-8 + 4}{-2} = 2$ et $\dfrac{-8 - 4}{-2} = 6$.
2. $a = -1$ : la parabole s'ouvre vers le bas, elle est au-dessus de l'axe entre ses racines.
3. L'inégalité est large : la solution est $\left[2 ; 6\right]$.
:::

:::attention
« Pas de racine » ne veut pas dire « pas de solution ». Pour $x^2 + x + 1 > 0$, le discriminant vaut $-3$, et l'inéquation est vraie pour **tous** les nombres. Et ne divise jamais une inégalité par $x$ : son signe est inconnu. $x^2 > 5x$ a aussi pour solutions tous les nombres négatifs.
:::

Au-delà du degré 2, il n'y a pas de formule à connaître. Mais on peut souvent abaisser le degré.

:::propriete id=prop-racine-evidente admis=openstax-college-algebra titre="Factoriser par une racine"
Si $r$ est une racine d'un polynôme $P$ de degré $3$, alors $P(x) = (x - r)Q(x)$, où $Q$ est un trinôme du second degré.
:::

:::exemple titre="Un degré 3 qui s'effondre"
Factorise $P(x) = x^3 - 3x^2 - 4x + 12$.

--- solution ---

1. On essaie des nombres simples : $P(1) = 6$, $P(-1) = 12$, $P(2) = 8 - 12 - 8 + 12 = 0$. La racine évidente est $2$.
2. $P(x) = (x - 2)(x^2 + ux + v)$. Le terme constant donne $-2v = 12$, donc $v = -6$. Le terme en $x^2$ donne $u - 2 = -3$, donc $u = -1$.
3. $x^2 - x - 6$ a pour racines $3$ et $-2$ : $P(x) = (x - 2)(x - 3)(x + 2)$.
:::

:::point id=P4 type=ensemble reponse="[1 ; 4]"
Résous $-2x^2 + 10x - 8 \geq 0$. Tape un intervalle.
:::

## Comme un quant {#S5}

:::finance sans_donnees="exemple fictif : effet de levier, modèle simplifié"
Exemple fictif, modèle simplifié. Avec un effet de levier $x$, on investit $x$ fois son argent, en empruntant le reste. La croissance annuelle moyenne attendue est $G(x) = 8x - 2x^2$, en %. Le gain espéré est proportionnel au levier, mais la perte due au risque grandit comme son **carré**. Le sommet est en $x = \dfrac{8}{4} = 2$, où $G(2) = 8$ %. Les racines sont $0$ et $4$ : avec un levier de $4$, la croissance est nulle, et avec un levier de $5$, on perd $10$ % par an. Une bonne idée, prise trop grosse, devient une mauvaise position.
:::

Trois réflexes pour les questions d'entretien sur ce chapitre :

- ne pas chercher $x$ quand la question ne le demande pas : une **identité** suffit souvent ;
- appeler $x$ un objet qui se contient lui-même, puis écrire l'équation ;
- mesurer en **multiples du sommet** au lieu de garder toutes les lettres.

:::exemple titre="Un produit à deviner"
Sans calculatrice : $97 \times 103$ est-il plus grand ou plus petit que $100^2$, et de combien ?

--- solution ---

1. **Comment y penser.** Deux nombres de somme fixée, $200$ : leur produit est un trinôme, et son sommet est au milieu, quand ils sont égaux.
2. $97 \times 103 = (100 - 3)(100 + 3) = 100^2 - 3^2 = 9\,991$.
3. Il est plus petit, de $9$. S'éloigner de $h$ du milieu coûte $h^2$ : c'est la parabole vue de l'intérieur.
:::

:::resume
- Sommet en $\alpha = -\dfrac{b}{2a}$ ; extremum $\beta = f(\alpha)$. Minimum si $a > 0$, maximum si $a < 0$. Symétrie autour de $\alpha$.
- Forme canonique : prends la moitié du coefficient de $x$, mets-la au carré, retire ce carré. $f(x) = a(x - \alpha)^2 + \beta$.
- $\Delta = b^2 - 4ac$. Négatif : aucune racine. Nul : une. Positif : deux, $\dfrac{-b \pm \sqrt{\Delta}}{2a}$, et $f(x) = a(x - x_1)(x - x_2)$.
- Somme des racines $-\dfrac{b}{a}$, produit $\dfrac{c}{a}$.
- Signe de $a$ partout, sauf entre les deux racines ; nul aux racines.
- Degré $3$ : essaie $-2$, $-1$, $0$, $1$, $2$, puis factorise par $x - r$.
- La somme des carrés des écarts à des mesures est minimale à leur moyenne.
:::

:::references
- [openstax-college-algebra] couvre : les fonctions du second degré, la complétion du carré, le discriminant et les zéros des polynômes ; en anglais.
- [openstax-finance] couvre : le risque d'un mélange d'actifs et la diversification ; en anglais.
:::
