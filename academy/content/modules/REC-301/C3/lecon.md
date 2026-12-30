## Combien pour jouer ? {#S1}

:::presentation
Un entretien de trading adore les jeux : un dé, une règle, un prix. Trois questions reviennent toujours. Combien vaut le jeu ? Quand faut-il s'arrêter ? Et combien miser ? Ce sont aussi les trois questions d'un trader.
:::

:::objectifs
- Calculer le prix juste d'un jeu.
- Décider de continuer ou de s'arrêter en partant de la fin.
- Transformer une cote en chance, et trouver ton avantage.
- Choisir une mise qui fait grandir ta fortune sans la ruiner.
:::

## Le juste prix {#S2}

:::definition id=def-valeur titre="Valeur d'un jeu"
La valeur d'un jeu est la moyenne de ses gains, chacun compté avec sa probabilité. C'est le prix qui n'avantage personne.
:::

:::point id=P1 type=nombre reponse="6" unite=€
30 % de chances de gagner 20 €, sinon rien. Prix juste, en € ?
:::

## Continuer, ou s'arrêter ? {#S3}

:::definition id=def-recul titre="Raisonner à rebours"
1. Se placer à la dernière étape.
2. Calculer ce qu'elle vaut.
3. Reculer d'une étape.
4. Comparer ce que l'on a avec ce que vaut la suite.
5. Garder le meilleur, et faire la moyenne.
:::

:::point id=P2 type=nombre reponse="30" unite=€
Tu as 40 €. Continuer : 60 % de chances d'avoir 50 €, sinon zéro. Que vaut continuer, en € ?
:::

## Lire une cote {#S4}

:::propriete id=prop-equilibre titre="Chance d'équilibre"
Avec une cote $c$, mise comprise, un pari est favorable quand ta chance dépasse $\frac{1}{c}$.
:::

:::demonstration de=prop-equilibre
Pour 1 € misé, tu récupères $c$ avec la probabilité $p$, donc $pc$ en moyenne. Le pari est favorable si $pc > 1$, c'est-à-dire si $p > \frac{1}{c}$.
:::

:::point id=P3 type=nombre reponse="20" unite=%
Une cote de 5, mise comprise. Chance d'équilibre, en % ?
:::

## Miser, mais combien ? {#S5}

:::propriete id=prop-kelly titre="Mise de Kelly, à gain égal à la mise"
Si la mise est doublée avec la probabilité $p$ et perdue sinon, la part $f$ qui fait croître la fortune le plus vite est $f = 2p - 1$.
:::

:::demonstration de=prop-kelly
Après beaucoup de parties, la fortune est multipliée par $(1 + f)$ une part $p$ du temps, et par $(1 - f)$ le reste du temps. Sa croissance moyenne, en logarithme, est $g(f) = p\ln(1 + f) + (1 - p)\ln(1 - f)$. Sa dérivée est $\frac{p}{1 + f} - \frac{1 - p}{1 - f}$. Elle s'annule quand $p(1 - f) = (1 - p)(1 + f)$, soit $f = 2p - 1$. Avant cette valeur, $g$ monte ; après, elle descend.
:::

Mille joueurs reçoivent 100 € et la même pièce, favorable à 60 %. Seule la mise change :

:::python
```python
import random
import statistics

h = random.Random(1)

def joueur(f):
    m = 100
    for t in range(100):
        if h.random() < 0.6:
            m = m * (1 + f)
        else:
            m = m * (1 - f)
    return m

for f in [0.1, 0.2, 0.4, 0.8]:
    x = [joueur(f) for i in range(1000)]
    k = sum(m < 100 for m in x)
    print('mise', int(100 * f), '%')
    print('  joueur du milieu',
          round(statistics.median(x)))
    print('  sous 100 € :', k)
```
:::

Tous avaient le même avantage. Avec 20 %, le joueur du milieu finit à 749 €. Avec 40 %, il finit à 78 € : il a perdu de l'argent sur un jeu favorable. Avec 80 %, presque tout le monde est ruiné. La mise de 10 % rapporte moins que celle de 20 %, mais seuls 72 joueurs sur mille terminent sous leur point de départ, au lieu de 189.

:::attention
Un avantage réel, connu et répété cent fois est très rare. Dans la vraie vie, ta chance est une estimation. C'est pour cela que l'on mise nettement moins que le calcul, et que l'on ne joue jamais l'argent dont on a besoin.
:::

:::point id=P4 type=nombre reponse="30" unite=%
Mise doublée ou perdue, 65 % de chances. Mise de Kelly, en % ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Un dé, une relance. Combien paies-tu ? »"
Tu réfléchis à voix haute, depuis la fin.

--- solution ---

« Un lancer vaut 3,50 €. Je relance donc 1, 2 et 3, et je garde 4, 5 et 6, qui valent 5 € en moyenne. La moitié du temps 5 €, l'autre moitié 3,50 € : le jeu vaut 4,25 €. Pour prendre le risque, je paierais un peu moins, disons 4 €. » On te demandera sûrement ce qui change avec deux relances. Tu sais déjà : la suite vaut 4,25 €, donc tu relances aussi le 4.
:::

## Récapitulatif {#S7}

:::resume
- Valeur : la moyenne des gains.
- On continue si la suite vaut plus que ce que l'on a.
- Cote $c$ : il faut plus d'une chance sur $c$.
- Trop miser ruine, même avec un avantage.
:::

:::references
- [bertsekas-tsitsiklis] couvre : moyennes et moyennes par étapes ; ouvrage non ouvert, en anglais.
- [jane-street-guide] couvre : valeur d'un jeu et prix proposé ; guide non relu en détail, en anglais.
:::
