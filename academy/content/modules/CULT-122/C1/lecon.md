## Une batte et une balle {#S1}

:::presentation
Une batte et une balle coûtent ensemble 1,10 dollar. La batte coûte 1 dollar de plus que la balle. Presque tout le monde répond, pour la balle, dix cents. C'est faux, et la bonne réponse se vérifie en trois secondes. Ce chapitre te fait d'abord tomber dans ce genre de piège, puis t'apprend à les sentir venir, et à savoir quand ton intuition mérite qu'on l'écoute.
:::

:::objectifs
- Repérer une réponse éclair, et l'écrire sans la croire.
- Vérifier une réponse par un autre chemin.
- Ne plus confondre « facile » et « juste ».
- Dire dans quels métiers une intuition est fiable.
:::

## La réponse éclair {#S2}

:::definition id=def-intuition titre="Réponse intuitive"
Une réponse qui **arrive vite**, sans que l'on voie comment. Elle peut être très bonne, quand elle vient d'un long entraînement. Elle peut aussi venir de la façon dont la question est posée.
:::

:::exemple titre="La batte et la balle, lentement"
Si la balle coûtait 10 cents, combien coûterait le tout ?

--- solution ---

La batte vaudrait 1 dollar de plus, soit 1,10. Le tout ferait 1,20, et non 1,10. Cherchons : si la balle vaut $x$, la batte vaut $x + 1$, et le tout $2x + 1 = 1{,}10$. Donc $x = 0{,}05$. Cinq cents. Le petit mot sauté est « de plus ».
:::

:::attention
Ce n'est pas une question d'intelligence. Les deux morceaux, 1 et 0,10, sont posés dans l'énoncé. Avec des nombres moins ronds, le piège disparaît presque.
:::

:::point id=P1 type=nombre unite="€" reponse="2"
Un bonnet et une écharpe coûtent ensemble 14 €. L'écharpe coûte 10 € de plus que le bonnet. Combien coûte le bonnet ?
:::

## Vérifier en une ligne {#S3}

:::definition id=def-verifier titre="Vérifier"
Soumettre une réponse à une épreuve qu'elle **pourrait rater** : la remettre dans l'énoncé, prendre un autre chemin, comparer à un ordre de grandeur. Relire n'est pas vérifier.
:::

:::propriete id=prop-moyenne titre="Aller et retour"
Si l'on fait un chemin à la vitesse $a$ et le retour à la vitesse $b$, la vitesse moyenne vaut $\frac{2ab}{a + b}$.
:::

:::demonstration de=prop-moyenne
Soit $d$ la longueur du chemin. L'aller dure $\frac{d}{a}$, le retour $\frac{d}{b}$. Le tout dure $\frac{d}{a} + \frac{d}{b} = \frac{d(a + b)}{ab}$. On a parcouru $2d$. La vitesse moyenne vaut donc $2d \times \frac{ab}{d(a + b)} = \frac{2ab}{a + b}$. La distance a disparu : on pouvait choisir n'importe laquelle pour vérifier.
:::

:::exemple titre="Trois épreuves pour une addition"
Un repas coûte 47,80 € pour six. Quelqu'un annonce 10,50 € chacun. Comment le contredire sans calculatrice ?

--- solution ---

Ordre de grandeur : six fois dix font soixante, c'est déjà trop. Retour à l'énoncé : $6 \times 10{,}5 = 63$, et non 47,80. Autre chemin : 48 divisé par 6 font 8, donc un peu moins de 8 €. Une seule des trois suffisait. Les trois ensemble prennent moins de temps que la dispute.
:::

:::attention
« J'ai retrouvé la même chose » ne prouve rien, si tu es passé par le même chemin.
:::

:::point id=P2 type=nombre unite="km/h" reponse="8"
Tu vas chez un ami à vélo, à 20 km/h. Un pneu crève, et tu rentres à pied, par le même chemin, à 5 km/h. Quelle est ta vitesse moyenne sur l'ensemble ?
:::

## Facile ne veut pas dire juste {#S4}

:::definition id=def-evidence titre="Sentiment d'évidence"
L'impression qu'une réponse va de soi. Il dit que **rien n'a fait obstacle**. Il ne dit pas que la réponse est juste.
:::

