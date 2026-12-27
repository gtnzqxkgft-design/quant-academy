## Deux prêts sur cent {#S1}

:::presentation
Une banque sait qu'une partie de ses clients ne remboursera pas. Elle ne sait pas lesquels. Elle leur prête pourtant, et elle gagne sa vie : c'est que chaque client paie, dans son taux, un morceau de ce que les autres laisseront derrière eux. Ce chapitre t'apprend à calculer ce morceau, à l'empiler avec les trois autres coûts d'un prêt, et à reconnaître le moment où monter le taux ne protège plus la banque, mais fabrique le problème.
:::

:::objectifs
- Calculer une perte attendue, en euros et en pourcentage du prêt.
- Séparer la probabilité de défaut et la part perdue.
- Dire pourquoi la vraie perte d'une année n'est presque jamais exactement la perte attendue.
- Construire un taux qui paie l'argent, la gestion, la perte attendue et les actionnaires.
- Expliquer pourquoi un taux plus haut peut augmenter la perte.
:::

Exemple fictif, qui sert dans tout le chapitre. Une banque a prêté $50$ k€ à chacun des cent commerces d'une ville : $5$ M€ en tout. Un **défaut** est l'arrêt des remboursements promis ; on dit ici que le prêt « tombe ». Il ne dit pas encore combien la banque perdra : un four, une machine ou un bail se revendent.

:::definition id=def-perte-attendue titre="La perte attendue"
Le montant prêté, multiplié par la part des clients qui font défaut dans l'année, multiplié par la part de l'argent que l'on ne récupère pas après un défaut. C'est ce que les défauts coûtent **en moyenne**, par an. En anglais : *expected loss*.
:::

:::exemple titre="La perte attendue de la ville"
$5$ M€ prêtés, $2$ % de défauts dans l'année, $40$ % de part perdue. Que coûte une année moyenne ?

--- solution ---

1. Montant en défaut : $5\,000\,000 \times 2$ % $= 100\,000$ €.
2. Montant perdu : $100\,000 \times 40$ % $= 40\,000$ €.
3. Rapporté au total prêté : $40\,000 / 5\,000\,000 = 0{,}80$ % par an.
:::

En pourcentage du prêt, le calcul se fait en une ligne : $2$ % $\times\ 40$ % $= 0{,}80$ %. C'est sous cette forme que le risque entre dans un taux.

:::attention
Le second pourcentage s'applique au **résultat** du premier, pas au prêt entier. Additionner $2$ % et $40$ % n'a pas de sens : ils ne portent pas sur la même somme.
:::

:::point id=P1 type=nombre reponse="4.2" unite="k€"
Exemple fictif. Des cafés doivent ensemble $350$ k€. Probabilité de défaut : $4$ % par an. Part perdue : $30$ %. Quelle est la perte attendue, en k€ par an ?
:::

## Trois nombres multipliés {#S2}

:::definition id=def-part-perdue titre="Deux questions, deux nombres"
- **Probabilité de défaut** (*probability of default*, PD) : sur cent clients comme lui, combien font défaut dans l'année.
- **Part perdue** (*loss given default*, LGD) : ce qui manque après un défaut, divisé par ce qui était dû. C'est $100$ % moins la part récupérée.
:::

Le troisième nombre est le montant dû au moment du défaut : l'**exposition** (*exposure at default*, EAD). Dans ce chapitre, sauf mention contraire, c'est le montant prêté : on raisonne sur une année où rien n'est encore rendu. En entretien, la formule s'écrit souvent ainsi : perte attendue = PD $\times$ LGD $\times$ EAD.

:::exemple titre="Le four et les étagères"
Deux commerces, $100$ k€ chacun. La boulangerie : $4$ % de défaut, $10$ % de part perdue, car son four se revend. La librairie : $1$ % de défaut, $60$ % de part perdue. Laquelle coûte le plus ?

--- solution ---

1. Boulangerie : $4$ % $\times\ 10$ % $= 0{,}4$ %, soit $400$ € par an.
2. Librairie : $1$ % $\times\ 60$ % $= 0{,}6$ %, soit $600$ € par an.
3. La librairie tombe quatre fois moins souvent, et coûte plus cher.
:::

