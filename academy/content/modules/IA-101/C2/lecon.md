## Une demande de six mots {#S1}

:::presentation
Une demande vague n'est pas une petite faute : elle laisse l'IA choisir à ta place. Tu vas compter ce qu'elle laisse libre, écrire ce qu'elle ne peut pas deviner, poser des contraintes que l'on contrôle, puis améliorer ta demande avec des mesures plutôt qu'avec des impressions.
:::

:::objectifs
- Dire à quoi servira la réponse avant de dire à quoi elle doit ressembler.
- Trier les informations : écrire, laisser de côté, protéger.
- Poser des contraintes que deux personnes vérifieraient de la même façon.
- Comparer deux versions d'une demande sur les mêmes cas.
:::

## Combien de réponses possibles ? {#S2}

:::propriete id=prop-choix titre="Les choix libres se multiplient"
Si une demande laisse libres $a$ lecteurs, $b$ longueurs et $c$ formats, alors $a \times b \times c$ réponses différentes la respectent.
:::

:::demonstration de=prop-choix
Chaque lecteur va avec chacune des $b$ longueurs : $a \times b$ combinaisons. Chacune va avec chacun des $c$ formats.
:::

Fixer un seul choix divise donc tout le reste. Le but est souvent la précision la plus utile, parce qu'il décide des autres : on n'écrit pas la même chose pour informer et pour faire signer.

:::point id=P1 type=nombre reponse="12"
Restent libres 3 lecteurs, 2 longueurs et 2 tons. Combien de réponses différentes ?
:::

## Ce qu'elle ne peut pas deviner {#S3}

:::methode titre="Trois questions avant d'envoyer"
1. La réponse changerait-elle sans cette information ? Si oui, l'écrire.
2. Est-elle exacte ? Coller le passage plutôt que son souvenir.
3. Ai-je le droit de l'envoyer ? Sinon, la remplacer ou l'enlever.
:::

:::point id=P2 type=nombre reponse="7"
Un bon contexte t'évite 3 échanges de 4 minutes. L'écrire prend 5 minutes. Combien de minutes gagnées ?
:::

## Des contraintes que l'on contrôle {#S4}

:::definition id=def-demande titre="Une demande complète"
1. **But** : ce que quelqu'un fera de la réponse.
2. **Contexte** : ce que l'IA ne peut pas deviner.
3. **Tâche** : un verbe, un objet.
4. **Contraintes** : ce que l'on pourra compter, et quoi faire si l'information manque.
5. **Format** : liste, tableau, courrier.
:::

Une bonne contrainte est si claire qu'un programme sait la contrôler. En voici un. Lance-le, puis ajoute une ligne sans chiffre à la réponse :

:::python
```python
reponse = '''- Le délai passe de 12 à 8 jours.
- Le coût baisse de 15 % dès mars.
- Sur 40 clients, 2 se plaignent.'''

points = reponse.split('\n')
mots = len(reponse.split())

def a_un_chiffre(ligne):
    for signe in ligne:
        if signe.isdigit():
            return True
    return False

avec = 0
for ligne in points:
    if a_un_chiffre(ligne):
        avec = avec + 1

print('points :', len(points))
print('mots et signes :', mots)
print('points avec un chiffre :', avec)
print('respectée :', len(points) == 3
      and mots <= 40 and avec == 3)
```
:::

Trois points, 25 mots et signes, un chiffre dans chaque point : la réponse respecte la demande. Le programme ne dit pas si elle est vraie. Il dit seulement qu'elle a la bonne forme, et c'est déjà un tri rapide. Remarque son piège : il compte aussi les tirets comme des mots.

:::point id=P3 type=nombre reponse="90"
Tu demandes 6 points de 15 mots au plus. Longueur maximale, en mots ?
:::

## Améliorer en mesurant {#S5}

:::methode titre="Une amélioration propre"
1. Dix cas réels, choisis avant.
2. Une grille, écrite avant.
3. Un seul changement à la fois.
4. Les mêmes cas, relancés plusieurs fois si l'on peut.
5. Garder la meilleure version, et la noter quelque part.
:::

:::point id=P4 type=nombre reponse="20"
Ta demande passe de 7 cas réussis sur 10 à 9 sur 10. Écart, en points de pourcentage ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Montrez-moi une demande que vous avez améliorée »"
On ne juge pas ton style. On regarde ta méthode.

--- solution ---

« Je devais trier des messages de clients. Ma première demande disait : *classe ces messages*. Sur vingt messages, treize étaient bien classés. Les erreurs venaient toutes des messages qui parlaient de deux choses. J'ai ajouté une seule règle : *si deux sujets, garder celui qui demande une action*. Sur les mêmes vingt messages : dix-huit. J'ai gardé cette version, et je sais ce qu'elle rate encore. » Tout est là : une mesure, une cause, un changement, une limite.
:::

:::attention
Ces outils changent vite. Une astuce de formulation peut cesser de marcher à la version suivante. Une demande claire et une grille de contrôle, elles, restent utiles avec tous les outils.
:::

## Récapitulatif {#S7}

:::resume
- But, contexte, tâche, contraintes, format.
- Chaque choix laissé libre multiplie les réponses possibles.
- Une contrainte utile se compte ou se voit.
- Prévoir quoi écrire si l'information manque.
- Mêmes cas, un seul changement, deux scores.
:::

:::references
- [cnil-ia-generative-qr] couvre : besoin de vérifier les réponses et de ne pas envoyer de données sensibles ; page lue en extrait.
:::
