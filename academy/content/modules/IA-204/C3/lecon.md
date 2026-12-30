## Un sac d'adaptateurs {#S1}

:::presentation
Brancher chaque outil sur chaque application demande un raccord par paire. MCP propose une prise commune. Tu vas voir qui parle à qui, lire deux messages, écrire un petit serveur, puis apprendre ce que cette norme ne vérifie pas.
:::

:::objectifs
- Dire le rôle du client, du serveur et du modèle.
- Lire une demande de liste et un appel d'outil.
- Nommer ce que le protocole ne garantit pas.
- Brancher un serveur avec prudence.
:::

## Une prise commune {#S2}

:::definition id=def-mcp titre="MCP, *Model Context Protocol*"
C'est une norme ouverte qui décrit comment une application d'IA demande des outils et des documents à un programme extérieur. Le serveur les possède, le client transmet les demandes, le modèle choisit.
:::

:::attention
Une norme change. Ce chapitre suit la version du 28 juillet 2026. Note toujours la version que tu utilises.
:::

:::point id=P1 type=nombre reponse="13"
Cinq applications et huit services adoptent la même norme. Combien de pièces faut-il écrire en tout ?
:::

## Demander, appeler {#S3}

Deux messages suffisent pour comprendre : la liste des outils, puis un appel. Ce petit serveur n'utilise pas de réseau.

:::python
```python
import json


def lire_agenda(jour):
    agenda = {'lundi': ['10 h : point projet'], 'mardi': []}
    return agenda.get(jour, 'jour inconnu')


outils = {'lire_agenda': (lire_agenda, "Rend les rendez-vous d'un jour.")}


def serveur(texte):
    message = json.loads(texte)
    if message['method'] == 'tools/list':
        rendu = [{'name': n, 'description': d} for n, (_, d) in outils.items()]
    else:
        p = message['params']
        rendu = outils[p['name']][0](**p['arguments'])
    return json.dumps({'id': message['id'], 'result': rendu}, ensure_ascii=False)


print(serveur('{"id": 1, "method": "tools/list"}'))
appel = {'id': 2, 'method': 'tools/call', 'params': {'name': 'lire_agenda', 'arguments': {'jour': 'lundi'}}}
print(serveur(json.dumps(appel)))
```
:::

Le numéro `id` relie chaque réponse à l'appel d'origine. Un vrai serveur suit le même plan, avec des champs en plus et des contrôles à chaque étape.

:::point id=P2 type=nombre reponse="4"
Un agent demande la liste des outils une fois, puis appelle trois outils. Combien de messages le client envoie-t-il au serveur ?
:::

## Ce qu'il ne vérifie pas {#S4}

:::propriete id=prop-limites titre="Ce que la norme laisse à ta charge"
Elle fixe la forme des messages. Elle ne prouve ni l'honnêteté d'un serveur, ni l'exactitude d'une description, ni l'absence de danger d'un outil. Sa propre documentation demande de ne pas se fier aux étiquettes d'un serveur inconnu, et de faire confirmer les actions sensibles.
:::

:::attention
Des données privées, des textes venus d'inconnus, un moyen d'envoyer dehors : ne réunis jamais les trois dans un même agent.
:::

:::point id=P3 type=nombre reponse="2"
Un serveur expose 7 outils. Cinq ne font que lire, un envoie des messages, un supprime des fichiers. Combien demandent un accord humain ?
:::

## Choisir un serveur {#S5}

:::methode titre="Brancher un serveur"
1. Vérifie qui l'a écrit et qui l'entretient.
2. Lis la liste de ses outils et leurs descriptions.
3. Essaie-le sur une copie des données.
4. Donne-lui une clé à droits limités, rangée hors du message.
5. N'active que les outils utiles.
6. Suis son journal, et relis la liste à chaque version.
:::

:::point id=P4 type=nombre reponse="20"
Un serveur expose 24 outils. Tu n'en gardes que 4. Combien en fermes-tu ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Que pensez-vous de MCP ? »"
Un avantage, une limite, un exemple.

--- solution ---

« C'est une bonne prise commune. On écrit un serveur une fois, et plusieurs applications s'en servent. Mais la norme ne dit pas si un serveur est honnête. Dans mon projet, j'ai branché un seul serveur, écrit par l'éditeur du service, avec quatre outils actifs sur vingt-quatre. Ceux qui changent quelque chose demandent un accord. Et je compare chaque jour les descriptions avec la copie que j'ai lue. »
:::

## Récapitulatif {#S7}

:::resume
- MCP : une prise commune, pas un modèle.
- Le modèle choisit, le client transmet, le serveur exécute.
- `tools/list`, puis `tools/call`.
- La norme vérifie la forme, jamais l'intention.
- Peu d'outils, une clé limitée, un journal.
:::

:::references
- [mcp-specification] couvre : listes et appels d'outils, étiquettes à ne pas croire, confirmation des actions sensibles ; version du 28 juillet 2026, vue en extrait. En anglais.
- [owasp-llm] couvre : ordres cachés dans un texte lu par un modèle ; liste vue en extrait. En anglais.
:::