D'où vient une probabilité de défaut ? Des archives. Une banque compte ses défauts passés, les ramène à une année, puis au nombre de prêts. Avec $400$ prêts suivis pendant trois ans et $24$ défauts : $24 / 3 = 8$ par an, et $8 / 400 = 2$ %. Ce nombre décrit le passé que l'on a noté. Si aucune crise ne s'y trouve, il ne l'annonce pas.

:::attention
Les fiches donnent parfois la part **récupérée**, parfois la part **perdue**. Lis le mot avant de multiplier : le calcul tombe juste dans les deux cas, et le résultat est faux dans l'un des deux.
:::

:::point id=P2 type=nombre reponse="65" unite="%"
Exemple fictif. Un restaurant devait $240$ k€. La banque en récupère $84$ k€, frais payés. Quelle est la part perdue, en % ?
:::

## Une moyenne qui n'arrive jamais {#S3}

:::definition id=def-moyenne titre="Perte moyenne et perte de l'année"
La perte attendue est la moyenne sur un très grand nombre d'années ou de prêts. La perte d'une vraie année tombe le plus souvent au-dessus ou au-dessous. Les clients paient la moyenne dans leur taux. Ce qui dépasse, une mauvaise année, s'appelle la **perte inattendue** (*unexpected loss*) : quelqu'un d'autre doit pouvoir l'encaisser.
:::

:::exemple titre="Le même chiffre, deux mondes"
Un seul prêt de $5$ M€, ou cent prêts de $50$ k€. Dans les deux cas : $2$ % de défaut, $40$ % de part perdue, $40$ k€ de perte attendue. Que coûte **un** défaut ?

--- solution ---

1. Prêt unique : $5\,000 \times 40$ % $= 2\,000$ k€. L'année coûte $0$ ou $2\,000$ k€, et aucune ne coûte $40$.
2. Cent prêts : $50 \times 40$ % $= 20$ k€ par défaut. L'année coûte $0$, $20$, $40$, $60$ k€…
3. Même moyenne, mais la pire année n'a rien à voir.
:::

Un ordinateur peut tirer au sort dix années de chacun des deux portefeuilles :

:::python
```python
import random
random.seed(27)

def perte(nombre, montant):            # une année, montants en k€
    defauts = sum(random.random() < 0.02 for _ in range(nombre))
    return round(defauts * montant * 0.40)

print([perte(100, 50) for _ in range(10)])
print([perte(1, 5000) for _ in range(10)])
```

```sortie
[80, 0, 20, 20, 60, 40, 40, 40, 20, 40]
[0, 0, 0, 0, 0, 2000, 0, 0, 0, 0]
```
:::

Ce tirage-ci contient l'accident. Quatre tirages de dix ans sur cinq ne le montrent pas ($0{,}98^{10} \approx 0{,}82$), et c'est ce qui rend le prêt unique si trompeur : neuf bonnes années disent très peu de la dixième.

:::attention
« Aucun défaut depuis trois ans, donc aucun risque. » Avec dix prêts à $2$ %, on attend $10 \times 3 \times 2$ % $= 0{,}6$ défaut en trois ans. N'en voir aucun est banal. Un risque rare se mesure sur beaucoup de prêts et beaucoup d'années.
:::

:::point id=P3 type=nombre reponse="90" unite="k€"
Exemple fictif. Une banque a $150$ prêts de $40$ k€. Probabilité de défaut : $2$ %. Part perdue : $25$ %. Cette année, neuf clients font défaut. Combien perd-elle cette année, en k€ ?
:::

## De quoi est fait un taux {#S4}

Un boulanger vend ses baguettes un peu plus cher que leur coût, parce que certaines finiront à la poubelle. Une banque fait la même chose avec ses prêts. Mais la perte attendue n'est que l'un des quatre étages.

