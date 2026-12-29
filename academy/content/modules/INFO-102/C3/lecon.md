## Le bug qui se tait {#S1}

:::presentation
Un bug est un écart entre ce que tu voulais et ce que la machine fait. Il existe deux familles : ceux qui arrêtent le programme avec un message, et ceux qui donnent un résultat faux en silence. Ce chapitre t'apprend à trouver les deux.
:::

:::objectifs
- Remplir le tableau des variables, tour par tour.
- Lire un message d'erreur, et remonter à la cause.
- Faire parler une boucle avec un `print`.
- Chercher un bug avec méthode.
:::

## Jouer à l'ordinateur {#S2}

:::definition id=def-trace titre="Trace d'un programme"
La trace est un tableau : une colonne par variable, une ligne par étape. On la remplit dans l'ordre d'exécution, avec les valeurs du moment. Une ancienne valeur remplacée est perdue, sauf si on l'a gardée ailleurs.
:::

:::python
```python
a = 5
b = 8
a, b = b, a
print(a, b)
```
```sortie
8 5
```
:::

Python permet cet échange en une ligne : la droite est calculée en entier, avant que la gauche ne change.

:::point id=P1 type=nombre reponse="9"
`a = 4`, puis `b = 2`, puis `a = a + 3`, puis `b = a + b`. Combien vaut `b` ?
:::

## Ce que Python te dit {#S3}

:::propriete id=met-message titre="Lire un message d'erreur"
Le message d'erreur se lit **de bas en haut**. La dernière ligne donne le nom de l'erreur et sa raison. Au-dessus, `line` donne l'endroit où Python s'est arrêté. Remonte ensuite jusqu'à la ligne qui a donné la mauvaise valeur.
:::

| Nom | Ce qu'il veut dire |
| --- | --- |
| `NameError` | un nom inconnu |
| `TypeError` | des types qui ne vont pas ensemble |
| `IndexError` | une case qui n'existe pas |
| `ValueError` | un texte impossible à convertir |
| `ZeroDivisionError` | une division par zéro |
| `SyntaxError` | une phrase mal écrite |

:::point id=P2 type=nombre reponse="3"
Python affiche : `line 3`, puis `NameError: name 'n' is not defined`. À quelle ligne s'est-il arrêté ?
:::

## L'espion {#S4}

:::definition id=def-espion titre="Le print espion"
C'est un `print` provisoire, placé dans la boucle. Il affiche à chaque tour le numéro du tour et la variable que l'on soupçonne. On l'efface une fois le bug trouvé.
:::

:::point id=P3 type=nombre reponse="6"
Un espion affiche une somme à chaque tour : 4, puis 9, puis 15. Quelle valeur a été ajoutée au dernier tour ?
:::

## Sans un bruit {#S5}

:::methode titre="Les cas qui font tomber les programmes"
1. Rien : une liste vide.
2. Un seul élément.
3. Des nombres négatifs, ou nuls.
4. Une valeur **exactement** sur la limite.
5. Une liste plus longue, ou plus courte, que d'habitude.
:::

:::attention
Un nombre écrit en dur, comme `s / 3`, est juste jusqu'au jour où les données changent. Écris `s / len(notes)`.
:::

:::point id=P4 type=nombre reponse="10"
La somme de quatre notes est 40. Quelle est la moyenne ?
:::

## Chercher comme un détective {#S6}

:::propriete id=met-chercher titre="La méthode"
Refais apparaître le bug. Réduis l'exemple. Fais **une** hypothèse, puis vérifie-la avec un `print`. Corrige une seule chose. Relance tous les essais, pas seulement celui qui échouait.
:::

:::point id=P5 type=nombre reponse="6"
Le bug est quelque part dans 64 lignes. Chaque essai élimine la moitié des lignes. Combien d'essais pour n'en garder qu'une ?
:::

## Comme un quant {#S7}

:::exemple titre="Le programme qui voyait l'avenir"
Un programme achète quand le prix va monter le lendemain. Il annonce un gain énorme sur le passé. Où est le bug ? (exemple fictif)

--- solution ---

1. **Le fait.** Le gain est trop beau pour être vrai.
2. **La question.** De quelles informations le programme se sert-il, le jour de l'achat ?
3. **La cause.** Il lit le prix du lendemain, que personne ne connaît ce jour-là.
4. **La correction.** On décide avec les prix connus la veille, et l'on relance tout.
5. **Le nom.** On parle de biais d'anticipation. C'est l'erreur la plus fréquente dans ce métier.
:::

**Ton tour.** Reprends un programme du chapitre 2, et casse-le exprès : une lettre, un signe, un décalage. Laisse-le reposer une heure. Combien de temps mets-tu à le réparer, avec un seul espion ?

## Récapitulatif {#S8}

:::resume
- Suis ce que la machine fait, pas ce que tu voulais.
- Un message se lit de bas en haut.
- La ligne du message n'est pas toujours la cause.
- Un espion dans la boucle, puis on l'efface.
- Essaie les bords : vide, un seul, négatif, limite.
- Une seule correction à la fois.
:::

:::references
- [mit-6-0001] couvre : les tests et la recherche de bugs ; en anglais.
- [python-tutoriel-fr] couvre : les erreurs et les exceptions, en français.
:::
