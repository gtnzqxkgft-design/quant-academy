## Une machine qui attend {#S1}

:::presentation
Une machine de calcul passe parfois presque tout son temps à attendre ses données. Tu apprends à le voir avec deux divisions, puis à choisir le changement qui aide. Les machines et les modèles de ce chapitre sont inventés.
:::

:::objectifs
- Calculer la durée de lecture et la durée de calcul.
- Comparer l'intensité d'un calcul au seuil d'une machine.
- Lire le modèle du toit.
- Dire quel changement aide, et jusqu'où.
:::

## Lire et calculer {#S2}

On compte les opérations en **Gop** (un milliard d'additions ou de multiplications) et les données en **Go** (un milliard d'octets).

:::definition id=def-durees titre="Deux durées"
La durée de calcul est le nombre d'opérations, divisé par le débit de calcul. La durée de lecture est le nombre d'octets, divisé par le débit de mémoire. Si les deux se recouvrent entièrement, l'ensemble dure autant que la plus longue.
:::

:::attention
Si le programme lit tout avant de calculer, les deux durées s'ajoutent. Avec 10 ms et 8 ms, on attend 18 ms au lieu de 10. La vraie durée est souvent entre les deux.
:::

:::exemple titre="Un jeton pour une personne seule"
Un modèle a 8 milliards de poids de 2 octets. La machine lit 800 Go/s et fait 40 000 Gop/s. Qu'est-ce qui limite ?

--- solution ---

On lit 16 Go, en $16 / 800 = 0{,}02$ s, soit 20 ms. On fait une multiplication et une addition par poids, donc 16 Gop, en 0,4 ms. La mémoire limite. Les calculateurs travaillent 2 % du temps, et l'on ne dépasse pas 50 jetons par seconde.
:::

:::point id=P1 type=nombre reponse="0.4" unite="s"
Un calcul fait 400 Gop et lit 40 Go. La machine fait 2 000 Gop/s et lit 100 Go/s, en même temps. Quelle durée, en secondes ?
:::

## Des opérations par octet {#S3}

:::definition id=def-intensite titre="Intensité et seuil"
L'intensité arithmétique d'un calcul est son nombre d'opérations, divisé par le nombre d'octets lus ou écrits en mémoire. Le seuil d'une machine est son débit de calcul, divisé par son débit de mémoire. Sous le seuil, la mémoire limite. Au-dessus, les calculateurs limitent.
:::

:::propriete id=prop-lot titre="Un lot augmente l'intensité, jusqu'à une limite"
Un tableau de $n \times n$ poids multiplie un lot de $b$ listes de $n$ nombres. Chaque nombre pèse 2 octets, et le tableau est lu une seule fois. L'intensité vaut $\dfrac{bn}{n + 2b}$. Elle augmente avec $b$, et reste sous $\dfrac{n}{2}$.
:::

:::demonstration de=prop-lot
Chaque poids sert une fois par liste, pour une multiplication et une addition : $2bn^2$ opérations. Le tableau pèse $2n^2$ octets. Les listes lues pèsent $2bn$ octets, les listes écrites autant. L'intensité vaut donc $\dfrac{2bn^2}{2n^2 + 4bn}$, et l'on divise le haut et le bas par $2n$.

On écrit ensuite $\dfrac{bn}{n + 2b} = \dfrac{n}{n/b + 2}$. Quand $b$ augmente, $n/b$ diminue, donc le rapport augmente. Comme $n/b$ est positif, le bas dépasse 2 : le rapport reste sous $n/2$.
:::

Pour un lot petit devant $n$, l'intensité est proche de $b$. Une personne seule donne donc environ une opération par octet.

:::attention
Une forte intensité n'est pas un but. Un programme qui fait des opérations inutiles a une intensité plus forte, et ne finit pas plus tôt.
:::

:::point id=P2 type=nombre reponse="12"
Un calcul fait 600 Gop et lit 50 Go. Combien d'opérations fait-il par octet ?
:::

