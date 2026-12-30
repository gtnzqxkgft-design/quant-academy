## Douze lundis {#S1}

:::presentation
Tu sais faire pousser un arbre, faire voter une forêt et tu as vu le principe du boosting. Un marché leur pose trois problèmes : le bruit est immense, les jours voisins se ressemblent, et l'effet d'une variable dépend souvent d'une autre. Ce chapitre règle les arbres pour ce terrain, et dit quand une simple droite fait mieux. Les chiffres sont inventés.
:::

:::objectifs
- Dire ce que vaut une coupe et une feuille, face au bruit.
- Rendre les arbres d'une forêt vraiment différents, sans tricher avec le temps.
- Régler le pas et le nombre d'arbres d'un boosting.
- Choisir entre une droite, des arbres, ou la moyenne des deux.
:::

## Une coupe, dans le bruit {#S2}

:::propriete id=prop-coupe titre="Ce que gagne une coupe"
Une coupe isole une part $p$ des jours, de moyenne $a$. Les autres ont pour moyenne $b$. L'erreur carrée moyenne baisse de $p (1 - p) (a - b)^2$. Pour deux moitiés égales, c'est $\left(\frac{a - b}{2}\right)^2$.
:::

:::demonstration de=prop-coupe
La moyenne générale vaut $m = p a + (1 - p) b$. Passer de $m$ à $a$ fait gagner $(a - m)^2$ sur une part $p$, et passer de $m$ à $b$ fait gagner $(b - m)^2$ sur le reste. Or $a - m = (1 - p)(a - b)$ et $b - m = -p(a - b)$. Le total vaut $p(1-p)^2(a-b)^2 + (1-p)p^2(a-b)^2 = p(1-p)(a-b)^2$.
:::

:::point id=P1 type=nombre reponse="0.09"
Une question coupe les jours en deux moitiés, de moyennes 0,4 % et −0,2 %. De combien baisse l'erreur carrée moyenne ?
:::

## Des arbres vraiment différents {#S3}

:::attention
Avec des réponses à $h$ jours, deux jours voisins partagent presque toute leur réponse. Tire des blocs de jours, jamais des jours isolés. Et ne note pas une forêt sur les jours « non tirés » : leurs voisins l'ont été.
:::

:::point id=P2 type=nombre reponse="50"
Tu as 2 000 jours, et des réponses à 40 jours. À peu près combien de réponses n'ont rien en commun ?
:::

## Corriger pas à pas {#S4}

:::methode titre="Le boosting, à petits pas"
1. **Pars** de la moyenne.
2. **Calcule** ce qui reste : la réalité moins la prévision du moment.
3. **Fais pousser** un petit arbre sur ce reste.
4. **Ajoute** une petite part de sa réponse, par exemple 5 %.
5. **Recommence**, et arrête-toi quand une période surveillée ne progresse plus.
:::

:::point id=P3 type=nombre reponse="3"
L'erreur vaut 12. Chaque arbre trouve toute l'erreur qui reste, et on applique la moitié de sa correction. Que reste-t-il après 2 arbres ?
:::

## Droite, ou arbres ? {#S5}

:::propriete id=prop-moyenne titre="La moyenne de deux modèles"
Deux modèles ont la même corrélation $c$ avec la réalité, des prévisions de même taille, et une corrélation $\rho$ entre elles. Leur moyenne a une corrélation $c \sqrt{\frac{2}{1 + \rho}}$ avec la réalité.
:::

:::demonstration de=prop-moyenne
Prends deux prévisions de variance 1. La covariance de leur moyenne avec la réalité ne change pas : $\frac{c + c}{2} = c$, pour une réalité de variance 1. La variance de la moyenne vaut $\frac{1 + 1 + 2\rho}{4} = \frac{1 + \rho}{2}$. La corrélation est donc $c$ divisé par $\sqrt{\frac{1 + \rho}{2}}$.
:::

Fabriquons un marché où la tendance continue le lendemain, mais seulement quand il est calme. Le signal explique environ 3 % des variations. On compare une droite, des arbres, une forêt et un boosting.

