## La mémoire déborde {#S1}

:::presentation
Un transformeur est un empilement de pièces que l'on peut changer une par une. Tu en étudies quatre : la normalisation, la position, le bloc dense et le partage des têtes. Pour chacune, tu calcules ce qu'elle fait sur un petit cas, ce qu'elle coûte, et le cas où elle gêne. Sauf pour le test de 2020 cité sur les portes, les modèles et leurs chiffres sont inventés.
:::

:::objectifs
- Normaliser un vecteur par son échelle, et dire ce qui n'est plus effacé.
- Tourner un vecteur, paire par paire, et montrer que le score dépend de l'écart des rangs.
- Comparer un bloc à porte et un bloc classique à nombre de poids égal.
- Programmer une attention à requêtes groupées, et calculer la mémoire de ses clés et de ses valeurs.
:::

## Diviser par l'échelle {#S2}

:::definition id=def-echelle titre="Normalisation par l'échelle"
L'échelle d'un vecteur $x$ de $n$ coordonnées est $e(x) = \sqrt{\frac{x_1^2 + \dots + x_n^2}{n}}$. Normaliser, c'est remplacer $x$ par $x / e(x)$, si $x$ n'est pas nul. Chaque coordonnée est ensuite multipliée par un gain appris.
:::

:::propriete id=prop-facteur titre="Un facteur commun disparaît, un décalage commun reste"
Pour tout $k > 0$ et tout $x$ non nul, $kx$ et $x$ ont la même version normalisée. En général, ce n'est pas vrai si l'on ajoute le même nombre à toutes les coordonnées.
:::

Le premier point vient de $e(kx) = k\,e(x)$ : le facteur $k$ se simplifie. Pour le second, un exemple suffit. Le vecteur $(-10 ; 10)$ devient $(-1 ; 1)$. Avec 100 de plus partout, $(90 ; 110)$ devient environ $(0{,}9 ; 1{,}1)$.

L'ancienne normalisation retire la moyenne, puis divise par l'écart type. Elle donne $(-1 ; 1)$ dans les deux cas. La nouvelle fait un calcul de moins, et laisse passer ce décalage.

:::attention
Un vecteur nul a une échelle nulle. Dans un programme, on ajoute un nombre minuscule sous la racine pour éviter la division par zéro.
:::

:::point id=P1 type=nombre reponse="15"
Quelle est l'échelle du vecteur (3 ; 21) ?
:::

## Tourner selon le rang {#S3}

:::definition id=def-rotation titre="Position rotative en deux dimensions"
Au rang $m$, on tourne la requête et la clé d'un angle $m\theta$. Le vecteur $(x ; y)$ devient $(x\cos m\theta - y\sin m\theta \;;\; x\sin m\theta + y\cos m\theta)$. Sa longueur ne change pas.
:::

:::propriete id=prop-ecart titre="Le score dépend de l'écart des rangs"
Une requête au rang $m$ et une clé au rang $n$ sont tournées de $m\theta$ et de $n\theta$. À vecteurs de départ fixés, leur produit scalaire ne dépend de $m$ et de $n$ que par $m - n$.
:::

:::demonstration de=prop-ecart
Avant rotation, la requête a une longueur $A$ et pointe à l'angle $\alpha$. La clé a une longueur $B$ et pointe à l'angle $\beta$.

Après rotation, les longueurs sont encore $A$ et $B$. Les angles sont $\alpha + m\theta$ et $\beta + n\theta$.

L'angle entre les deux vaut $(\alpha + m\theta) - (\beta + n\theta) = (\alpha - \beta) + (m - n)\theta$.

Le produit scalaire vaut donc $AB\cos\big((\alpha - \beta) + (m - n)\theta\big)$. Les rangs n'y entrent que par leur écart.
:::

Une seule vitesse de rotation ne suffit pas. À 90° par rang, un écart de 5 donne le même angle qu'un écart de 1, à un tour près. Avec une seconde paire à 10° par rang, les cosinus de cette paire valent 0,985 et 0,643 : le modèle peut séparer les deux écarts.

