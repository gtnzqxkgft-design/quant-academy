## Des jours mélangés {#S1}

:::presentation
Tu n'as qu'un seul passé. Comment savoir ce qui aurait pu arriver ? Le bootstrap fabrique des milliers de passés possibles, en retirant au hasard dans tes propres jours. En finance, il faut les tirer par blocs, sinon les mauvaises périodes disparaissent. À la fin, ton Sharpe n'est plus un nombre : c'est un intervalle. Les chiffres sont inventés.
:::

:::objectifs
- Refaire une série par tirage, et mesurer ce que l'on veut dessus.
- Tirer des blocs, pour garder les périodes.
- Choisir une longueur de bloc d'après la mémoire de la série.
- Construire un intervalle, et le lire sans lui faire dire autre chose.
:::

## Retirer dans ses données {#S2}

:::definition id=def-bootstrap titre="Le bootstrap"
On tire au hasard, avec remise, autant de jours que dans la série de départ. On calcule la mesure voulue. On recommence des milliers de fois : la dispersion des résultats montre la part de la chance.
:::

:::point id=P1 type=nombre reponse="6"
Trois rendements, dans l'ordre : 2, 5 et 8. On tire le troisième, le premier, puis encore le troisième. Quelle est la moyenne de ce tirage ?
:::

## Garder les séries {#S3}

:::definition id=def-blocs titre="Le bootstrap par blocs"
On tire des départs au hasard, et l'on garde à chaque fois les $b$ jours qui suivent. Les blocs, mis bout à bout, refont une série de même longueur. Dans chaque bloc, l'ordre est respecté.
:::

:::point id=P2 type=nombre reponse="40"
Tu refais une série de 600 jours avec des blocs de 15 jours. Combien de blocs tires-tu ?
:::

## Choisir la longueur {#S4}

:::propriete id=prop-memoire titre="Le prix de la mémoire"
Si la corrélation entre deux jours séparés de $k$ jours vaut $\rho^k$, la variance de la moyenne d'une longue série est multipliée par $\frac{1 + \rho}{1 - \rho}$.
:::

:::demonstration de=prop-memoire
Prenons des jours de variance 1. La variance de la somme de $n$ jours additionne toutes les corrélations. Un jour situé loin des bords a une corrélation de 1 avec lui-même, puis $\rho$, $\rho^2$, $\rho^3$… de chaque côté. Son total vaut $1 + 2(\rho + \rho^2 + \dots) = 1 + \frac{2\rho}{1 - \rho} = \frac{1 + \rho}{1 - \rho}$. Sans mémoire, il vaudrait 1.
:::

:::point id=P3 type=nombre reponse="100"
À cause de la mémoire d'une série, il faut diviser son nombre de jours par 5. Combien de jours sans lien valent 500 jours de cette série ?
:::

Mettons la méthode à l'épreuve. Nous inventons une série de 1 000 jours où chaque jour ressemble un peu à la veille, avec une corrélation de 0,5. Comme nous l'avons inventée, nous pouvons en fabriquer mille autres, et connaître la vraie marge de son Sharpe. Le bootstrap, lui, n'en voit qu'une à la fois.

:::python
```python
import numpy as np

g = np.random.default_rng(17)
n, rho = 1000, 0.5

def series(combien):
    e = g.normal(size=(n + 50, combien))
    for i in range(1, n + 50):
        e[i] += rho * e[i - 1]
    return 0.05 + e[50:]

def sharpe(x):
    return x.mean(axis=0) / x.std(axis=0) * 250 ** 0.5

def tirages(x, b, combien=400):
    departs = g.integers(0, n, size=(n // b, combien))
    pas = np.arange(b)[:, None, None]
    pos = (departs[None] + pas) % n
    return sharpe(x[pos].reshape(n, combien))

vraie = sharpe(series(1000)).std()
print(f'vraie marge du Sharpe : {vraie:.2f}')
exemples = series(10)
for b in (1, 5, 20, 50, 200, 500):
    m = np.mean([tirages(exemples[:, k], b).std() for k in range(10)])
    print(f'blocs de {b:3d} jours : marge {m:.2f}')

x = exemples[:, 2]
t = np.sort(tirages(x, 20, 2000))
print(f'\nun Sharpe de {sharpe(x):.2f}, entre {t[50]:.2f} et {t[-51]:.2f}')
```
:::

La vraie marge vaut 0,86. En tirant les jours un par un, on trouve 0,50 : on se croit presque deux fois plus sûr que l'on ne l'est. Avec des blocs de 20 jours, on arrive à 0,82. Au-delà, la marge redescend, pour une autre raison : il ne reste plus que quelques blocs à tirer.

La dernière ligne raconte la vie d'un quant. Quatre ans de données, un Sharpe de 0,60, et un intervalle qui va de −0,92 à 2,12. Le vrai Sharpe, que nous avons fixé nous-mêmes, vaut environ 0,7. Impossible de le voir avec une seule série.

## Lire l'intervalle {#S5}

:::methode titre="Un intervalle par bootstrap"
1. **Choisis** la longueur des blocs, d'après la mémoire de la série.
2. **Tire** au moins mille séries, et calcule la mesure sur chacune.
3. **Range** les résultats.
4. **Laisse** la même part en bas et en haut : 2,5 % de chaque côté pour un intervalle à 95 %.
5. **Recommence** avec une longueur deux fois plus courte, puis deux fois plus longue.
:::

:::point id=P4 type=nombre reponse="100"
Tu ranges 4 000 résultats de tirages. Pour un intervalle à 95 %, combien en laisses-tu de chaque côté ?
:::

## Comme un quant {#S6}

:::exemple titre="« Quelle est votre pire baisse ? »"
Ta stratégie a perdu au pire 11 % en huit ans. Un investisseur te demande s'il peut compter sur ce chiffre. Que fais-tu ?

--- solution ---

« Je n'ai qu'un seul passé, et 11 % n'est que ce qui est arrivé. J'ai donc rejoué deux mille histoires de huit ans, par blocs de vingt jours.

Dans la moitié d'entre elles, la pire baisse dépasse 14 %. Dans une sur vingt, elle dépasse 24 %. Avec des tirages jour par jour, j'aurais annoncé 17 %, et je vous aurais trompé : mes mauvaises semaines se suivent.

Je vous propose donc de vous préparer à 25 %. Et je vous préviens : si une crise jamais vue arrive, aucun de ces tirages ne la contient. »
:::

## Récapitulatif {#S7}

:::resume
- Retirer ses propres jours, avec remise.
- Des blocs, pour garder les périodes.
- Trop courts, ils cachent le risque. Trop longs, on n'en a plus.
- La mémoire de la série fixe la longueur.
- On range, on coupe les deux bouts.
- L'intervalle parle d'une moyenne, pas de l'an prochain.
- Une crise absente reste absente.
:::

:::references
- [mit-18-05] couvre : le bootstrap et les intervalles de confiance. En anglais.
- [stanford-cs229] couvre : l'estimation d'une erreur. En anglais.
:::