:::definition id=def-etages titre="Les quatre étages d'un taux"
1. **L'argent emprunté** : ce que la banque paie à ceux qui lui prêtent, dont ses déposants.
2. **La gestion** : l'analyse du dossier, son suivi, l'agence.
3. **La perte attendue** : les défauts d'une année moyenne.
4. **Les actionnaires** : le supplément qu'ils exigent, parce que leur argent encaisse les années pires que la moyenne. Le métier appelle cet argent le « capital » de la banque ; ce n'est pas le capital qu'un client rend.
:::

La **marge du prêt** est ce qui dépasse le premier étage. Elle doit payer les trois autres, pas seulement la perte attendue.

:::exemple titre="Le taux de la librairie"
En % du prêt et par an : argent emprunté $2{,}9$ ; gestion $0{,}5$. Les actionnaires apportent $6$ % de l'argent prêté et veulent $10$ % de plus que les prêteurs de la banque. Défaut $1$ %, part perdue $60$ %. Quel taux couvre juste les coûts ?

--- solution ---

1. Actionnaires : $6$ % $\times\ 10$ % $= 0{,}6$ %.
2. Perte attendue : $1$ % $\times\ 60$ % $= 0{,}6$ %.
3. Taux : $2{,}9 + 0{,}5 + 0{,}6 + 0{,}6 = 4{,}6$ %.
:::

Trois simplifications se cachent ici. La part perdue comprend aussi les intérêts que le client en défaut ne verse pas. Le quatrième étage est compté avant l'impôt payé par la banque. Et l'on ne regarde que le prêt : un client peut aussi acheter une assurance ou un compte, ce qui change la négociation, pas le coût du risque.

:::propriete id=prop-minimum titre="Le taux minimal"
Si la probabilité de défaut et la part perdue sont bien estimées, une banque qui prête au-dessous de la somme des quatre étages ne paie pas, en moyenne, tous les coûts de ce prêt.
:::

:::demonstration de=prop-minimum
**Idée.** Compter une année moyenne, pour $100$ € prêtés.

1. L'argent et la gestion se paient tous les ans : $2{,}9 + 0{,}5$ pour la librairie.
2. En moyenne, les défauts retirent $0{,}6$.
3. Les actionnaires attendent $0{,}6$ pour le risque des mauvaises années.
4. Si le client verse moins que le total, l'un des quatre n'est pas payé. Qu'un client rembourse tout n'y change rien : il est l'un des bons cas déjà comptés dans la moyenne.
:::

:::attention
N'ajoute pas la **probabilité de défaut** au taux. Ajoute la **perte attendue**. Avec $3$ % de défaut et $30$ % de part perdue, l'étage du risque mesure $0{,}9$ %, pas $3$ %.
:::

:::finance sans_donnees="raisonnement sur le métier, aucune donnée de marché"
Une garantie agit sur un seul nombre : la part perdue. Elle ne rend pas le client plus solide. Elle fait baisser l'étage du risque, donc le taux que la banque peut accepter. Voilà pourquoi une négociation sur le taux se termine souvent par une conversation sur les garanties.
:::

:::point id=P4 type=nombre reponse="5.9" unite="%"
Exemple fictif, en % du prêt et par an. Argent emprunté $3{,}0$ ; gestion $0{,}6$ ; actionnaires $0{,}5$. Probabilité de défaut : $4$ %. Part perdue : $45$ %. Quel taux couvre juste les coûts, en % ?
:::

## Quand le taux fabrique le défaut {#S5}

:::definition id=def-trop-risque titre="Ce qu'un taux plus haut change"
- Il **pèse** : les intérêts augmentent, le dû peut dépasser l'argent disponible, et le client tombe à cause du taux.
- Il **choisit** : les clients solides vont ailleurs, les fragiles restent. C'est l'**antisélection** (*adverse selection*).

Dans les deux cas, la probabilité de défaut monte avec le taux qu'elle devait justifier.
:::

:::exemple titre="Le restaurant de plage"
$200$ k€ prêtés, $20$ k€ de capital à rendre dans l'année, $40$ k€ disponibles, pas d'impôt, aucune réserve. Que se passe-t-il à $5$ %, puis à $15{,}8$ % ?

--- solution ---

