## La note ne monte plus {#S1}

:::presentation
L'algorithme espérance-maximisation devine d'où vient chaque point, corrige ses réglages, puis recommence. Tu apprends à démontrer que sa note ne baisse pas, à construire un cas où il reste coincé, et à dire ce que cette montée ne garantit pas.
:::

:::objectifs
- Construire une borne sous la log-vraisemblance.
- Démontrer que la vraisemblance ne baisse à aucun tour.
- Trouver un départ qui bloque l'algorithme.
- Distinguer la convergence de la note et celle des réglages.
:::

La **vraisemblance** est la chance, ou la densité, que le modèle donne aux points observés. La **log-vraisemblance** est son logarithme : c'est la « note » que l'on suit.

## Une borne sous la courbe {#S2}

:::propriete id=prop-jensen titre="Inégalité de Jensen, pour le logarithme"
La moyenne pondérée des logarithmes de nombres positifs ne dépasse pas le logarithme de leur moyenne pondérée. Si tous les poids sont positifs, il y a égalité seulement quand tous ces nombres sont égaux.
:::

:::demonstration de=prop-jensen
Soit $m$ la moyenne. La courbe du logarithme est sous sa tangente en $m$ : pour tout $t > 0$, $\ln t \leq \ln m + \frac{t - m}{m}$. Prends la moyenne des deux côtés. La moyenne de $t - m$ est nulle, il reste : moyenne de $\ln t$ $\leq \ln m$. La tangente ne touche la courbe qu'en $t = m$, d'où le cas d'égalité.
:::

:::definition id=def-borne titre="La borne d'un point"
Un point $x$ vient d'un groupe caché $z$. Soit $p(x, z)$ la chance d'avoir ce groupe et ce point ensemble, et $q(z)$ des parts dont la somme vaut 1. La borne de la **log-vraisemblance** est $B = \sum_z q(z) \ln \frac{p(x, z)}{q(z)}$. La borne de la **vraisemblance** est $e^B$. Avec deux groupes et un partage moitié-moitié, $e^B$ est la racine du produit des deux rapports $\frac{p(x, z)}{q(z)}$.
:::

Pourquoi $B$ est-elle sous la courbe ? La vraisemblance du point est $\sum_z p(x, z) = \sum_z q(z) \frac{p(x, z)}{q(z)}$ : une moyenne de rapports, pondérée par les parts. Jensen donne donc $B \leq \ln \sum_z p(x, z)$. Pour plusieurs points indépendants, on ajoute les bornes $B$.

L'égalité demande des rapports tous égaux. C'est le cas quand $q(z)$ est la probabilité que le point vienne du groupe $z$, calculée avec les réglages actuels.

:::point id=P1 type=nombre reponse="0.6"
Chance de « A et ce point » : 0,12. De « B et ce point » : 0,08. Quelle part donner à A pour que la borne touche la vraisemblance ?
:::

## Une marche qui ne descend pas {#S3}

:::methode titre="Un tour"
1. **Deviner (étape E)** : avec les réglages $\theta_0$, calculer les parts de chaque groupe dans chaque point.
2. **Corriger (étape M)** : garder ces parts, et chercher les réglages $\theta_1$ où la borne est la plus haute.
3. Recommencer depuis $\theta_1$.
:::

:::propriete id=prop-montee titre="La vraisemblance ne baisse pas"
Soit $L$ la log-vraisemblance. Si $\theta_1$ est obtenu à partir de $\theta_0$ par un tour, alors $L(\theta_1) \geq L(\theta_0)$.
:::

:::demonstration de=prop-montee
Les parts sont calculées en $\theta_0$ : la borne touche la courbe, $B(\theta_0) = L(\theta_0)$. Le réglage $\theta_1$ maximise la borne : $B(\theta_1) \geq B(\theta_0)$. La borne vaut pour tout partage, donc aussi en $\theta_1$ avec les anciennes parts : $L(\theta_1) \geq B(\theta_1)$. En mettant bout à bout : $L(\theta_1) \geq B(\theta_1) \geq B(\theta_0) = L(\theta_0)$.
:::

