## Quarante ailes {#S1}

:::presentation
Un calcul de physique peut durer des heures. On peut apprendre à l'imiter, puis répondre en un instant. Tu apprends à compter ce que coûte cette imitation, à construire un petit opérateur de Fourier, à voir où il se trompe, et à le comparer honnêtement au calcul qu'il remplace.
:::

:::objectifs
- Calculer à partir de combien d'usages un remplaçant est rentable.
- Expliquer ce qu'apprend un opérateur, et ce que fait une couche de Fourier.
- Dire où le remplaçant se trompe.
- Comparer deux méthodes à précision égale.
:::

## Rembourser la préparation {#S2}

:::definition id=def-seuil titre="Seuil de rentabilité"
Soit $P$ la durée de préparation, $L$ celle du calcul lent, $V$ celle du remplaçant, avec $V < L$. Le seuil est le nombre d'usages $N$ tel que $N \times (L - V) = P$, donc $N = \frac{P}{L - V}$. Au-delà, le remplaçant fait gagner du temps.
:::

La préparation comprend le calcul des exemples et l'entraînement. Les exemples viennent souvent du calcul lent lui-même.

En 2021, les auteurs de l'opérateur neuronal de Fourier donnent 0,005 s par réponse, contre 2,2 s pour un calcul classique, sur une grille de 256 × 256. Avec 10 heures de préparation, durée inventée, le seuil serait d'environ 16 400 usages.

:::point id=P1 type=nombre reponse="50"
La préparation dure 5 heures. Chaque usage fait gagner 6 minutes. Combien d'usages pour la regagner ?
:::

## Apprendre tous les départs {#S3}

:::definition id=def-operateur titre="Opérateur"
Un opérateur transforme une fonction en une autre fonction. Ici, il reçoit le départ entier et rend la solution entière. Un opérateur neuronal est un réseau qui apprend cette transformation à partir d'exemples.
:::

:::definition id=def-lineaire titre="Opérateur linéaire"
Un opérateur $G$ est linéaire s'il respecte deux règles, pour tous les départs $u$ et $v$ et tout nombre $c$ : $G(u + v) = G(u) + G(v)$, et $G(c\,u) = c\,G(u)$. Autrement dit, les effets s'additionnent, et un départ doublé donne une solution doublée.
:::

:::propriete id=prop-somme titre="Deux réponses suffisent pour deux cases"
Soit une barre à deux cases, $e_1$ le départ « un degré à gauche » et $e_2$ le départ « un degré à droite ». Si $G$ est linéaire, alors pour tout départ $(m\,;\,n)$, la solution vaut $m\,G(e_1) + n\,G(e_2)$.
:::

:::demonstration de=prop-somme
Le départ se décompose : $(m\,;\,n) = m\,e_1 + n\,e_2$. La première règle donne $G(m\,e_1 + n\,e_2) = G(m\,e_1) + G(n\,e_2)$. La seconde sort les nombres : $G(m\,e_1) = m\,G(e_1)$ et $G(n\,e_2) = n\,G(e_2)$. On additionne, et la formule est là.
:::

**La barre est-elle bien linéaire ?** Un pas remplace la gauche $g$ et la droite $d$ par $0{,}9g + 0{,}1d$ et $0{,}1g + 0{,}9d$. Si l'on additionne deux départs, chaque ligne s'additionne. Si l'on multiplie $g$ et $d$ par $c$, chaque ligne est multipliée par $c$. Les deux règles sont donc respectées. Elles le restent quand on enchaîne les pas : chaque pas transmet la somme et le facteur au suivant.

:::attention
Avec une loi au carré, la somme échoue. Si la perte de pression vaut 2 fois le carré du débit, les débits 1 et 3 donnent 2 et 18, soit 20. Le débit 4 donne 32. Pour une loi pareille, il faut un modèle qui ne soit pas limité aux sommes.
:::

**Des cases aux ondes.** Sur une grille de $n$ cases, un opérateur linéaire quelconque demande $n \times n$ nombres, et il faut tout réapprendre si la grille change. La transformée de Fourier offre un autre chemin : elle écrit un signal comme une somme d'ondes. L'onde $k$ fait $k$ allers-retours sur la longueur de la grille. Une onde lente a un petit $k$, une onde rapide un grand $k$.

:::definition id=def-fourier titre="Couche de Fourier"
Elle reçoit un signal $u$ sur une grille et enchaîne cinq gestes.

1. Transformée de Fourier : on calcule la quantité $\hat u_k$ de chaque onde.
2. Poids appris : pour les ondes lentes, $k \leq K$, on remplace $\hat u_k$ par $w_k\,\hat u_k$. Les autres sont effacées.
3. Transformée inverse : on revient à un signal sur la grille.
4. Terme local : en chaque point, on ajoute $a\,u(x)$, où $a$ est appris aussi.
5. Non-linéarité : en chaque point, on applique une fonction $\sigma$ qui n'est pas une droite.

