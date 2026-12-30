## Un euro de plus {#S1}

:::presentation
Un réseau de cent couches se dérive avec deux règles : multiplier le long d'un chemin, additionner les chemins. Tu vas les appliquer à la main, puis en matrices, puis écrire un petit moteur qui le fait seul.
:::

:::objectifs
- Calculer une pente sur un graphe de calcul.
- Écrire la rétropropagation d'une couche en matrices.
- Construire un moteur de dérivation.
- Vérifier ses pentes et les garder raisonnables.
:::

## Le graphe de calcul {#S2}

:::definition id=def-graphe titre="Graphe de calcul"
On découpe un calcul en petites opérations. Chaque opération est une case, chaque résultat est un trait. Chaque case connaît sa **pente locale** : de combien son résultat varie quand une entrée varie un peu.
:::

:::propriete id=prop-chaine titre="Multiplier, puis additionner"
La pente de la perte $L$ selon un nombre $x$ vaut
$$\frac{\partial L}{\partial x} = \sum_i \frac{\partial L}{\partial u_i} \times \frac{\partial u_i}{\partial x}$$
où les $u_i$ sont les résultats dans lesquels $x$ entre directement.
:::

:::demonstration de=prop-chaine
Si $x$ augmente d'un petit $h$, chaque $u_i$ augmente de $\frac{\partial u_i}{\partial x} h$, à un terme négligeable près. La perte dépend des $u_i$ : au premier ordre, ses variations s'additionnent, chacune multipliée par $\frac{\partial L}{\partial u_i}$. On divise par $h$, et on fait tendre $h$ vers zéro.
:::

:::point id=P1 type=nombre reponse="4"
$f = (a + b) \times c$, avec a = 2, b = 3, c = 4. Quelle est la pente de f selon a ?
:::

## Tout un paquet à la fois {#S3}

:::propriete id=prop-couche titre="Les pentes d'une couche"
Soit $S = X W + b$, où $X$ a $n$ lignes (les exemples) et $W$ a $a$ lignes et $b$ colonnes. Si $D$ est la pente de la perte selon $S$, alors la pente selon $W$ est $X^T D$. Celle selon $X$ est $D W^T$. Celle selon le biais est la somme des lignes de $D$.
:::

:::demonstration de=prop-couche
Le poids $W_{jk}$ agit sur $S_{ik}$ pour chaque exemple $i$, avec la pente locale $X_{ij}$. On additionne les chemins : $\sum_i X_{ij} D_{ik}$. C'est le coefficient $(j, k)$ de $X^T D$. De même, $X_{ij}$ agit sur tous les $S_{ik}$ avec la pente $W_{jk}$, d'où $\sum_k D_{ik} W_{jk}$, le coefficient $(i, j)$ de $D W^T$. Le biais agit sur chaque ligne avec la pente 1.
:::

:::propriete id=prop-softmax titre="La première pente d'un classement"
Les probabilités $p_k$ viennent des scores $s_k$ par $p_k = e^{s_k} / \sum_j e^{s_j}$. La perte vaut $-\ln p_c$, où $c$ est la bonne réponse. Sa pente selon $s_k$ vaut $p_k$ pour une mauvaise réponse, et $p_c - 1$ pour la bonne.
:::

:::demonstration de=prop-softmax
On écrit la perte $-s_c + \ln \sum_j e^{s_j}$. La dérivée du logarithme selon $s_k$ vaut $e^{s_k} / \sum_j e^{s_j} = p_k$. Le terme $-s_c$ ajoute $-1$ quand $k = c$.
:::

:::point id=P2 type=nombre reponse="50"
Un paquet de 32 exemples, 10 entrées, 5 sorties. Combien de nombres dans la pente selon W ?
:::

## Un moteur qui dérive seul {#S4}

:::methode titre="Construire un moteur"
1. Chaque nombre garde sa valeur, sa pente et ses origines.
2. Chaque opération note ses entrées et leurs pentes locales.
3. On range les nombres pour que chacun passe après tous ceux qui l'utilisent.
4. On donne 1 à la perte, et on remonte, en **ajoutant** les pentes.
5. On remet tout à zéro avant le pas suivant.
:::

Le moteur des cartes suit chaque chemin séparément : c'est simple, mais trop lent quand les chemins se multiplient. Celui-ci range d'abord les nombres, puis visite chacun une seule fois. Il apprend la lampe à deux interrupteurs.

