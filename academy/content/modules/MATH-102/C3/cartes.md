## Une parabole a un seul sommet {#S1}

:::mission ref=K01 kp=MATH-102.C3:optimiser retour=S5 titre="Emprunter pour investir plus : jusqu'où ?"
Une bonne idée, prise deux fois plus grosse, rapporte-t-elle deux fois plus ? Réponds et indique ta confiance : la correction vient à la fin.
--- apres ---
$G(x) = 8x - 2x^2$ s'annule en $0$ et en $4$ ; son sommet est au milieu, à un levier de $2$. À $5$, on perd $10$ % par an. Le gain grandit comme le levier, le risque comme son carré. Une taille trop grande détruit une bonne idée.
:::

:::predire ref=K02 kp=MATH-102.C3:sommet confiance=oui titre="Qui gagne, loin de zéro ?"
Deux termes tirent en sens contraire. L'un des deux a un grand coefficient.
--- apres ---
Le degré l'emporte sur le coefficient. Une courbe $ax^2 + bx + c$ finit toujours du côté de $a$ : vers le haut s'il est positif, vers le bas s'il est négatif.
:::

:::manipuler modele=fonction famille=trinome ref=K03 kp=MATH-102.C3:sommet titre="Amène le sommet où tu veux" a=-1 b=0 b_min=-8 b_max=8 b_pas=1 c=0 x_min=-9 x_max=9 y_min=-20 y_max=20 sans=racines,delta
Fais varier $b$ et note la place du sommet. Une règle apparaît.
--- apres ---
$b$ pousse le sommet deux fois moins vite que lui-même. Le coefficient $a$ joue aussi : la règle complète arrive.
:::

:::carte ref=K04 kp=MATH-102.C3:sommet lire=prop-sommet titre="La place du sommet"
Un **trinôme** $ax^2 + bx + c$ a pour courbe une **parabole**. Son sommet est en
$$\alpha = -\dfrac{b}{2a}$$
C'est un minimum si $a > 0$, un maximum si $a < 0$. Sa hauteur est $\beta = f(\alpha)$.
:::

:::exemple kp=MATH-102.C3:optimiser ref=K05 pourquoi_apres=3 titre="Le meilleur prix, résolu"
Exemple fictif. Au prix de $x$ €, on vend $120 - 4x$ objets par jour.
--- etape but="Écrire la recette" ---
$x(120 - 4x) = -4x^2 + 120x$.
--- etape but="Où est le sommet ?" ---
$-\dfrac{120}{2 \times (-4)} = 15$ €.
--- etape but="Combien vaut-il ?" ---
$15 \times 60 = 900$ €.
:::

:::estompe ref=K06 kp=MATH-102.C3:sommet montrer=1 parties=b,c titre="Où, combien, et en face"
La place du sommet est trouvée. Continue : sa hauteur, puis la symétrie.
--- etape but="Où" ---
$\dfrac{12}{2 \times 2} = 3$.
--- etape but="Combien" ---
$2 \times 9 - 12 \times 3 + 7 = -11$.
--- etape but="Par symétrie" ---
$0$ est à $3$ du sommet. L'autre nombre est $6$.
:::

:::piege ref=K07 kp=MATH-102.C3:optimiser confiance=oui titre="Le plus grand gain"
--- apres ---
« Quelle taille ? » et « combien rapporte-t-elle ? » sont deux questions. Un ordre trop gros déplace le prix contre toi : ce coût en $q^2$ s'appelle l'**impact de marché**.
:::

:::pont ref=K08 kp=MATH-102.C3:optimiser domaine=finance figure=deux-actifs titre="Ajouter du risque pour en enlever"
Mélanger un placement prudent et un placement risqué donne-t-il toujours plus de risque que le prudent seul ? Le carré du risque est un trinôme.
--- apres ---
Un peu du placement risqué **réduit** le risque total, parce que les deux ne chutent pas ensemble. C'est la diversification, et c'est un sommet de parabole.
:::

:::recap refs=K04/2,P1 titre="Sans regarder"
:::

## Compléter le carré {#S2}

:::predire ref=K09 kp=MATH-102.C3:forme-canonique confiance=oui titre="Presque un carré"
Le but de la section : faire tenir $x$ dans un seul carré.
--- apres ---
$x^2 + 6x$ est un carré auquel il manque un morceau. On complète, puis on retire ce qu'on a ajouté.
:::

