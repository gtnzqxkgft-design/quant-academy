## À cent quatre-vingts kilomètres du pôle {#S1}

:::presentation
En janvier 1909, Ernest Shackleton est plus près du pôle Sud que personne avant lui. Il lui reste 180 kilomètres, et pas assez de vivres. Il fait demi-tour. Ce chapitre explique pourquoi il est si difficile de s'arrêter, comment compter à partir d'aujourd'hui, et comment décider de la limite avant d'en avoir besoin.
:::

:::objectifs
- Reconnaître une dépense irrécupérable.
- Comparer ce qui reste à payer et ce qui reste à gagner.
- Prévoir un dépassement à partir de cas semblables.
- Écrire une règle d'arrêt.
:::

## Ce qui est déjà parti {#S2}

:::definition id=def-perdu titre="Dépense irrécupérable"
De l'argent, du temps ou des efforts déjà donnés, qu'**aucune décision ne peut plus rendre**. Elle est la même, quoi que l'on choisisse ensuite.
:::

:::exemple titre="Les abonnés de l'Ohio"
En 1982, soixante personnes achètent un abonnement au théâtre. Le hasard leur attribue un prix : 15, 13 ou 8 dollars la place. Les pièces sont les mêmes. Qui s'y rend le plus souvent, au premier semestre ?

--- solution ---

Ceux qui ont payé 15 dollars. Leur argent était pourtant aussi perdu que celui des autres. Hal Arkes et Catherine Blumer, qui racontent l'expérience en 1985, y voient la peur de gaspiller. On finit l'assiette pour honorer l'addition.
:::

:::attention
Ce que l'on peut revendre ou se faire rembourser n'est pas encore perdu. Vérifie avant de tourner la page.
:::

:::point id=P1 type=nombre unite="€" reponse="25"
Tu as payé un billet 50 €, non remboursable. Le trajet coûte encore 20 €. La soirée vaut 45 € à tes yeux. À partir de maintenant, combien gagnes-tu à y aller ?
:::

## Compter à partir d'aujourd'hui {#S3}

:::definition id=def-reste titre="Ce qui compte encore"
Pour décider de la suite, on compare **ce qui reste à payer** et **ce qui reste à gagner**. Rien d'autre ne change selon la décision.
:::

:::propriete id=prop-passe titre="Le passé s'annule"
Un projet a déjà coûté $d$. Il reste $k$ à payer, et il vaudra $v$. Il vaut mieux le finir si $v > k$, quel que soit $d$.
:::

:::demonstration de=prop-passe
Si l'on finit, le bilan total est $v - k - d$. Si l'on s'arrête, il est $-d$. La différence vaut $(v - k - d) - (-d) = v - k$. Le nombre $d$ a disparu. Finir est meilleur exactement quand $v - k$ est positif.
:::

:::exemple titre="Deux projets, deux réponses"
Le premier a coûté 80 000 €, demande encore 30 000 € et en vaudra 20 000. Le second a coûté 6 000 €, demande encore 2 000 € et en vaudra 4 500. (Cas fictifs.) Lesquels faut-il finir ?

--- solution ---

Le premier : $20\,000 - 30\,000 = -10\,000$. On s'arrête. Le second : $4\,500 - 2\,000 = 2\,500$. On le finit, même si son bilan total restera négatif. Dans les deux cas, le passé ne dit rien de la bonne réponse.
:::

:::python
```python
def bilan(deja, reste, valeur):
    finir = valeur - reste - deja
    arret = -deja
    print(finir, arret, finir - arret)

bilan(80, 30, 20)
bilan(6, 2, 4.5)
```
```sortie
-90 -80 -10
-3.5 -6 2.5
```
:::

:::attention
Ne pas compter le passé ne veut pas dire s'arrêter. Cela veut dire regarder devant, dans les deux sens.
:::

:::point id=P2 type=nombre unite="€" reponse="2000"
Un projet a coûté 9 000 €. Il faut encore 3 000 € pour finir, et il vaudra 5 000 €. À partir d'aujourd'hui, combien gagne-t-on à le finir ?
:::

## Presque fini {#S4}

