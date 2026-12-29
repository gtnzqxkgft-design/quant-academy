## Mille réglages, un gagnant {#S1}

:::presentation
Régler une stratégie, c'est choisir parmi des résultats. Le meilleur doit une partie de son score à la chance, et cette part disparaît sur des données nouvelles. Ce chapitre montre comment garder des données pour la fin, comment avancer dans le temps comme un vrai gérant, et comment éviter que le test ne fuie dans l'apprentissage.
:::

:::objectifs
- Couper un historique en apprentissage, validation et test.
- Mesurer ce qui se perd hors échantillon.
- Construire un walk-forward, glissant ou ancré.
- Purger les jours qui chevauchent une coupure.
:::

## Couper l'historique {#S2}

:::definition id=def-coupe titre="Trois périodes"
- **Apprentissage** : on y essaie autant de réglages qu'on veut.
- **Validation** : on y compare quelques candidats.
- **Test** : on y mesure le candidat retenu, une seule fois.

Les périodes se suivent dans l'ordre du temps, le test à la fin.
:::

:::exemple titre="Répartir vingt ans"
Données de 2005 à 2024 : 50 % pour apprendre, 25 % pour valider. Quelles sont les périodes ?

--- solution ---

Apprentissage : 2005 à 2014. Validation : 2015 à 2019. Test : 2020 à 2024.
:::

:::attention
Un test ouvert deux fois n'est plus un test. Si le premier résultat te fait changer un réglage, la période devient une période de validation, et il te faut d'autres données pour mesurer.
:::

:::point id=P1 type=nombre reponse="6"
Tu as 30 ans de données : 60 % pour apprendre, 20 % pour valider, le reste pour tester. Combien d'années dure le test ?
:::

## Ce qui se perd {#S3}

:::definition id=def-ecart titre="Dégradation hors échantillon"
Avec un Sharpe $S_a$ sur l'apprentissage et $S_h$ hors échantillon, la part perdue est
$$1 - \frac{S_h}{S_a}.$$
Le **surajustement** est le cas où le réglage a surtout appris le hasard : la perte approche alors 100 %.
:::

:::exemple titre="Pourquoi le meilleur baisse"
Un réglage gagne vraiment 2 % par an. Sur l'apprentissage, la chance lui ajoute 6 points. Que faut-il attendre ensuite ?

--- solution ---

Il affiche 8 %, et c'est peut-être pour cela qu'on l'a choisi. Sur des données nouvelles, la chance vaut zéro en moyenne : on attend 2 %. La baisse ne vient pas du marché, mais du choix.
:::

Plus une stratégie a de paramètres, plus elle peut suivre le hasard du passé. Au début, un paramètre de plus aide à décrire la règle. Au-delà d'un certain nombre, le score d'apprentissage monte encore, et le score hors échantillon descend.

:::point id=P2 type=nombre reponse="60" unite=%
Une stratégie a un Sharpe de 2 sur l'apprentissage et de 0,8 hors échantillon. Quelle part du Sharpe est perdue, en % ?
:::

## Avancer pas à pas {#S4}

:::definition id=def-avancer titre="Walk-forward"
1. Régler sur les $a$ dernières années.
2. Mesurer sur les $b$ années suivantes.
3. Avancer de $b$ années, et recommencer.

Une fenêtre **glissante** garde la longueur $a$. Une fenêtre **ancrée** part toujours du début et grandit. Avec $n$ années de données, on fait $\dfrac{n - a}{b}$ étapes.
:::

Les périodes de test, mises bout à bout, forment un seul historique. Leurs gains se composent.

:::exemple titre="Une étape de walk-forward, en Python"
`g[i][t]` est le gain du réglage `i` l'année `t`. Quel réglage garder pour l'année `t` ?

--- solution ---

```python
g = [[2, 2, 0, 5, 1],
     [1, 4, 3, 0, 2]]
a, t = 2, 3
s = [sum(x[t-a:t]) for x in g]
i = s.index(max(s))
print(s, i, g[i][t])
```

Sur les années 1 et 2, les réglages ont gagné 2 et 7. On garde le deuxième, qui gagne 0 l'année 3. Le premier aurait gagné 5, mais on ne pouvait pas le savoir.
:::

:::point id=P3 type=nombre reponse="5"
Tu as 16 ans de données. Tu règles sur 6 ans, puis tu mesures sur 2 ans, et tu avances. Combien d'étapes fais-tu ?
:::

## Couper pour de vrai {#S5}

:::definition id=met-purge titre="Purge et embargo"
Si chaque jour est noté avec le rendement des $h$ jours suivants :
- **purge** : retirer de l'apprentissage les $h$ derniers jours avant la coupure ;
- **embargo** : attendre encore quelques jours après la coupure, le temps que les effets se dissipent.
:::

:::methode titre="Trois fuites à fermer"
1. L'horizon du signal traverse la coupure : purger.
2. Une moyenne ou un remplissage de trous utilise toute la période : le calculer sur l'apprentissage seul.
3. Les jours ont été mélangés : couper par blocs, dans l'ordre du temps.
:::

:::point id=P4 type=nombre reponse="290"
L'apprentissage compte 300 jours. Chaque jour est noté avec le rendement des 10 jours suivants. Combien de jours gardes-tu après la purge ?
:::

## Comme un quant {#S6}

:::exemple titre="Un protocole à écrire avant de commencer"
Que note un chercheur prudent avant d'ouvrir ses données ?

--- solution ---

1. Les dates des trois périodes.
2. La liste des réglages à essayer, et leur nombre.
3. La règle de choix du candidat.
4. Le résultat minimal qui le ferait continuer.
5. L'engagement de publier le test, bon ou mauvais.
:::

Calcule aussi, avant le test, l'erreur type qu'il aura. Un test de deux ans ne peut presque jamais confirmer un Sharpe de 0,5 : mieux vaut le savoir d'avance.

## Récapitulatif {#S7}

:::resume
- Apprendre, valider, tester : dans l'ordre du temps.
- Le test s'ouvre une seule fois.
- Le meilleur réglage doit une part de son score à la chance.
- Walk-forward : régler, mesurer, avancer.
- Purge et embargo autour de chaque coupure.
:::

:::references
- [stanford-cs229] couvre : l'apprentissage, la validation et le test d'un modèle, et le surajustement.
- [bailey-2014] couvre : la performance hors échantillon d'une stratégie choisie parmi beaucoup d'essais ; notice et résumé lus, article non ouvert.
- [python-tutoriel-fr] couvre : les tranches de listes utilisées dans les programmes.
:::
