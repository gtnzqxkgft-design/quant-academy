## Une idée qui te trotte {#S1}

:::presentation
Cinquième projet : une petite recherche, de l'idée au verdict. Tu écris une hypothèse, tu la mesures sur des centaines d'actions, tu retires les frais, puis tu décides. La plupart des idées échouent : savoir le voir est le vrai savoir-faire.
:::

:::objectifs
- Transformer une intuition en hypothèse testable.
- Mesurer le lien entre un score et la suite, avec des rangs.
- Comparer les groupes extrêmes, frais compris.
- Juger la force d'un résultat en comptant ses essais.
:::

:::attention
Les actions, les scores et les résultats de ce chapitre sont inventés. Rien ici n'est un conseil d'achat.
:::

## Une question qui peut échouer {#S2}

:::definition id=def-hypothese titre="Hypothèse testable"
Une phrase qui donne un score calculable aujourd'hui, une suite mesurable plus tard, et un résultat qui la contredirait.
:::

:::point id=P1 type=nombre reponse="20" unite=%
Prix il y a un an : 50 €. Il y a un mois : 60 €. Aujourd'hui : 57 €. Score sur un an, sans le dernier mois, en % ?
:::

## Deux classements {#S3}

:::definition id=def-lien titre="Corrélation des rangs"
Sans égalité, $\rho = 1 - \dfrac{6 \sum d_i^2}{n(n^2 - 1)}$, où $d_i$ est l'écart entre les deux rangs de l'action $i$. C'est la corrélation ordinaire, calculée sur les rangs.
:::

:::point id=P2 type=nombre reponse="0.8"
Cinq actions, somme des écarts au carré : 4. Corrélation des rangs ?
:::

## Le haut contre le bas {#S4}

:::methode titre="Comparer les groupes"
1. Chaque mois, classe les actions avec le score connu ce jour-là.
2. Forme cinq groupes de même taille.
3. Le mois suivant, calcule la moyenne de chaque groupe.
4. Retire du groupe du haut celui du bas.
5. Retire les frais des actions remplacées.
:::

:::point id=P3 type=nombre reponse="1.2"
Groupe du haut : 1,4 % par mois. Groupe du bas : 0,2 %. Écart, en points ?
:::

## Vrai, ou chanceux ? {#S5}

:::definition id=def-force titre="Force d'un signal"
$t = \dfrac{\bar{x}}{s / \sqrt{n}}$ : la moyenne mensuelle, divisée par son erreur. Pour une seule idée, choisie d'avance, on demande souvent plus de 2. Après des dizaines d'essais, bien davantage.
:::

La recherche entière, sur 200 actions fabriquées et 60 mois :

:::python
```python
import numpy as np
import pandas as pd

g = np.random.default_rng(2)
liens, ecarts = [], []
for mois in range(60):
    score = g.normal(0, 1, 200)
    bruit = g.normal(0, 8, 200)
    suite = 0.4 * score + bruit
    a = pd.Series(score).rank()
    b = pd.Series(suite).rank()
    liens.append(a.corr(b))
    s = suite[np.argsort(score)]
    e = s[-40:].mean() - s[:40].mean()
    ecarts.append(e)

def force(x):
    x = np.array(x)
    e = x.std(ddof=1) / len(x) ** 0.5
    return round(x.mean() / e, 1)

print('lien ', round(np.mean(liens), 3))
print('force', force(liens))
print('écart', round(np.mean(ecarts), 2), '%')
```
:::

Remplace `0.4` par `0` : le score ne vaut plus rien, et la force retombe. Change ensuite la graine plusieurs fois, et regarde combien de fois elle dépasse 2 quand même.

:::point id=P4 type=nombre reponse="3"
100 mois. Lien moyen : 0,06. Écart type des liens : 0,2. Force du signal ?
:::

## Comme un quant {#S6}

:::exemple titre="« Racontez-moi une idée qui n'a pas marché »"
Une question d'entretien.

--- solution ---

Je pensais que les actions les plus échangées montaient ensuite. Score : volume du mois, comparé à l'année. Sur 60 mois, le lien valait 0,01, avec une force de 0,6. Rien. J'aurais pu chercher un autre réglage, mais j'avais écrit d'avance que je m'arrêterais sous 2. J'ai noté l'échec et la raison probable, puis je suis passé à la suite.
:::

## Récapitulatif {#S7}

:::resume
- Une hypothèse peut échouer, sinon elle n'apprend rien.
- Score d'un côté, suite de l'autre, sans contact.
- Un petit lien, souvent répété, peut suffire.
- Compter ses essais, retirer les frais, ouvrir une seule fois les années neuves.
:::

:::references
- [pandas-10-minutes] couvre : rangs et regroupements ; en anglais.
- [bailey-2014] couvre : effet du nombre d'essais ; en anglais, article non ouvert.
:::
