## Huit heures du matin {#S1}

:::presentation
Toutes les paires finissent par se casser. Certaines d'un coup, d'autres en silence. Ce chapitre t'apprend à reconnaître les deux, à sortir, et à faire en sorte qu'aucune rupture ne puisse t'emporter.
:::

:::objectifs
- Distinguer un écart de prix d'un changement d'entreprise.
- Détecter une dérive lente avec un cumul.
- Mesurer la perte réelle, quand le prix saute l'arrêt.
- Répartir les paires pour survivre aux ruptures.
:::

:::attention
Les entreprises et les offres de ce chapitre sont inventées.
:::

## Pourquoi a-t-il bougé ? {#S2}

:::definition id=def-rupture titre="Rupture de relation"
Une paire est **rompue** quand la raison qui ramenait son écart a disparu : rachat, scission, changement de métier, nouvelle règle qui ne touche qu'une des deux.
:::

:::point id=P1 type=nombre reponse="6000" unite=€
500 titres vendus à 30 €. Une offre les porte à 42 €. Perte, en € ?
:::

## La dérive silencieuse {#S3}

:::definition id=def-cumul titre="Cumul avec marge"
$c_t = \max(0, \; c_{t-1} + z_t - d)$. La marge $d$ absorbe le hasard ordinaire. L'alarme sonne quand $c_t$ dépasse un seuil.
:::

:::python
```python
import random
import matplotlib.pyplot as plt

g = random.Random(12)
z = [g.gauss(0, 1) for _ in range(80)]
z += [g.gauss(1.2, 1)
      for _ in range(40)]

c, r, alarme = 0, [], None
for i, v in enumerate(z):
    c = max(0, c + v - 0.6)
    r.append(c)
    if c > 6 and alarme is None:
        alarme = i
print('rupture au jour 80')
print('alarme au jour', alarme)

plt.plot(z, label='score')
plt.plot(r, label='cumul')
plt.axhline(6)
plt.legend()
plt.xlabel('jour')
plt.show()
```
:::

Les scores restent presque ordinaires après le jour 80. Le cumul, lui, décolle. Pour surveiller l'autre sens, on fait un second cumul avec $-z_t$.

:::point id=P2 type=nombre reponse="7"
Score moyen après rupture : 1,5. Marge : 0,5. Alarme à 7. Combien de jours en moyenne ?
:::

## Sortir, mais à quel prix ? {#S4}

:::propriete id=prop-saut titre="Arrêt et saut"
Avec $q$ unités, une entrée au score $a$ et un écart type $s$, la perte vaut $q (b - a) s$, où $b$ est le score du **premier prix possible** après l'arrêt, pas l'arrêt lui-même.
:::

:::point id=P3 type=nombre reponse="1000" unite=€
200 unités, entrée à 2, arrêt à 4. L'écart saute à 7. Un écart type vaut 1 €. Perte, en € ?
:::

## Ne pas tout perdre à la fois {#S5}

:::propriete id=prop-dispersion titre="Coût moyen et mauvaise année"
Le coût moyen des ruptures ne dépend pas du nombre de paires. Mais avec $n$ paires égales et sans lien, l'écart type de ce coût est divisé par $\sqrt{n}$.
:::

:::demonstration de=prop-dispersion
Le coût du fonds est la moyenne de $n$ coûts de même espérance et de même variance $V$. L'espérance de la moyenne est la même. Sa variance vaut $\dfrac{nV}{n^2} = \dfrac{V}{n}$ si les coûts sont sans lien. Si toutes les paires se cassent ensemble, elle reste égale à $V$.
:::

:::point id=P4 type=nombre reponse="4" unite=%
10 paires égales. L'une se casse et perd 40 % de sa part. Perte du fonds, en % ?
:::

## Comme un quant {#S6}

:::exemple titre="« Que faites-vous quand une paire explose ? »"
Une question d'entretien.

--- solution ---

Je lis d'abord les nouvelles. Si l'une des deux est rachetée ou change de métier, je ferme les deux côtés ensemble, au prix du moment. Je ne double jamais. Cette paire pèse au plus 4 % du fonds, et aucun métier ne dépasse 20 % : la perte était prévue dans le budget. Puis j'écris ce que j'aurais pu voir plus tôt.
:::

## Récapitulatif {#S7}

:::resume
- Demander pourquoi l'écart a bougé, avant de combien.
- Un cumul voit les dérives lentes.
- Un arrêt n'arrête pas un saut : la taille, si.
- Répartir sur plusieurs métiers, pas seulement plusieurs paires.
:::

:::references
- [gatev-2006] couvre : positions ouvertes en fin de période et risque de non-retour ; article non ouvert, en anglais.
- [bkm-investments] couvre : fonds neutres au marché et paires ; ouvrage non ouvert.
- [mit-18-s096] couvre : séries temporelles en finance ; en anglais.
:::