1. À $5$ % : $10 + 20 = 30$ k€ dus. Il en a $40$, il passe.
2. À $15{,}8$ % : $31{,}6 + 20 = 51{,}6$ k€ dus. Il manque $11{,}6$ k€.
3. Le taux avait été calculé pour un défaut sur cinq. Avec ces comptes, il mène au défaut.
:::

:::exemple titre="Ceux qui restent"
Cent clients : $80$ solides à $1$ % de défaut, $20$ fragiles à $6$ %. La banque monte son taux, $50$ solides s'en vont. Que devient le défaut moyen ?

--- solution ---

1. Avant : $(80 \times 1 + 20 \times 6) / 100 = 2$ %.
2. Après : $(30 \times 1 + 20 \times 6) / 50 = 3$ %.
3. Aucun client n'est devenu plus fragile. Le mélange a changé.
:::

Quand le taux ne règle plus rien, il reste à changer le prêt : une garantie qui réduit la part perdue, un montant plus petit, une durée plus longue qui allège chaque échéance. Ou à refuser.

:::attention
« Ce client est très risqué, donc on le fait payer très cher. » Vérifie d'abord qu'il **peut** payer ce prix. Un taux que le client ne peut pas verser n'existe que sur le papier.
:::

:::point id=P5 type=nombre reponse="3" unite="k€"
Exemple fictif. Un glacier doit $150$ k€, à $14$ % par an, et doit rendre $12$ k€ de capital cette année. Il ne paie pas d'impôt et n'a pas de réserve. Il aura $30$ k€ disponibles pour ses prêteurs. Combien lui manque-t-il, en k€ ?
:::

## Comme en entretien {#S6}

Devant un prêt, pose trois questions dans cet ordre. Combien coûte-t-il en moyenne ? Le taux paie-t-il les quatre étages ? Le client peut-il payer ce taux ?

:::exemple titre="La durée se paie"
$600$ k€, rendus en parts égales sur cinq ans ou sur sept. Perte attendue : $0{,}5$ % par an du capital encore dû en début d'année. Laquelle coûte le plus ?

--- solution ---

1. **Comment y penser.** Le risque porte sur l'argent encore dehors. J'additionne les montants dus année après année.
2. Cinq ans : $600 + 480 + 360 + 240 + 120 = 1\,800$, donc $9$ k€. Sept ans : $2\,400$, donc $12$ k€.
3. **À voix haute.** « Deux ans de plus coûtent trois mille euros de perte attendue. En échange, le client respire chaque année. Je peux l'accepter, à condition de le faire payer. »
:::

:::exemple titre="Le kiosque et le supermarché"
Même probabilité de défaut, même part perdue. Le suivi coûte $1\,500$ € par an, pour $50$ k€ prêtés au kiosque et $5$ M€ au supermarché. Pourquoi deux taux ?

--- solution ---

1. **Comment y penser.** Même risque : je cherche l'étage qui diffère. $1\,500 / 50\,000 = 3$ %, contre $1\,500 / 5\,000\,000 = 0{,}03$ %.
2. **À voix haute.** « Ce n'est pas votre risque qui coûte près de trois points de plus, c'est votre dossier : il demande le même travail, pour un prêt cent fois plus petit. »
:::

:::resume
- Perte attendue : montant $\times$ probabilité de défaut $\times$ part perdue. C'est une moyenne, par an.
- Part perdue : $100$ % moins la part récupérée. Une garantie la réduit, elle ne rend pas le client plus solide.
- La vraie perte d'une année s'écarte de la moyenne, surtout quand il y a peu de gros prêts.
- Un taux paie quatre étages : argent emprunté, gestion, perte attendue, actionnaires.
- Un taux plus haut pèse sur le client et fait fuir les meilleurs : il peut augmenter le risque.
- Quand le taux ne suffit plus : garantie, montant, durée, ou refus.
:::

:::references
- [mi-corporate-banking] couvre : le métier de la banque de financement et l'analyse d'un dossier de crédit ; site qui vend des formations, en anglais. Le calcul du taux est construit ici sur des exemples fictifs.
- [openstax-finance] couvre : les taux d'intérêt et les dettes d'une entreprise, en anglais.
:::
