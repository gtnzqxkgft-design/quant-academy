## La clé qui reste {#S1}

:::presentation
Un code peut donner le bon résultat et rester dangereux. Aucun essai ne le verra. Tu vas repérer un secret en clair, empêcher une saisie de devenir une commande, vérifier une bibliothèque avant de l'installer, et décider de ce que tu refuses.
:::

:::objectifs
- Repérer un secret écrit dans le code, et savoir réagir s'il est parti.
- Séparer la commande et la donnée.
- Vérifier qu'une bibliothèque existe, et que tu en as besoin.
- Donner à un programme juste les droits qu'il lui faut.
:::

## Un secret dans le code {#S2}

:::definition id=def-secret titre="Secret"
Un secret est une valeur qui permet d'agir à ta place : mot de passe, clé, jeton d'accès. Il ne s'écrit ni dans le code, ni dans un commentaire, ni dans une conversation avec une IA.
:::

:::methode titre="Un secret vient de partir en ligne"
1. Désactive-le tout de suite, chez le service qui l'a créé.
2. Crées-en un nouveau, et range-le dans un réglage de la machine.
3. Regarde si l'ancien a servi.
4. Nettoie le code et son historique, sans compter là-dessus.
:::

:::point id=P1 type=nombre reponse="50" unite="secondes"
Un code secret a 4 chiffres. Un robot essaie 200 codes par seconde. En combien de secondes les a-t-il tous essayés ?
:::

## Quand la donnée devient une commande {#S3}

:::definition id=def-injection titre="Injection"
Il y a injection quand une donnée venue de l'extérieur est lue comme une partie de la commande. La cause est toujours la même : le programme a collé la donnée et la commande dans un seul texte.
:::

Voici les deux façons de poser la même question à une base de données, avec la même saisie :

:::python
```python
import sqlite3

db = sqlite3.connect(':memory:')
db.execute('CREATE TABLE comptes (nom, solde)')
db.execute("INSERT INTO comptes VALUES ('Ana', 50), ('Luc', 90), ('Zoé', 20)")

def collee(nom):
    # la saisie est collée dans la commande
    q = "SELECT nom, solde FROM comptes WHERE nom = '" + nom + "'"
    return db.execute(q).fetchall()

def separee(nom):
    # la saisie voyage à part
    q = 'SELECT nom, solde FROM comptes WHERE nom = ?'
    return db.execute(q, (nom,)).fetchall()

for saisie in ['Ana', "x' OR '1'='1"]:
    print('saisie  :', saisie)
    print('collée  :', collee(saisie))
    print('séparée :', separee(saisie))
```
:::

Avec « Ana », les deux répondent pareil : un essai ordinaire ne voit rien. Avec la saisie piégée, la première rend les trois comptes, la seconde n'en rend aucun. Garde cette saisie parmi tes essais.

Le guide de l'OWASP, une association qui publie des règles de sécurité pour les sites, place cette séparation en première défense. Un nom de table ou de colonne ne peut pas voyager à part : on le compare alors à une liste permise.

:::point id=P2 type=nombre reponse="3000" unite="lignes"
Une table contient 3 000 clients. La saisie `x' OR '1'='1` est collée dans la condition. Combien de lignes la requête rend-elle ?
:::

## Une bibliothèque qui n'existe pas {#S4}

:::definition id=def-dependance titre="Dépendance"
Une dépendance est un code écrit par d'autres, dont ton programme a besoin pour marcher. L'installer, c'est faire confiance à ses auteurs, et à ceux de toutes les bibliothèques qu'elle installe.
:::

Un modèle de langage écrit le nom le plus vraisemblable, qu'il existe ou non. Une étude présentée à la conférence USENIX Security en 2025 a testé seize modèles, en Python et en JavaScript, et décrit ce phénomène comme courant. Le danger vient ensuite : quelqu'un peut publier une vraie bibliothèque, malveillante, sous un nom inventé.

:::point id=P3 type=nombre reponse="16"
Tu installes une bibliothèque. Elle en installe 3, qui en installent 4 chacune. Combien en tout, avec la première ?
:::

## Décider, et borner les dégâts {#S5}

:::propriete id=prop-droit titre="Le moindre droit"
Donne à un programme les droits dont sa mission a besoin, et aucun autre. Le dégât le plus grave qu'il peut causer est borné par ses droits, pas par ses intentions.
:::

:::demonstration de=prop-droit
Un programme qui ne peut que lire ne peut pas effacer, même s'il contient une erreur, même s'il est détourné par une saisie piégée. L'action interdite échoue, quelle que soit la raison qui l'a déclenchée. Il peut encore lire ce qu'il ne devrait pas montrer : borner n'est pas supprimer.
:::

Pour choisir entre plusieurs protections, compare un coût moyen : la chance de l'accident, multipliée par son prix. Ces chances sont mal connues ; le calcul sert à comparer des ordres de grandeur, pas à prédire.

:::point id=P4 type=nombre reponse="120" unite="€"
Chaque mois, il y a une chance sur 50 d'avoir un accident à 6 000 €. Combien cela coûte-t-il en moyenne par mois ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Relisez ce code de dix lignes, côté sécurité »"
On te donne deux minutes, sans ordinateur. Dis ce que tu cherches, dans l'ordre.

--- solution ---

« Je cherche d'abord un secret : une clé, un mot de passe, un jeton écrit entre guillemets. Ensuite, je suis chaque donnée qui vient de l'extérieur : est-elle collée dans une commande, une requête ou un `eval` ? Puis je regarde les bibliothèques : est-ce que je les connais, sont-elles nécessaires ? Enfin, je demande quels droits aura ce programme. Je ne garantis pas d'avoir tout vu : pour un code sensible, je le fais relire par un spécialiste. »
:::

:::attention
Ne teste une saisie piégée que sur ton propre programme, ou avec une autorisation écrite. Sur le site de quelqu'un d'autre, c'est interdit par la loi, même « pour voir ».
:::

## Récapitulatif {#S7}

:::resume
- Un secret publié se désactive, il ne se cache pas.
- La commande et la donnée voyagent séparément.
- Vérifie la page officielle avant d'installer.
- Le moins de droits possible, et un plafond.
- Des essais réussis ne prouvent pas la sécurité.
:::

:::references
- [owasp-injection-sql] couvre : requêtes paramétrées en première défense, liste permise pour les noms de colonnes ; en anglais, page vue en extrait.
- [python-sqlite3-fr] couvre : requêtes avec des valeurs données à part ; page vue en extrait.
- [usenix-paquets-inventes] couvre : bibliothèques inventées par les modèles qui écrivent du code ; en anglais, résumé vu en extrait.
:::
