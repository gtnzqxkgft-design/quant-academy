## Hier, vers quinze heures {#S1}

:::presentation
Un service en ligne fait des milliers de choses sans toi. Le journal raconte ce qui s'est passé. Tu vas choisir quoi noter, relier les étapes d'une demande, cacher les données des personnes, puis poser des questions au journal.
:::

:::objectifs
- Choisir les informations utiles à chaque appel.
- Suivre une demande grâce à son numéro.
- Masquer, limiter et effacer.
- Tirer une décision d'un journal.
:::

## Quoi noter ? {#S2}

:::definition id=def-journal titre="Journal"
Une suite de lignes, une par évènement, écrites au moment où il se produit. Pour un appel à un modèle : le numéro de la demande, l'heure, la version de la consigne et du modèle, la durée, les jetons, le coût, le code de réponse.
:::

:::attention
Une réponse fausse porte souvent le code 200. Ne garder que les erreurs, c'est ne jamais la retrouver.
:::

:::point id=P1 type=nombre reponse="3"
On te propose de noter : l'heure, le code de réponse, la durée, le mot de passe. Combien de ces informations gardes-tu ?
:::

## Suivre une demande {#S3}

:::definition id=def-trace titre="Trace"
Toutes les lignes qui portent le même numéro de demande, dans l'ordre. Elle montre le chemin : recherche, appels au modèle, outils, mise en forme, avec la durée de chacun.
:::

:::point id=P2 type=nombre reponse="1100" unite="ms"
Trois lignes de journal : demande 7, recherche, 200 ms ; demande 8, recherche, 300 ms ; demande 7, modèle, 900 ms. Combien de millisecondes a duré la demande 7 ?
:::

## Ce qui ne doit pas rester {#S4}

:::methode titre="Écrire un journal sans danger"
1. Ne note que ce qui répond à une question connue.
2. Masque les courriels, numéros et noms avant d'écrire.
3. Range le journal à part, avec peu de lecteurs.
4. Efface les vieilles lignes tout seul, chaque nuit.
5. Relis dix lignes au hasard chaque mois.
:::

:::attention
Un numéro relié à un nom par une table reste une donnée personnelle. En général, la CNIL recommande de garder un journal entre six mois et un an.
:::

:::point id=P3 type=nombre reponse="30000"
Un service écrit 1 000 lignes par jour. Tu effaces celles de plus de 30 jours. Combien de lignes contient le journal, une fois le rythme pris ?
:::

## Faire parler le journal {#S5}

Un petit journal, trois questions : les pannes par version, l'étape la plus longue, et ce qui a été caché.

:::python
```python
import json
import re


def note(journal, **faits):
    ligne = json.dumps(faits, ensure_ascii=False)
    journal.append(re.sub(r'[^\s"]+@[^\s"]+', '[courriel]', ligne))


journal = []
note(journal, id=1, version='v1', etape='modèle', ms=900, code=200)
note(journal, id=2, version='v1', etape='recherche', ms=110, code=200)
note(journal, id=2, version='v1', etape='modèle', ms=1400, code=200)
note(journal, id=3, version='v2', etape='modèle', ms=300, code=500, texte='réponds à ana@test.fr')
note(journal, id=4, version='v2', etape='modèle', ms=1000, code=200)

lignes = [json.loads(x) for x in journal]
for v in ('v1', 'v2'):
    demandes = {x['id'] for x in lignes if x['version'] == v}
    pannes = {x['id'] for x in lignes if x['version'] == v and x['code'] >= 500}
    print(v, ':', len(pannes), 'panne(s) sur', len(demandes), 'demandes')
lente = max(lignes, key=lambda x: x['ms'])
print('la plus longue : demande', lente['id'], '-', lente['etape'], lente['ms'], 'ms')
print(journal[3])
```
:::

L'adresse est cachée **avant** l'écriture : même toi, tu ne peux plus la lire.

:::point id=P4 type=nombre reponse="3"
Voici les codes d'une heure : 200, 500, 404, 503, 200, 500. Combien de pannes du service ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment suivez-vous votre moteur en ligne ? »"
Ce que tu notes, ce que tu caches, ce que tu en fais.

--- solution ---

« Chaque demande a un numéro, et chaque étape écrit une ligne : version, durée, jetons, coût, code. Aucun texte de client, sauf un échantillon masqué, effacé après deux semaines. Chaque matin, trois questions : le taux de panne, l'attente, le coût par demande. En mars, la version 2 est montée à 6 % de pannes contre 1 %. Je l'ai vu en une heure, et je suis revenu en arrière. »
:::

## Récapitulatif {#S7}

:::resume
- Un numéro, une heure, une version, une durée, un coût, un code.
- Une trace : toutes les étapes d'une demande.
- Masquer avant d'écrire, effacer sans y penser.
- Des taux, pas des nombres seuls.
- Une question chaque matin.
:::

:::references
- [cnil-journalisation] couvre : durée générale de six mois à un an, séparation et accès limités ; délibération de 2021, vue en extrait. En français.
- [sre-surveillance] couvre : attente, trafic, erreurs et saturation comme premières mesures ; chapitre vu en extrait. En anglais.
:::