La preuve n'utilise pas tout le maximum : il suffit que la borne ne baisse pas. Un tour qui monte seulement un peu la borne garde donc la garantie.

:::attention
Une baisse nette de la log-vraisemblance signale une erreur de programme. Une baisse infime peut venir des arrondis de l'ordinateur.
:::

:::point id=P2 type=nombre reponse="-15"
La log-vraisemblance vaut −20, et la borne la touche. Après la correction, la borne a monté de 3, et la courbe est 2 au-dessus d'elle. Quelle est la nouvelle log-vraisemblance ?
:::

## Coincé sur un petit sommet {#S4}

**D'abord à la main, avec un algorithme plus simple.** Dans la version **tranchée**, chaque point va en entier au centre le plus proche, puis chaque centre va à la moyenne de ses points. Ce n'est pas l'algorithme espérance-maximisation : il n'y a ni parts, ni vraisemblance. On suit un coût, la somme des carrés des distances. Ce coût ne remonte pas, pour deux raisons. Choisir le centre le plus proche ne peut pas l'augmenter. Aller à la moyenne non plus.

:::python
```python
pts = [0, 2, 10, 12, 100, 102]

def cout(c):
    return sum(min((x - m) ** 2 for m in c) for x in pts)

def tour(c):
    g = [[] for m in c]
    for x in pts:
        d = [abs(x - m) for m in c]
        g[d.index(min(d))].append(x)
    return [sum(p) / len(p) for p in g if p]

for c in ([5, 100, 102], [0, 10, 60]):
    print('départ', c)
    for t in range(4):
        print('   tour', t, '  coût', cout(c), '  centres', c)
        c = tour(c)
```
:::

Le premier départ a un coût de 108. Il descend à 104, puis ne bouge plus. Le second part de bien plus haut, à 3 372, et arrive à 6 en un tour. Un bon coût au départ n'annonce donc pas un bon coût à l'arrivée.

**Ensuite avec trois vraies cloches.** Elles ont le même poids, 1/3, et une largeur fixée à 1. Seuls leurs centres bougent. Cette fois, chaque point se partage entre les trois, et la note est la log-vraisemblance.

:::python
```python
from math import exp, log, pi, sqrt

pts = [0, 2, 10, 12, 100, 102]

def cloches(x, c):
    return [exp(-(x - m) ** 2 / 2) / sqrt(2 * pi) / 3 for m in c]

def note(c):
    return sum(log(sum(cloches(x, c))) for x in pts)

def tour(c):
    s, n = [0, 0, 0], [0, 0, 0]
    for x in pts:
        h = cloches(x, c)
        for k in range(3):
            part = h[k] / sum(h)            # deviner
            n[k] += part
            s[k] += part * x
    return [s[k] / n[k] for k in range(3)]  # corriger

for c in ([5, 100, 102], [0, 10, 100]):
    print('départ', c)
    for t in range(51):
        if t in (0, 1, 50):
            print('   tour', t, '  note', round(note(c), 2), '  centres', [round(m, 2) for m in c])
        c = tour(c)
```
:::

Depuis 5, 100 et 102, la note monte de −65,85 à −63,72. Une cloche se pose en 6, entre deux groupes. Les deux autres se rapprochent de 101 : après 50 tours, elles en sont à moins de 0,2. Depuis 0, 10 et 100, la note passe de −18,11 à −15,11, avec les centres 1, 11 et 101.

L'écart final est d'environ 48,6. Tu peux le retrouver à la main. Avec une cloche en 6 et deux en 101, les distances au carré font $104 + 2 = 106$, contre 6 pour la bonne solution. La moitié de la différence vaut 50. Les deux points de droite profitent de deux cloches au lieu d'une, ce qui rend $2 \ln 2 \approx 1{,}4$.

