## Combien pour un kiosque ? {#S1}

:::presentation
Tu sais déjà calculer un DCF. En entretien, il faut le **raconter** : en deux minutes, à quelqu'un qui te coupe, sans tableur. Ce chapitre donne six phrases, les calculs qui tiennent de tête, et les relances qui reviennent le plus souvent.
:::

:::objectifs
- Raconter un DCF en six phrases, sans sigle que tu ne saurais traduire.
- Donner le flux de trésorerie, et défendre chaque ligne.
- Estimer une valeur finale de tête, et dire son poids.
- Trouver l'hypothèse qui porte la valeur, et conclure par une fourchette.
:::

Un kiosque verse $100$ k€ par an, sans fin et sans hausse. Si tu exiges $10$ %, il vaut $\frac{100}{0{,}10} = 1\,000$ k€. Tous les chiffres de ce chapitre sont fictifs.

:::point id=P1 type=nombre reponse="1200" unite="k€"
Un commerce verse $60$ k€ par an, sans fin et sans hausse. Tu exiges $5$ % par an. Combien peux-tu le payer, au maximum ?
:::

## Six phrases {#S2}

:::propriete id=met-six titre="Le récit d'un DCF"
On cherche ce que valent aujourd'hui les flux futurs. **Prévoir** les flux. **Choisir** le taux exigé par ceux qui financent. **Estimer** la valeur au bout des années prévues. **Ramener** le tout à aujourd'hui. **Retirer** la dette nette. **Tester** l'hypothèse qui compte le plus.
:::

:::definition id=def-ramener titre="Ramener à aujourd'hui"
Un montant $M$ reçu dans $n$ années, au taux $t$, vaut aujourd'hui $\frac{M}{(1 + t)^n}$.
:::

:::exemple titre="Le récit complet, à voix haute"
« Expliquez-moi un DCF. »

--- solution ---

1. On cherche combien payer aujourd'hui pour l'argent que l'entreprise rapportera.
2. Je prévois sa trésorerie sur cinq ans, puis j'estime ce qu'elle vaudra ensuite.
3. Je ramène chaque montant à aujourd'hui, avec le taux qu'exigent prêteurs et actionnaires.
4. J'additionne : c'est la valeur de l'entreprise. Je retire la dette nette pour arriver aux actions.
5. Enfin je teste l'hypothèse la plus sensible, souvent le taux ou la croissance à long terme, et je donne une fourchette.
:::

:::attention
Le résultat net n'est pas un flux de trésorerie, et l'addition des flux ne donne pas les actions : ce sont les deux erreurs les plus fréquentes du récit.
:::

:::point id=P3 type=nombre reponse="200" unite="M€"
Tu recevras $242$ M€ dans deux ans. Le taux est de $10$ %. Combien cela vaut-il aujourd'hui ?
:::

## L'argent qui rentre {#S3}

:::definition id=def-flux titre="Flux de trésorerie disponible"
$$\text{flux} = \text{résultat d'exploitation} \times (1 - \text{impôt}) + \text{amortissements} - \text{investissements} - \text{hausse du BFR}$$
:::

Les intérêts n'y sont pas : le taux d'actualisation contient déjà ce que demandent les prêteurs.

:::propriete id=prop-amortissement titre="Des amortissements plus élevés"
Si les amortissements augmentent de $A$ et que rien d'autre ne change, le flux augmente de $A \times \text{taux d'impôt}$.
:::

:::demonstration de=prop-amortissement
Le résultat d'exploitation baisse de $A$, donc de $A(1 - t)$ après impôt. On rajoute ensuite $A$, car aucun argent n'est sorti. Au total : $-A(1 - t) + A = At$.
:::

:::exemple titre="Un flux de tête"
Résultat d'exploitation $100$, impôt $25$ %, amortissements $30$, investissements $40$, hausse du BFR $10$.

--- solution ---

1. Après impôt : $75$.
2. Plus les amortissements : $105$.
3. Moins les investissements et la hausse du BFR : $55$ M€.
:::

:::point id=P2 type=nombre reponse="60" unite="M€"
Résultat d'exploitation $100$, impôt $25$ %, amortissements $20$, investissements $30$, hausse du BFR $5$, en M€. Quel est le flux ?
:::

## Tout ce qui vient après {#S4}

:::propriete id=prop-finale titre="Valeur finale à croissance constante"
Si le flux de l'année suivante est $F$, puis grandit de $g$ par an sans fin, et si le taux $t$ dépasse $g$, la valeur à la fin de la prévision est $\frac{F}{t - g}$.
:::

