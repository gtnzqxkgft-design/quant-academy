## Contre qui joue-t-il ? {#S1}

:::presentation
Dire qu'un fonds a gagné 12 % ne dit rien de son gérant. Il faut un point de comparaison juste, et il est facile d'en choisir un mauvais. Ce chapitre donne les questions à poser.
:::

:::objectifs
- Vérifier les qualités d'un indice de référence.
- Corriger une comparaison : dividendes, monnaie, risque, frais.
- Repérer les biais d'un indice de fonds.
- Fabriquer une référence pour un fonds alternatif.
:::

## Un adversaire juste {#S2}

:::definition id=def-reference titre="Indice de référence"
C'est le placement que le client aurait pu choisir à la place du fonds. Il doit être :

- **fixé d'avance**, avant la période mesurée ;
- **clair** : on connaît les titres et leurs poids ;
- **investissable** : on peut vraiment l'acheter ;
- **adapté** au style et aux règles du fonds.
:::

:::point id=P1 type=nombre reponse="8" unite=%
Référence : 60 % d'actions, 40 % d'obligations. Actions : +10 %. Obligations : +5 %. Rendement de la référence, en % ?
:::

## Comparer ce qui est comparable {#S3}

:::methode titre="Quatre vérifications"
1. Dividendes : les compter des deux côtés.
2. Monnaie : la même des deux côtés.
3. Risque : un bêta proche.
4. Frais : comparer ce qui reste au client.
:::

:::point id=P2 type=nombre reponse="1"
Indice de prix : 5 %. Dividendes : 3 %. Fonds, dividendes compris : 9 %. Écart avec une référence juste, en points ?
:::

## Des moyennes trop belles {#S4}

:::definition id=def-biais titre="Trois biais des indices de fonds"
- **Survivant** : les fonds fermés sortent de la moyenne.
- **Remplissage** : le passé d'un fonds est ajouté quand il arrive, et seuls les bons débuts arrivent.
- **Prix lissés** : des actifs peu échangés sont estimés, et leur volatilité paraît faible.

Les bases de fonds alternatifs y sont exposées, car leurs déclarations sont le plus souvent volontaires.
:::

:::point id=P3 type=nombre reponse="5" unite=%
Dix fonds démarrent. Neuf survivent et gagnent 10 %. Le dernier ferme, après avoir perdu 40 %. Moyenne des dix, en % ?
:::

## Et pour un fonds alternatif ? {#S5}

:::definition id=def-melange titre="Référence de même bêta"
Pour un fonds de bêta $\beta$, on place $\beta$ dans l'indice et le reste au taux sans risque :

$$R_{ref} = \beta R_m + (1 - \beta) R_f$$

Un fonds neutre au marché se compare donc au taux sans risque.
:::

:::attention
Le bêta d'un fonds alternatif change avec le temps. Un fonds très calme peut aussi porter un risque rare que le bêta ne montre pas.
:::

:::point id=P4 type=nombre reponse="7" unite=%
Bêta : 0,5. Actions : 12 %. Taux sans risque : 2 %. Rendement de la référence de même bêta, en % ?
:::

## Comme en entretien {#S6}

Un même fonds, quatre références :

```python
fonds = 9
refs = {
    'prix': 6,
    'avec dividendes': 9.5,
    'même bêta (0,7)': 0.7 * 9.5 + 0.3 * 2,
    'taux sans risque': 2,
}
for nom, r in refs.items():
    print(nom, ':', round(fonds - r, 2))
```

De +7 à −0,5 point : le choix de la référence change le verdict. C'est pourquoi on le fixe avant.

:::exemple titre="Relire une fiche de fonds"
« Notre fonds d'actions européennes, bêta 1,2, a gagné 11 %, contre 8 % pour l'indice de prix. » Dividendes de l'indice : 2,5 %. Taux sans risque : 2 %. Que reste-t-il de l'avance ?

--- solution ---

Avec les dividendes, l'indice gagne 10,5 %. Avec un bêta de 1,2, la référence vaut $1{,}2 \times 10{,}5 - 0{,}2 \times 2 = 12{,}2$ %. Le fonds est en retard de 1,2 point. Les 3 points d'avance venaient du choix de l'indice et du risque pris.
:::

## Récapitulatif {#S7}

:::resume
- Une référence se choisit avant, et peut s'acheter.
- Mêmes dividendes, même monnaie, même risque, frais compris.
- Un indice de fonds oublie souvent les perdants.
- Fonds alternatif : bêta en indice, le reste sans risque.
- Un objectif n'est pas une référence.
:::

:::references
- [bkm-investments] couvre : les indices de référence et les biais des fonds alternatifs ; en anglais, ouvrage non ouvert.
- [cfa-programme] couvre : les qualités d'une référence ; en anglais.
- [python-tutoriel-fr] couvre : les boucles et les dictionnaires des programmes.
:::
