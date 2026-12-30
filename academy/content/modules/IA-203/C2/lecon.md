## Juste, et compté faux {#S1}

:::presentation
Tu as des questions et un corrigé. Il faut maintenant noter. Selon la réponse, tu compareras des lettres, des nombres ou une grille de critères. Quand il faut retrouver une liste, tu mesureras ce qui est montré à tort et ce qui est oublié.
:::

:::objectifs
- Choisir entre comparaison exacte et grille de critères.
- Écrire un critère que deux personnes notent pareil.
- Calculer précision, rappel et score F1.
- Choisir la mesure d'après l'erreur qui coûte le plus.
:::

## Pareil, ou pas ? {#S2}

:::definition id=def-exact titre="Taux de réponses exactes"
C'est la part des réponses égales au corrigé, après un nettoyage décidé à l'avance : majuscules, espaces, écriture des nombres et des dates.
:::

:::attention
Trop stricte, la comparaison refuse « 1250 euros ». Trop large, elle accepte « 30 jours, ou peut-être 60 ». Demander une sortie rangée, une case par information, évite les deux.
:::

:::point id=P1 type=nombre reponse="82" unite="%"
Sur 50 réponses, 41 sont identiques au corrigé après nettoyage. Quel est le taux de réponses exactes ?
:::

## Une grille de critères {#S3}

:::definition id=def-critere titre="Critère"
Un critère est une question fermée, unique, à laquelle deux personnes répondent pareil devant la même réponse. Il peut valoir des points, ou être éliminatoire.
:::

:::point id=P2 type=nombre reponse="85" unite="%"
Une grille de 4 critères sert à noter 20 réponses. On compte 68 oui en tout. Quelle part des cases porte un oui ?
:::

## Trop, ou pas assez {#S4}

:::definition id=def-precision titre="Précision et rappel"
La précision est la part de vrai dans ce que l'outil montre. Le rappel est la part de ce qui existe que l'outil a trouvée.
:::

Un assistant cherche les échéances d'un contrat. Ce programme donne les deux mesures, puis leur score F1, pour trois réglages inventés.

:::python
```python
vrais = {f'e{i}' for i in range(10)}
reglages = {
    'prudent': {'e0', 'e1', 'e2'},
    'moyen': {'e0', 'e1', 'e2', 'e3', 'e4', 'e5', 'x1', 'x2'},
    'large': vrais | {f'x{i}' for i in range(30)},
}
print('réglage  précision  rappel  F1')
for nom, vus in reglages.items():
    bons = len(vus & vrais)
    p, q = bons / len(vus), bons / len(vrais)
    print(f'{nom:8} {p:8.2f} {q:7.2f} {2 * p * q / (p + q):5.2f}')
```
:::

Le réglage prudent ne se trompe jamais, et oublie sept échéances sur dix. Le large les trouve toutes, au milieu de trente fausses. Le moyen a le meilleur F1.

:::point id=P3 type=nombre reponse="50" unite="%"
Un contrat contient 16 échéances. L'assistant en montre 10, dont 8 vraies. Quel est son rappel ?
:::

## Choisir sa mesure {#S5}

:::definition id=def-f1 titre="Score F1"
Le score F1 réunit la précision $p$ et le rappel $q$ : $F_1 = \frac{2pq}{p + q}$. Il reste proche de la plus basse des deux.
:::

:::methode titre="Choisir une mesure"
1. Dis à quoi sert la réponse, et qui s'en sert.
2. Nomme l'erreur qui coûte le plus.
3. Choisis la mesure qui la voit : le rappel pour les oublis, la précision pour les fausses alertes.
4. Compare à un outil bête, qui répond toujours la même chose.
5. Fixe le score à atteindre avant de lancer le test.
:::

:::point id=P4 type=nombre reponse="0,72"
La précision vaut 0,6 et le rappel 0,9. Quel est le score F1 ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre outil lit nos contrats. Est-il bon ? »"
La question est trop large. À toi de la rendre précise.

--- solution ---

« Cela dépend de l'erreur que vous craignez. Pour les échéances, un oubli peut vous coûter une pénalité, donc je regarde d'abord le rappel : il en trouve neuf sur dix. Il montre aussi quelques fausses échéances, environ deux sur dix, qu'une personne écarte en une minute. Pour les résumés, je n'ai pas de réponse unique : j'utilise quatre questions fermées, et une réponse fausse est éliminée, même bien écrite. »
:::

## Récapitulatif {#S7}

:::resume
- Lettres, nombres ou critères : selon la réponse.
- Un critère : une question fermée, une seule.
- Précision : ce qu'il montre. Rappel : ce qu'il trouve.
- F1 punit le déséquilibre.
- La mesure suit l'erreur qui coûte le plus.
:::

:::references
- [arxiv-juge-llm] couvre : notation des réponses libres de modèles ; résumé lu. En anglais.
:::
