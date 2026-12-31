## Deux filtres sur la table {#S1}

:::presentation
Un modèle qui réussit tous ses exemples a peut-être compris. Il a peut-être seulement retenu. Tu apprends à séparer les deux, à mesurer une erreur sur des cas nouveaux, et à dire de combien cette mesure peut se tromper.
:::

:::objectifs
- Séparer l'erreur sur les exemples et l'erreur vraie.
- Calculer le tremblement d'une erreur mesurée.
- Borner l'écart d'un seul modèle avec l'inégalité de Hoeffding.
- Reconnaître les situations où cette borne ne s'applique pas.
:::

## Deux erreurs {#S2}

:::definition id=def-erreurs titre="Erreur mesurée, erreur vraie"
Une source produit des cas au hasard. L'erreur vraie d'un modèle, ou risque vrai, est la chance qu'il se trompe sur un nouveau cas de cette source. L'erreur mesurée, ou risque empirique, est la part de ses fautes sur $n$ cas que l'on a comptés.
:::

Un cahier qui retient chaque exemple a une erreur mesurée nulle sur ces exemples. Son erreur vraie dépend de ce qu'il répond aux cas absents du cahier. L'écart entre les deux peut donc être très grand.

:::point id=P1 type=nombre reponse="0.11" forme=probabilite
Une part de 0,6 des cas est facile, avec une erreur de 0,05. Les autres sont difficiles, avec une erreur de 0,2. Quelle est l'erreur vraie ?
:::

## Une mesure qui tremble {#S3}

:::propriete id=prop-tremble titre="La mesure tourne autour de la vérité"
Un modèle est fixé, et son erreur vraie vaut $p$. Sur $n$ nouveaux cas indépendants de la même source, son erreur mesurée a pour moyenne $p$, et pour écart type $\sqrt{p(1-p)/n}$.
:::

:::demonstration de=prop-tremble
On note $Z_i = 1$ si le modèle se trompe sur le cas $i$, et $0$ sinon. La moyenne de $Z_i$ vaut $p$. Comme $Z_i^2 = Z_i$, sa variance vaut $p - p^2 = p(1-p)$. L'erreur mesurée est $\frac{1}{n}(Z_1 + \dots + Z_n)$ : sa moyenne vaut $p$. Les cas sont indépendants, donc les variances s'ajoutent : la variance de la somme vaut $n\,p(1-p)$. On divise par $n^2$, il reste $p(1-p)/n$.
:::

La démonstration utilise deux fois l'énoncé : le modèle est fixé avant le tirage, et les cas sont indépendants.

:::point id=P2 type=nombre reponse="0.05"
L'erreur vraie vaut 0,2, et le test compte 64 cas. Quel est l'écart type de l'erreur mesurée ?
:::

## Borner l'écart {#S4}

:::propriete id=prop-hoeffding titre="Inégalité de Hoeffding, pour un modèle fixé"
Un modèle est fixé avant le tirage de $n$ cas indépendants de la même source. Pour tout $\varepsilon > 0$, la chance que l'erreur mesurée soit à $\varepsilon$ ou plus de l'erreur vraie est au plus $2e^{-2n\varepsilon^2}$.
:::

:::demonstration de=prop-hoeffding
Soit $S$ la somme des $Z_i - p$. Dépasser l'erreur vraie d'au moins $\varepsilon$, c'est avoir $S \ge n\varepsilon$. Pour $s > 0$, cela revient à $e^{sS} \ge e^{sn\varepsilon}$. L'inégalité de Markov donne un plafond : la moyenne de $e^{sS}$, divisée par $e^{sn\varepsilon}$.

Les cas sont indépendants : la moyenne de $e^{sS}$ est le produit de $n$ moyennes égales. Le logarithme de chacune vaut $\varphi(s) = \ln(1 - p + pe^s) - sp$. On vérifie que $\varphi(0) = 0$ et $\varphi'(0) = 0$. De plus, $\varphi''(s) = q(1-q)$, avec $q = \frac{pe^s}{1 - p + pe^s}$. Ce produit est au plus $\frac{1}{4}$, donc $\varphi(s) \le \frac{s^2}{8}$.

Le plafond devient $e^{-n(s\varepsilon - s^2/8)}$. Il est le plus bas pour $s = 4\varepsilon$, où il vaut $e^{-2n\varepsilon^2}$. Le même calcul vaut pour une mesure trop basse. On ajoute les deux chances, d'où le $2$.
:::

