## Un texte dans un tiroir {#S1}

:::presentation
Qui a le droit de décider, et qui l'a décidé ? Ce chapitre part d'un étudiant et d'un texte vieux de deux siècles. Tu vois ce que dit une Constitution, combien de voix il faut pour la changer, à quel rythme on le fait en France, et ce que l'on n'a pas le droit de toucher. Il compte les votes et ne juge pas le fond. Ce n'est pas un conseil juridique.
:::

:::objectifs
- Dire ce qu'une Constitution décide.
- Expliquer comment on la change.
- Calculer le nombre de voix qu'il faut.
- Discuter ce que l'on met hors de portée d'un vote.
:::

## Le texte qui dit qui décide {#S2}

:::definition id=def-constitution titre="La Constitution"
Le texte **au-dessus des lois**. Il dit **qui** fait la loi, qui gouverne, qui juge, et **comment on le change** lui-même. Une loi ordinaire ne peut pas le contredire.
:::

:::exemple titre="Deux cent deux ans de tiroir"
En 1982, aux États-Unis, l'étudiant Gregory Watson trouve un texte proposé le 25 septembre 1789. Il dit qu'un élu ne peut pas augmenter sa propre paie avant l'élection suivante. Comment entre-t-il dans la Constitution ?

--- solution ---

Il faut l'accord des trois quarts des 50 États. $50 \times 3 \div 4 = 37{,}5$ : il en faut 38. Watson lance une campagne auprès des États. Le 38e donne son accord le 7 mai 1992, 202 ans et 7 mois après le départ. L'idée plaisait à presque tout le monde depuis le début. Il manquait quelqu'un pour suivre le chemin jusqu'au bout.
:::

:::attention
Une Constitution ne règle pas les détails. Elle dit qui a le droit de les régler.
:::

:::point id=P1 type=nombre unite="États" reponse="30"
Une union fictive compte 40 États. Pour changer son texte le plus haut, il faut l'accord des trois quarts. Combien d'États, au moins ?
:::

## Combien de voix pour le changer {#S3}

:::definition id=def-exprimees titre="Les voix exprimées"
Les **« pour »** et les **« contre »**, réunis. Les **abstentions** n'y sont pas. En France, le **Congrès** réunit les deux chambres, et il faut **trois cinquièmes** des voix exprimées.
:::

:::methode titre="Changer la Constitution, en France"
1. L'Assemblée et le Sénat votent **les mêmes mots**.
2. Ensuite, deux chemins : un **référendum**, ou le **Congrès**.
3. Au Congrès, compte les voix exprimées.
4. Prends trois cinquièmes, et arrondis au-dessus.
:::

:::exemple titre="Deux votes de notre époque"
Le 4 mars 2024, le Congrès vote une révision sur l'interruption de grossesse : 780 pour, 72 contre, 50 abstentions. En 2026, l'Assemblée vote pour un texte sur l'autonomie de la Corse, puis le Sénat vote contre. Que dit la règle, dans chaque cas ?

--- solution ---

Premier cas : $780 + 72 = 852$ voix exprimées, et $852 \times 3 \div 5 = 511{,}2$. Il en fallait 512 : la révision est adoptée. Second cas : 271 voix contre 202 à l'Assemblée le 23 juin, et 134 voix contre 181 au Sénat le 26 octobre. Les deux chambres n'ont pas dit la même chose. Le texte retourne à l'Assemblée, et le Congrès attend. La suite, après octobre 2026, n'a pas été vérifiée ici.
:::

:::attention
S'abstenir n'est pas voter contre. Le total exprimé baisse, et le nombre de « pour » à atteindre baisse avec lui.
:::

:::point id=P2 type=nombre unite="voix" reponse="300"
Un congrès fictif vote : 330 pour, 170 contre, 40 abstentions. Il faut trois cinquièmes des voix exprimées. Combien de voix, au moins ?
:::

## Gravé dans le marbre ? {#S4}

:::definition id=def-rigide titre="Un texte rigide"
Un texte que l'on change par un chemin **plus difficile** que celui d'une loi. Il **protège** contre la majorité du moment, et il **lie** aussi ceux qui viennent après.
:::

:::exemple titre="Vingt-cinq révisions"
De 1958 à mars 2024, la Constitution française a été révisée 25 fois, et 14 autres projets n'ont pas abouti. Est-elle gravée dans le marbre ?

--- solution ---

