## Odette lève la main {#S1}

:::presentation
Une société a soixante millions dont elle n'a pas besoin. Elle peut les verser en dividende, ou racheter ses propres actions. Une actionnaire veut le dividende, « pour toucher quelque chose ». Le fondateur veut le rachat, « pour faire monter le bénéfice par action ». Les deux ont tort, et cela se démontre en cinq lignes. Puis la vraie vie entre dans la salle, avec son impôt, ses frais et ses mauvais prix, et la question redevient intéressante.
:::

:::objectifs
- Comparer ce que possède un actionnaire après un dividende et après un rachat d'actions.
- Expliquer pourquoi le bénéfice par action bouge sans que le cours suive, et à quelle condition il monte.
- Fabriquer soi-même le dividende que l'on veut, ou rendre celui dont on ne veut pas.
- Dire qui paie quand le prix du rachat est faux, et ce qui départage les deux voies en pratique.
:::

Tarembole (exemple fictif) fabrique des instruments de musique. Elle vaut $300$ M€ en bourse : $5$ M d'actions à $60$ €. Elle n'a pas de dette. Sur ces $300$ M€, $60$ M€ dorment en banque. Elle veut les rendre à ses actionnaires.

:::definition id=def-rachat titre="Rachat d'actions"
La société achète ses propres actions (*share buyback*), puis les **annule** : elles n'existent plus. L'argent sort de la caisse, comme pour un dividende. Le nombre d'actions baisse, ce qu'un dividende ne fait pas.
:::

:::exemple titre="Les deux mondes d'Odette"
Exemple fictif, sans impôt ni frais. Odette possède $50$ actions. Que possède-t-elle après un dividende de $12$ € par action ? Et après un rachat de $60$ M€ au cours du jour, si elle ne vend rien ?

--- solution ---

1. **Dividende.** La société vaut $300 - 60 = 240$ M€ pour $5$ M d'actions : $48$ €. Odette a $50 \times 48 = 2\,400$ € d'actions, et $50 \times 12 = 600$ € en main. Total : $3\,000$ €.
2. **Rachat.** $60$ M€ achètent $1$ M d'actions. Il reste $240$ M€ pour $4$ M d'actions : $60$ €. Odette a $50 \times 60 = 3\,000$ € d'actions, et rien en main. Total : $3\,000$ €.
:::

:::propriete id=prop-neutralite titre="La neutralité de la distribution"
Une société vaut $V$, compte $Q$ actions au cours $P = \frac{V}{Q}$, et rend $M$ euros, avec $M < V$. On suppose : ni impôt, ni frais ; des actions rachetées à leur valeur $P$ ; tout le monde sait la même chose. Alors un actionnaire qui possède $a$ actions garde une richesse de $a \times P$, que l'argent soit versé en dividende ou en rachat.
:::

:::demonstration de=prop-neutralite
**Idée.** Ne pas suivre le cours seul. Suivre tout ce que l'actionnaire possède : ses actions, et l'argent reçu.

1. **Dividende.** Chaque action reçoit $\frac{M}{Q}$ et vaut ensuite $\frac{V - M}{Q}$. Pour $a$ actions : $a \times \frac{V - M}{Q} + a \times \frac{M}{Q} = a \times \frac{V}{Q} = a \times P$.
2. **Rachat.** Au prix $P$, $M$ euros achètent $\frac{M}{P}$ actions. Il en reste $Q - \frac{M}{P}$, pour une valeur $V - M$.
3. Comme $V = P \times Q$, on écrit $V - M = P \times \left(Q - \frac{M}{P}\right)$. Le nouveau cours est donc $P$ : il n'a pas bougé.
4. Celui qui garde ses $a$ actions possède $a \times P$. Celui qui en vend $b$ possède $(a - b) \times P$ en actions et $b \times P$ en argent : le même total.
:::

