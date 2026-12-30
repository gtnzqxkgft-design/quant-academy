## L'assistant sans mémoire {#S1}

:::presentation
Un assistant qui discute n'est pas un modèle qui se souvient : c'est un programme qui tient un carnet. Tu vas fabriquer la liste de messages, la faire grandir, la couper au bon endroit, et lire l'étiquette de chaque réponse avant de la montrer.
:::

:::objectifs
- Construire une liste de messages, avec le bon rôle pour chacun.
- Donner sa mémoire au modèle, tour après tour.
- Garder le fil sans dépasser la limite.
- Reconnaître une réponse coupée.
:::

## Qui parle ? {#S2}

:::definition id=def-message titre="Message et rôle"
Un message contient un texte et un rôle. `system` : la consigne du programme. `user` : ce qu'écrit la personne. `assistant` : ce qu'a répondu le modèle. Certains services demandent la consigne à part, hors de la liste.
:::

:::point id=P1 type=nombre reponse="2" unite="messages"
Tu envoies une consigne et une première question. Combien de messages contient la liste ?
:::

## Tenir le carnet {#S3}

:::propriete id=prop-memoire titre="Un appel ne garde rien"
Entre deux appels, le modèle ne garde aucune trace de la conversation. Tout ce qu'il doit savoir doit se trouver dans l'envoi.
:::

:::demonstration de=prop-memoire
Le texte écrit dépend de l'envoi, du modèle et du tirage des mots. Un appel ne modifie pas le modèle. L'appel précédent n'a donc aucun moyen d'agir sur le suivant, sauf si le programme recopie son contenu dans le nouvel envoi. Certains services proposent de garder l'historique pour toi : ils font cette recopie à ta place.
:::

Voici un faux modèle, qui cherche seulement un prénom dans ce qu'il lit. Il suffit pour voir la différence :

:::python
```python
def m(role, texte):
    return {'role': role, 'content': texte}

def faux_modele(messages):
    # il ne connaît que ce qu'on lui envoie
    for x in messages:
        if x['content'].startswith("Je m'appelle "):
            return "Tu t'appelles " + x['content'][13:]
    return 'Je ne sais pas.'

a = m('user', "Je m'appelle Ana")
b = m('assistant', 'Bonjour !')
c = m('user', "Comment je m'appelle ?")

print('question seule :', faux_modele([c]))
print('toute la liste :', faux_modele([a, b, c]))
print('liste coupée   :', faux_modele([a, b, c][-2:]))
```
:::

La troisième ligne montre le prix d'une coupe : le prénom était dans le message jeté.

:::point id=P2 type=nombre reponse="6" unite="messages"
Une consigne, deux échanges complets, puis une nouvelle question. Combien de messages envoies-tu ?
:::

## Trop long {#S4}

:::definition id=def-fenetre titre="Fenêtre de contexte"
La fenêtre de contexte est le nombre maximal de jetons qu'un modèle accepte de traiter en un appel. L'envoi et la réponse y tiennent ensemble.
:::

:::methode titre="Faire tenir une conversation"
1. Réserve la place de la consigne, de la nouvelle question et de la réponse.
2. Remplis le reste avec les échanges, du plus récent au plus ancien.
3. Arrête-toi au premier qui ne tient pas : pas de trou.
4. Résume ce que tu jettes, ou note les faits utiles à part.
:::

:::point id=P3 type=nombre reponse="4" unite="échanges"
Limite de 1 000 jetons pour l'envoi. La consigne en prend 200, chaque échange 200. Combien d'échanges peux-tu garder ?
:::

## Lire l'étiquette {#S5}

:::definition id=def-arret titre="Raison d'arrêt"
Avec le texte, le service renvoie la raison pour laquelle le modèle s'est arrêté : il avait fini, ou il a atteint la longueur maximale que tu avais fixée. Dans le second cas, le texte est coupé.
:::

Les noms changent d'un service à l'autre. Chez l'un, la réponse coupée porte `length` ; chez un autre, `max_tokens`. L'idée reste la même : n'affiche que ce qui est allé jusqu'au bout.

:::point id=P4 type=nombre reponse="750" unite="jetons"
Un appel envoie 600 jetons et en reçoit 150. Combien de jetons as-tu utilisés ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Dessinez-moi un assistant qui discute »"
On te donne un tableau blanc et trois minutes.

--- solution ---

« Une boucle. La personne écrit, j'ajoute son message à la liste. Je compte les jetons ; si c'est trop, je garde la consigne et les derniers échanges, avec un résumé du début. J'envoie la liste, je lis la raison d'arrêt, je vérifie la réponse. Si tout va bien, je l'ajoute à la liste et je l'affiche. La liste est enregistrée pour chaque personne séparément. Et je note les jetons, la durée et la raison d'arrêt, sans le contenu. »
:::

:::attention
Une liste de messages contient ce que des gens ont écrit. Garde-la le moins longtemps possible, sépare chaque personne, et dis-leur ce que tu conserves.
:::

## Récapitulatif {#S7}

:::resume
- Le modèle ne garde rien : le programme renvoie tout.
- Trois rôles : consigne, personne, modèle.
- Coupe l'ancien, jamais la consigne, sans trou.
- Lis la raison d'arrêt avant le texte.
- Une consigne oriente, elle ne garantit pas.
:::

:::references
- [python-tutoriel-fr] couvre : listes et dictionnaires ; page vue en extrait.
- [doc-mistral-conversation] couvre : liste de messages, rôles, longueur maximale ; en anglais, page vue en extrait.
- [doc-claude-messages] couvre : envoi de tout l'historique à chaque appel, raison d'arrêt ; en anglais, page vue en extrait.
:::
