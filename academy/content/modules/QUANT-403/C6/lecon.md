## Convaincre sans tricher {#S1}

:::presentation
Tu sais construire un signal, le tester et mesurer ses risques. Reste à en faire un dossier qu'un inconnu peut vérifier et sur lequel il peut décider. C'est aussi ce qu'on te demandera en entretien : non pas une stratégie miracle, mais un raisonnement complet.
:::

:::objectifs
- Écrire une hypothèse qui peut être fausse.
- Donner un résultat net, avec son incertitude et ses risques.
- Mesurer ce que la stratégie ajoute à un portefeuille.
- Conclure par une décision et une règle d'arrêt.
:::

## La question d'abord {#S2}

:::definition id=def-protocole titre="Protocole"
1. L'hypothèse et les règles, écrites et datées.
2. Les données, connues à la date où l'on décide.
3. Les réglages, sur les premières périodes seulement.
4. Un seul jugement, sur la dernière.
5. Le compte de **tous** les essais.
:::

:::point id=P1 type=nombre reponse="6"
120 réglages sans effet réel, seuil de 5 %. Combien de fausses découvertes attendues ?
:::

## Les bons chiffres {#S3}

:::methode titre="La fiche d'une stratégie"
- Gain net par an, avec les frais supportables.
- Volatilité, ratio de Sharpe, score $t$, nombre d'essais.
- Pire perte et durée pour en sortir.
- Le résultat bloc par bloc.
:::

:::point id=P2 type=nombre reponse="0,4" unite=%
Gain brut : 4 % par an. Rotation : 10 fois le capital. Frais qui effacent tout, en % de chaque échange ?
:::

## Par rapport à quoi ? {#S4}

:::propriete id=prop-ajout titre="Ce qu'une stratégie ajoute"
Portefeuille de ratio de Sharpe $S$. On lui ajoute, à la bonne taille, une stratégie dont l'alpha a pour ratio d'information $I$. Le nouveau ratio vaut

$$\sqrt{S^2 + I^2}$$
:::

:::demonstration de=prop-ajout
L'alpha est, par construction, sans lien avec le portefeuille. Prenons une part $a$ du premier et une part $b$ du second, chacun de volatilité 1. Le ratio vaut $(aS + bI) / \sqrt{a^2 + b^2}$. Il est le plus grand quand $a$ et $b$ sont proportionnels à $S$ et $I$ : on obtient $(S^2 + I^2) / \sqrt{S^2 + I^2}$.
:::

Avec $S = 0{,}4$ et $I = 0{,}3$, le ratio passe à 0,5 : un petit alpha sans lien avec le reste compte déjà.

:::point id=P3 type=nombre reponse="5" unite=%
Stratégie : 8 %. Marché : 6 %. Bêta : 0,5. Alpha, en % ?
:::

## Décider {#S5}

:::methode titre="Conclure"
1. Le gain attendu, avec un ratio réduit par prudence.
2. Une mauvaise année ordinaire, chiffrée.
3. Le montant de départ, et quand on l'augmente.
4. La règle d'arrêt : un nombre et une date.
:::

:::attention
Le score $t$ ne dit pas s'il faut investir. Il dit si le hasard suffit à expliquer le résultat. La décision dépend aussi du risque, des frais et de ce que l'on possède déjà.
:::

:::point id=P4 type=nombre reponse="4" unite=%
Ratio du test : 0,8. Tu en gardes la moitié. Volatilité visée : 10 %. Gain attendu, en % par an ?
:::

## Comme en entretien {#S6}

Une fiche calculée sur deux périodes. Ici, l'alpha réel est connu : 0,3 % par mois.

```python
import numpy as np
g = np.random.default_rng(8)
T = 360
m = g.normal(0.6, 4, T)
r = 0.5 + 0.3 * m
r += g.normal(0, 3, T)
def fiche(n, r, m, f=0.2):
    c = np.cov(r, m)
    b = c[0, 1] / c[1, 1]
    a = r - f - b * m
    e = a.std() / len(a) ** 0.5
    t = a.mean() / e
    print(n, ': bêta', round(float(b), 2),
          ', alpha', round(float(a.mean()), 2),
          ', t', round(float(t), 1))
fiche('240 mois', r[:240], m[:240])
fiche('120 derniers', r[240:], m[240:])
```

L'effet existe, puisque nous l'avons fabriqué. Pourtant, dix ans de test ne suffisent pas toujours à le voir. L'absence de preuve n'est pas une preuve d'absence, et l'inverse est vrai aussi.

:::exemple titre="« Présentez-moi une stratégie »"
Momentum mensuel sur 600 actions. Brut 9 % par an, frais 3,5 %, bêta 0,2, marché 7,5 % au-dessus du taux sans risque. Douze réglages essayés. Volatilité 10 %.

--- solution ---

Net : 5,5 %. Part du marché : 1,5 %. Alpha : 4 %, soit un ratio d'environ 0,4 avant prudence. J'annoncerais 2 % par an, une mauvaise année ordinaire vers −8 %, et le risque d'un rebond brutal. Douze essais : le seuil doit monter. Je proposerais un petit montant, avec un arrêt à −20 % ou après trois ans sans alpha.
:::

## Récapitulatif {#S7}

:::resume
- Une hypothèse écrite avant les chiffres.
- Net de frais, avec l'incertitude et le nombre d'essais.
- L'alpha : ce que la stratégie ajoute.
- Un gain attendu prudent, une mauvaise année chiffrée.
- Une règle d'arrêt décidée à froid.
:::

:::references
- [bkm-investments] couvre : l'alpha, le ratio d'information et la combinaison de portefeuilles ; en anglais, ouvrage non ouvert.
- [mit-18-s096] couvre : les facteurs et les séries temporelles ; en anglais, cours avancé.
- [lo-mackinlay-1988] couvre : un exemple d'étude avec hypothèse, test et limites ; en anglais, article non ouvert.
- [numpy-debutants] couvre : les tableaux du programme ; en anglais.
:::
