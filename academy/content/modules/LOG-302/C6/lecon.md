## Convaincre en trois diapositives {#S1}

:::presentation
Tu as trouvé le bon réseau. Il reste à le faire choisir par des gens pressés, qui n'ont pas vu tes calculs. Dans ce chapitre, tu apprends à tenir en trois diapositives : ta réponse, le chiffre qui la porte, et la limite où elle cesse d'être bonne. Puis tu réponds aux objections. L'entreprise et ses montants sont fictifs.
:::

:::objectifs
- Écrire un choix en une phrase.
- Donner un chiffre que l'on peut refaire.
- Calculer la limite d'un choix, et la montrer.
- Répondre à une objection, même sans avoir le nombre.
:::

## La réponse d'abord {#S2}

:::definition id=def-message titre="Titre-message"
Un **titre-message** est une phrase complète, avec un verbe, qui dit ce qu'il faut retenir de la diapositive. Lus à la suite, les titres racontent toute l'histoire.
:::

:::exemple titre="Dix points au test"
Dans un cours de sciences de la Terre, Michael Alley et ses collègues ont changé seulement les titres : des phrases pour un groupe, deux ou trois mots pour l'autre. Qu'ont-ils mesuré ?

--- solution ---

79 % de bonnes réponses avec les phrases, 69 % avec les titres courts, sur les idées principales. C'est une expérience, dans un seul cours, avec un professeur. L'équipe a publié d'autres essais qui vont dans le même sens. Le conseil ne coûte rien : écris des phrases.
:::

:::point id=P1 type=nombre reponse="3" unite="minutes"
Tu as 12 minutes, dont 3 gardées pour les questions, et 3 diapositives. Combien de minutes pour chacune ?
:::

## Un chiffre qui se vérifie {#S3}

:::propriete id=prop-chiffre titre="Ce qui rend un chiffre solide"
Un chiffre solide dit **par an ou en tout**, **par rapport à quoi**, et se **décompose** en deux ou trois morceaux que l'on peut additionner. Il est **arrondi** à ce que l'on sait vraiment.
:::

:::exemple titre="Quatre millions, ligne par ligne"
Aujourd'hui : transport 22, loyers 12, stock 6. Demain : 25, 7 et 4. Comment le dis-tu ?

--- solution ---

« Quatre millions de moins par an, soit dix pour cent, à ventes égales. Cinq de moins en loyers, deux en stock, et trois de plus en transport. » La ligne qui monte est dite tout de suite. On peut refaire le calcul de tête, et l'on n'a rien à te reprocher.
:::

:::attention
Le délai de remboursement, **dépense ÷ gain annuel**, oublie le prix du temps : un euro dans sept ans vaut moins qu'un euro aujourd'hui. Il sert à dire vite un ordre de grandeur, pas à choisir entre deux projets proches.
:::

:::point id=P2 type=nombre reponse="3.5" unite="années"
Un projet coûte 14 millions et fait gagner 4 millions par an. En combien d'années est-il remboursé ?
:::

## La limite de ton choix {#S4}

:::propriete id=prop-limite titre="La hausse qui efface le gain"
Quand un prix monte, **tous** les réseaux le paient. Seule compte la **différence** entre eux. La hausse qui efface un gain $g$ vaut $\dfrac{g}{n - a}$, où $n$ et $a$ sont les dépenses concernées dans le **nouveau** et dans l'**ancien** réseau.
:::

:::python
```python
def reste(gain, ancien, nouveau, hausse):
    return round(gain - hausse * (nouveau - ancien), 1)

for h in [0, 0.1, 0.2, 0.3, 0.4]:
    print(round(100 * h), reste(4, 20, 30, h))
```
```sortie
0 4
10 3.0
20 2.0
30 1.0
40 0.0
```
:::

:::exemple titre="La phrase de la troisième diapositive"
Le gain est de 4 millions. Le transport passe de 20 à 30 avec le nouveau réseau. Qu'écris-tu ?

--- solution ---

« Ce choix tient tant que le transport monte de moins de 40 %. » Un calcul de dix secondes, $4 \div 10$. Celui qui l'écrit lui-même n'a plus peur de la question.
:::

:::point id=P3 type=nombre reponse="40" unite="%"
Transport : 20 avec l'ancien réseau, 30 avec le nouveau. Le nouveau économise 4 au total. Quelle hausse du transport efface l'économie, en % ?
:::

## Trois objections {#S5}

:::propriete id=prop-objection titre="Répondre en trois temps"
**Redis** l'objection en une phrase, pour vérifier que tu l'as comprise. **Réponds** à cette phrase-là, par un nombre, un fait ou une question. **Dis** ce que tu ne sais pas encore, et quand tu le sauras.
:::

:::exemple titre="« Attendons six mois »"
Le projet coûte 20 millions et fait gagner 9 millions par an. Les prix de construction pourraient baisser de 5 %. Que réponds-tu ?

--- solution ---

« Vous pensez que nous paierons moins cher à l'automne ? Nous gagnerions un million. Nous en perdrions quatre et demi en attendant. L'attente coûte trois millions et demi. » L'objection était bonne, elle méritait un calcul. Et si l'attente permettait d'apprendre quelque chose qui change le choix, elle pourrait valoir ce prix.
:::

:::point id=P4 type=nombre reponse="2.7" unite="millions"
60 personnes partent, avec 45 000 € d'accompagnement chacune. Combien cela coûte-t-il, en millions d'euros ?
:::

## Comme à l'oral {#S6}

:::exemple titre="Les trois diapositives, en entier"
Le comité t'écoute. Montre le chapitre en trois titres.

--- solution ---

Un : « Passons de sept entrepôts à trois. » Deux : « Quatre millions de moins par an, et cinq clients sur cent livrés un jour plus tard. » Trois : « Ce choix tient tant que le transport monte de moins de 40 %, et 80 personnes changent de site ou partent : le plan est prêt. » Un choix, son prix, sa limite. Il te reste sept minutes pour les questions.
:::

## Récapitulatif {#S7}

:::resume
- La réponse d'abord, en une phrase.
- Un titre est un message, pas une étiquette.
- Un chiffre : par an, comparé à quoi, en morceaux.
- La limite : gain ÷ différence.
- Redis l'objection, réponds, dis ce que tu ignores.
:::

:::references
- [alley-titres-phrases] couvre : des titres en phrases, et ce que l'on en retient.
- [minto-pyramide] couvre : la réponse en haut, les raisons dessous.
:::