En une ligne : $u \mapsto \sigma\big(a\,u + F^{-1}(w \cdot F u)\big)$, où $F$ est la transformée de Fourier.
:::

Chaque geste a une raison. Les poids $w_k$ relient d'un coup tous les points de la grille. Le terme local laisse passer une part des ondes rapides, que le deuxième geste efface. La non-linéarité permet d'apprendre autre chose que des sommes : sans elle, dix couches empilées resteraient un opérateur linéaire.

L'opérateur neuronal de Fourier empile plusieurs couches de ce genre. En pratique, chaque point porte plusieurs nombres au lieu d'un seul, et $w_k$ et $a$ deviennent des matrices. Les poids sont attachés aux ondes, pas aux cases : on peut donc les réutiliser sur une grille plus fine.

:::point id=P2 type=nombre reponse="45"
Les effets s'additionnent. Un degré à gauche laisse 0,75 à gauche, un degré à droite y envoie 0,25. Départ : 40 à gauche, 60 à droite. Combien à gauche ?
:::

## Où il se trompe {#S4}

:::propriete id=prop-dehors titre="Dedans et dehors"
Si la vraie loi est $x^2$ et le remplaçant la droite par les exemples $a$ et $b$, l'écart en $x$ vaut $(x - a)(x - b)$.
:::

:::demonstration de=prop-dehors
La droite est $(a + b)x - ab$ : en $x = a$, elle vaut $a^2$, et en $x = b$, elle vaut $b^2$. L'écart est donc $x^2 - (a + b)x + ab = (x - a)(x - b)$. Entre les exemples, sa taille ne dépasse pas $(b - a)^2 / 4$. Au-delà, elle grandit sans limite.
:::

**La même chose avec un opérateur.** Voici une loi inventée. En chaque point, $u$ devient $u - u^3$. Puis la chaleur se répand : l'onde $k$ est multipliée par $0{,}9^{k^2}$. On apprend le cœur d'une couche de Fourier, c'est-à-dire les poids $w_k$ des ondes 0 à 4, sans terme local ni non-linéarité. Les quatre exemples sont les ondes 1 à 4, de hauteur 0,2, sur 32 points.

:::python
```python
import numpy as np

def onde(hauteur, k, n):
    x = 2 * np.pi * np.arange(n) / n
    return hauteur * np.sin(k * x)

def calcul_lent(u):                      # la vraie loi
    n = len(u)
    k = np.arange(n // 2 + 1)
    c = np.fft.rfft(u - u**3)
    return np.fft.irfft(c * 0.9**(k**2), n)

def appris(u, w):                        # ondes lentes seulement
    n = len(u)
    c = np.fft.rfft(u)
    c[:5] = w * c[:5]
    c[5:] = 0
    return np.fft.irfft(c, n)

# les exemples, vus comme des quantités d'ondes
U = np.array([onde(0.2, k, 32) for k in (1, 2, 3, 4)])
V = np.array([calcul_lent(u) for u in U])
A = np.fft.rfft(U)[:, :5] / 32
B = np.fft.rfft(V)[:, :5] / 32

w = np.zeros(5, dtype=complex)
for t in range(40):                      # descente de gradient
    w += 50 * (np.conj(A) * (B - w * A)).sum(axis=0)

for nom, h, k, n in [('dedans', 0.1, 1, 32),
                     ('grille plus fine', 0.1, 1, 64),
                     ('hauteur 1', 1.0, 1, 32),
                     ('onde 6', 0.1, 6, 32)]:
    u = onde(h, k, n)
    vrai = calcul_lent(u)
    e = np.linalg.norm(appris(u, w) - vrai) / np.linalg.norm(vrai)
    print(f'{nom:17s} erreur {100 * e:.1f} %')
```
:::

Les erreurs se calculent aussi à la main, car $\sin^3 x = \frac{3}{4}\sin x - \frac{1}{4}\sin 3x$. Un exemple de hauteur 0,2 donne $w_1 = 0{,}9 \times (1 - 0{,}75 \times 0{,}2^2) = 0{,}873$.

- **Dedans, hauteur 0,1 : 2,3 %.** Le vrai facteur de l'onde 1 est 0,893, tout près de 0,873.
- **Grille de 64 points : 2,3 % encore.** Les poids appris sur 32 points ont servi tels quels.
- **Hauteur 1 : 267,5 %.** Le cube n'est plus négligeable. Le vrai facteur tombe à 0,225, et une onde 3 apparaît, que la couche linéaire ne sait pas créer.
- **Onde 6 : 100 %.** Elle a été effacée. La réponse est zéro.

Deux sorties du domaine, deux causes. Pour la hauteur, il manque une non-linéarité et des exemples plus hauts. Pour l'onde 6, il manque un poids, ou un terme local, et des exemples plus rapides. Ajouter la non-linéarité permet d'apprendre le cube là où il y a des exemples. Cela ne garantit rien au-delà.

