## Mille périodes {#S1}

:::presentation
Un pendule sans frottement garde son énergie. Une simulation, ou un réseau, ne le fait pas forcément. Tu apprends à mesurer cette dérive, à choisir un pas qui tient, puis à faire apprendre une énergie plutôt qu'une trajectoire. Tu vois aussi quand il ne faut pas imposer cette règle.
:::

:::objectifs
- Mesurer la dérive d'énergie de deux méthodes.
- Démontrer pourquoi l'une dérive et l'autre non.
- Déduire un mouvement d'une énergie apprise.
- Entraîner un réseau dont la perte contient des pentes.
- Dire quand la conservation est une mauvaise règle.
:::

## L'énergie qui dérive {#S2}

:::definition id=def-energie titre="L'énergie du ressort"
Une masse de 1, un ressort de raideur 1, une position $q$, une vitesse $p$. Le mouvement suit $q' = p$ et $p' = -q$. L'énergie vaut $E = (q^2 + p^2)/2$. Sans frottement, elle est constante : l'état tourne sur un cercle, dans le plan $(q, p)$.
:::

:::propriete id=prop-euler titre="Euler gagne de l'énergie"
Sur ce ressort, un pas d'Euler de taille $h$ multiplie l'énergie par $1 + h^2$.
:::

:::demonstration de=prop-euler
La nouvelle position est $q + hp$, la nouvelle vitesse $p - hq$. La somme de leurs carrés vaut $q^2 + 2hqp + h^2p^2 + p^2 - 2hqp + h^2q^2$. Les termes en $2hqp$ s'annulent. Il reste $(1 + h^2)(q^2 + p^2)$.
:::

Sur une durée $T$, il y a $T/h$ pas. L'énergie est donc multipliée par $(1 + h^2)^{T/h}$, soit environ $e^{hT}$ quand $h$ est petit. Un pas dix fois plus petit divise l'exposant par dix. Il ne l'annule pas.

:::point id=P1 type=nombre reponse="1.09"
Euler, avec un pas de 0,3. Par combien un pas multiplie-t-il l'énergie du ressort ?
:::

## Un pas qui tient {#S3}

:::methode titre="Un pas d'Euler symplectique"
1. Calcule la force à la position actuelle.
2. Mets à jour la vitesse : $P = p - hq$.
3. Déplace la position avec cette nouvelle vitesse : $Q = q + hP$.
:::

:::propriete id=prop-tenir titre="Une grandeur voisine est gardée"
Sur ce ressort, ce pas garde exactement $q^2 + p^2 - hqp$. Si $h < 2$, l'énergie reste donc entre deux bornes, quel que soit le nombre de pas.
:::

:::demonstration de=prop-tenir
On a $p = P + hq$. Donc $(Q^2 + P^2) - (q^2 + p^2) = h^2P^2 - h^2q^2$. De même, $hQP - hqp = (hqP + h^2P^2) - (hqP + h^2q^2) = h^2P^2 - h^2q^2$. Les deux variations sont égales : $C = q^2 + p^2 - hqp$ ne change pas.

Or $qp$ est compris entre $-(q^2 + p^2)/2$ et $(q^2 + p^2)/2$. Donc $C$ est compris entre $(1 - h/2)(q^2 + p^2)$ et $(1 + h/2)(q^2 + p^2)$. Si $h < 2$, le premier facteur est positif, et $q^2 + p^2$ reste entre $C/(1 + h/2)$ et $C/(1 - h/2)$.
:::

:::python
```python
def energie(q, p):
    return (q * q + p * p) / 2

h = 0.1
a, b = 1.0, 0.0    # Euler
q, p = 1.0, 0.0    # symplectique
for n in range(1, 1001):
    a, b = a + h * b, b - h * a
    p = p - h * q
    q = q + h * p
    if n in (10, 100, 1000):
        x = energie(a, b) / 0.5
        y = energie(q, p) / 0.5
        print(n, round(x, 2), round(y, 2))
```
:::

La deuxième colonne est le facteur d'Euler : environ 1,1 après dix pas, 2,7 après cent, près de 21 000 après mille. La troisième reste entre 0,95 et 1,06, comme la démonstration l'annonce.

:::attention
Trois limites. Avec $h = 3$, un seul pas fait passer l'énergie de 0,5 à 36,5 : les bornes n'existent plus. Une énergie qui tient ne dit rien de l'avance ou du retard pris sur le vrai mouvement.

Enfin, la démonstration utilise la force du ressort, proportionnelle à $q$. Un pendule qui monte haut a une force en $\sin q$. En général, aucune grandeur voisine n'est alors gardée exactement : avec un petit pas fixe, l'énergie reste seulement proche de sa valeur, pendant très longtemps.
:::

