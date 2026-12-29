## Trois fois la même erreur {#S1}

:::presentation
Une action, une obligation, une option : trois classes qui se ressemblent. Plutôt que de recopier, on écrit une fois ce qui est commun. Ce chapitre montre comment, et surtout quand il vaut mieux faire autrement.
:::

:::objectifs
- Écrire une classe qui part d'une autre.
- Dire quelle méthode sera appelée.
- Compléter le travail de la classe mère avec `super()`.
- Choisir entre « est un » et « a un ».
:::

## Une classe qui part d'une autre {#S2}

:::definition id=def-heritage titre="Classe mère, classe fille"
`class Option(Titre):` dit qu'une option **est un** titre. La fille `Option` reçoit toutes les méthodes de la mère `Titre`, et peut en ajouter. La mère ne change pas.
:::

:::point id=P1 type=nombre reponse="6"
La mère a 4 méthodes. La fille en ajoute 2, avec des noms nouveaux. Combien de méthodes un objet de la fille connaît-il ?
:::

## Quelle méthode est appelée ? {#S3}

:::definition id=def-recherche titre="La recherche d'une méthode"
Pour `o.frais()`, Python regarde dans l'objet, puis dans sa classe, puis dans la classe mère, et ainsi de suite. Il prend la **première** version trouvée. Dans toutes ces méthodes, `self` reste l'objet de départ.
:::

:::point id=P2 type=nombre reponse="20"
`Mere.f` rend 10. `Fille(Mere)` réécrit `f`, qui rend 20. Que rend `Fille().f()` ?
:::

## Appeler la classe mère {#S4}

:::definition id=def-mere titre="`super()`"
`super().prix()` appelle la version de la mère, sur le même objet. Quand la fille écrit son propre `__init__`, elle commence par `super().__init__(…)`.
:::

:::python
```python
class Titre:
    def frais(self):
        return 1

class Option(Titre):
    def frais(self):
        return super().frais() + 2

print(Option().frais())
```
:::

:::point id=P3 type=nombre reponse="105"
`Mere.prix()` rend 100. `Fille.prix()` rend `super().prix() + 5`. Que rend `Fille().prix()` ?
:::

## Être ou avoir {#S5}

:::definition id=def-composition titre="« A un » : la composition"
Un portefeuille **a** des lignes : il les garde dans un attribut, par exemple une liste. Pour calculer sa valeur, il demande la sienne à chaque ligne. On préfère « a un » dès que la phrase « est un » sonne faux.
:::

:::attention
Une fille doit pouvoir remplacer sa mère partout. Sinon, l'héritage est mal choisi.
:::

:::point id=P4 type=nombre reponse="110" unite="€"
Un fonds a deux lignes : 10 titres à 5 €, et 2 titres à 30 €. Que vaut le fonds, en € ?
:::

## Comme un quant {#S6}

:::exemple titre="Comparer des stratégies"
Comment comparer honnêtement deux stratégies ?

--- solution ---

Un seul simulateur, avec les mêmes prix et les mêmes frais. Chaque stratégie est un objet avec une méthode `signal`. Les écarts de résultat viennent alors des stratégies, et de rien d'autre.
:::

:::methode titre="Avant d'écrire une classe fille"
1. La phrase « un … est un … » est-elle vraie ?
2. La fille tient-elle toutes les promesses de la mère ?
3. Un attribut suffirait-il ?
4. Le constructeur appelle-t-il `super().__init__` ?
5. Plus de deux niveaux : est-ce vraiment utile ?
:::

**Ton tour.** Écris une classe `Compte`, puis `CompteJeune`, qui refuse les retraits de plus de 50 €.

## Récapitulatif {#S7}

:::resume
- `class Fille(Mere)` : la fille reçoit tout.
- Python prend la première version trouvée, en remontant.
- `super()` appelle la version de la mère.
- « Est un » : héritage. « A un » : attribut.
- Une fille tient les promesses de sa mère.
:::

:::references
- [python-tutoriel-fr] couvre : l'héritage et la recherche des attributs.
- [mit-6-100l] couvre : les hiérarchies de classes ; en anglais.
:::