:::attention
La neutralité ne dit pas que distribuer ne sert à rien. Elle dit que la **voie** choisie, dividende ou rachat, ne crée pas de richesse par elle-même. Si l'une fait mieux que l'autre, c'est qu'une des hypothèses est tombée.
:::

Dernière remarque : celui qui ne vend pas voit sa **part** de la société grandir. Bilal possède $1$ M d'actions. Il passe de $20$ % à $25$ % des votes, sans dépenser un euro.

:::point id=P1 type=nombre reponse="30" unite="%"
Exemple fictif. Une société compte $12$ M d'actions à $20$ €. Elle en rachète pour $40$ M€ au cours du jour, puis les annule. Une actionnaire en possède $3$ M et ne vend rien. Quelle part de la société possède-t-elle ensuite, en % ?
:::

## La serviette de Bilal {#S2}

:::definition id=def-multiple titre="Le bénéfice par action, et le multiple"
Le **bénéfice par action** (BPA) est le bénéfice total divisé par le nombre d'actions. Le cours divisé par le BPA s'appelle le **PER** (*price-earnings ratio*) : le nombre d'années de bénéfice que l'on paie en achetant l'action.
:::

:::exemple titre="Un BPA qui monte de 25 %"
Tarembole (exemple fictif) gagne $18$ M€ par an. Ses $60$ M€ dorment et ne rapportent rien. Que deviennent le BPA et le PER après chaque opération ?

--- solution ---

1. **Avant.** BPA : $\frac{18}{5} = 3{,}60$ €. PER : $\frac{60}{3{,}60} = 16{,}7$.
2. **Dividende.** BPA inchangé, $3{,}60$ €. Cours : $48$ €. PER : $\frac{48}{3{,}60} = 13{,}3$.
3. **Rachat.** BPA : $\frac{18}{4} = 4{,}50$ €. Cours : $60$ €. PER : $\frac{60}{4{,}50} = 13{,}3$.
4. Le PER est le même des deux côtés. L'argent qui dormait comptait dans le cours, sans apporter de bénéfice. Une fois rendu, il ne reste que les ateliers.
:::

:::attention
L'erreur la plus fréquente : $\frac{300}{4} = 75$ €. Elle divise la valeur d'**avant** par les actions d'**après**. L'argent du rachat est sorti de la société.
:::

:::propriete id=prop-bascule titre="Quand le BPA monte-t-il ?"
Une société dépense $M$ euros, placés jusque-là au rendement $r$ après impôt, pour racheter ses actions au cours $P$. Son BPA monte si $r < \frac{\text{BPA}}{P}$, baisse si $r > \frac{\text{BPA}}{P}$, et ne bouge pas en cas d'égalité.
:::

:::demonstration de=prop-bascule
**Idée.** Compter ce que l'on perd en haut de la fraction, et ce que l'on gagne en bas.

1. Le bénéfice perd $r \times M$ : c'est ce que rapportaient les placements vendus.
2. $\frac{M}{P}$ actions disparaissent. Pour garder le même BPA, elles auraient demandé $\text{BPA} \times \frac{M}{P}$ de bénéfice.
3. Le BPA monte si l'on perd moins que ce que l'on n'a plus à partager : $r \times M < \text{BPA} \times \frac{M}{P}$.
4. On divise par $M$, qui est positif : $r < \frac{\text{BPA}}{P}$.
:::

Pour Tarembole, $\frac{3{,}60}{60} = 6$ %. Si les $60$ M€ rapportaient $8$ %, le bénéfice tomberait à $13{,}2$ M€ et le BPA à $3{,}30$ €. Le cours théorique, lui, resterait à $60$ € : la société a rendu $60$ M€ de placements qui valaient $60$ M€.

:::point id=P2 type=nombre reponse="3.11" unite="€" tolerance="0.005"
Exemple fictif. Une société gagne $30$ M€ et compte $10$ M d'actions à $50$ €. Elle vend $50$ M€ de placements qui rapportaient $4$ % après impôt, déjà comptés dans son bénéfice, et rachète ses actions au cours du jour. Quel est son nouveau bénéfice par action, en €, au centime ?
:::