## Le modèle du toit {#S4}

:::definition id=def-toit titre="Le toit"
Le débit atteint au mieux est le plus petit de deux nombres : l'intensité multipliée par le débit de mémoire, et le pic de la machine. Dessiné en fonction de l'intensité, il monte en pente droite, puis devient plat à partir du seuil.
:::

Le programme suivant suit un lot qui grossit, avec un tableau de 512 × 512 poids. La machine lit 500 Go/s et son pic est de 20 000 Gop/s : son seuil est de 40.

:::python
```python
n = 512
mem = 500
pic = 20000
for b in (1, 4, 16, 64, 256):
    i = b * n / (n + 2 * b)
    d = min(i * mem, pic)
    print(b, round(i, 1), round(d))
```
:::

De 1 à 16 personnes, le débit passe de 498 à 7 529 Gop/s. À 64, l'intensité vaut 51,2 : le seuil est franchi, et le pic atteint. À 256, l'intensité monte encore, à 128, mais le débit reste à 20 000.

:::attention
Le toit est un maximum. Si les données ne tiennent pas dans la petite réserve proche des calculateurs, les mêmes octets sont relus. Une intensité de 40 sur le papier tombe à 10 quand chaque octet voyage quatre fois.
:::

:::point id=P3 type=nombre reponse="1200" unite="Gop/s"
Le pic est de 3 000 Gop/s, et la mémoire lit 200 Go/s. Un calcul fait 6 opérations par octet. Quel débit atteint-il au mieux, en Gop/s ?
:::

## Le changement qui aide {#S5}

:::methode titre="Choisir un changement"
1. Calcule la durée de lecture et la durée de calcul.
2. Repère la plus longue.
3. Si c'est la lecture : une mémoire plus rapide, des poids sur moins d'octets, ou un lot plus grand.
4. Si c'est le calcul : des calculateurs plus rapides, ou moins d'opérations.
5. Refais les deux durées après le changement : la limite a pu passer de l'autre côté.
:::

Un lot plus grand ne raccourcit pas le pas. Il fait sortir plus de jetons du même pas, tant que la lecture limite. Au-delà, chacun attend plus longtemps, et le débit total ne monte plus.

Des poids sur 8 bits au lieu de 16 divisent la lecture par deux environ. Le gain de temps n'atteint deux que si la lecture reste la plus longue après le changement, et si la conversion des nombres ne coûte presque rien.

:::point id=P4 type=nombre reponse="4"
Par jeton, la lecture prend 12 ms et le calcul 3 ms, en même temps. La mémoire devient 6 fois plus rapide. Combien de fois plus vite sort un jeton ?
:::

## Comme en entretien {#S6}

:::exemple titre="« On change de carte ? »"
Un service lit ses poids en 30 ms par pas et calcule 1 ms par personne, avec des lots de 5. On propose une carte aux calculateurs trois fois plus rapides, avec la même mémoire. Que réponds-tu ?

--- solution ---

On pose les deux durées. Lecture : 30 ms. Calcul : 5 ms, en même temps. Avec la nouvelle carte, le calcul tombe à moins de 2 ms, et le pas dure encore 30 ms. Avec des lots de 30 sur la carte actuelle, le pas dure aussi 30 ms, mais six fois plus de jetons en sortent.

En deux phrases : « Cette carte accélère la partie que l'on n'attend pas. J'essaierais d'abord des lots plus grands, et je mesurerais la durée du pas avant d'acheter. »
:::

## Récapitulatif {#S7}

:::resume
- Si lire et calculer se recouvrent, la plus longue durée commande.
- L'intensité : des opérations par octet, à comparer au seuil.
- Le toit : une pente (mémoire), puis un plafond (calculateurs).
- Un lot réutilise les poids lus.
- Après un changement, la limite peut se déplacer.
:::

:::references
- [arxiv-int8] couvre : passer à 8 bits la plupart des dimensions d'un modèle, sans perte mesurée. En anglais.
:::