:::carte ref=K10 kp=MATH-102.C3:forme-canonique lire=def-canonique titre="Une forme où tout se lit"
La **forme canonique** est
$$f(x) = a(x - \alpha)^2 + \beta$$
Le carré vaut au moins $0$, et il vaut $0$ quand $x = \alpha$. Le sommet se lit sans calcul : où, $\alpha$ ; combien, $\beta$. Attention au signe devant $\alpha$.
:::

:::exemple kp=MATH-102.C3:forme-canonique ref=K11 pourquoi_apres=2 titre="Compléter, puis compenser, résolu"
Mets $x^2 - 10x + 7$ sous forme canonique.
--- etape but="La moitié du coefficient de x" ---
La moitié de $-10$ est $-5$ : on essaie $(x - 5)^2$.
--- etape but="Compenser" ---
$x^2 - 10x = (x - 5)^2 - 25$.
--- etape but="Finir" ---
$(x - 5)^2 - 25 + 7 = (x - 5)^2 - 18$.
:::

:::estompe ref=K12 kp=MATH-102.C3:forme-canonique montrer=1 parties=b,c titre="Avec un coefficient devant, avec de l'aide"
Le coefficient est mis en facteur. Le reste est à toi.
--- etape but="Mettre en facteur" ---
$3x^2 + 12x + 2 = 3(x^2 + 4x) + 2$.
--- etape but="Compléter le carré" ---
$x^2 + 4x = (x + 2)^2 - 4$.
--- etape but="Sortir de la parenthèse" ---
$3(x + 2)^2 - 12 + 2 = 3(x + 2)^2 - 10$.
:::

:::piege ref=K14 kp=MATH-102.C3:forme-canonique confiance=oui titre="Une moitié qui ne tombe pas juste"
--- apres ---
Un nombre entier au départ, des quarts à l'arrivée : c'est normal. Le carré d'une demi-valeur est un quart de carré.
:::

:::estompe ref=K13 kp=MATH-102.C3:forme-canonique montrer=1 parties=b,c titre="La démonstration, première moitié"
**Idée.** Refaire les mêmes gestes avec des lettres, pour ne plus jamais avoir à les refaire. La moitié du coefficient est trouvée.
--- etape but="La moitié du coefficient de x" ---
$k = \dfrac{b}{2a}$.
--- etape but="Son carré, à retirer" ---
$n = \dfrac{b^2}{4a^2}$.
--- etape but="Réunir les nombres" ---
$-\dfrac{b^2}{4a} + c = -\dfrac{b^2 - 4ac}{4a}$.
:::

:::python kp=MATH-102.C3:optimiser titre="Chercher un sommet en essayant tout"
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
--- apres ---
La boucle garde le meilleur essai. Elle ne voit que des entiers : si le sommet était en $6{,}4$, elle répondrait encore $6$. Le calcul, lui, tombe juste.
:::

:::pont ref=K15 kp=MATH-102.C3:optimiser domaine=ia titre="Trois mesures, un seul nombre"
Pour résumer des mesures par un seul nombre, un modèle minimise souvent la somme des **carrés** des écarts. C'est un trinôme : tu sais où est son minimum.
--- apres ---
Le meilleur résumé, au sens des carrés, est la moyenne. Une régression fait pareil avec une droite : un trinôme en $m$ et en $p$, et son sommet. Cela s'appelle les **moindres carrés**.
:::

:::recap refs=K10/2,P2 titre="Sans regarder"
:::

## Le discriminant décide {#S3}

:::manipuler modele=fonction famille=trinome ref=K16 kp=MATH-102.C3:racines titre="Juste un point de contact" a=1 b=-6 c=2 c_min=0 c_max=14 c_pas=1 x_min=-2 x_max=8 y_min=-10 y_max=16 masquer=racines,delta
Fais varier $c$ et compte les points communs avec l'axe horizontal.
--- apres ---
Deux points, un seul, puis aucun. Un nombre calculé avec $a$, $b$ et $c$ suffit à dire dans quel cas on est : tu l'as déjà rencontré dans la démonstration.
:::