L'arrivée 6, 101, 101 est un vrai petit sommet : si l'on déplace un peu une cloche, la note baisse. Ce n'est pas le cas de deux cloches confondues au milieu de deux groupes bien séparés, qu'un petit décalage libère. Pour améliorer le résultat, il faudrait envoyer une cloche de droite à gauche. Or elle ne reçoit presque rien des points de gauche, et la note baisserait en chemin.

Jin et ses coauteurs ont montré en 2016 que ce défaut existe dès trois groupes, même bien séparés, de même poids, et avec une infinité de données. Certains mauvais sommets y sont aussi mauvais qu'on veut. Un relecteur a demandé si le départ au hasard, que l'article étudie, compte en pratique quand les groupes se voient bien.

:::methode titre="Réduire le risque"
1. Choisir des départs écartés les uns des autres, et différents entre eux.
2. Lancer l'algorithme depuis chacun.
3. Écarter les essais où une cloche s'est écrasée sur un point.
4. Garder la meilleure note finale parmi les autres.
:::

:::point id=P3 type=nombre reponse="64" unite="%"
Un départ au hasard réussit une fois sur cinq. On en lance deux, indépendants. Quel est le risque que les deux échouent, en % ?
:::

## Ce que la montée garantit {#S5}

**La note.** Une suite qui monte et reste bornée a une limite. Cette limite peut être bien plus basse que le meilleur sommet.

**Les réglages.** Leur convergence est une question à part. C'est sur elle que portait l'erreur de l'article de 1977, repérée par Jeff Wu en 1983. La montée de la vraisemblance, elle, reste un résultat admis.

**Le plafond.** Il peut manquer, quand les largeurs sont libres. Une cloche de largeur $\sigma$ a une hauteur d'environ $0{,}4 / \sigma$. Pose-la sur un seul point et rétrécis-la : la hauteur passe de 4 pour $\sigma = 0{,}1$ à 400 pour $\sigma = 0{,}001$. Si une autre cloche couvre le reste des points, la vraisemblance n'a pas de maximum. On impose donc une largeur minimale.

**L'arrêt.** Si chaque gain vaut $k$ fois le précédent, avec $0 < k < 1$, il reste à gagner $\frac{k}{1 - k}$ fois le dernier gain. Pour $k = 0{,}99$, cela fait 99 fois.

:::point id=P4 type=nombre reponse="20"
La hauteur d'une cloche en son centre vaut environ 0,4 divisé par sa largeur. La largeur vaut 0,02. Quelle est cette hauteur ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Vos groupes changent à chaque lancement »"
Deux lancements sur les mêmes clients donnent des groupes différents. Que répondez-vous ?

--- solution ---

**Raisonner.** Je compare d'abord les notes finales. Si elles sont égales, je regarde si les groupes ont seulement échangé leurs noms. Si elles sont différentes, au moins un des deux lancements s'est arrêté trop bas. Je vérifie aussi les largeurs : une cloche écrasée sur un point gonfle la note sans rien décrire.

**Le dire.** « L'algorithme monte à chaque tour, mais son arrivée dépend du départ. Je lance donc plusieurs départs, j'écarte les cloches écrasées, et je garde la meilleure note parmi les autres. »
:::

## Récapitulatif {#S7}

:::resume
- La moyenne des logarithmes reste sous le logarithme de la moyenne.
- $B$ borne la log-vraisemblance, $e^B$ borne la vraisemblance.
- Le bon partage fait toucher la borne.
- Toucher, monter, rester dessous : la vraisemblance ne baisse pas.
- Dès trois groupes, un mauvais départ peut bloquer l'algorithme.
- La note peut se bloquer trop bas, ou monter sans limite.
- On compare plusieurs départs.
:::

:::references
- [convergence-em-2005] couvre : la vraisemblance qui ne baisse pas, et la convergence des réglages, qui est une autre question. En anglais.
- [jin-2016] couvre : les mauvais sommets dès trois groupes, et l'échec fréquent d'un départ au hasard. En anglais.
- [jin-relectures-2016] couvre : la question d'un relecteur sur l'intérêt pratique du départ au hasard. En anglais.
:::