:::python
```python
import numpy as np

g = np.random.default_rng(8)

def marche(n):
    x = g.normal(size=(n, 6))                      # 0 : tendance, 1 : calme
    return x, 0.25 * x[:, 0] * (x[:, 1] > 0) + g.normal(size=n)

xa, ya = marche(3000)
xn, yn = marche(6000)
Q = np.arange(0.1, 1, 0.1)

def arbre(x, y, prof, mini, cols):
    if prof == 0 or len(y) < 2 * mini:
        return y.mean()
    haut, choix = 0, None
    for j in g.permutation(x.shape[1])[:cols]:
        for s in np.quantile(x[:, j], Q):
            a = x[:, j] <= s
            n, k = a.sum(), len(y)
            if n < mini or k - n < mini:
                continue
            ecart = y[a].mean() - y[~a].mean()
            if n * (k - n) / k * ecart ** 2 > haut:
                haut, choix = n * (k - n) / k * ecart ** 2, (j, s)
    if choix is None:
        return y.mean()
    a = x[:, choix[0]] <= choix[1]
    return (*choix, arbre(x[a], y[a], prof - 1, mini, cols),
            arbre(x[~a], y[~a], prof - 1, mini, cols))

def lire(t, x):
    if not isinstance(t, tuple):
        return np.full(len(x), t)
    a = x[:, t[0]] <= t[1]
    return np.where(a, lire(t[2], x), lire(t[3], x))

def boosting(n, pas):
    pa, pn = np.full(len(ya), ya.mean()), np.full(len(yn), ya.mean())
    for _ in range(n):
        t = arbre(xa, ya - pa, 2, 100, 6)
        pa, pn = pa + pas * lire(t, xa), pn + pas * lire(t, xn)
    return pa, pn

def foret(n):
    ts = []
    for _ in range(n):
        i = g.integers(len(ya), size=len(ya))
        ts.append(arbre(xa[i], ya[i], 5, 60, 3))
    return [np.mean([lire(t, x) for t in ts], axis=0) for x in (xa, xn)]

w = np.linalg.lstsq(np.c_[np.ones(3000), xa], ya, rcond=None)[0]
droite = [np.c_[np.ones(len(x)), x] @ w for x in (xa, xn)]
fin = arbre(xa, ya, 9, 5, 6)
essais = [('droite', droite), ('arbre profond', [lire(fin, xa), lire(fin, xn)]),
          ('forêt', foret(40)), ('boosting, 40 pas', boosting(40, 0.1)),
          ('boosting, 40 grands', boosting(40, 1.0))]
note = lambda y, p: 100 * (1 - np.sum((y - p) ** 2) / np.sum((y - ya.mean()) ** 2))
print('modèle                appris     neuf')
for nom, (pa, pn) in essais:
    print(f'{nom:20s} {note(ya, pa):5.1f} %  {note(yn, pn):6.1f} %')
```
:::

L'arbre profond est le meilleur sur les jours appris, avec 28,4 %, et le pire sur les jours neufs, avec −22,6 %. Le boosting à grands pas tombe dans le même piège, plus doucement.

La droite tient, à 1,3 %, mais elle ne voit qu'un effet moyen de la tendance. La forêt et le boosting à petits pas font mieux, 1,7 %, car ils ont trouvé que cet effet dépend du calme. Le gain est modeste, sur un marché que nous avons pourtant fabriqué pour eux.

:::point id=P4 type=nombre reponse="0.075"
Deux modèles ont chacun une corrélation de 0,06 avec la réalité, et une corrélation de 0,28 entre eux. Quelle corrélation obtient leur moyenne ?
:::

## Comme un quant {#S6}

:::exemple titre="« Forêt, boosting, ou régression ? »"
On te donne vingt ans de données sur cinq cents actions, trente variables, et un horizon d'un mois. Par quoi commences-tu ?

--- solution ---

« Par compter ce que j'ai vraiment. Vingt ans font 240 mois séparés. Les cinq cents actions bougent en partie ensemble, donc j'ai bien moins que $240 \times 500$ exemples.

Je remplace chaque variable par son rang du mois, pour qu'un seuil garde le même sens dans le temps.

Je commence par une régression freinée : c'est la barre à franchir. Puis un boosting prudent : arbres de deux ou trois questions, feuilles de plusieurs mois, petit pas, arrêt sur une période surveillée.

Je note les deux en avançant la coupure chaque année, avec un mois d'écart. Si le boosting gagne nettement, je cherche quelle interaction il a trouvée. S'ils se valent, je garde leur moyenne, ou le plus simple. »
:::

## Récapitulatif {#S7}

:::resume
- Une belle règle sur douze jours : du hasard.
- De grandes feuilles, comptées en périodes séparées.
- Des blocs de jours, jamais des jours isolés.
- La forêt vote, le boosting corrige.
- Petit pas, puis arrêt surveillé.
- Une droite rate les effets qui dépendent d'un autre.
- Deux modèles différents : leur moyenne.
:::

:::references
- [stanford-cs229] couvre : les arbres de décision, les forêts et le boosting. En anglais.
- [mit-18-05] couvre : l'erreur type d'une moyenne. En anglais.
:::
