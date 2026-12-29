## Un chiffre exact qui trompe {#S1}

:::presentation
Calculer une performance ne suffit pas : il faut la montrer sans tromper. Des normes internationales, les GIPS, disent comment faire. Elles sont volontaires, mais beaucoup de grands clients les exigent.
:::

:::objectifs
- Calculer le rendement d'un composite.
- Passer du brut au net, et du total au rythme annuel.
- Repérer une période, des comptes ou une échelle choisis.
- Construire un tableau de performance honnête.
:::

## Montrer tout le monde {#S2}

:::definition id=def-composite titre="Composite"
C'est la moyenne, pondérée par les montants, de **tous** les comptes réels qu'une société gère librement selon une même stratégie. Un compte qui part y reste jusqu'à son départ.
:::

:::point id=P1 type=nombre reponse="6" unite=%
Deux comptes : 20 M€ à +10 %, et 80 M€ à +5 %. Rendement du composite, en % ?
:::

## Écrire un rapport honnête {#S3}

:::methode titre="Ce que demandent les normes GIPS (extraits)"
1. Au moins cinq ans de résultats, ou depuis le début s'il est plus récent, puis jusqu'à dix ans.
2. Un indice de référence à côté, sur les mêmes années.
3. Pas de rendement annualisé sur moins d'un an.
4. L'écart type annualisé sur trois ans, du fonds et de l'indice.
5. Dire si le rendement est brut ou net de frais.
:::

:::point id=P2 type=nombre reponse="10" unite=%
Un fonds gagne 21 % en tout, sur deux ans. Rythme annuel, en % ?
:::

## Repérer la tromperie {#S4}

:::definition id=def-choix titre="Trois choix qui trompent"
- **La période** : commencer au plus bas, s'arrêter au plus haut.
- **Les comptes** : oublier ceux qui ont perdu, ou les fonds fermés.
- **La simulation** : présenter un calcul sur le passé comme un résultat vécu.
:::

:::attention
Une simulation n'est pas interdite partout, mais elle doit être annoncée comme telle, et séparée des résultats réels. Les règles exactes dépendent du pays et du type de client.
:::

:::point id=P3 type=nombre reponse="25" unite=%
Un fonds vaut 100 au départ, 80 au creux, 100 aujourd'hui. Gain affiché « depuis le creux », en % ?
:::

## Lire comme un client {#S5}

:::methode titre="Cinq questions devant une brochure"
1. Brut ou net ?
2. Depuis quand, et pourquoi cette date ?
3. Contre quel indice, dividendes compris ?
4. Quelle a été la pire année ?
5. Tous les comptes sont-ils dedans ?
:::

:::point id=P4 type=nombre reponse="8" unite=%
Une année à +20 %, puis une année à −10 %. Rendement total, en % ?
:::

## Comme en entretien {#S6}

Le même fonds, selon la date de départ que l'on choisit :

```python
v = [100, 120, 70, 84, 105, 110]
for d in range(5):
    n = 5 - d
    g = v[5] / v[d] - 1
    a = (v[5] / v[d]) ** (1 / n) - 1
    print('depuis', d, ':',
          round(100 * g), '% en tout,',
          round(100 * a, 1), '% par an')
```

De −8 % à +57 % en tout, sans changer un seul nombre de la courbe. Un lecteur averti demande toujours la première date.

:::exemple titre="Corriger une publicité"
« Notre fonds : +75 % depuis 2020 ! » Le fonds date de 2017. Il valait 100 au départ, 60 au creux de 2020, 105 aujourd'hui. Brut de frais. Que faut-il écrire ?

--- solution ---

Depuis le début, le fonds gagne 5 % en tout, avant frais. Il faut toutes les années depuis 2017, le rendement net, et l'indice à côté. Le « +75 % » compare 105 à 60 : le calcul est juste, la date est choisie.
:::

## Récapitulatif {#S7}

:::resume
- Composite : tous les comptes de la stratégie, pondérés.
- Net pour le client, brut pour le gérant : toujours le dire.
- Jamais de rythme annuel sur moins d'un an.
- Méfie-toi de la date, des comptes et de l'échelle.
- Un indice et la pire année, toujours à côté.
:::

:::references
- [gips-2020] couvre : les règles de présentation citées dans ce chapitre ; en anglais, extraits lus.
- [cfa-programme] couvre : les normes GIPS et l'éthique de présentation ; en anglais.
- [python-tutoriel-fr] couvre : les boucles des programmes.
:::
