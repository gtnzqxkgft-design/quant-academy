## 61e sur 100 {#S1}

:::presentation
Un backtest surappris ressemble à un très bon backtest. Pour les distinguer, il faut des examens. Ce chapitre t'en donne quatre : comparer pendant et après, refaire le partage des données des dizaines de fois, bouger les réglages, et compter ce que coûte chaque opération. À la fin, tu rends un verdict en un mot, avec ses preuves. Les chiffres sont inventés.
:::

:::objectifs
- Mesurer si le classement de l'apprentissage se transmet à la suite.
- Calculer la probabilité de surapprentissage d'un choix.
- Regarder les voisins d'un réglage, et retirer les règles une par une.
- Classer un résultat : robuste, fragile ou surappris.
:::

## Pendant, puis après {#S2}

:::definition id=def-pente titre="La pente entre pendant et après"
Chaque réglage donne un point : son Sharpe pendant l'apprentissage, et son Sharpe après. La pente du nuage dit quelle part d'une avance se garde. Près de 1, le choix se transmet. Près de 0, il ne sert à rien.
:::

:::point id=P1 type=nombre reponse="0.3"
Deux réglages ont un Sharpe de 1 et de 2 pendant l'apprentissage, puis de 0,2 et de 0,5 après. Quand le Sharpe d'apprentissage monte de 1, de combien monte celui d'après ?
:::

## Le champion ailleurs {#S3}

:::definition id=def-pbo titre="La probabilité de surapprentissage"
On coupe l'histoire en blocs. On choisit le champion sur une moitié des blocs, et l'on regarde son rang sur l'autre moitié. On recommence avec tous les partages possibles. La probabilité de surapprentissage est la part des partages où le champion finit dans la mauvaise moitié du classement.
:::

:::point id=P2 type=nombre reponse="30" unite="%"
Sur 70 partages, le champion finit 21 fois dans la mauvaise moitié du classement. Quelle est la probabilité de surapprentissage, en % ?
:::

Comparons deux mondes. Dans le premier, cent réglages n'ont aucune valeur. Dans le second, certains réglages sont vraiment meilleurs que d'autres. Vu de l'apprentissage seul, sauras-tu les distinguer ?

:::python
```python
from itertools import combinations
import numpy as np

g = np.random.default_rng(3)
reglages, blocs, jours = 100, 8, 250
partages = list(combinations(range(blocs), blocs // 2))

def sharpe(somme, carres, n):
    m = somme / n
    return m / np.sqrt(carres / n - m ** 2) * 250 ** 0.5

def examen(vrais):
    x = g.normal(size=(blocs, jours, reglages)) + vrais / 250 ** 0.5
    s, c = x.sum(axis=1), (x ** 2).sum(axis=1)
    out = []
    for p in partages:
        q = [b for b in range(blocs) if b not in p]
        n = jours * len(p)
        pendant = sharpe(s[list(p)].sum(axis=0), c[list(p)].sum(axis=0), n)
        apres = sharpe(s[q].sum(axis=0), c[q].sum(axis=0), n)
        k = pendant.argmax()
        rate = (apres > apres[k]).sum() >= reglages / 2
        out.append((pendant[k], apres[k], rate))
    return np.mean(out, axis=0)

print(f'{len(partages)} partages par histoire, 8 histoires')
print('monde              pendant   après   champion déçu')
for nom, force in (('sans valeur', 0), ('avec de la valeur', 0.8)):
    vrais = force * np.linspace(-1, 1, reglages)
    a, b, r = np.mean([examen(vrais) for _ in range(8)], axis=0)
    print(f'{nom:<19s}{a:5.2f}{b:9.2f}{100 * r:12.0f} %')
```
:::

Pendant l'apprentissage, les deux mondes se ressemblent : 1,24 contre 1,58. Un beau Sharpe ne permet pas de les séparer.

L'examen, lui, tranche. Dans le monde sans valeur, le champion retombe à zéro, et déçoit une fois sur deux : autant tirer au sort. Dans l'autre, il garde 0,55 et ne déçoit que 15 fois sur 100. Remarque qu'il perd quand même les deux tiers de son Sharpe. Perdre n'est pas surapprendre : c'est le prix normal d'un choix parmi cent.

## Bouger les réglages {#S4}

:::methode titre="Tâter le terrain"
1. **Bouge** chaque réglage d'un cran, puis de 20 %, dans les deux sens.
2. **Compare** la moyenne des voisins au réglage choisi.
3. **Retire** les règles une par une.
4. **Enlève** pour de bon celles qui ne servent à rien.
5. **Étudie** celle qui porte tout : pourquoi marche-t-elle, et depuis quand ?
:::

:::point id=P3 type=nombre reponse="80" unite="%"
Un réglage a un Sharpe de 1,25. Ses quatre voisins font 1,0 ; 0,9 ; 1,1 et 1,0. Quelle part de son Sharpe les voisins gardent-ils en moyenne, en % ?
:::

## Rendre un verdict {#S5}

:::definition id=def-verdict titre="Robuste, fragile, surappris"
Un résultat est robuste s'il tient après l'apprentissage, avec d'autres réglages et à chaque période. Il est fragile s'il tient, mais dépend d'un point précis que l'on sait nommer. Il est surappris si rien ne reste après l'apprentissage.
:::

:::point id=P4 type=nombre reponse="0.15" unite="%"
Une stratégie gagne 6 % par an avant les frais, avec 40 opérations par an. Quel coût par opération annule tout le gain, en % ?
:::

## Comme un quant {#S6}

:::exemple titre="« Est-ce que je peux y croire ? »"
Un collègue te confie sa stratégie avant de la présenter. Sharpe de 1,9, choisie parmi 400 réglages. Il te laisse une heure. Que fais-tu ?

--- solution ---

« Dix minutes pour les partages. Je coupe en huit blocs, soit 70 partages. Son champion finit dans la mauvaise moitié 31 fois sur 70, donc 44 %. Le choix n'apporte presque rien.

Vingt minutes pour le relief. Autour du réglage choisi, le Sharpe tombe à 0,5. J'enlève les règles une par une : l'une d'elles porte presque tout, et elle n'agit que huit jours en dix ans.

Vingt minutes pour regarder ces huit jours. Six sont en mars 2020.

Verdict : surappris. Mais je ne m'arrête pas là. Je lui propose de garder l'idée de départ, avec trois réglages au lieu de onze. Le Sharpe d'apprentissage tombe à 0,8, et celui d'après monte à 0,5. C'est moins beau, et c'est vrai. »
:::

## Récapitulatif {#S7}

:::resume
- Le champion perd presque toujours.
- La pente dit si le classement se transmet.
- Beaucoup de partages, pas un seul.
- 50 % de déceptions : autant tirer au sort.
- Un plateau plutôt qu'un pic.
- Retirer les règles une par une.
- Le coût qui annule le gain.
- Un mot, avec ses preuves.
:::

:::references
- [stanford-cs229] couvre : le biais, la variance et le diagnostic d'un modèle. En anglais.
- [mit-18-05] couvre : la régression et la pente d'un nuage. En anglais.
:::
