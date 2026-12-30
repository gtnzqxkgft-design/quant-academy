## Il répond, mais il ne fait rien {#S1}

:::presentation
Un modèle écrit du texte. Pour qu'il lise un fichier ou envoie un message, un programme doit lui donner des outils et l'appeler plusieurs fois. Tu vas écrire cette boucle, suivre ce qu'elle coûte, poser ses limites, et apprendre à t'en passer.
:::

:::objectifs
- Écrire une boucle : observer, choisir, agir.
- Prévoir le nombre de jetons relus.
- Placer trois conditions d'arrêt.
- Choisir entre un agent et une suite fixe.
:::

## Observer, choisir, agir {#S2}

:::definition id=def-agent titre="Agent"
Un agent est un programme qui laisse un modèle choisir la prochaine action, l'exécute, lui montre le résultat, et recommence jusqu'à la réponse ou jusqu'à une limite.
:::

Le modèle ci-dessous est faux : trois règles écrites à la main. La boucle, elle, est la vraie.

:::python
```python
factures = [('A12', 40), ('B07', 3), ('C31', 65), ('D02', 12)]
journal = []


def lire_retards():
    return [nom for nom, jours in factures if jours > 30]


def prevenir():
    return 'message envoyé'


outils = {'lire_retards': lire_retards, 'prevenir': prevenir}


def modele(vu):
    if not vu:
        return 'outil', 'lire_retards'
    if len(vu) == 1 and vu[0]:
        return 'outil', 'prevenir'
    return 'fin', f'{len(vu[0])} factures en retard'


def agent(maximum):
    vu = []
    for tour in range(1, maximum + 1):
        quoi, x = modele(vu)
        if quoi == 'fin':
            return x
        vu.append(outils[x]())
        journal.append((tour, x, vu[-1]))
    return 'arrêt : budget épuisé'


print(agent(5))
print(agent(1))
for ligne in journal[:2]:
    print(ligne)
```
:::

Avec cinq tours permis, il lit, prévient, puis répond. Avec un seul, il s'arrête en route et le dit. Le journal garde la trace de chaque outil appelé.

:::point id=P1 type=nombre reponse="5"
Un agent utilise 4 outils, un par tour, puis écrit sa réponse. Combien d'appels au modèle fait-il ?
:::

## Ce que l'agent a sous les yeux {#S3}

:::definition id=def-etat titre="État d'un agent"
L'état est tout ce que le programme renvoie au modèle à chaque tour : la demande, la liste des outils, les résultats déjà obtenus. Entre deux appels, le modèle ne retient rien d'autre.
:::

:::attention
Un modèle peut écrire « c'est envoyé » sans avoir rien envoyé. Seul le journal, écrit par ton programme, dit ce qui a été fait.
:::

:::point id=P2 type=nombre reponse="2100" unite="jetons"
Un message fait 600 jetons au départ, et chaque tour en ajoute 300. Combien le modèle en lit-il au sixième tour ?
:::

## Savoir s'arrêter {#S4}

:::methode titre="Trois façons de s'arrêter"
1. Le but est atteint : le modèle rend une réponse finale.
2. Le budget est épuisé : un nombre maximum de tours et un prix maximum, tenus par le code.
3. L'agent tourne en rond : trois appels identiques à la suite.
:::

:::attention
Avant de recommencer une action qui paie, envoie ou efface, assure-toi que la première n'a pas déjà réussi. Un numéro unique par demande évite les doublons.
:::

:::point id=P3 type=nombre reponse="10"
Un agent aurait besoin de 14 tours pour finir. Son maximum est de 10. Combien de tours fait-il ?
:::

## Agent, ou suite fixe ? {#S5}

:::exemple titre="Trois étapes connues d'avance"
Lire un reçu, trouver le total, l'écrire dans un tableau. Faut-il un agent ?

--- solution ---

Non. L'ordre ne change jamais : une suite fixe suffit. Le modèle sert à une seule étape, trouver le total. Le reste est un programme ordinaire, moins cher et plus facile à tester.
:::

:::point id=P4 type=nombre reponse="80" unite="€"
Une suite fixe coûte 0,01 € par demande, un agent 0,05 €. Sur 2 000 demandes, combien l'agent coûte-t-il en plus ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Avez-vous déjà construit un agent ? »"
On attend un exemple, une limite, une trace.

--- solution ---

« Oui, un petit. Il lit des factures, repère les retards et prépare un message. Le modèle choisit l'outil, mon programme l'exécute. J'ai fixé douze tours au plus, et il s'arrête s'il répète trois fois le même appel. Chaque action est dans un journal, que je peux relire. Pour les reçus, je n'ai pas mis d'agent : les étapes sont toujours les mêmes. »
:::

## Récapitulatif {#S7}

:::resume
- Un agent : un modèle, des outils, une boucle.
- Le modèle choisit, le programme exécute.
- Tout est relu à chaque tour : garde les résultats courts.
- Trois arrêts : but, budget, répétition.
- Chemin connu d'avance : une suite fixe.
:::

:::references
- [arxiv-react] couvre : alterner raisonnement et action avec des outils ; résumé lu. En anglais.
:::