:::exemple titre="Un détail cruel"
Au test de trois questions de la famille de la batte, 48 % des étudiants du MIT ont tout juste, et 5 % de ceux d'une autre université américaine. On leur demande aussi si c'était facile. Que découvre-t-on ?

--- solution ---

Ceux qui se sont trompés trouvent les questions **plus faciles** que ceux qui ont réussi. Ils n'ont pas vu le piège. L'écart entre les deux universités, lui, ne mesure pas l'intelligence : le test récompense aussi l'habitude des énoncés et l'aisance avec les nombres. Une habitude se prend.
:::

:::python
```python
for balle in range(0, 13, 2):
    batte = balle + 100
    tout = balle + batte
    print(balle, batte, tout)
```
```sortie
0 100 100
2 102 104
4 104 108
6 106 112
8 108 116
10 110 120
12 112 124
```
:::

:::attention
N'en déduis pas que tout ce qui est facile est faux. Déduis-en que « facile » ne te dispense pas des trois secondes.
:::

:::point id=P3 type=nombre unite="%" reponse="25"
80 personnes se disent sûres de leur réponse. 60 ont juste. Quelle part de ces personnes sûres se trompe ?
:::

## Quand suivre son intuition {#S5}

:::definition id=def-terrain titre="Terrain où l'intuition s'apprend"
Un domaine où les situations **se répètent**, et où l'on voit **vite** si l'on avait raison. Sans ces deux conditions, l'expérience donne de l'assurance, mais pas de justesse.
:::

:::methode titre="Écouter, ou se méfier"
1. Cette situation, l'ai-je rencontrée souvent ?
2. Ai-je su, chaque fois, si j'avais raison ?
3. Le hasard y joue-t-il un petit rôle ?
4. Si une réponse est non, j'écris mon intuition, et je vérifie.
:::

:::exemple titre="Deux adversaires d'accord"
Daniel Kahneman étudiait les erreurs de l'intuition. Gary Klein étudiait les pompiers et les joueurs d'échecs, qui décident juste en un instant. En 2009, ils écrivent un article ensemble. Qui a gagné ?

--- solution ---

Personne, et c'est ce qui le rend précieux. Ils s'accordent sur deux conditions : un milieu régulier, et la possibilité d'apprendre de ses erreurs. Le joueur d'échecs les remplit. Celui qui prédit la bourse, beaucoup moins. D'autres chercheurs ajoutent que ceux qui répondent juste à la fin avaient souvent juste du premier coup : l'intuition n'est pas l'ennemie du calcul, elle en est parfois l'élève.
:::

:::attention
« J'ai trente ans d'expérience » peut vouloir dire trente ans de leçons, ou trente ans sans réponse.
:::

:::point id=P4 type=nombre unite="leçons" reponse="240"
Quelqu'un prend 12 décisions par jour, 200 jours par an. Il n'apprend la suite que de 10 % d'entre elles. Combien de leçons reçoit-il par an ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Un pas dans l'escalier"
Ma mère savait toujours lequel de nous rentrait, rien qu'au bruit de l'escalier. « C'est ton frère. » Elle ne se trompait pas. Un soir, elle a levé la tête et elle a dit : « Il s'est passé quelque chose. » Comment le savait-elle ?

--- solution ---

Mon frère est entré. Il a dit : « Salut. » Comme d'habitude. Il a pendu sa veste. Comme d'habitude. Ma mère a sorti une deuxième assiette creuse, et elle a réchauffé la soupe sans rien demander. Au milieu de la soupe, il s'est mis à parler. Elle m'a expliqué, bien plus tard : « Il monte deux par deux. Depuis qu'il a dix ans. Ce soir-là, il a posé le pied sur toutes les marches. » Dix ans d'escalier, et tous les soirs la porte qui s'ouvrait pour lui dire si elle avait raison.
:::

## Récapitulatif {#S7}

:::resume
La première réponse arrive vite et sans explication. Écris-la, puis mets-la à l'épreuve : dans l'énoncé, par un autre chemin, avec un ordre de grandeur. Le sentiment de facilité ne prouve rien. Ton intuition devient fiable là où les situations se répètent et où la réalité te répond vite.
:::

:::references
- [crt-physique] couvre : le test de trois questions et ses résultats.
- [kahneman-klein-2009] couvre : les deux conditions d'une intuition fiable.
- [deneys-batte-balle] couvre : ceux qui ont juste dès la première réponse.
:::