:::exemple titre="L'opéra de Sydney"
Prévu à 7 millions de dollars australiens, payé 102 millions, ouvert en 1973 avec dix ans de retard. Fallait-il l'arrêter en route ?

--- solution ---

Le prix a été multiplié par $102 \div 7$, soit 14,6. À chaque étape, la bonne question était : combien reste-t-il à payer, et que vaudra l'opéra fini ? Il est devenu le symbole de la ville, et cela n'était dans aucun calcul. Mais attention à cet exemple : on se souvient des projets ruineux qui ont réussi. Les autres n'ont pas de carte postale.
:::

:::attention
Un devis décrit le chantier où tout se passe bien. Pour prévoir, regarde plutôt comment ont fini des chantiers semblables.
:::

:::point id=P3 type=nombre unite="%" reponse="45"
Un devis annonçait 200 €. La facture est de 290 €. De combien de pour cent le devis est-il dépassé ?
:::

## La règle d'arrêt {#S5}

:::definition id=def-arret titre="Règle d'arrêt"
Une **limite écrite avant de commencer** : une date, une somme, un nombre d'essais. Quand on l'atteint, on s'arrête, au moins pour refaire le compte.
:::

:::methode titre="Continuer, ou non"
1. Avant de commencer, écris une limite, en argent et en date.
2. En route, note ce que tu dépenses et ce que tu apprends.
3. À la limite, mets de côté ce qui est déjà parti.
4. Compare ce qui reste à payer et ce qui reste à gagner.
5. Si tu continues, écris une nouvelle limite.
:::

:::exemple titre="Vingt mille pièces"
Un économiste, Steven Levitt, propose sur un site de tirer à pile ou face les décisions de ceux qui hésitent. Plus de 20 000 pièces sont lancées. Que disent les participants, six mois après ?

--- solution ---

Pour les grandes décisions, ceux que la pièce a poussés à changer se disent plus heureux. Les participants étaient volontaires, et ils hésitaient déjà beaucoup : on ne peut pas en tirer une règle pour tout le monde. Cela suggère que, parmi ceux qui hésitent longtemps, beaucoup attendent trop.
:::

:::attention
Le passé garde un rôle : il renseigne. D'autres économistes rappellent qu'il dit combien la suite risque de coûter, et que tout abandonner abîme une réputation.
:::

:::point id=P4 type=nombre unite="mois" reponse="12"
Tu te fixes un plafond de 800 €. Le départ coûte 200 €, puis chaque mois 50 €. Au bout de combien de mois atteins-tu le plafond ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le pull de ma tante"
Ma tante tricotait un pull pour son filleul. Elle avait commencé en octobre. En mars, il ne manquait qu'une manche. On le lui a essayé, sans la manche. Il lui arrivait au-dessus du nombril. Il avait grandi. « Finis-le quand même, a dit ma mère. Après tout ce travail. » Qu'a fait ma tante ?

--- solution ---

Elle a cherché le bout du fil, et elle a tiré. Le petit a crié. Puis il a trouvé cela magnifique. Il a couru autour de la table avec le fil, et le pull a fondu, rang après rang, jusqu'à ne plus être qu'une grosse pelote frisée. « Mais tout ce travail ! » répétait ma mère. Ma tante a soupesé la pelote. « La laine est là », a-t-elle dit. En mai, il y avait un pull pour lui. Il restait de quoi faire un bonnet. Elle l'a donné à ma mère.
:::

## Récapitulatif {#S7}

:::resume
Une dépense irrécupérable est la même quoi que tu décides. Pour choisir, compare ce qui reste à payer et ce qui reste à gagner. Cela peut conduire à finir un mauvais projet, ou à en quitter un beau. Prévois avec des cas semblables. Écris ta limite avant de commencer, et garde ce que le passé t'a appris.
:::

:::references
- [shackleton-1909] couvre : le demi-tour de janvier 1909.
- [arkes-blumer-1985] couvre : les abonnés du théâtre.
- [opera-sydney] couvre : le coût et le retard de l'opéra.
- [opera-toit-sphere] couvre : le toit, encore cherché après le début du chantier.
- [levitt-piece-2016] couvre : les pièces virtuelles.
- [mcafee-2010] couvre : les cas où tenir compte du passé se défend.
:::
