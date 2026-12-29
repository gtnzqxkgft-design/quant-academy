## Un nombre plausible {#S1}

:::presentation
Un programme faux affiche des nombres comme un programme juste. La différence se voit seulement si l'on compare à des réponses connues. Ce chapitre t'apprend à écrire ces comparaisons, et à trouver une panne sans tâtonner.
:::

:::objectifs
- Écrire un test qui peut vraiment échouer.
- Choisir les cas limites.
- Vérifier qu'une fonction refuse ce qu'elle doit refuser.
- Chercher une panne avec méthode.
:::

## Un test qui dit oui ou non {#S2}

:::definition id=def-test titre="Test"
Un test est une petite fonction, nommée `test_…`, qui compare un résultat à une réponse connue d'avance, avec `assert`. L'outil `pytest` lance tous les tests et compte ceux qui réussissent. Un test porte sur un seul sujet, et son nom dit lequel.
:::

:::python
```python
def remise(p):
    return p * 9 / 10

def test_remise():
    assert remise(50) == 45

test_remise()
print('ok')
```
:::

:::point id=P1 type=nombre reponse="9"
pytest lance 12 tests, et 3 échouent. Combien ont réussi ?
:::

## Les cas qui font mal {#S3}

:::definition id=def-limites titre="Cas limites"
Les fautes se cachent sur les bords : liste vide, un seul élément, zéro, valeur négative, doublon, borne exacte. Pour une règle entre deux bornes, on essaie juste avant, **sur** la borne, et juste après.
:::

:::attention
Deux nombres à virgule se comparent avec une tolérance : `math.isclose(a, b)`.
:::

:::point id=P2 type=nombre reponse="5"
Un billet est valable de 4 à 25 ans, bornes comprises. Tu essaies 3, 4, 15, 25 et 26 ans. Combien de cas ?
:::

## Tester une erreur {#S4}

:::definition id=def-refus titre="Refus attendu"
Une fonction qui reçoit une donnée impossible lève une erreur claire. Le test vérifie que l'erreur vient, que c'est **la bonne**, et que rien n'a été modifié. Avec pytest : `with pytest.raises(ValueError):`.
:::

:::point id=P3 type=nombre reponse="0"
Le test attend une `ValueError`. La fonction accepte la valeur et ne lève rien. Combien de tests réussissent sur 1 ?
:::

## Trouver la panne {#S5}

:::definition id=def-chasse titre="La chasse méthodique"
Reproduire sur un petit exemple, écrire le test qui échoue, chercher où la valeur devient fausse, corriger **une** chose, relancer tous les tests. Pour chercher, on regarde au milieu du calcul : chaque regard élimine la moitié.
:::

:::point id=P4 type=nombre reponse="6"
Une faute se cache dans 64 lignes. Chaque essai élimine la moitié. Combien d'essais au plus ?
:::

## Comme un quant {#S6}

:::exemple titre="Tester un simulateur"
Comment tester un simulateur, quand personne ne connaît la bonne réponse ?

--- solution ---

On cherche des cas où elle est connue. Aucun ordre : le résultat est 0. Un seul achat gardé jusqu'au bout : on le calcule à la main. Des prix au hasard : aucun gain régulier. Deux fois plus de frais : un résultat plus bas.
:::

:::methode titre="Avant d'annoncer un résultat"
1. Un cas calculé à la main est-il juste ?
2. Les bords sont-ils essayés ?
3. Les données impossibles sont-elles refusées ?
4. Le hasard donne-t-il « rien » ?
5. Tous les tests ont-ils tourné, et combien ?
:::

**Ton tour.** Reprends une fonction que tu as écrite. Trouve trois entrées qui pourraient la casser, et essaie-les.

## Récapitulatif {#S7}

:::resume
- Un test compare à une réponse connue d'avance.
- Les fautes se cachent sur les bords.
- Un refus attendu se teste aussi.
- Panne : petit exemple, test, recherche, une correction.
- Au milieu du calcul : la moitié éliminée.
:::

:::references
- [python-tutoriel-fr] couvre : les exceptions et l'instruction `assert`.
- [mit-6-100l] couvre : les tests et la recherche des pannes ; en anglais.
:::
