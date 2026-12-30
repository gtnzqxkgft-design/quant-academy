## Quatre secondes en moyenne {#S1}

:::presentation
Un service peut être rapide en moyenne et insupportable pour un client sur vingt. Tu vas apprendre à mesurer ce client-là, à trouver l'étape qui le fait attendre, et à choisir le bon remède.
:::

:::objectifs
- Lire une médiane et un 95e centile.
- Traduire un centile en personnes.
- Trouver l'étape la plus longue.
- Raccourcir l'attente sans perdre en justesse.
:::

## Médiane et 95e centile {#S2}

:::definition id=def-centile titre="Médiane et 95e centile"
Range les temps du plus court au plus long. La médiane est au milieu : la moitié des demandes attend moins. Le 95e centile est au rang 95 sur 100 : une demande sur vingt attend davantage.
:::

:::attention
La moyenne mélange tout le monde. Un seul temps énorme la fait monter, sans changer la vie des autres.
:::

:::point id=P1 type=nombre reponse="2" unite="s"
Cinq temps de réponse, en secondes : 3, 1, 20, 2, 1. Quelle est leur médiane ?
:::

## Du centile au client {#S3}

Une page qui fait dix appels a dix occasions d'être lente. Avec 5 % de risque à chaque appel, seulement 60 pages sur 100 sont rapides du début à la fin.

:::methode titre="Tenir une promesse de rapidité"
1. Choisis une limite en secondes, et une part de demandes.
2. Compte chaque jour les demandes au-dessus.
3. Compare avec ce que la promesse permet.
4. Quand la marge fond, on corrige avant d'ajouter du neuf.
:::

:::point id=P2 type=nombre reponse="20"
Un service répond à 400 demandes par jour. Le 95e centile vaut 3 secondes. Combien de demandes attendent plus de 3 secondes ?
:::

## L'étape qui fait attendre {#S4}

La trace donne la durée de chaque étape. Accélérer une étape courte ne change rien : on commence par la plus longue.

:::point id=P3 type=nombre reponse="75" unite="%"
Une demande dure 2 000 ms, dont 1 500 ms pour le modèle. Quelle part du temps prend le modèle ?
:::

## Faire attendre moins {#S5}

:::attention
Quatre remèdes : lancer ensemble ce qui peut l'être, garder en mémoire ce qui se répète, raccourcir la réponse, l'afficher au fur et à mesure. Après chacun, on vérifie la justesse.
:::

Un tableau de bord en vingt lignes, sur dix demandes inventées :

:::python
```python
import math

demandes = [
    {'file': 0, 'recherche': 200, 'modèle': 900}, {'file': 0, 'recherche': 180, 'modèle': 1000},
    {'file': 0, 'recherche': 210, 'modèle': 1100}, {'file': 50, 'recherche': 190, 'modèle': 800},
    {'file': 0, 'recherche': 200, 'modèle': 1200}, {'file': 0, 'recherche': 220, 'modèle': 950},
    {'file': 100, 'recherche': 200, 'modèle': 1000}, {'file': 0, 'recherche': 190, 'modèle': 1050},
    {'file': 0, 'recherche': 200, 'modèle': 1100}, {'file': 7000, 'recherche': 210, 'modèle': 1000}]


def centile(temps, p):
    t = sorted(temps)
    return t[math.ceil(p * len(t) / 100) - 1]


totaux = [sum(d.values()) for d in demandes]
print('moyenne      :', sum(totaux) / len(totaux), 'ms')
print('médiane      :', centile(totaux, 50), 'ms')
print('95e centile  :', centile(totaux, 95), 'ms')
lente = max(demandes, key=lambda d: sum(d.values()))
print('la plus lente :', max(lente, key=lente.get), max(lente.values()), 'ms')
```
:::

Le modèle n'est pas en cause : la demande la plus lente a passé 7 secondes dans la file.

:::point id=P4 type=nombre reponse="900" unite="ms"
Deux recherches durent 600 ms et 900 ms. Tu les lances en même temps. Au bout de combien de temps as-tu les deux résultats ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre service est trop lent, que faites-vous ? »"
Mesurer, localiser, corriger, vérifier.

--- solution ---

« Je regarde d'abord la médiane et le 95e centile : 1,2 et 8 secondes. Le client du milieu va bien, un sur vingt souffre. Je lis les traces des demandes lentes : la recherche tourne trois fois, l'une après l'autre. Je les lance ensemble, le 95e centile descend à 3 secondes. Puis je repasse mon jeu de test : 91 % avant, 91 % après. Je peux publier. »
:::

## Récapitulatif {#S7}

:::resume
- Médiane : le client du milieu. 95e centile : un client sur vingt.
- Un centile se traduit en personnes par jour.
- La trace montre l'étape la plus longue.
- Ensemble, en mémoire, plus court, au fur et à mesure.
- Après chaque gain, vérifier la justesse.
:::

:::references
- [sre-surveillance] couvre : attente des demandes comme mesure de base, et intérêt des centiles ; chapitre vu en extrait. En anglais.
:::