:::definition id=def-paires titre="Le cas général : une vitesse par paire"
On coupe un vecteur de $d$ coordonnées, $d$ pair, en $d/2$ paires numérotées $i = 0, 1, 2, \dots$ Au rang $m$, la paire $i$ tourne de $m\theta_i$ radians. On prend ici $\theta_i = B^{-2i/d}$, où $B > 1$ est un réglage choisi avant l'entraînement.
:::

La première paire tourne d'un radian par rang. D'une paire à la suivante, la vitesse est divisée par $B^{2/d}$. Avec $d = 4$ et $B = 100$, les deux vitesses sont 1 et 0,1. Le nombre 100 est choisi pour que le calcul se suive à la main.

Le score total est la somme des scores des paires. Chacun ne dépend des rangs que par $m - n$, donc leur somme aussi.

:::python
```python
import math

def tourne(v, rang, B=100):
    d, s = len(v), []
    for i in range(0, d, 2):              # i = 0, 2, 4 : le début de chaque paire
        a = rang / B ** (i / d)
        x, y = v[i], v[i + 1]
        s.append(x * math.cos(a) - y * math.sin(a))
        s.append(x * math.sin(a) + y * math.cos(a))
    return s

def score(q, m, k, n):
    return sum(a * b for a, b in zip(tourne(q, m), tourne(k, n)))

v = [1, 0, 1, 0]
print([round(x, 3) for x in tourne(v, 1)])
print([round(x, 3) for x in tourne(v, 10)])

q, k = [1, 2, 0, 1], [2, 1, 1, 1]
print(abs(score(q, 5, k, 3) - score(q, 106, k, 104)) < 1e-9)
```
:::

Au rang 1, le vecteur devient environ (0,54 ; 0,841 ; 0,995 ; 0,1) : la première paire a bien tourné, la seconde à peine. Au rang 10, la seconde paire vaut (0,54 ; 0,841), comme la première au rang 1. La dernière ligne affiche `True` : ajouter 101 mots au début ne change pas le score.

:::attention
Le score se calcule pour n'importe quel écart. Cela ne prouve pas que le modèle sait se servir d'écarts absents de son entraînement. Il faut le mesurer.
:::

:::point id=P2 type=nombre reponse="90" unite="°"
Chaque rang ajoute 15°. Avant rotation, une requête et une clé ont la même direction. La requête est au rang 10, la clé au rang 4. Quel angle les sépare ?
:::

## Une porte dans le bloc dense {#S4}

:::definition id=def-porte titre="Bloc dense à porte"
Deux matrices lisent le même jeton $x$. L'une donne le contenu $Wx$. L'autre donne $Vx$, qui passe par une activation et devient la porte. On multiplie les deux, coordonnée par coordonnée, puis une troisième matrice ramène le résultat à la largeur du modèle.
:::

Dans la version appelée SwiGLU, l'activation de la porte est $z \mapsto \frac{z}{1 + e^{-z}}$. Elle est proche de 0 quand $z$ est très négatif, et proche de $z$ quand $z$ est grand. Une telle porte peut donc aussi amplifier.

:::propriete id=prop-tiers titre="La règle des deux tiers"
Un bloc classique de largeur $d$ et de largeur cachée $4d$ a $8d^2$ poids. Un bloc à porte a le même nombre de poids si sa largeur cachée vaut $\frac{8d}{3}$, soit les deux tiers de $4d$.
:::

Le calcul tient en une ligne : trois matrices de $d \times h$ poids coûtent $3dh$, et $3dh = 8d^2$ donne $h = \frac{8d}{3}$. En pratique, on arrondit $h$ à un entier commode.

:::methode titre="Juger une pièce nouvelle"
1. Change une seule pièce, et égalise le nombre de poids.
2. Garde les mêmes données et les mêmes réglages.
3. Lance plusieurs entraînements de chaque côté, pour connaître le bruit.
4. Écris le gain mesuré. Écris la cause seulement si une expérience l'a testée.
:::