## Le piano d'Odette {#S3}

:::definition id=def-maison titre="Le dividende maison"
Si la société rachète ses actions et que tu voulais de l'argent, vends-en quelques-unes. Si elle verse un dividende dont tu ne voulais pas, rachète des actions avec. Chacun règle seul la somme qu'il touche : c'est le **dividende maison** (*homemade dividend*).
:::

:::exemple titre="Six cents euros pour l'accordeur"
Exemple fictif, sans impôt ni frais. Tarembole a choisi le rachat. Odette a $50$ actions à $60$ € et veut $600$ €. Que fait-elle, et que possède-t-elle ensuite ?

--- solution ---

1. Elle vend $\frac{600}{60} = 10$ actions.
2. Il lui en reste $40$, soit $40 \times 60 = 2\,400$ €, et $600$ € en main. Le dividende l'aurait laissée exactement là.
:::

:::attention
Avec un dividende, on garde toutes ses actions ; avec une vente, on en a moins. Cela ne veut pas dire que le dividende laisse le capital intact : chaque action a baissé du montant versé.
:::

:::definition id=def-juste-prix titre="Qui paie un mauvais prix ?"
La valeur après rachat est la valeur restante, divisée par les actions restantes. Rachat **au-dessus** de la valeur : ceux qui partent gagnent, ceux qui restent perdent. Rachat **au-dessous** : l'inverse. La somme des gains et des pertes est nulle.
:::

:::python
```python
def apres(prix):
    rachetees = 60 / prix              # en millions d'actions
    return (300 - 60) / (5 - rachetees)

for prix in (48, 60, 80):
    print(prix, round(apres(prix), 2))
```

```sortie
48 64.0
60 60.0
80 56.47
```
:::

À $80$ €, $0{,}75$ M d'actions partent, et chaque action gardée perd $3{,}53$ € : $4{,}25 \times 3{,}53 = 15$ M€. Ceux qui ont vendu ont reçu $20$ € de trop sur $0{,}75$ M d'actions : $15$ M€ aussi.

:::point id=P3 type=nombre reponse="9"
Exemple fictif, sans impôt ni frais. Une société rachète ses actions au juste prix au lieu de verser $4$ € par action. Le cours reste à $40$ €. Une actionnaire possède $90$ actions. Combien doit-elle en vendre pour avoir en main la somme que le dividende lui aurait versée ?
:::

:::point id=P4 type=nombre reponse="22.86" unite="€" tolerance="0.005"
Exemple fictif. Une société compte $8$ M d'actions, qui valent $25$ € l'une. Elle dépense $40$ M€ pour en racheter à $40$ € l'une, puis les annule. Que vaut ensuite une action, pour ceux qui l'ont gardée, en €, au centime ?
:::

## La vraie vie entre dans la salle {#S4}

:::definition id=def-frictions titre="Ce qui départage les deux voies"
- **L'impôt.** Souvent, le dividende est imposé en entier, et une vente seulement sur le gain. Celui qui ne vend rien ne paie rien cette année-là. Les taux et les règles changent selon le pays.
- **Les frais.** Un dividende arrive tout seul. Une vente coûte un ordre, et l'on ne vend que des actions entières.
- **Le signal.** Un dividende annuel est attendu chaque année. Le relever engage ; le couper inquiète. Un rachat ne promet rien pour la suite.
- **Le prix.** Un rachat au mauvais prix déplace de la valeur entre actionnaires. Un dividende, non.
:::

:::exemple titre="Avec un impôt inventé de 20 %"
Exemple fictif : $20$ % sur les dividendes et sur les gains. Odette veut $600$ €. Ses actions valent $60$ € et lui ont coûté $45$ €. Que lui reste-t-il, impôt payé ?

--- solution ---

1. **Dividende.** $600 \times 0{,}80 = 480$ €.
2. **Vente de $10$ actions.** Gain : $10 \times (60 - 45) = 150$ €. Impôt : $30$ €. Il reste $570$ €.
:::

