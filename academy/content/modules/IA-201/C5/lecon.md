## Quatre mille fois la même question {#S1}

:::presentation
Dans presque tous les produits, une partie des questions revient. Tu vas garder les réponses déjà payées, reconnaître une même demande, jeter ce qui n'est plus vrai, et refuser de garder ce qui pourrait nuire. Tu apprendras aussi à dire « pas maintenant » quand les répétitions sont trop rares.
:::

:::objectifs
- Mesurer ce que rapporterait une réserve avant de la construire.
- Construire une clé qui contient tout ce qui change la réponse.
- Choisir une durée de garde, et vider au bon moment.
- Empêcher les fuites et la copie des erreurs.
:::

## Garder une réponse {#S2}

:::definition id=def-cache titre="Cache"
Un cache est une réserve de réponses déjà obtenues. Devant une nouvelle demande, le programme cherche d'abord dans la réserve, et n'appelle le modèle que s'il n'y trouve rien.
:::

:::point id=P1 type=nombre reponse="650" unite="appels"
Sur 1 000 questions, 35 % sont déjà dans la réserve. Combien d'appels paies-tu ?
:::

## La clé {#S3}

:::methode titre="Choisir la clé"
1. Liste tout ce qui peut changer la réponse : modèle, consigne, question, langue, client.
2. Mets-le dans la clé, et rien d'autre.
3. Nettoie la question : espaces en trop, majuscules.
4. Quand la consigne change, change sa version dans la clé.
:::

:::point id=P2 type=nombre reponse="300" unite="clés"
Tu utilises 2 modèles et 3 consignes, pour 50 questions différentes. Combien de clés au maximum ?
:::

Une autre réserve existe chez certains fournisseurs. Si le début de l'envoi est strictement identique à celui d'un appel récent, et assez long, ils réutilisent leur travail et facturent ce début moins cher. Le modèle écrit quand même une nouvelle réponse. Pour en profiter, mets d'abord ce qui ne change pas, puis ce qui change. Les conditions et les prix diffèrent d'un fournisseur à l'autre.

## La date de péremption {#S4}

Voici une réserve complète, avec une clé, une durée et un gardien. Le modèle est faux, et l'heure est donnée à la main :

:::python
```python
reserve, appels = {}, []

def modele(question):
    appels.append(question)
    return '' if question == 'panne' else 'réponse à ' + question

def demander(question, client, heure, duree=60):
    cle = (client, question.strip().lower())
    if cle in reserve and heure - reserve[cle][0] < duree:
        return reserve[cle][1] + ' (réserve)'
    texte = modele(cle[1])
    if texte:                          # le gardien
        reserve[cle] = (heure, texte)
    return texte or 'pas de réponse'

print(demander('Mon colis ?', 'Alice', 0))
print(demander(' mon COLIS ?', 'Alice', 30))
print(demander('Mon colis ?', 'Bruno', 31))
print(demander('Mon colis ?', 'Alice', 60))
print(demander('panne', 'Alice', 61))
print(len(appels), 'appels payés,', len(reserve), 'réponses gardées')
```
:::

Une seule réponse vient de la réserve : même client, même question nettoyée, moins de 60 minutes. Bruno a sa propre clé, la première réponse d'Alice a expiré à la minute 60, et la panne n'a pas été rangée.

:::point id=P3 type=nombre reponse="10" unite="minutes"
Une réponse est rangée à 14 h pour 90 minutes. Il est 15 h 20. Combien de minutes lui reste-t-il ?
:::

## Ce qu'on ne garde pas {#S5}

:::attention
Une réserve est un fichier comme un autre : il peut être lu, copié, volé. N'y mets ni données personnelles inutiles, ni secret. Et si une réponse dépend d'une personne, cette personne doit être dans la clé.
:::

:::propriete id=prop-copie titre="L'erreur est copiée"
Une réponse fausse, servie $n$ fois par heure et retirée après $h$ heures, atteint $n \times h$ personnes.
:::

:::demonstration de=prop-copie
Chaque heure, $n$ demandes trouvent cette réponse dans la réserve et la reçoivent sans nouveau contrôle. Au bout de $h$ heures, on a donc servi $n$ réponses fausses, $h$ fois. Raccourcir la durée de garde réduit $h$ ; contrôler avant de ranger évite tout.
:::

:::point id=P4 type=nombre reponse="120" unite="personnes"
Une réponse fausse est servie 20 fois par heure. Tu la retires après 6 heures. Combien de personnes l'ont reçue ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Quand n'utiliseriez-vous pas de cache ? »"
La question vérifie que ce n'est pas un réflexe.

--- solution ---

« Trois cas. Quand les questions ne se répètent presque pas : je le vérifie dans le journal avant de construire. Quand la réponse doit être fraîche à la seconde, comme un stock presque vide. Et quand elle contient des données sensibles que je n'ai pas besoin de garder. Dans les autres cas, je commence par une durée courte, je mesure la part servie par la réserve, puis j'ajuste. »
:::

## Récapitulatif {#S7}

:::resume
- Compte les répétitions avant de construire.
- La clé contient tout ce qui change la réponse.
- La durée suit la vie de l'information.
- Contrôle avant de ranger.
- Chez le fournisseur : le fixe d'abord, le variable après.
:::

:::references
- [doc-mistral-cache] couvre : réutilisation d'un début d'envoi identique et tarif réduit ; page vue en extrait.
- [python-tutoriel-fr] couvre : dictionnaires et ensembles ; page vue en extrait.
:::