:::python
```python
import random

random.seed(1)

class N:
    def __init__(self, v, de=()):
        self.v, self.p, self.de = v, 0.0, de
    def __add__(self, o):
        o = o if isinstance(o, N) else N(o)
        return N(self.v + o.v, ((self, 1), (o, 1)))
    def __mul__(self, o):
        o = o if isinstance(o, N) else N(o)
        return N(self.v * o.v, ((self, o.v), (o, self.v)))
    def coupe(self):
        return N(max(0, self.v), ((self, 1 if self.v > 0 else 0),))
    def remonter(self):
        rang, vus = [], set()
        def visiter(n):
            if id(n) not in vus:
                vus.add(id(n))
                for m, _ in n.de:
                    visiter(m)
                rang.append(n)
        visiter(self)
        self.p = 1.0
        for n in reversed(rang):
            for m, k in n.de:
                m.p += n.p * k

poids = [N(random.uniform(-1, 1)) for i in range(13)]

def reseau(a, b):
    h = [(poids[3 * i] * a + poids[3 * i + 1] * b + poids[3 * i + 2]).coupe() for i in range(3)]
    return h[0] * poids[9] + h[1] * poids[10] + h[2] * poids[11] + poids[12]

cas = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
for pas in range(201):
    perte = N(0)
    for a, b, y in cas:
        e = reseau(a, b) + (-y)
        perte = perte + e * e
    for w in poids:
        w.p = 0.0
    perte.remonter()
    for w in poids:
        w.v -= 0.1 * w.p
    if pas % 50 == 0:
        print(f'pas {pas:3d}   perte {perte.v:.4f}')

print([round(reseau(a, b).v, 2) for a, b, y in cas], 'au lieu de [0, 1, 1, 0]')
```
:::

Personne n'a écrit la dérivée de ce réseau. Le moteur l'a trouvée, à partir de trois opérations.

:::attention
Ce départ a été choisi parmi vingt : six seulement réussissent, les quatorze autres restent bloqués. Change le nombre dans `random.seed` pour le voir. Les pentes sont justes, mais le point de départ compte. C'est le sujet du chapitre suivant.
:::

:::point id=P3 type=nombre reponse="6"
$y = a \times a$, avec a = 3. Quelle pente le moteur accumule-t-il pour a ?
:::

## Vérifier et protéger {#S5}

:::attention
Une pente fausse ne provoque aucune erreur. Compare-la toujours avec une mesure : la perte un cent-millième plus haut, moins la perte un cent-millième plus bas, divisée par deux cent-millièmes.
:::

:::exemple titre="Quand les pentes s'éteignent ou explosent"
Vingt couches. Que devient une pente de 1 ?

--- solution ---

Avec un facteur 0,8 par couche, il reste $0{,}8^{20}$, soit environ 0,01 : le bas du réseau n'apprend presque plus. Avec un facteur 1,5, on obtient $1{,}5^{20}$, soit plus de 3 000 : un seul pas détruit les poids. On vise donc un facteur proche de 1, grâce aux poids de départ, à la normalisation et à une limite sur la longueur des pentes.
:::

:::point id=P4 type=nombre reponse="0.25"
La pente a une longueur de 20. On la limite à 5. Par quel facteur la multiplie-t-on ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Expliquez-moi backward() »"
C'est la commande qui lance la remontée dans PyTorch.

--- solution ---

« Pendant l'aller, la bibliothèque note chaque opération et ses entrées : c'est le graphe de calcul. Au retour, elle part de la perte avec une pente de 1. Elle visite les opérations à l'envers, multiplie par la pente locale et ajoute le résultat à chaque entrée. À la fin, chaque poids connaît sa pente. Comme elle ajoute, il faut remettre à zéro avant le pas suivant. J'ai écrit un petit moteur de ce type pour le comprendre. »
:::

## Récapitulatif {#S7}

:::resume
- Multiplier le long d'un chemin, additionner les chemins.
- L'addition recopie, le produit échange, la coupure ferme.
- La pente a la taille de ce qu'elle corrige.
- Remettre à zéro à chaque pas.
- Mesurer quelques pentes avant de croire les autres.
:::

:::references
- [stanford-cs231n] couvre : graphe de calcul, rétropropagation. En anglais.
:::