:::estompe ref=K17 kp=MATH-102.C3:racines montrer=1 parties=b,c titre="La démonstration, seconde moitié"
**Idée.** Dans la forme canonique, $x$ n'apparaît qu'une fois : on peut l'isoler.
--- etape but="Isoler le carré" ---
$\left(x + \dfrac{b}{2a}\right)^2 = \dfrac{D}{4a^2}$.
--- etape but="Lire le signe" ---
Si $D < 0$, un carré serait négatif : aucune solution.
--- etape but="Prendre la racine" ---
$x = \dfrac{-b \pm \sqrt{D}}{2a}$.
:::

:::carte ref=K18 kp=MATH-102.C3:racines lire=prop-racines figure=trois-discriminants titre="Le nombre qui décide"
Le **discriminant** est $\Delta = b^2 - 4ac$. Négatif : aucune racine. Nul : une seule. Positif : deux,
$$x = \dfrac{-b \pm \sqrt{\Delta}}{2a}$$
Tu viens de démontrer cette formule.
:::

:::exemple kp=MATH-102.C3:racines ref=K19 pourquoi_apres=2 titre="Résoudre, puis factoriser, résolu"
Résous $3x^2 + 5x - 2 = 0$, puis factorise.
--- etape but="Le discriminant" ---
$25 - 4 \times 3 \times (-2) = 49$.
--- etape but="Les racines" ---
$\dfrac{-5 - 7}{6} = -2$ et $\dfrac{-5 + 7}{6} = \dfrac{1}{3}$.
--- etape but="La factorisation" ---
$3(x + 2)\left(x - \dfrac{1}{3}\right)$.
:::

:::estompe ref=K20 kp=MATH-102.C3:racines montrer=1 parties=b,c titre="Un profit nul, avec de l'aide"
Le discriminant est calculé. Trouve les deux quantités.
--- etape but="Le discriminant" ---
$26^2 - 4 \times (-2) \times (-60) = 196$, et $\sqrt{196} = 14$.
--- etape but="La plus petite" ---
$\dfrac{-26 + 14}{-4} = 3$.
--- etape but="La plus grande" ---
$\dfrac{-26 - 14}{-4} = 10$.
:::

:::carte ref=K21 kp=MATH-102.C3:somme-produit lire=prop-somme-produit titre="Deux racines pour le prix d'une"
Si un trinôme a deux racines, leur somme vaut $-\dfrac{b}{a}$ et leur produit $\dfrac{c}{a}$. De quoi en trouver une sans formule, et contrôler un calcul en deux secondes.
:::

:::piege ref=K22 kp=MATH-102.C3:racines confiance=oui titre="Diviser, mais tout"
--- apres ---
La barre de fraction couvre tout le numérateur. $\dfrac{2 + 2\sqrt{5}}{2} = 1 + \sqrt{5}$, jamais $2 + \sqrt{5}$.
:::

:::carte ref=K23 kp=MATH-102.C3:racines titre="À toi, sans aide"
Contrôle ta réponse avec la somme des racines avant de valider.
:::

:::recap refs=K18/2,P3 titre="Sans regarder"
:::

## Positif ou négatif ? {#S4}

:::predire ref=K24 kp=MATH-102.C3:signe confiance=oui titre="Aucune racine, et alors ?"
Imagine la parabole avant de répondre. Touche-t-elle l'axe ?
--- apres ---
Une courbe qui ne touche jamais l'axe reste toujours du même côté. « Pas de racine » dit quelque chose de très fort : le signe ne change jamais.
:::

:::carte ref=K25 kp=MATH-102.C3:signe lire=prop-signe titre="Le signe, en un dessin"
Un trinôme a le signe de $a$ partout, **sauf entre ses deux racines**, s'il en a, et il est nul aux racines. Mets tout du même côté, trouve les racines, dessine la parabole en trois secondes, puis lis la réponse.
:::

:::exemple kp=MATH-102.C3:signe ref=K26 pourquoi_apres=2 titre="Un coefficient négatif, résolu"
Résous $-x^2 + 8x - 12 \geq 0$.
--- etape but="Les racines" ---
$\Delta = 64 - 48 = 16$. Racines : $2$ et $6$.
--- etape but="Le côté" ---
On garde les nombres entre les racines.
--- etape but="Les bornes" ---
Inégalité large : $\left[2 ; 6\right]$.
:::