En 2020, Noam Shazeer compare plusieurs blocs denses. Il égalise leur taille par la règle des deux tiers. Sur SuperGLUE, une série d'épreuves de langue, la moyenne passe de 72,76 avec ReLU, sans porte, à 74,56 avec SwiGLU. Il dit ne pas savoir expliquer ce gain.

Que peut-on en conclure ? Entre ces deux blocs, la porte et l'activation changent ensemble. L'écart mesure donc le bloc entier, pas l'effet de la porte seule. Pour isoler la porte, il faut comparer deux blocs de même activation, avec et sans porte. Le bruit de cette mesure n'est pas donné ici : garde-le en tête avant de t'appuyer sur 1,8 point.

:::point id=P3 type=nombre reponse="6"
Contenu (8 ; 10), portes (0,5 ; 0,2). On multiplie coordonnée par coordonnée, puis on additionne. Combien ?
:::

## Partager les clés et les valeurs {#S5}

Pour écrire le mot suivant, le modèle compare sa requête aux clés de tous les jetons déjà lus. Il garde donc ces clés et ces valeurs en mémoire, au lieu de les recalculer. Cette réserve s'appelle le cache.

:::definition id=def-groupes titre="Attention à requêtes groupées"
Les $H$ têtes de requêtes sont rangées en $G$ groupes égaux. Les têtes d'un même groupe lisent la même clé et la même valeur. Avec $G = H$, on retrouve l'attention habituelle. Avec $G = 1$, toutes les têtes partagent une seule clé et une seule valeur par jeton.
:::

:::propriete id=prop-cache titre="La taille du cache"
Avec $L$ couches, $G$ groupes, des clés et des valeurs de $t$ nombres et $b$ octets par nombre, un texte de $N$ jetons occupe $2 \times L \times G \times t \times b \times N$ octets.
:::

Le nombre de têtes de requêtes n'apparaît pas dans cette formule. Passer de $H$ clés à $G$ clés divise le cache par $H / G$. Le nombre de tables de scores, lui, reste $H$ : chaque tête pose encore sa propre question.

Les poids baissent un peu aussi. Pour un modèle de largeur $d$, voici les matrices d'une couche d'attention, avant et après le partage :

- requêtes : $d \times Ht$, sans changement ;
- clés : $d \times Ht$, puis $d \times Gt$ ;
- valeurs : $d \times Ht$, puis $d \times Gt$ ;
- sortie : $Ht \times d$, sans changement.

Dans les exercices de ce chapitre, on suppose les poids inchangés. C'est une approximation : le total réel est un peu plus bas.

Voici la couche entière sur un petit cas : $d = 16$, 4 têtes, 2 groupes, des clés de 4 nombres, 3 jetons. Les poids sont tirés au hasard, car on vérifie le mécanisme, pas la qualité.

:::python
```python
import math, random

random.seed(0)
d, H, G, t = 16, 4, 2, 4

def matrice(n, m):
    return [[random.gauss(0, 1) for _ in range(m)] for _ in range(n)]

def produit(v, M):                        # v : n nombres, M : n lignes, m colonnes
    return [sum(a * ligne[j] for a, ligne in zip(v, M)) for j in range(len(M[0]))]

def couper(v):                            # un morceau de t nombres par tête, ou par groupe
    return [v[i:i + t] for i in range(0, len(v), t)]

def tourne(v, rang, B=100):
    s = []
    for i in range(0, len(v), 2):
        a = rang / B ** (i / len(v))
        x, y = v[i], v[i + 1]
        s.append(x * math.cos(a) - y * math.sin(a))
        s.append(x * math.sin(a) + y * math.cos(a))
    return s

Wq, Wo = matrice(d, H * t), matrice(H * t, d)
Wk, Wv = matrice(d, G * t), matrice(d, G * t)

def attention(X, debut=0):
    Q = [[tourne(q, debut + n) for q in couper(produit(x, Wq))] for n, x in enumerate(X)]
    K = [[tourne(k, debut + n) for k in couper(produit(x, Wk))] for n, x in enumerate(X)]
    V = [couper(produit(x, Wv)) for x in X]
    sortie = []
    for n in range(len(X)):
        y = []
        for h in range(H):
            g = h * G // H                # le groupe de la tête h
            z = [sum(a * b for a, b in zip(Q[n][h], K[m][g])) / math.sqrt(t)
                 for m in range(n + 1)]   # seulement les jetons déjà lus
            haut = max(z)
            p = [math.exp(u - haut) for u in z]
            for j in range(t):
                y.append(sum(p[m] * V[m][g][j] for m in range(n + 1)) / sum(p))
        sortie.append(produit(y, Wo))
    cache = sum(len(c) for T in (K, V) for jeton in T for c in jeton)
    return sortie, cache

X = matrice(3, d)
A, cache = attention(X)
B, _ = attention(X, debut=100)
print(len(A), len(A[0]), cache)
print(max(abs(a - b) for u, v in zip(A, B) for a, b in zip(u, v)) < 1e-9)
```
:::