:::point id=P2 type=nombre reponse="4.8"
$q = 2$, $p = 1$, $h = 0{,}1$. Combien vaut la grandeur gardée, $q^2 + p^2 - hqp$ ?
:::

## Apprendre une énergie {#S4}

:::definition id=def-ham titre="Réseau hamiltonien"
Un hamiltonien est une énergie écrite avec la position $q$ et l'impulsion $p$, c'est-à-dire la masse fois la vitesse. Un réseau hamiltonien reçoit $(q, p)$ et rend un seul nombre, $H$. Le mouvement s'en déduit : $q'$ est la pente de $H$ selon $p$, et $p'$ est l'opposé de sa pente selon $q$.
:::

Jusqu'ici, la masse valait 1, donc $p$ était aussi la vitesse. Ce n'est plus vrai en général. Dans $H = aq^2 + bp^2$, la vitesse est $q' = 2bp$, et la masse vaut $1/(2b)$. Avec $b = 0{,}5$, on retrouve une masse de 1.

:::propriete id=prop-ham titre="H est constante par construction"
Le long du mouvement exact déduit de $H$, la valeur de $H$ ne change pas, que $H$ soit bien ou mal apprise.
:::

:::demonstration de=prop-ham
Notons $A$ la pente de $H$ selon $q$, et $B$ sa pente selon $p$. La valeur de $H$ change à la vitesse $Aq' + Bp'$. Comme $q' = B$ et $p' = -A$, on obtient $AB - BA = 0$.
:::