:::methode titre="Annoncer une marge"
- Choisis le risque accepté, $\delta$.
- Calcule $\varepsilon = \sqrt{\ln(2/\delta) / (2n)}$.
- Annonce l'erreur mesurée, plus ou moins $\varepsilon$, avec le risque $\delta$.
:::

La borne vaut pour toutes les erreurs vraies à la fois. Elle est donc prudente. Le programme la compare au risque exact, pour une erreur vraie de 0,5 et un écart de 0,27.

:::python
```python
import math

def exact(n, p, w):
    t = 0
    for k in range(n + 1):
        if abs(k/n - p) >= w:
            c = math.comb(n, k)
            t += c * p**k * (1-p)**(n-k)
    return t

for n in (4, 10, 20):
    b = 2 * math.exp(-2 * n * 0.27**2)
    e = exact(n, 0.5, 0.27)
    print(n, round(e, 3), round(b, 3))
```
:::

Avec 4 cas, le risque exact vaut 0,125 et la borne 1,116 : elle ne dit rien. Avec 10 cas, 0,109 contre 0,465. Avec 20 cas, 0,012 contre 0,108. La borne reste au-dessus, et les deux nombres baissent.

:::point id=P3 type=nombre reponse="9"
50 cas, un écart de 0,3. Combien vaut $2n\varepsilon^2$ ?
:::

## Quand la garantie tombe {#S5}

:::attention
La borne demande un modèle choisi sans ces cas, et des cas indépendants, tirés de la source où le modèle servira. Si une condition manque, le nombre calculé n'est plus une garantie.
:::

Prends 192 modèles qui répondent à pile ou face, et un test de 6 questions. L'erreur vraie de chacun vaut 0,5. En moyenne, 3 ont pourtant tout juste. Si tu gardes l'un d'eux après avoir vu les notes, son erreur mesurée vaut 0, et l'écart vaut 0,5.

La source peut aussi changer. En 2019, quatre chercheurs ont refait les tests de deux jeux d'images connus, en imitant leur fabrication. Les modèles y perdent de 3 à 15 % d'exactitude sur CIFAR-10, et de 11 à 14 % sur ImageNet. Les auteurs l'attribuent à des images un peu plus difficiles, et non à un ancien test trop consulté.

:::point id=P4 type=nombre reponse="3"
48 modèles répondent à pile ou face à 4 questions par oui ou non. Combien ont tout juste, en moyenne ?
:::

## Comme en entretien {#S6}

:::exemple titre="« 95 % de réussite, garanti ? »"
Un fournisseur annonce 5 % d'erreur, mesurés sur 400 cas. Que lui demandes-tu ?

--- solution ---

Je vérifie d'abord les conditions, puis je calcule. Le modèle était-il gelé avant ces 400 cas ? Combien de versions ont été comparées dessus ? Les cas ressemblent-ils aux nôtres, et sont-ils indépendants ? Si tout est en ordre, la marge au risque de 5 % vaut $\sqrt{3{,}69 / 800} \approx 0{,}068$.

En deux phrases : « Vos 5 % peuvent cacher une erreur vraie de près de 12 %. Je voudrais un test sur nos propres cas, tirés au sort, ouvert une seule fois. »
:::

## Récapitulatif {#S7}

:::resume
- L'erreur mesurée se compte. L'erreur vraie s'estime.
- Zéro faute sur les exemples ne sépare pas réciter et comprendre.
- L'erreur mesurée d'un modèle fixé tremble de $\sqrt{p(1-p)/n}$.
- Le risque d'un écart $\varepsilon$ est au plus $2e^{-2n\varepsilon^2}$.
- Quatre fois plus de cas divisent la marge par deux.
- Un modèle choisi avec le test, ou une source qui change, et la garantie tombe.
:::

:::references
- [recht-2019] couvre : la baisse d'exactitude sur des tests refaits, et sa cause selon les auteurs. En anglais.
- [dwork-2015] couvre : pourquoi les garanties supposent une analyse choisie avant de voir les données. En anglais.
- [ng-cs229-2019] couvre : l'inégalité de Hoeffding appliquée à l'erreur d'un modèle. En anglais.
:::