La première ligne affiche `3 16 48` : trois jetons ressortent avec leur largeur de 16, et le cache garde $2 \times 2 \times 4 \times 3 = 48$ nombres. Sans partage, il en garderait 96. La seconde ligne affiche `True` : décaler tous les rangs de 100 ne change pas la sortie.

Compte aussi les poids : $256 + 128 + 128 + 256 = 768$, contre 1 024 sans partage.

:::exemple titre="La carte de 24 Go"
Les poids prennent 14 Go. Le cache prend 0,2 Go par millier de jetons. On passe de 32 groupes à 8, et on suppose les poids inchangés. Combien de jetons tiennent, avant et après ?

--- solution ---

Il reste 10 Go pour le cache. Avant : $10 / 0{,}2 = 50$ milliers de jetons. Après, chaque millier coûte quatre fois moins, soit 0,05 Go : $10 / 0{,}05 = 200$ milliers. Le nombre de jetons possibles est multiplié par 4, sans changer de carte. Reste à mesurer la qualité des réponses.
:::

:::attention
Un cache quatre fois plus petit ne veut pas dire un modèle quatre fois plus rapide. Le bloc dense et les requêtes coûtent autant qu'avant.
:::

:::point id=P4 type=nombre reponse="256"
Une couche a 16 têtes de requêtes et 4 groupes. Les clés et les valeurs ont 32 nombres chacune. Combien de nombres garde-t-on par jeton dans cette couche ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Quelle pièce changez-vous en premier ? »"
Un modèle répond bien, mais il ne tient pas en mémoire quand vingt personnes lui envoient de longs documents. Tu peux changer une seule pièce, puis réentraîner. Laquelle ?

--- solution ---

Pour raisonner, cherche d'abord ce qui grossit. Les poids sont chargés une fois pour tout le monde. Le cache, lui, existe pour chaque personne et s'allonge avec chaque document. La normalisation, la porte et la rotation ne changent pas sa taille.

Pour le dire en deux phrases : « Je partage les clés et les valeurs entre groupes de têtes, car le cache est ce qui grandit avec les textes et les utilisateurs. J'essaie plusieurs nombres de groupes, et je garde le plus grand qui tient en mémoire, après avoir mesuré la qualité. »
:::

## Récapitulatif {#S7}

:::resume
- Diviser par l'échelle efface un facteur commun, pas un décalage.
- La rotation garde la longueur ; le score suit l'écart des rangs.
- Chaque paire a sa vitesse, de plus en plus lente.
- À poids égaux, la porte garde deux tiers de la largeur cachée.
- Le cache compte les groupes.
:::

:::references
- [su-2021] couvre : la position rotative, d'abord en deux dimensions, puis dans le cas général. En anglais.
- [shazeer-2020] couvre : la comparaison des activations à porte et des activations simples, et l'aveu que le gain n'est pas expliqué. En anglais.
:::
