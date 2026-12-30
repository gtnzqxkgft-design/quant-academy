## Un défaut que personne n'a vu {#S1}

:::presentation
Aucun contrôle ne voit tout. La dernière protection, c'est la façon de publier : un petit groupe, assez de demandes, une règle écrite avant. Puis tu mettras ton moteur en service, avec son prix par séance et son bouton d'arrêt.
:::

:::objectifs
- Choisir un petit groupe qui ressemble au grand.
- Savoir combien de demandes attendre.
- Écrire et appliquer une règle de retour en arrière.
- Mettre ton moteur en service, avec un budget.
:::

## Un petit groupe d'abord {#S2}

:::definition id=def-canari titre="Publication à une petite part"
La nouvelle version est montrée à une petite part des personnes, choisies au hasard et toujours les mêmes. Les autres gardent l'ancienne. On compare, puis on monte par paliers. En anglais, on parle de « canary release ».
:::

:::attention
Le tirage se fait par personne, pas par demande : sinon, la même personne change de version à chaque clic.
:::

:::point id=P1 type=nombre reponse="2000"
40 000 personnes utilisent un service. La nouvelle version est montrée à 5 % d'entre elles. Combien de personnes la voient ?
:::

## Assez de demandes pour juger {#S3}

Avec 100 demandes, une panne de plus change le taux d'un point. Avec 2 000 demandes, il en faut vingt. Le temps d'attente dépend donc du nombre de demandes, pas du calendrier.

:::attention
Certains défauts arrêtent tout au premier cas : une donnée montrée à la mauvaise personne, un paiement en double.
:::

:::point id=P2 type=nombre reponse="20" unite="heures"
Le petit groupe reçoit 50 demandes par heure. Tu veux 1 000 demandes avant de juger. Combien d'heures attendre ?
:::

## La règle écrite avant {#S4}

:::methode titre="Écrire la règle"
1. Choisis ce que tu mesures : pannes, attente, bonnes réponses, coût.
2. Fixe un nombre minimal de demandes.
3. Fixe l'écart permis avec l'ancienne version.
4. Liste les défauts qui arrêtent tout au premier cas.
5. Fais accepter la règle avant l'essai, et laisse la machine l'appliquer.
:::

:::python
```python
def nouvelle(numero, part):
    return numero % 100 < part


def decide(n, ancien, nouveau):
    if n < 1000:
        return 'attendre'
    return 'revenir' if nouveau - ancien > 2 else 'monter'


def essai(nom, pannes_nouvelle, demandes_par_heure=8000):
    part, vues, ratees, heure = 5, 0, 0, 0
    print(nom)
    while part < 100:
        heure += 1
        n = demandes_par_heure * part // 100
        vues, ratees = vues + n, ratees + n * pannes_nouvelle // 100
        avis = decide(vues, 2, 100 * ratees / vues)
        if avis == 'attendre':
            continue
        print(f'  heure {heure} : {vues} demandes à {part} %, {ratees} pannes -> {avis}')
        if avis == 'revenir':
            return
        part, vues, ratees = min(100, part * 4), 0, 0
    print('  toutes les personnes ont la nouvelle version')


print('à 5 % :', [g for g in (101, 204, 350, 499, 603) if nouvelle(g, 5)])
essai('version saine', 2)
essai('version malade', 9)
```
:::

La version malade est arrêtée après 1 200 demandes. Publiée d'un coup, elle en aurait reçu 24 000 dans le même temps.

:::point id=P3 type=nombre reponse="4" unite="points"
L'ancienne version a 2 % de pannes, la nouvelle 6 %. La règle permet 3 points d'écart. Quel est l'écart ?
:::

## Le moteur en service {#S5}

:::attention
Le vrai prix est celui d'une séance : tous les appels d'une personne, plus une part du serveur. Un budget par jour, avec arrêt automatique, fixe le pire cas.
:::

:::point id=P4 type=nombre reponse="500"
Une séance coûte 0,06 €. Ton budget est de 30 € par jour. Au bout de combien de séances le service s'arrête-t-il ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Racontez une mise en ligne. »"
Le groupe, le nombre, la règle, la suite.

--- solution ---

« La version 3 de mon moteur est partie à 5 % des personnes, un mardi. Ma règle : deux mille demandes, deux points d'écart au plus, arrêt immédiat si une donnée est montrée à la mauvaise personne. Au bout de huit heures, 6 % de pannes contre 2 % : la machine a remis la version 2, et m'a prévenu. La cause était un document trop long. Corrigée, elle est repartie le jeudi. En tout, une centaine de personnes ont vu le défaut, au lieu de deux mille. »
:::

## Récapitulatif {#S7}

:::resume
- Une petite part, au hasard, toujours les mêmes personnes.
- Un nombre de demandes avant de juger.
- Une règle écrite avant, appliquée par la machine.
- Certains défauts arrêtent tout au premier cas.
- Un prix par séance, un arrêt au budget.
:::

:::references
- [sre-canari] couvre : version envoyée à une petite part du trafic, puis comparée ; chapitre vu en extrait. En anglais.
- [owasp-llm] couvre : consommation sans limite parmi les risques d'une application à base de modèle. En anglais.
:::
