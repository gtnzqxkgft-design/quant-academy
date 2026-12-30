## Une idée, ou cinq cents {#S1}

:::presentation
Tester une idée est facile. En tester mille l'est aussi, et c'est là que les ennuis commencent : même sans aucun signal, quelques p-valeurs seront minuscules. Ce chapitre t'apprend deux promesses différentes. La première protège toute la liste contre une seule erreur. La seconde accepte une petite part de faux, pour ne pas rater les vrais. Les chiffres sont inventés.
:::

:::objectifs
- Corriger une p-valeur par le nombre d'essais.
- Appliquer la méthode de Holm, et savoir où s'arrêter.
- Appliquer la méthode de Benjamini-Hochberg, et lire son résultat.
- Choisir entre les deux selon le prix d'une erreur.
:::

## Le risque d'une liste {#S2}

:::propriete id=prop-bonferroni titre="La correction de Bonferroni"
Si l'on fait $n$ tests, chacun au seuil $\frac{\alpha}{n}$, la chance d'avoir au moins un faux dans la liste ne dépasse pas $\alpha$, même si les tests sont liés entre eux.
:::

:::demonstration de=prop-bonferroni
La chance qu'au moins un événement arrive ne dépasse jamais la somme des chances de chacun. Chaque test sans effet réel a une chance $\frac{\alpha}{n}$ de passer. Il y en a au plus $n$. La somme vaut donc au plus $n \times \frac{\alpha}{n} = \alpha$.
:::

:::point id=P1 type=nombre reponse="0.2" unite="%"
Tu fais 25 tests, avec un risque de famille de 5 %. Quel seuil Bonferroni donne-t-il à chaque test, en % ?
:::

## Descendre la liste {#S3}

:::methode titre="Holm"
1. **Range** les p-valeurs, de la plus petite à la plus grande.
2. **Compare** la première à $\frac{\alpha}{n}$, la deuxième à $\frac{\alpha}{n - 1}$, la troisième à $\frac{\alpha}{n - 2}$, et ainsi de suite.
3. **Garde** chaque idée qui passe.
4. **Arrête-toi** au premier échec : toutes les suivantes sont refusées.
:::

:::point id=P2 type=nombre reponse="0.625" unite="%"
Dix p-valeurs sont rangées, avec un risque de famille de 5 %. Les deux premières sont acceptées. Quel est le seuil de Holm pour la troisième, en % ?
:::

## Accepter quelques erreurs {#S4}

:::definition id=def-fdr titre="Le taux de fausses découvertes"
C'est la part moyenne de faux parmi les signaux que l'on garde. Si l'on n'en garde aucun, on la compte pour zéro.
:::

:::methode titre="Benjamini-Hochberg"
1. **Range** les p-valeurs, de la plus petite à la plus grande.
2. **Calcule** le seuil de chaque rang $k$ : $\frac{k}{n} \times q$, où $q$ est le taux accepté.
3. **Cherche** le dernier rang dont la p-valeur passe.
4. **Garde** tous les signaux jusqu'à ce rang, même ceux qui avaient échoué en route.
:::

:::attention
La promesse vaut quand les tests sont sans lien, ou liés dans le même sens. Pour des signaux qui s'opposent fortement, il faut une version plus sévère.
:::

:::point id=P3 type=nombre reponse="2" unite="%"
Vingt signaux sont testés, avec 10 % de fausses découvertes acceptées. Quel est le seuil du quatrième rang, en % ?
:::

## La bonne question {#S5}

Fabriquons 1 000 signaux, dont 100 vrais. La force des preuves vaut 0 en moyenne pour les faux, et 3 pour les vrais. On recommence deux cents fois, avec quatre façons de décider.

:::python
```python
import numpy as np
from scipy.stats import norm

g = np.random.default_rng(6)
n, vrais, tours = 1000, 100, 200
rang = np.arange(1, n + 1)

def sans(p):
    return int((p <= 0.05).sum())

def bonferroni(p):
    return int((p <= 0.05 / n).sum())

def holm(p):
    rate = np.nonzero(p > 0.05 / (n - rang + 1))[0]
    return int(rate[0]) if len(rate) else n

def decouvertes(p):
    passe = np.nonzero(p <= rang / n * 0.10)[0]
    return int(passe[-1]) + 1 if len(passe) else 0

regles = {'aucune correction': sans, 'Bonferroni, 5 %': bonferroni,
          'Holm, 5 %': holm, 'découvertes, 10 %': decouvertes}
bilan = {nom: [] for nom in regles}
for _ in range(tours):
    z = g.normal(size=n)
    z[:vrais] += 3
    p = norm.sf(z)
    ordre = np.argsort(p)
    for nom, regle in regles.items():
        gardes = ordre[:regle(p[ordre])]
        bilan[nom].append((len(gardes), int((gardes >= vrais).sum())))
print('règle                 gardés    faux   au moins un faux')
for nom, v in bilan.items():
    v = np.array(v)
    print(f'{nom:<20s}{v[:, 0].mean():8.1f}{v[:, 1].mean():8.1f}'
          f'{100 * (v[:, 1] > 0).mean():12.0f} %')
```
:::

Sans correction, on garde 135 signaux, et un tiers sont faux. Avec Bonferroni ou Holm, un faux n'apparaît que 4 fois sur 100, comme promis. Mais il ne reste que 19 signaux : quatre vrais sur cinq ont été jetés. Ici, Holm n'aide presque pas, parce que la liste est longue.

La dernière ligne garde près de 80 signaux, dont moins de 8 faux. La liste contient toujours un faux quelque part, et pourtant c'est elle qui sauve le plus de vrais. Les deux promesses sont tenues : ce n'est simplement pas la même.

:::point id=P4 type=nombre reponse="4"
Tu gardes 40 signaux, avec un taux de fausses découvertes de 10 %. Combien de faux attends-tu en moyenne ?
:::

## Comme un quant {#S6}

:::exemple titre="« J'ai trouvé douze signaux »"
Un collègue a testé 300 signaux. Douze ont une p-valeur sous 2 %. Il veut les présenter demain. Que lui dis-tu ?

--- solution ---

« Sur 300 signaux sans aucune valeur, six passeraient sous 2 % par hasard. Tu en as douze : il y a peut-être quelque chose, mais la moitié est sans doute fausse.

Range-les. Pour garder le douzième avec 20 % de fausses découvertes, il faudrait une p-valeur sous $12 / 300 \times 20 = 0{,}8$ %. Regarde lesquels passent leur seuil, en partant du bas.

Ensuite, prends les années que tu n'as pas utilisées, et teste seulement ceux-là, avec Holm. Demain, présente ceux qui restent, et dis que tu en as essayé 300. Ce nombre te rendra plus crédible, pas moins. »
:::

## Récapitulatif {#S7}

:::resume
- Une p-valeur, avec le nombre d'essais.
- Bonferroni : multiplie par le nombre d'essais.
- Holm : même promesse, seuils plus larges, arrêt au premier échec.
- Benjamini-Hochberg : le dernier rang qui passe.
- Une erreur coûte cher : Holm. On trie des pistes : fausses découvertes.
- Regarder, c'est déjà essayer.
- Confirmer sur des données neuves.
:::

:::references
- [mit-18-05] couvre : la p-valeur et le problème des tests répétés. En anglais.
- [stanford-cs229] couvre : le choix d'un modèle parmi plusieurs. En anglais.
:::
