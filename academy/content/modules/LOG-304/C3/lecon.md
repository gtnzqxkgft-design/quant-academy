## Elle passe devant la porte {#S1}

:::presentation
Un premier plan de tournées est rarement le meilleur. Ce chapitre apprend à l'améliorer : déplacer un client d'une tournée à l'autre, dénouer un croisement, casser un quartier puis le reconstruire. Il apprend aussi à s'arrêter, quand le gain ne paie plus le temps passé. Les données sont fictives.
:::

:::objectifs
- Calculer le gain net d'un client déplacé.
- Reconnaître et dénouer un croisement.
- Comprendre une méthode qui retire des clients puis les replace.
- Décider quand un plan est assez bon.
:::

## Changer un client de tournée {#S2}

:::definition id=def-deplacer titre="Retrait et insertion"
**Retirer** un client situé entre $p$ et $n$ fait gagner $d(p, x) + d(x, n) - d(p, n)$. L'**insérer** entre deux autres arrêts $u$ et $v$ coûte $d(u, x) + d(x, v) - d(u, v)$. Le gain net d'un **déplacement** est le premier nombre moins le second.
:::

:::methode titre="Améliorer par déplacements"
1. Pour chaque client, calculer le gain du retrait.
2. Essayer toutes les places possibles dans toutes les tournées, et garder l'insertion la moins chère.
3. Vérifier la charge du camion, la durée et les horaires.
4. Faire le meilleur déplacement, puis recommencer la liste.
5. Si un camion est plein, essayer un **échange** de deux clients.
:::

:::exemple titre="M. Roche, du mardi"
Karim va de P à Roche (7 km), puis à N (9 km). De P à N : 2 km. Louise va de A à B (3 km) ; par chez Roche, elle ferait 1 km puis 3 km. Faut-il le déplacer ?

--- solution ---

Retrait : $7 + 9 - 2 = 14$ km. Insertion : $1 + 3 - 3 = 1$ km. Gain net : 13 km, si le camion de Louise a la place et si l'heure convient à M. Roche.
:::

:::attention
Un client retiré doit réapparaître ailleurs. Après chaque changement, compte les clients : le total ne doit pas bouger.
:::

:::point id=P1 type=nombre unite="km" reponse="11"
Retirer un client d'une tournée fait gagner 17 km. L'insérer dans une autre allonge celle-ci de 6 km. Quel est le gain net ?
:::

## Dénouer les croisements {#S3}

:::propriete id=prop-croise titre="Un croisement se dénoue"
Avec des distances à vol d'oiseau, une tournée dont deux trajets se croisent peut toujours être raccourcie.
:::

:::demonstration de=prop-croise
Les trajets $AC$ et $BD$ se coupent en un point $O$, et la tournée va de $A$ à $C$, puis, plus loin, de $B$ à $D$. Remplaçons-les par $AB$ et $CD$, en retournant le morceau entre $C$ et $B$. Dans le triangle $AOB$, $AB < AO + OB$. Dans le triangle $COD$, $CD < CO + OD$. En additionnant : $AB + CD < (AO + OC) + (BO + OD) = AC + BD$. La nouvelle tournée est donc plus courte.
:::

:::exemple titre="Le nœud de la gare"
Deux trajets de 9 et 11 km se croisent. On les remplace par deux trajets de 6 et 5 km, dans une tournée de 60 km. Que gagne-t-on ?

--- solution ---

$9 + 11 - 6 - 5 = 9$ km, soit 15 % de la tournée. Le morceau entre les deux se parcourt maintenant dans l'autre sens : il faut revoir l'heure de passage de ces clients.
:::

:::attention
L'absence de croisement ne prouve rien : beaucoup de tournées propres sont trop longues. Et dans une ville, avec de vraies rues et des sens uniques, un trajet qui se recoupe peut être le bon.
:::

:::point id=P2 type=nombre unite="km" reponse="9"
On dénoue un croisement : deux trajets de 15 et 11 km sont remplacés par deux trajets de 9 et 8 km. Combien de kilomètres gagne-t-on ?
:::

## Casser, puis reconstruire {#S4}

:::definition id=def-ruine titre="Ruine et reconstruction"
La méthode **ruine et reconstruction** retire d'un coup plusieurs clients, souvent voisins, puis les replace un par un à l'endroit le moins cher. On garde le nouveau plan s'il est meilleur, ou parfois s'il est à peine moins bon. Schrimpf et trois autres chercheurs l'ont publiée sous ce nom en 2000, avec de très bons résultats sur des problèmes d'entraînement.
:::

:::exemple titre="Six clients en l'air"
Un plan fait 200 km. Sans six clients voisins, il en fait 150. Les replacer coûte 8, 12, 5, 9, 6 et 4 km. Que garde-t-on ?

--- solution ---