Pour entraîner le réseau, on ne mesure pas l'énergie. On compare les pentes de $H$ au mouvement observé : la perte vaut $(B - q')^2 + (A + p')^2$.

Si l'on connaît la forme $H = aq^2 + bp^2$, les moindres carrés suffisent : $p' = -2aq$ donne $a$, et $q' = 2bp$ donne $b$. Un réseau sert quand on ne connaît pas la forme.

:::propriete id=prop-double titre="Une perte qui contient des pentes"
Son gradient demande deux dérivations : $H$ par rapport à l'état $(q, p)$, pour obtenir $A$ et $B$, puis la perte par rapport aux poids. Un même poids agit alors par plusieurs chemins, et l'on additionne leurs effets.
:::

:::exemple titre="Deux dérivations sur un neurone"
$H = z^2$, avec $z = wq + up$. Comment $B$, la pente selon $p$, change-t-elle quand $u$ change ? Prends $w = u = q = p = 1$.

--- solution ---

Première dérivation, selon $p$ : $B = 2uz$. Ici $z = 2$, donc $B = 4$.

Seconde dérivation, selon $u$. Ce poids est devant $z$, et aussi dans $z$. Les deux chemins donnent $2z + 2up = 4 + 2 = 6$.

Vérifie avec $u = 1{,}01$ : $B = 2 \times 1{,}01 \times 2{,}01 = 4{,}0602$. La hausse vaut bien environ $6 \times 0{,}01$.

Il reste à multiplier par la dérivée du carré : le gradient de $(B - q')^2$ par rapport à $u$ est $2(B - q') \times 6$.
:::

Dans un vrai réseau, la rétropropagation fait les deux passages. Il faut seulement garder le premier calcul en mémoire, pour pouvoir le dériver à son tour.

Voici les deux réseaux, avec 16 neurones chacun, sur les mêmes mesures bruitées du ressort. L'ordinaire rend directement $q'$ et $p'$. L'autre rend $H$. On les laisse ensuite tourner sur leurs propres prédictions.

:::python
```python
import numpy as np

rng = np.random.default_rng(0)
J = np.array([[0.0, -1.0], [1.0, 0.0]])            # (A, B) devient (B, -A)
X = rng.uniform(-1.5, 1.5, (200, 2))               # q, p
Y = X @ J + rng.normal(0, 0.1, (200, 2))           # q', p' mesurés, avec du bruit

def mouvement(reseau, x, ham):
    W, b, c = reseau
    T = np.tanh(x @ W.T + b)
    if ham:
        return ((1 - T * T) * c) @ W @ J           # première dérivation : les pentes de H
    return T @ c

def entrainer(ham, pas=0.0002):
    W, b = rng.normal(0, 1, (16, 2)), rng.normal(0, 1, 16)
    c = np.zeros(16) if ham else np.zeros((16, 2))
    for t in range(10000):
        T = np.tanh(X @ W.T + b)
        S = 1 - T * T
        if ham:
            R = (S * c) @ W - Y @ J.T              # écarts : A + p' et B - q'
            M = R @ W.T
            D = -2 * T * S * c * M                 # chemin 1 : le poids change z
            gW = D.T @ X + c[:, None] * (S.T @ R)  # chemin 2 : le poids est devant
            gc = (S * M).sum(0)
        else:
            R = T @ c - Y
            D = S * (R @ c.T)
            gW, gc = D.T @ X, T.T @ R
        W, b, c = W - pas * gW, b - pas * D.sum(0), c - pas * gc
    return W, b, c

neufs = rng.uniform(-1.5, 1.5, (200, 2))
for nom, ham in (('ordinaire', False), ('hamiltonien', True)):
    reseau = entrainer(ham)
    f = lambda x: mouvement(reseau, x, ham)
    print(nom, 'erreur de test', round(((f(neufs) - neufs @ J) ** 2).mean(), 5))
    x, h = np.array([[1.0, 0.0]]), 0.1
    for n in range(1, 6284):                       # environ 100 périodes
        k1 = f(x)
        k2 = f(x + h / 2 * k1)
        k3 = f(x + h / 2 * k2)
        k4 = f(x + h * k3)
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if n in (63, 628, 6283):
            print('   pas', n, ' vraie énergie', round((x ** 2).sum() / 2, 3))
```
:::

Lance-le, et lis deux choses : l'erreur de test, puis la vraie énergie après 1, 10 et 100 périodes. Elle vaut 0,5 au départ. Chez l'ordinaire, rien ne la retient : elle peut monter, descendre, ou se fixer à une mauvaise valeur. Chez l'hamiltonien, le mouvement suit de près une ligne de niveau de $H$. Si cette ligne ressemble au vrai cercle, l'énergie va et vient sans s'enfuir. Change la graine `0` et relance : un seul tirage ne suffit pas pour conclure.

Le programme avance avec la méthode de Runge-Kutta d'ordre 4, très précise pour ce pas et cette durée. Le pas symplectique en deux lignes ne convient pas tel quel : il suppose que $H$ est une partie en $q$ plus une partie en $p$, et ce réseau mélange les deux.

En 2019, sur un pendule simulé et filmé, Greydanus et ses coauteurs trouvent des erreurs de test proches : 17 pour le réseau ordinaire, 18 pour le hamiltonien. Les erreurs d'énergie, elles, sont de 9,3 et 0,15, dans l'échelle de leur tableau.

:::point id=P3 type=nombre reponse="16"
$H = 3q^2 + 2p^2$, où $p$ est l'impulsion. En $q = 1$, $p = 4$, combien vaut la vitesse $q'$ ?
:::

## Quand l'énergie se perd {#S5}

On reprend le ressort de masse 1 : $p$ est de nouveau la vitesse.

:::propriete id=prop-frotte titre="Ce que prend le frottement"
Si une force $-cp$ s'ajoute au ressort, l'énergie change à la vitesse $-cp^2$.
:::

:::demonstration de=prop-frotte
$E' = qq' + pp'$. Avec $q' = p$ et $p' = -q - cp$, on obtient $qp - qp - cp^2$.
:::

Sur un vrai pendule, qui frotte un peu, la même étude donne un classement qui dépend du critère. Erreur de test : 2,2 pour le réseau ordinaire, 6,0 pour le hamiltonien. Erreur d'énergie : 390 et 14. Imposer une énergie constante donne de la tenue, et coûte ici de la justesse.

:::attention
Deux erreurs peuvent se cacher l'une l'autre. Euler ordinaire avec $h = 0{,}1$ ajoute autant d'énergie, en moyenne, qu'un frottement $c = 0{,}1$ en retire. La courbe est presque plate, et la simulation est fausse. Teste d'abord sans frottement.
:::

:::point id=P4 type=nombre reponse="-5"
Frottement $c = 0{,}2$, vitesse $p = 5$. À quelle vitesse l'énergie change-t-elle ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Notre réseau suit le pendule à 0,1 % près »"
On te demande s'il peut remplacer la simulation, pour mille périodes.

--- solution ---

« Ce 0,1 % est mesuré sur un pas. Je le fais tourner sur ses propres prédictions, et je trace l'énergie. Si elle glisse toujours du même côté, il ne tiendra pas. Je le compare aussi à un simple pas symplectique, qui ne demande aucun entraînement. Enfin, je demande si le vrai pendule frotte : si oui, l'énergie doit baisser, et je veux que le modèle le montre. »

En deux phrases : « Une petite erreur par pas ne dit rien de la durée. Je regarde l'énergie sur mille périodes, et je la compare à une méthode simple. »
:::

## Récapitulatif {#S7}

:::resume
- Une petite erreur qui va dans le même sens finit par tout emporter.
- Sur le ressort, Euler multiplie l'énergie par $1 + h^2$ à chaque pas.
- Le pas symplectique garde une grandeur voisine de l'énergie.
- Un réseau hamiltonien garde l'énergie apprise, juste ou fausse.
- Quand ça frotte, on ajoute un terme de perte.
:::

:::references
- [greydanus-2019] couvre : le réseau hamiltonien, et sa comparaison avec un réseau ordinaire sur des pendules simulé, réel et filmé. En anglais.
:::
