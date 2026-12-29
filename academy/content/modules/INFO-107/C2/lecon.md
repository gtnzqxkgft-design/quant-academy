## L'ordre sans nom {#S1}

:::presentation
Tes objets savent agir. Il leur manque de se présenter, de se comparer, de s'additionner. Python prévoit pour cela des méthodes aux noms étranges, avec deux traits de chaque côté. Tu les écris, et c'est Python qui les appelle.
:::

:::objectifs
- Donner à un objet une présentation utile.
- Distinguer « égaux » et « le même objet ».
- Donner un sens à `+`, `<` et `len`.
- Écrire une classe de données en quelques lignes.
:::

## Un objet qui se présente {#S2}

:::definition id=def-repr titre="La méthode `__repr__`"
`__repr__(self)` rend un **texte** qui présente l'objet. `print`, les listes et les messages d'erreur s'en servent. `__str__`, si elle existe, sert à `print` seul.
:::

:::point id=P1 type=nombre reponse="5"
On affiche une liste de 5 ordres, une seule fois. Combien de fois `__repr__` de la classe `Ordre` est-elle appelée ?
:::

## Égaux, ou le même {#S3}

:::definition id=def-eq titre="La méthode `__eq__`"
`a == b` appelle `a.__eq__(b)`. Sans elle, deux objets sont égaux seulement s'ils sont le même. `a is b` demande toujours si c'est le même objet. `in`, `count` et `index` utilisent `==`.
:::

:::attention
Une classe avec `__eq__` et sans `__hash__` ne peut plus entrer dans un `set` ni servir de clé.
:::

:::point id=P2 type=nombre reponse="2"
`__eq__` compare les valeurs. La liste contient `Euro(5)`, `Euro(10)` et `Euro(5)`. Que donne `l.count(Euro(5))` ?
:::

## Donner un sens aux opérateurs {#S4}

:::definition id=def-operateurs titre="Opérateurs"
`a + b` appelle `__add__`, `a < b` appelle `__lt__`, `len(a)` appelle `__len__`. Une addition rend un **nouvel** objet. Avec `__lt__`, les fonctions `sort`, `min` et `max` savent ranger tes objets.
:::

:::python
```python
class Pas:
    def __init__(self, x):
        self.x = x

    def __add__(self, b):
        return Pas(self.x + b.x)

print((Pas(2) + Pas(3)).x)
```
:::

:::point id=P3 type=nombre reponse="5"
Un panier contient 3 titres, un autre 2 titres différents. `+` les réunit. Que donne `len(a + b)` ?
:::

## La classe en trois lignes {#S5}

:::definition id=def-dataclass titre="Dataclass"
Avec `@dataclass` au-dessus de la classe, on liste les champs : `prix: float`. Python écrit `__init__`, `__repr__` et `__eq__`. Avec `frozen=True`, l'objet ne se modifie plus : `replace(a, prix=12)` en fabrique un autre.
:::

:::point id=P4 type=nombre reponse="0"
Une dataclass a 3 champs. Combien de lignes `self.x = x` dois-tu écrire toi-même ?
:::

## Comme un quant {#S6}

:::exemple titre="Un ordre"
Comment représenter un ordre envoyé au marché ?

--- solution ---

Une dataclass figée : titre, sens, quantité, prix, heure. La présentation est lisible dans le journal, deux ordres se comparent, et rien ne peut le modifier après l'envoi. Une annulation est un **autre** objet.
:::

:::methode titre="Avant d'ajouter une méthode spéciale"
1. Le sens est-il évident pour quelqu'un d'autre ?
2. `+` rend-il un nouvel objet ?
3. `==` accepte-t-il un objet d'une autre classe ?
4. Des nombres à virgule : faut-il une tolérance ?
5. Une dataclass suffirait-elle ?
:::

**Ton tour.** Écris une classe `Carte` (valeur, couleur) et trie une main de cinq cartes.

## Récapitulatif {#S7}

:::resume
- `__repr__` rend un texte court et utile.
- `__eq__` : égaux en valeur. `is` : le même objet.
- `__add__`, `__lt__`, `__len__` : `+`, tri, longueur.
- `@dataclass` écrit les méthodes de base.
- `frozen=True` : un objet que l'on ne modifie plus.
:::

:::references
- [python-tutoriel-fr] couvre : les classes et les dataclasses.
- [mit-6-100l] couvre : les méthodes spéciales ; en anglais.
:::
