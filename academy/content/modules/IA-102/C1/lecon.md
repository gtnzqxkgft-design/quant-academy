## Trois essais réussis, et une panne {#S1}

:::presentation
Une IA écrit une fonction en quelques secondes. Le travail difficile est avant et après : dire exactement ce que tu veux, puis savoir si tu l'as reçu. Tu vas écrire des consignes que l'on peut tester, avec un contrat, des cas limites et des exemples bien choisis.
:::

:::objectifs
- Écrire le contrat d'une fonction : entrées, sortie, unités.
- Prévoir les cas limites avant de demander le code.
- Choisir l'exemple qui sépare deux lectures.
- Découper une demande trop grande en morceaux que l'on essaie un par un.
:::

## Le contrat {#S2}

:::definition id=def-contrat titre="Contrat d'une fonction"
Le contrat dit ce que la fonction reçoit, ce qu'elle renvoie, dans quelles unités, et ce qui est interdit. Il ne dit pas comment faire.
:::

« Renvoie » et « affiche » sont deux demandes différentes. Une fonction qui affiche montre un nombre à l'écran ; une fonction qui renvoie donne ce nombre au reste du programme.

:::point id=P1 type=nombre reponse="60" unite="€"
`apres_remise(prix, taux)` renvoie le prix une fois la remise retirée, taux en %. Que renvoie `apres_remise(80, 25)` ?
:::

## Les bords {#S3}

:::definition id=def-limite titre="Cas limite"
Un cas limite est une entrée permise où la règle change, ou n'a plus de réponse évidente : liste vide, un seul élément, valeur exactement égale au seuil, nombre négatif.
:::

Un essai est une entrée et la réponse attendue. En voici trois, pour une fonction reçue d'une IA :

:::python
```python
def moyenne(l):
    if len(l) < 2:
        return 0
    return sum(l) / len(l)

# chaque essai : entrée, réponse attendue
essais = [
    ([12, 8, 10], 10),
    ([7], 7),
    ([], 0),
]

for entree, attendu in essais:
    rendu = moyenne(entree)
    if rendu == attendu:
        verdict = 'juste'
    else:
        verdict = 'FAUX, attendu ' + str(attendu)
    print(entree, 'donne', rendu, ':', verdict)
```
:::

Le cas banal est juste, le cas vide aussi. Le deuxième essai est faux : la moyenne de `[7]` vaut 7, pas 0. L'IA a voulu protéger la liste vide, et elle a pris trop large. Remplace `len(l) < 2` par `len(l) == 0`, puis relance.

:::point id=P2 type=nombre reponse="50" unite="€"
Livraison offerte à partir de 50 €, sinon 5 €. Le panier vaut exactement 50 €. Que paies-tu en tout ?
:::

## L'exemple qui départage {#S4}

:::propriete id=prop-exemple titre="Un exemple utile"
Un exemple n'élimine une lecture de la consigne que si cette lecture donne un autre résultat que celui de l'exemple.
:::

:::demonstration de=prop-exemple
Si deux lectures donnent le même résultat sur l'exemple, un code qui suit l'une ou l'autre passe l'essai. L'exemple ne permet donc pas de savoir laquelle a été suivie. Si elles diffèrent, un seul des deux codes passe.
:::

:::point id=P3 type=nombre reponse="4"
La « valeur du milieu », avec l'exemple `[9, 1, 2]` donne 2. Que doit donner `[3, 20, 4]` ?
:::

## Un morceau à la fois {#S5}

:::methode titre="De l'idée au premier morceau"
1. Décris le résultat final, avec un exemple.
2. Liste les morceaux : un verbe, un morceau.
3. Écris le contrat du premier, et ses cas limites.
4. Demande ce morceau seul, et essaie-le.
5. Passe au suivant, en te servant de ce qui est déjà sûr.
:::

Le calcul des cartes suppose que les erreurs arrivent indépendamment, ce qui est une simplification : une IA qui a mal compris la consigne se trompe souvent partout à la fois. Raison de plus pour essayer tôt.

:::point id=P4 type=nombre reponse="0.81"
Une fonction reçue est juste 9 fois sur 10. Quelle est la chance que deux fonctions soient justes toutes les deux ? Écris un nombre entre 0 et 1.
:::

## Comme en entretien {#S6}

:::exemple titre="« Montrez-moi une consigne que vous avez écrite »"
On te demande du concret. Montre une consigne courte, avec tout ce qu'il faut pour la vérifier.

--- solution ---

« `retard(echeance, jour)` reçoit deux dates et renvoie le nombre de jours de retard. Si la facture n'est pas en retard, elle renvoie 0, jamais un nombre négatif. Exemples : échéance le 10, jour le 13, elle renvoie 3 ; échéance le 10, jour le 10, elle renvoie 0. Pas d'accès à internet. » Une entrée, une sortie, un cas limite, deux exemples, un interdit : cinq lignes, et l'on sait déjà comment la vérifier.
:::

:::attention
Ne colle jamais dans une consigne un vrai fichier de clients, ni un mot de passe. Invente trois lignes qui ont la même forme : elles suffisent pour écrire le code.
:::

## Récapitulatif {#S7}

:::resume
- Contrat : entrées, sortie, unités, interdits.
- Renvoyer n'est pas afficher.
- Essaie les bords : vide, un seul, juste au seuil.
- Un bon exemple sépare deux lectures.
- Un morceau, un essai, puis le suivant.
:::

:::references
- [python-tutoriel-fr] couvre : définition d'une fonction, valeur renvoyée et conditions ; page lue en extrait.
:::