:::propriete id=prop-enchaine titre="L'erreur enchaînée"
Soit $e_0$ l'erreur de départ. Si chaque pas multiplie l'erreur par $q$ puis ajoute $p$, l'erreur après $n$ pas vaut $e_n = q^n e_0 + p\,(1 + q + \dots + q^{n-1})$. Pour $0 < q < 1$, elle se stabilise vers $\frac{p}{1 - q}$, quel que soit $e_0$. Pour $q > 1$, $p > 0$ et $e_0 \geq 0$, elle grandit sans limite.
:::

:::demonstration de=prop-enchaine
Par récurrence. Après un pas, $e_1 = q\,e_0 + p$ : la formule est juste pour $n = 1$. Supposons-la juste pour $n$. Alors $e_{n+1} = q\,e_n + p = q^{n+1} e_0 + p\,(q + q^2 + \dots + q^n) + p$, soit $q^{n+1} e_0 + p\,(1 + q + \dots + q^n)$. Elle est donc juste pour $n + 1$.

Pour $q \neq 1$, la somme vaut $\frac{1 - q^n}{1 - q}$. Si $0 < q < 1$, $q^n$ tend vers 0 : le départ s'oublie, et il reste $\frac{p}{1 - q}$. Si $q > 1$, la somme contient $n$ termes au moins égaux à 1 : elle dépasse toute limite.
:::

:::methode titre="Construire et contrôler un remplaçant"
1. Fixe le domaine des questions à venir, réglage par réglage.
2. Lance le calcul lent sur des cas de ce domaine, et mets une partie des résultats de côté.
3. Entraîne sur le reste. Mesure l'erreur moyenne et la pire erreur sur les cas mis de côté.
4. Enchaîne-le aussi longtemps qu'il servira, et compare au calcul lent.
5. Vérifie une loi simple : un signe, une somme qui se conserve.
6. Hors du domaine, relance le calcul lent.
:::

:::point id=P3 type=nombre reponse="24"
La vraie loi est le carré de x. Le remplaçant est la droite par les exemples x = 0 et x = 2. Quel écart en x = 6 ?
:::

## Comparer honnêtement {#S5}

Un calcul classique se règle. Des cases plus grandes et des pas plus longs le rendent plus rapide et moins précis. On le compare donc au remplaçant à la même précision.

Dans une étude publiée en 2024, deux chercheurs ont relu 76 articles qui disent battre une méthode classique sur des équations de fluides. Dans 60 cas, soit 79 %, la comparaison était trop faible. Cela ne prouve pas que les remplaçants sont inutiles. Cela dit que le gain annoncé y est mal mesuré.

:::attention
Un calcul classique dix fois plus rapide que prévu repousse le seuil d'environ dix fois. Avec 10 heures de préparation, durée inventée, il passe de 16 400 à 167 000 usages.
:::

:::point id=P4 type=nombre reponse="6"
Le calcul classique très fin prend 9 s. Réglé à la précision du remplaçant, il prend 3 s. Le remplaçant prend 0,5 s. Combien de fois est-il plus rapide, à précision égale ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Faut-il remplacer notre simulation ? »"
Une entreprise inventée lance 5 000 calculs par an, de 3 minutes chacun. Un remplaçant répond presque aussitôt, avec 2 % d'erreur, après 100 heures de préparation. Que réponds-tu ?

--- solution ---

Raisonne en deux temps. Avec 3 minutes, l'année coûte 250 heures : le remplaçant semble rentable dès 2 000 calculs. Mais demande le temps du calcul classique réglé à 2 % d'erreur. S'il tombe à 1 minute, l'année ne coûte plus que 83 heures, et le seuil monte à 6 000 calculs.

À dire : « Contre la simulation actuelle, il est rentable dès la première année. Contre une simulation bien réglée, il ne l'est qu'à la deuxième, si vos questions restent dans le domaine appris. »
:::

## Récapitulatif {#S7}

:::resume
- Le seuil : la préparation, divisée par le gain d'un usage.
- La préparation comprend le calcul des exemples.
- Un opérateur reçoit tout le départ et rend toute la solution.
- Une couche de Fourier règle les ondes lentes.
- Hors des exemples, et enchaîné, le remplaçant peut se tromper beaucoup.
- On compare à précision égale, avec un adversaire bien réglé.
:::

:::references
- [li-2021] couvre : l'opérateur neuronal de Fourier, et ses temps de calcul sur un écoulement. En anglais.
- [mcgreivy-2024] couvre : les comparaisons trop faibles dans 60 articles sur 76. En anglais.
- [grossmann-2024] couvre : les réseaux informés par la physique face aux éléments finis, en temps et en précision. En anglais.
:::