:::attention
Avant de choisir une voie, une question passe devant : faut-il rendre cet argent ? Avec un atelier dont la VAN est de $+20$ M€, l'action vaut $\frac{300 + 20}{5} = 64$ €. L'argent rendu, elle n'en laisse que $60$. On finance d'abord les projets à VAN positive ; on distribue ce qui reste.
:::

:::finance sans_donnees="comptes publiés de L'Oréal, recopiés et contrôlés par un test"
En 2025, l'activité de L'Oréal dégage 8 656,9 M€, et le groupe achète pour 1 495,3 M€ d'immobilisations. Il verse 3 917,0 M€ de dividendes et consacre 501,5 M€, nets des ventes, à ses propres actions. Les deux voies coexistent donc, et la première pèse bien plus que la seconde. Ce sont des chiffres pour apprendre à lire, pas un avis sur l'action.
:::

:::point id=P5 type=nombre reponse="540" unite="€"
Exemple fictif. Une actionnaire vend $12$ actions à $50$ €, qu'elle avait payées $30$ €. L'impôt prend $25$ % du gain. Que lui reste-t-il en tout, impôt payé, en € ?
:::

## Comme en entretien {#S5}

La phrase qui sert à toutes les questions : « au juste prix, sans impôt ni frais, c'est pareil ; voyons laquelle de ces conditions est fausse ici ».

:::exemple titre="Dividende ou rachat ?"
« Notre groupe a trop d'argent. Dividende ou rachat ? » (Exemple fictif, sans autre donnée.)

--- solution ---

1. **Comment y penser.** Commence par la question d'avant : y a-t-il un projet à VAN positive ? Ensuite la règle, puis les conditions : impôt des actionnaires, prix de l'action, promesse que l'on veut faire.
2. **À voix haute.** « D'abord, je vérifie qu'il n'y a pas de meilleur usage. Ensuite, sans impôt et au juste prix, les deux se valent ; je choisirais le rachat si l'action n'est pas trop chère et si l'argent ne reviendra pas chaque année, le dividende si l'on peut tenir la promesse. »
:::

:::exemple titre="Le BPA monte, donc l'action monte ?"
« Un rachat augmente le bénéfice par action. Est-ce une bonne nouvelle ? » (Exemple fictif.)

--- solution ---

1. **Comment y penser.** Deux rendements à comparer : ce que rapportait l'argent, et BPA ÷ cours. Puis le cours, qui ne dépend pas de cette comparaison.
2. **À voix haute.** « Il monte si l'argent dépensé rapportait moins que le bénéfice par action divisé par le cours. Mais au juste prix, l'action ne vaut pas un centime de plus : on partage le même bénéfice entre moins d'actions, dans une société plus petite. »
:::

:::resume
- Dividende : le cours baisse du montant versé. Rachat au juste prix : le cours tient, le nombre d'actions baisse. La richesse est la même.
- La preuve suppose : ni impôt, ni frais, un juste prix, la même information pour tous.
- Le BPA monte si l'argent dépensé rapportait moins que BPA ÷ cours. Ce n'est pas une création de valeur.
- Dividende maison : vendre un peu, ou racheter un peu. Chacun règle sa somme.
- Rachat trop cher : ceux qui restent paient ceux qui partent. Trop bon marché : l'inverse.
- En pratique : impôt, frais, signal, prix. Et avant tout, les projets à VAN positive.
:::

:::references
- [vernimmen] couvre : dividendes et rachats d'actions, neutralité et politique de distribution, présentation française.
- [bma-corporate-finance] couvre : la démonstration de la neutralité et les raisons qui la font tomber, en anglais.
- [mit-15-401] couvre : la valeur d'une action et la décision d'investir, cours filmé, en anglais.
- [loreal-urd-2025] couvre : le tableau des flux consolidé, dividendes versés et rachats d'actions.
:::