:::demonstration de=prop-finale
On additionne $\frac{F}{1 + t} + \frac{F(1 + g)}{(1 + t)^2} + \dots$ C'est une suite géométrique de premier terme $\frac{F}{1 + t}$ et de raison $\frac{1 + g}{1 + t}$, plus petite que $1$. Sa somme est $\frac{F}{1 + t} \times \frac{1}{1 - \frac{1 + g}{1 + t}} = \frac{F}{t - g}$.
:::

:::exemple titre="Un DCF sur deux ans"
Flux : $110$ puis $121$. Valeur finale dans deux ans : $1\,210$. Taux : $10$ %.

--- solution ---

1. $\frac{110}{1{,}1} = 100$ et $\frac{121}{1{,}21} = 100$.
2. $\frac{1\,210}{1{,}21} = 1\,000$.
3. L'entreprise vaut $1\,200$ M€, dont $83$ % viennent de la valeur finale.
:::

:::attention
« Pour toujours », aucune entreprise ne grandit plus vite que l'économie. Une croissance sans fin trop haute gonfle la valeur sans que rien ne se voie.
:::

:::point id=P4 type=nombre reponse="1000" unite="M€"
Le flux suivant sera de $60$ M€, puis grandira de $2$ % par an sans fin. Le taux est de $8$ %. Quelle est la valeur finale ?
:::

## L'hypothèse qui porte tout {#S5}

:::propriete id=met-porteuse titre="Trouver l'hypothèse porteuse"
On change une hypothèse à la fois, du même pas, et on note l'effet sur la valeur. Celle qui la fait le plus bouger porte le résultat. On conclut par une fourchette, avec ce qu'il faudrait croire pour être en haut ou en bas.
:::

:::exemple titre="Un point de taux"
Flux suivant : $60$ M€, croissance $2$ %. Le taux passe de $8$ à $7$ %.

--- solution ---

1. À $8$ % : $\frac{60}{6\,\%} = 1\,000$ M€.
2. À $7$ % : $\frac{60}{5\,\%} = 1\,200$ M€.
3. Un point de taux ajoute $20$ % à la valeur finale.
:::

:::point id=P5 type=nombre reponse="20" unite="%"
La croissance sans fin est de $4$ %. Le taux passe de $8$ % à $9$ %. De combien de pour cent la valeur finale baisse-t-elle ?
:::

## Les relances {#S6}

:::propriete id=met-controle titre="Contrôler avec un multiple"
On divise la valeur d'entreprise trouvée par l'EBITDA, et on compare aux entreprises du même métier. Un grand écart se justifie, ou se corrige.
:::

| Relance | Effet sur la valeur | Raison |
|---|---|---|
| Le taux monte | baisse | les flux lointains valent moins |
| Les clients paient plus tard | baisse | le BFR monte |
| Les amortissements montent | monte un peu | moins d'impôt |
| Emprunt gardé en caisse | inchangée | dette nette inchangée |

:::attention
Pas de DCF pour une banque, dont la dette est la matière première, ni pour une société dont les flux sont imprévisibles. Dis quelle autre méthode tu prendrais.
:::

:::point id=P6 type=nombre reponse="9"
Ton DCF donne $900$ M€, pour un EBITDA de $100$ M€. À combien de fois l'EBITDA cela revient-il ?
:::

## Comme en entretien {#S7}

:::methode titre="S'entraîner à voix haute"
1. Mets un minuteur sur deux minutes et raconte, debout, sans notes.
2. Réécoute : as-tu dit les six verbes ? As-tu utilisé un sigle sans le traduire ?
3. Recommence en une minute.
4. Demande à quelqu'un d'un autre métier de te répéter ce qu'il a compris.
:::

:::exemple titre="Une relance bien menée"
« Et si les taux montent ? »

--- solution ---

1. **Cause.** Les placements sans risque rapportent plus.
2. **Mécanisme.** Les investisseurs exigent donc davantage : le taux d'actualisation monte.
3. **Effet.** Les flux lointains valent moins, et la valeur baisse, surtout si la valeur finale pèse lourd.
4. **Nuance.** Les clients aussi peuvent dépenser moins : les flux seraient touchés à leur tour.
:::

## Récapitulatif {#S8}

:::resume
- Le but d'abord : combien payer aujourd'hui pour l'argent de demain.
- Six verbes : prévoir, choisir, estimer, ramener, retirer, tester.
- Flux : impôt, amortissements, investissements, BFR. Jamais les intérêts.
- Valeur finale : flux suivant, divisé par l'écart entre taux et croissance.
- Elle pèse souvent plus de la moitié : dis-le toi-même.
- Conclus par une fourchette, et par l'hypothèse qui la fait bouger.
:::

:::references
- [mi-ib-questions] couvre : les questions sur le DCF et leurs relances ; en anglais, sur un site qui vend des formations.
- [vernimmen-quiz] couvre : des questions corrigées sur l'actualisation et la valorisation ; en français.
:::