Non. $66 \div 25 = 2{,}64$ : environ une révision tous les deux ans et demi. Et sur 39 essais, 25 ont abouti, soit 64 %. Mais le chemin reste étroit, et chaque révision a demandé plus que la moitié. Elle est souvent changée, et jamais par hasard.
:::

:::attention
Exiger l'accord de tout le monde paraît très juste. En réalité, une seule personne peut alors tout arrêter.
:::

:::point id=P3 type=nombre unite="ans" reponse="7.5"
En 90 ans, un pays fictif a changé sa Constitution 12 fois. Une fois tous les combien d'années, en moyenne ?
:::

## Ce que l'on ne vote pas {#S5}

:::definition id=def-noyau titre="Hors de portée"
Ce que **même une révision** n'a pas le droit de toucher. En France, c'est la **forme républicaine du gouvernement**.
:::

:::exemple titre="Sept juges contre six"
En Inde, en 1973, la Cour suprême doit dire si le Parlement peut tout changer dans la Constitution. Que répond-elle, et qu'en penser ?

--- solution ---

Par 7 voix contre 6, elle dit qu'il peut la modifier, sans en détruire les bases. Pour les uns, cela protège chacun contre une majorité qui voudrait tout prendre. Pour les autres, sept personnes non élues ont limité des millions d'électeurs. Les deux arguments tiennent. Un pays doit choisir qui garde la porte, et ce choix n'est jamais tout à fait confortable.
:::

:::propriete id=prop-bascule titre="Combien pour que tout bascule"
Une décision prise par $a$ voix contre $b$, avec un nombre impair de juges, s'inverse si au moins $(a - b + 1) \div 2$ juges changent d'avis.
:::

:::demonstration de=prop-bascule
Un juge qui change retire une voix à $a$ et l'ajoute à $b$. L'écart baisse donc de 2 à chaque fois. L'écart de départ est $a - b$. Il est impair, puisque le nombre de juges est impair. Pour qu'il devienne négatif, il faut $n$ changements avec $2 \times n > a - b$. Le plus petit entier qui convient est $(a - b + 1) \div 2$. Avec 7 contre 6, c'est 1.
:::

:::python
```python
pour = 7
contre = 6
n = 0
while pour > contre:
    pour = pour - 1
    contre = contre + 1
    n = n + 1
print(n, pour, contre)
```
```sortie
1 6 7
```
:::

:::attention
« On a voté » ne suffit pas toujours. Demande d'abord si la chose était à vous.
:::

:::point id=P4 type=nombre unite="juges" reponse="3"
Une cour fictive décide par 10 voix contre 5. Combien de juges, au moins, devaient changer d'avis pour que le résultat s'inverse ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le papier sous le sucrier"
Mes grands-parents avaient écrit leurs règles le soir de leurs fiançailles, sur une feuille de carnet. Elle était sous le sucrier. Article 1 : on se dit tout, sauf le prix des cadeaux. Article 2 : celui qui cuisine ne lave pas. Article 3 : le premier qui part attend l'autre. Ils l'avaient signée tous les deux. Pour la changer, il fallait deux voix sur deux. Après l'enterrement de mon grand-père, ma grand-mère a soulevé le sucrier. La feuille avait changé. Qu'y avait-il ?

--- solution ---

Une ligne de plus, sous l'article 3, avec l'écriture tremblée de l'hôpital. « Modifié. Elle prend tout son temps. » Il avait signé. À côté, il avait laissé la place pour l'autre signature. Ma grand-mère a lu, et elle a pincé les lèvres. « Il n'avait pas le droit, tout seul », a-t-elle dit. Elle a remis la feuille, et le sucrier dessus. C'était il y a neuf ans. Dimanche, en desservant, j'ai regardé. Elle a appris à nager, elle a un chat, elle part en mai voir la mer du Nord. Elle avait signé.
:::

## Récapitulatif {#S7}

:::resume
La Constitution dit qui décide et comment on la change. En France : les mêmes mots dans les deux chambres, puis un référendum ou trois cinquièmes des voix exprimées au Congrès. Vingt-cinq révisions de 1958 à mars 2024. La forme républicaine reste hors de portée. Protéger des bases oblige à dire qui les garde.
:::

:::references
- [amendement-27] couvre : le texte de 1789 et la campagne de Gregory Watson.
- [revision-congres] couvre : les deux chemins et les trois cinquièmes.
- [ivg-congres-2024] couvre : le vote du 4 mars 2024.
- [corse-2026] couvre : les votes de juin et d'octobre 2026.
- [revisions-1958] couvre : les révisions et les projets sans suite.
- [kesavananda-1973] couvre : la décision indienne de 1973.
:::
