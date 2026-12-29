## Six cents lignes {#S1}

:::presentation
Tu sais écrire des classes et des tests. Il reste à les assembler en un petit projet que quelqu'un d'autre peut lancer. Le fil conducteur : un système de planètes fictif, lu dans un fichier, calculé, puis résumé.
:::

:::objectifs
- Découper un programme en fichiers qui ont chacun un rôle.
- Construire le calcul d'abord, avec ses tests.
- Protéger le lancement et lire des données imparfaites.
- Livrer un projet que l'on peut refaire ailleurs.
:::

## Un fichier, un rôle {#S2}

:::definition id=def-module titre="Module"
Un module est un fichier Python que l'on importe. On sépare : lire les données, calculer, afficher, tester. Les dépendances vont dans **un seul sens** : le système connaît les planètes, une planète ne connaît pas le système.
:::

:::point id=P1 type=nombre reponse="4"
Un projet sépare la lecture, le calcul, l'affichage et les tests. Combien de fichiers Python au minimum ?
:::

## Le calcul d'abord {#S3}

:::definition id=def-coeur titre="Le cœur du projet"
On commence par une phrase qui dit le but, puis un exemple calculé à la main. On écrit ensuite la plus petite pièce de calcul et ses tests, puis celle qui l'utilise. La lecture et l'affichage viennent en dernier.
:::

:::python
```python
class Planete:
    def __init__(self, nom, a):
        if a <= 0:
            raise ValueError
        self.nom = nom
        self.a = a

    def periode(self):
        return self.a ** 1.5

print(Planete('Orla', 4).periode())
```
:::

:::point id=P2 type=nombre reponse="8" unite="ans"
Dans ce système fictif, $T^2 = a^3$. Une planète est à la distance 4. Combien d'années dure son tour ?
:::

## Lancer, importer, lire {#S4}

:::definition id=def-lancer titre="Le lancement protégé"
Importer un fichier l'exécute en entier. On place donc le lancement sous `if __name__ == '__main__':`. Cette condition est vraie quand on lance le fichier, fausse quand on l'importe.
:::

:::attention
Un mot de passe ou une clé ne s'écrit jamais dans le code.
:::

:::point id=P3 type=nombre reponse="9"
Un fichier a 12 lignes : une ligne de titre, 2 lignes vides, et une planète sur chaque autre ligne. Combien de planètes ?
:::

## Finir et livrer {#S5}

:::definition id=def-livrer titre="Un projet livré"
Un `README` dit ce que fait le projet, comment le lancer et ce que l'on doit voir. On y ajoute la liste des bibliothèques avec leur version, des chemins relatifs, et la graine s'il y a du hasard.
:::

:::point id=P4 type=nombre reponse="3"
Un projet a 10 étapes. 7 sont finies et testées. Combien en reste-t-il ?
:::

## Comme un quant {#S6}

:::exemple titre="Un simulateur en quatre pièces"
Comment organiser un simulateur de stratégies ?

--- solution ---

`donnees.py` lit et nettoie les prix. `strategie.py` décide. `simulateur.py` exécute, compte les frais et ne lit jamais le futur. `rapport.py` présente. Chaque pièce a ses tests, et le rapport garde les réglages et la date des données.
:::

:::methode titre="Avant de montrer un projet"
1. Une phrase dit-elle ce qu'il fait ?
2. Se lance-t-il en deux minutes, ailleurs ?
3. Les tests passent-ils tous ?
4. Un résultat peut-il être refait dans trois mois ?
5. Aucun secret dans le code ?
:::

**Ton tour.** Construis le projet « Système de planètes » sur ta machine : deux classes, cinq tests, un fichier de données, un `README`.

## Récapitulatif {#S7}

:::resume
- Un fichier, un rôle ; un seul sens de dépendance.
- Le calcul rend, le lancement affiche.
- Le cœur et ses tests d'abord.
- `if __name__ == '__main__':` protège le lancement.
- Livrer : `README`, versions, chemins relatifs, graine.
:::

:::references
- [python-tutoriel-fr] couvre : les modules et le lancement d'un script.
- [mit-6-100l] couvre : la conception de programmes ; en anglais.
:::
