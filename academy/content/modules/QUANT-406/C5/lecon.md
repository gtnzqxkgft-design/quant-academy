## 95 % des mauvais payeurs {#S1}

:::presentation
Dans un projet de finance, le modèle prend une journée, et le tableau de données plusieurs semaines. C'est là que tout se joue. Ce chapitre t'apprend à fabriquer des colonnes comparables, à choisir la réponse qui correspond à ta décision, à ranger chaque nombre à sa vraie date, et à chasser les fuites avec trois tests simples. Les chiffres sont inventés.
:::

:::objectifs
- Transformer un prix, un volume ou un bénéfice en colonne comparable.
- Choisir une réponse : horizon, comparaison, objectif et arrêt.
- Ranger chaque donnée à la date où elle est connue.
- Mesurer ce qu'une fuite ajoute à une note, et la trouver.
:::

## Fabriquer une information {#S2}

:::definition id=def-reduit titre="L'écart réduit"
Si une mesure vaut $x$ aujourd'hui, et si elle avait une moyenne $m$ et un écart type $s$ sur les jours d'avant, son écart réduit vaut $\frac{x - m}{s}$.
:::

:::point id=P1 type=nombre reponse="1.5"
Une mesure vaut d'habitude 15, avec un écart type de 2. Elle vaut 18 aujourd'hui. Quel est son écart réduit ?
:::

## Choisir ce que l'on prévoit {#S3}

:::definition id=def-barrieres titre="La réponse par première ligne touchée"
On fixe un objectif de gain, un arrêt de perte et une durée. La réponse vaut 1 si l'objectif est touché en premier, −1 si l'arrêt l'est, et 0 si la durée se termine avant.
:::

:::point id=P2 type=nombre reponse="-2"
En vingt jours, une action gagne 4 %, et le marché 6 %. Quelle réponse relative donnes-tu à cette action, en points ?
:::

## La bonne date {#S4}

:::methode titre="Un tableau sans futur"
1. **Fixe** l'heure de la décision.
2. **Écris**, pour chaque source, le délai entre l'événement et sa publication.
3. **Range** chaque nombre à sa date de publication, dans sa première version.
4. **Bouche** les trous avec la dernière valeur connue, jamais avec la suivante.
5. **Calcule** la réponse à partir de l'instant qui suit la décision.
:::

:::point id=P3 type=nombre reponse="141"
Un trimestre finit au jour 90. Les comptes paraissent 50 jours plus tard, le soir. Tu décides le matin. À partir de quel jour peux-tu les utiliser ?
:::

## Traquer les fuites {#S5}

Voici une expérience sans aucun signal : mille colonnes et des réponses, toutes tirées au hasard. La seule note honnête est zéro. On garde les vingt colonnes les plus liées à la réponse, puis on apprend sur la première moitié et on note sur la seconde.

:::python
```python
import numpy as np

g = np.random.default_rng(21)
n, colonnes, gardees = 600, 1000, 20
moitie = n // 2

def lien(x, y):
    a = (x - x.mean(axis=0)) / x.std(axis=0)
    return a.T @ (y - y.mean()) / (len(y) * y.std())

def note(x, y, jours_du_tri):
    fort = np.argsort(-np.abs(lien(x[jours_du_tri], y[jours_du_tri])))[:gardees]
    a = np.c_[np.ones(n), x[:, fort]]
    w = np.linalg.lstsq(a[:moitie], y[:moitie], rcond=None)[0]
    return np.corrcoef(a[moitie:] @ w, y[moitie:])[0, 1]

tout, passe = slice(0, n), slice(0, moitie)
fuite, propre = [], []
for _ in range(15):
    x, y = g.normal(size=(n, colonnes)), g.normal(size=n)
    fuite.append(note(x, y, tout))
    propre.append(note(x, y, passe))
print('corrélation sur les jours neufs, 15 essais')
print(f'tri sur tous les jours      : {np.mean(fuite):5.2f}'
      f'   (de {min(fuite):.2f} à {max(fuite):.2f})')
print(f'tri sur le passé seulement  : {np.mean(propre):5.2f}'
      f'   (de {min(propre):.2f} à {max(propre):.2f})')
```
:::

Le premier tri donne une corrélation de 0,35, sur des jours que la régression n'a jamais vus, et avec des données de pur hasard. Même le plus mauvais essai affiche 0,24. Un chef de projet signerait tout de suite.

La seule différence tient en un mot, `tout` ou `passe`. Quand le tri ne regarde que le passé, la note revient à zéro. La coupure était propre : c'est le tri, fait avant elle, qui avait vu les réponses.

:::point id=P4 type=nombre reponse="75"
Une note vaut 0,16 avec une fuite, et 0,04 une fois la fuite bouchée. Quelle part de la première note venait de la fuite, en % ?
:::

:::methode titre="Trois tests avant de montrer une note"
1. **Mélange** les réponses et relance tout : la note doit tomber à zéro.
2. **Retarde** toutes les informations d'un jour : la note doit baisser doucement.
3. **Retire** les colonnes une par une : aucune ne doit tout emporter.
:::

## Comme un quant {#S6}

:::exemple titre="« Une corrélation de 0,25 »"
Un collègue t'annonce une corrélation de 0,25 avec les rendements du lendemain. Il te demande ton avis avant de le dire au chef. Que fais-tu ?

--- solution ---

« Je lui demande l'heure de sa décision, puis l'heure où chaque colonne est connue. Nous écrivons les deux côte à côte.

Ensuite, je lance les trois tests. Je mélange les réponses : si la note reste haute, le problème est dans la coupure, le tri ou la mise à l'échelle. Je retarde tout d'un jour : si la note s'effondre, une colonne contient la journée à prévoir. Je retire les colonnes une par une pour trouver laquelle.

Je corrige, et je note de nouveau. Il restera peut-être 0,03. Je lui dis que c'est une bonne nouvelle : 0,03 qui résiste vaut mieux que 0,25 qui disparaît devant le chef. »
:::

## Récapitulatif {#S7}

:::resume
- Des colonnes comparables : rapports, écarts réduits, rangs.
- La réponse ressemble à la décision.
- L'ordre des événements compte.
- Chaque nombre à sa date de publication.
- Première version, dernière valeur connue.
- Trier les colonnes, c'est déjà apprendre.
- Trois tests : mélanger, retarder, retirer.
:::

:::references
- [stanford-cs229] couvre : la sélection de variables et la validation. En anglais.
- [mit-18-05] couvre : l'écart réduit et la corrélation. En anglais.
:::