Le nouveau plan fait $150 + 44 = 194$ km : 3 % de mieux, on le garde. Si l'essai suivant donne 206 km, on revient à 194. Un essai raté ne coûte que son temps de calcul.
:::

:::python
```python
import math, random

random.seed(4)
pts = [(random.randint(0, 99), random.randint(0, 99))
       for _ in range(30)]

def d(a, b):
    return math.dist(pts[a], pts[b])

def km(t):
    return sum(d(a, b) for a, b in zip(t, t[1:]))

def inserer(t, x):
    c = [d(a, x) + d(x, b) - d(a, b)
         for a, b in zip(t, t[1:])]
    i = c.index(min(c)) + 1
    return t[:i] + [x] + t[i:]

t, reste = [0], list(range(1, 30))
while reste:
    x = min(reste, key=lambda y: d(t[-1], y))
    t.append(x)
    reste.remove(x)
t.append(0)
print('depart', round(km(t)))

for essai in range(1, 1001):
    c = random.choice(t[1:-1])
    p = sorted(t[1:-1], key=lambda y: d(c, y))[:6]
    n = [y for y in t if y not in p]
    random.shuffle(p)
    for x in p:
        n = inserer(n, x)
    if km(n) < km(t):
        t = n
    if essai in (10, 100, 1000):
        print(essai, round(km(t)))
```
```sortie
depart 563
10 514
100 475
1000 475
```
:::

:::attention
Dans ce programme, les neuf cents derniers essais n'apportent rien. Soit le plan est le meilleur, soit la méthode est bloquée : le programme seul ne dit pas lequel. Pour le savoir, il faut une borne, un autre point de départ, ou accepter parfois un petit recul.
:::

:::point id=P3 type=nombre unite="%" reponse="4"
Un plan passe de 200 km à 192 km. De quel pourcentage a-t-il baissé ?
:::

## Savoir s'arrêter {#S5}

:::definition id=def-ecart titre="Ce qu'il reste à gagner"
Une **borne** est une longueur sous laquelle aucun plan ne peut descendre. La différence entre ton plan et la borne est le **plus** que tu puisses encore gagner. Le vrai gain possible est peut-être plus petit, et peut-être nul.
:::

:::methode titre="S'arrêter au bon moment"
1. Chiffrer le gain en euros par an, pas en kilomètres.
2. Le comparer au coût du temps, de l'outil, et du départ retardé.
3. Compter le coût du changement pour les chauffeurs et les clients.
4. Garder de la place pour les commandes qui changeront pendant la nuit.
:::

:::exemple titre="Douze kilomètres par jour"
Un logiciel fait gagner 12 km par jour, 250 jours par an, à 1,20 € le kilomètre. Il coûte 200 € par mois. Faut-il le prendre ?

--- solution ---

Gain : $12 \times 250 \times 1{,}20 = 3\,600$ €. Coût : 2 400 €. Il reste 1 200 € par an. Le seuil est à 8 km par jour : en dessous, il perd de l'argent. On mesure donc le gain réel pendant un mois d'essai, avant de signer pour un an.
:::

:::attention
Un plan calculé au mètre près, la veille, peut être faux le matin. Quand beaucoup de commandes changent, un plan un peu moins court, avec de la place libre, tient mieux.
:::

:::point id=P4 type=nombre unite="€" reponse="4500"
Une amélioration fait gagner 10 km par jour, 300 jours par an. Un kilomètre coûte 1,50 €. Combien cela rapporte-t-il par an ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le tour du cimetière"
À la Toussaint, ma grand-mère fleurit sept tombes, dans trois villages. Mon cousin a calculé le tour le plus court : 41 km, au lieu de 58. Elle a regardé la feuille, puis elle a repris l'ancien chemin. Pourquoi ?

--- solution ---

« Parce que je finis par ton grand-père », a-t-elle dit. Dans le tour de mon cousin, il était troisième. Il a ajouté cette condition, sans discuter. On arrive à 49 km. Ce n'est plus le plus court, c'est le meilleur. Elle a trouvé que c'était un garçon intelligent. Depuis, c'est lui qui conduit. Au dernier arrêt, il reste dans la voiture, et il coupe le moteur.
:::

## Récapitulatif {#S7}

:::resume
Améliore un plan par petits pas : déplacer un client, échanger, dénouer un croisement. Quand plus rien ne bouge, casse un quartier et reconstruis-le, avec le meilleur plan en copie. Chiffre chaque gain en euros, compare-le à une borne, et arrête-toi avant que le temps coûte plus que les kilomètres.
:::

:::references
- [croes-1958] couvre : l'échange de deux trajets dans une tournée.
- [ruine-reconstruction-2000] couvre : la méthode qui retire des clients puis les replace.
- [larson-odoni-tournees] couvre : des tournées que l'on améliore à l'œil, après une méthode rapide.
:::
