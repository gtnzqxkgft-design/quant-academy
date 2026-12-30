## Quatre-vingt-quatorze pour cent {#S1}

:::presentation
Rejouer le passé est tentant : on connaît la fin. Il suffit d'une colonne remplie trop tard, d'un chiffre corrigé, d'une liste trop récente, et le résultat devient superbe. Et faux. On apprend ici à remettre chaque chiffre à sa date.
:::

:::objectifs
- Distinguer la fin d'une période et sa publication.
- Trouver la colonne qui raconte la fin.
- Couper des dossiers dans le temps.
- Lire un score sans se laisser flatter.
:::

## Quand l'a-t-on su ? {#S2}

:::definition id=def-deux-dates titre="Les deux dates d'un chiffre"
La **fin de période** dit ce que le chiffre décrit. La **publication** dit quand on a pu le lire. Un test ne regarde que la seconde. Si un chiffre est corrigé plus tard, on garde aussi l'ancien.
:::

:::point id=P1 type=nombre reponse="55" unite="jours"
Des comptes sont clos depuis 20 jours. La société publie 75 jours après la clôture. Dans combien de jours pourra-t-on les utiliser ?
:::

## La fin racontée d'avance {#S3}

:::definition id=def-fuite titre="Une fuite d'information"
Le modèle reçoit, sans qu'on l'ait voulu, un renseignement sur ce qu'il doit prévoir. Trois sources fréquentes : une colonne remplie **après**, une liste qui ne garde que les **survivants**, un modèle de langage qui a **déjà lu** la suite.
:::

:::point id=P2 type=nombre reponse="3"
On prévoit une faillite un an à l'avance. Laquelle de ces colonnes fuit ? 1. ventes du dernier rapport publié ; 2. nombre de salariés ; 3. date du jugement de faillite.
:::

## Couper dans le temps {#S4}

:::methode titre="Un test sans tricher"
1. Note la date de publication de chaque chiffre.
2. Coupe à une date : le passé pour apprendre.
3. Laisse vide le temps de connaître la fin des décisions.
4. Choisis la version sur une période à part.
5. Juge une seule fois, sur la dernière période.
:::

:::point id=P3 type=nombre reponse="2"
Huit années de données. On apprend sur les 5 premières, on laisse la suivante vide. Combien d'années restent pour le test ?
:::

:::python
```python
import random

rng = random.Random(3)
dossiers = []
for i in range(3000):
    dette = rng.random()
    faillite = rng.random() < 0.05 + 0.25 * dette
    # rempli par le tribunal, donc seulement après la faillite
    frais_avocat = 1 if faillite and rng.random() < 0.9 else 0
    dossiers.append((dette, frais_avocat, faillite))


def trouvees(regle):
    vraies = [d for d in dossiers if d[2]]
    return round(100 * sum(regle(d) for d in vraies) / len(vraies))


def fausses(regle):
    saines = [d for d in dossiers if not d[2]]
    return round(100 * sum(regle(d) for d in saines) / len(saines))


avec_fuite = lambda d: d[1] == 1
sans_fuite = lambda d: d[0] > 0.6
print('avec la colonne du tribunal :', trouvees(avec_fuite), '% trouvées,', fausses(avec_fuite), '% de fausses alertes')
print('avec la dette seule         :', trouvees(sans_fuite), '% trouvées,', fausses(sans_fuite), '% de fausses alertes')
```
:::

La première règle paraît magique. Pour une société d'aujourd'hui, sa colonne est toujours vide : elle ne trouverait rien.

## Trop beau pour être vrai {#S5}

:::attention
Un score se compare à une règle simple, jamais à zéro. Et plus on essaie de versions, plus la meilleure doit à la chance. Garde une dernière période fermée, et ouvre-la une seule fois.
:::

:::point id=P4 type=nombre reponse="5" unite="points"
Un modèle faisait 94 % avec une fuite. Sans elle, il fait 71 %. Une règle simple fait 66 %. De combien de points bat-il la règle ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Racontez-moi un projet qui a mal tourné. »"
Le trop bon score, l'enquête, la réparation.

--- solution ---

« Mon modèle prévoyait 94 % des faillites. C'était trop beau. J'ai pris chaque colonne et demandé : quand se remplit-elle ? L'une d'elles venait du tribunal, après la faillite. Sans elle, 71 %, contre 66 % pour une règle simple. J'ai recoupé les données à une date, avec une année vide, et gardé la dernière année fermée jusqu'à la fin. Depuis, chaque chiffre de mes tableaux porte deux dates. »
:::

## Récapitulatif {#S7}

:::resume
- Deux dates : fin de période, publication.
- Une colonne remplie après raconte la fin.
- Les disparus comptent autant que les survivants.
- On coupe à une date, avec une année vide.
- Un trop bon score ouvre une enquête.
:::

:::references
- [sarkar-vafa-anticipation] couvre : un modèle de langage laisse passer des informations du futur dans une prévision ; article lu en extrait. En anglais.
:::