:::estompe ref=K27 kp=MATH-102.C3:signe montrer=1 parties=b,c titre="Une taille ni trop petite ni trop grande"
Tout est du même côté. Trouve les racines, puis les tailles qui conviennent.
--- etape but="Tout du même côté" ---
$E = -q^2 + 12q - 20$, et on veut $E \geq 0$.
--- etape but="Les racines" ---
$2$ et $10$.
--- etape but="Les tailles" ---
$\left[2 ; 10\right]$.
:::

:::piege ref=K30 kp=MATH-102.C3:signe confiance=oui titre="Simplifier trop vite"
--- apres ---
On ne divise pas une inégalité par un nombre dont on ignore le signe. Tout du même côté, on factorise, on dessine.
:::

:::carte ref=K28 kp=MATH-102.C3:degre-trois lire=prop-racine-evidente titre="Au degré 3, chercher une porte"
Pas de formule à retenir au degré $3$. On cherche une **racine évidente** $r$ parmi des nombres simples : $-2$, $-1$, $0$, $1$, $2$. Alors le polynôme se factorise par $x - r$, et il reste un second degré.
:::

:::estompe ref=K29 kp=MATH-102.C3:degre-trois montrer=1 parties=b,c titre="Descendre d'un degré, avec de l'aide"
Le trinôme qui reste est presque connu. Finis le travail.
--- etape but="Comparer les termes en x²" ---
$u - 2 = -3$, donc $u = -1$.
--- etape but="Les racines du trinôme" ---
$x^2 - x - 6$ : somme $1$, produit $-6$, donc $3$ et $-2$.
--- etape but="Le produit complet" ---
$(x - 2)(x - 3)(x + 2)$.
:::

:::pont ref=K31 kp=MATH-102.C3:racines domaine=finance titre="Combien d'actions dans la liste ?"
Pour repérer deux actions qui bougent ensemble, un quant compare chaque titre à tous les autres. Le nombre de paires grandit comme un carré.
--- apres ---
Dix fois plus d'actions, environ cent fois plus de paires. Et sur des milliers de paires, quelques-unes se ressemblent par pur hasard : trouver un lien ne suffit pas, il faut le vérifier sur d'autres données.
:::

:::recap refs=K25/2,P4 titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K32 kp=MATH-102.C3:somme-produit titre="À toi : ne cherche pas x"
La solution la plus courte tient en deux lignes.
--- apres ---
La question ne demande pas $x$. Mets au carré ce que tu connais : le double produit vaut $2$, quel que soit $x$. Avant de résoudre une équation, regarde si l'énoncé t'en demande vraiment autant.
:::

:::carte ref=K33 kp=MATH-102.C3:racines titre="À toi : un taux caché dans deux paiements"
Un euro dans deux ans ne vaut pas un euro dans un an. Écris ce qui se passe, année par année.
--- apres ---
Un compte au taux cherché, deux retraits, zéro à la fin : c'est un trinôme. Ce taux s'appelle le **taux de rendement interne**. Avec trente paiements, l'équation est de degré trente : on la résout par essais, sur ordinateur.
:::

:::carte ref=K34 kp=MATH-102.C3:optimiser titre="À toi : l'entrepôt, avec des carrés"
Tu as déjà placé cet entrepôt pour réduire la somme des distances. Change la règle, et regarde s'il bouge.
--- apres ---
Avec les carrés, la meilleure place est la moyenne ; avec les distances simples, c'était le client du milieu. Éloigne encore le dernier client : la moyenne le suit, le milieu ne bouge pas. Choisir la mesure de l'erreur, c'est déjà choisir la réponse.
:::

:::piege ref=K36 kp=MATH-102.C3:optimiser confiance=oui titre="Se tromper d'un facteur deux"
En vrai, personne ne connaît la meilleure taille avec précision. Quelle erreur coûte le plus cher ?
--- apres ---
C'est la leçon de la mission, en un calcul : la pénalité n'est pas la même des deux côtés.
:::

:::piege ref=K35 kp=MATH-102.C3:racines confiance=oui titre="Une racine sans fin"
Rien ne sert de calculer longtemps. Cherche ce qui se répète.
--- apres ---
Ce qui se trouve sous la première racine, après $6 +$, est le nombre de départ tout entier. Un objet qui se contient lui-même donne une équation, même s'il paraît infini.
:::
