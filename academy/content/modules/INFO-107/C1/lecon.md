## Deux portefeuilles qui se mélangent {#S1}

:::presentation
Une fonction oublie tout dès qu'elle a fini. Un **objet**, lui, se souvient. Un compte retient son solde, un portefeuille retient ses titres. Ici, tu écris tes premières classes, tu suis l'état d'un objet, et tu évites le partage involontaire.
:::

:::objectifs
- Écrire une classe avec un constructeur et des méthodes.
- Prédire l'état d'un objet après plusieurs appels.
- Reconnaître deux noms pour un même objet.
- Choisir entre tuple, dictionnaire et classe.
:::

## Un moule, des objets {#S2}

:::definition id=def-classe titre="Classe et objet"
Une **classe** est un moule. L'appeler, comme dans `Compte(10)`, fabrique un **objet** et lance `__init__`. Les valeurs rangées avec `self.nom = …` sont ses **attributs** : chaque objet a les siens.
:::

:::python
```python
class Compte:
    def __init__(self, s):
        self.solde = s

a = Compte(10)
b = Compte(25)
print(a.solde, b.solde)
```
:::

:::point id=P1 type=nombre reponse="4"
La classe `Compte` est écrite une fois. Le programme appelle `Compte(…)` quatre fois. Combien d'objets sont fabriqués ?
:::

## Des méthodes {#S3}

:::definition id=def-methode titre="Méthode et self"
Une **méthode** est une fonction écrite dans la classe. Dans `c.depose(5)`, l'objet `c` devient `self`, et 5 devient le paramètre suivant. Une méthode peut changer l'objet, rendre une valeur, ou les deux.
:::

:::point id=P2 type=nombre reponse="35" unite="€"
Un compte démarre à 20 €. On appelle trois fois `c.depose(5)`. Quel est son solde, en euros ?
:::

## Un objet, plusieurs noms {#S4}

:::propriete id=prop-alias titre="Un second nom"
`b = a` ne copie pas l'objet : `a` et `b` désignent le même. Un changement fait avec l'un se voit avec l'autre. Pour un second objet, il faut un second appel de la classe.
:::

:::attention
Une liste écrite dans la classe, ou donnée comme valeur par défaut, est fabriquée une seule fois. Tous les objets s'en servent. Fabrique-la dans `__init__`.
:::

:::point id=P3 type=nombre reponse="15" unite="€"
`a = Compte(10)`, puis `b = a`, puis `b.depose(5)`. Que vaut `a.solde`, en euros ?
:::

## Quand écrire une classe {#S5}

:::propriete id=met-classe titre="Écrire une classe"
On liste ce que l'objet doit **savoir faire**. On en déduit ce qu'il doit **retenir**. On écrit le constructeur, puis les méthodes, puis un petit essai. Deux valeurs sans règle tiennent dans un tuple.
:::

:::point id=P4 type=nombre reponse="35" unite="€"
Une position achète 10 titres à 20 €, puis 30 titres à 40 €. Quel est son prix moyen d'achat, en euros ?
:::

## Comme un quant {#S6}

:::exemple titre="Un objet neuf par test"
Tu compares deux stratégies avec la classe `Fonds`. Que fais-tu entre les deux ?

--- solution ---

Je crée un nouvel objet pour chaque stratégie, avec le même argent de départ. Réutiliser le premier ferait partir la seconde avec les titres et l'argent de la première.
:::

:::methode titre="Avant de garder une classe"
1. A-t-elle un seul rôle, que je dis en une phrase ?
2. Chaque liste est-elle fabriquée dans `__init__` ?
3. Les règles sont-elles dans les méthodes ?
4. Un objet neuf donne-t-il toujours le même résultat ?
5. Un tuple ou un dictionnaire suffirait-il ?
:::

**Ton tour.** Écris une classe `Tirelire` qui refuse un montant négatif, et essaie de la tromper.

## Récapitulatif {#S7}

:::resume
- Classe : le moule. Objet : ce qui en sort.
- `self.x` : ce que l'objet retient.
- Méthode : elle change l'objet, ou elle répond.
- `b = a` : deux noms, un objet.
- Une classe réunit des données et leurs règles.
:::

:::references
- [python-tutoriel-fr] couvre : le chapitre sur les classes.
- [mit-6-100l] couvre : les objets et les classes ; en anglais.
:::
