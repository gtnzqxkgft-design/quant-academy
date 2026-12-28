## Avec moins sans {#S1}

:::presentation
Une laiterie veut lancer un yaourt à boire. Le tableau du stagiaire annonce une belle VAN. Les calculs sont justes, et la conclusion est peut-être fausse : une VAN ne vaut que ce que valent les flux que l'on y met. Ce chapitre apprend à les choisir. Quelle ligne entre, quelle ligne n'a rien à faire là, et lesquelles manquent parce que personne n'envoie de facture ? Le taux exigé est donné partout ; seuls les flux sont en cause.
:::

:::objectifs
- Garder les seules lignes que la décision change, et écarter le passé.
- Compter ce que le projet fait perdre ailleurs : un loyer, une marge.
- Passer de l'excédent au flux après impôt, avec l'économie d'impôt de l'amortissement.
- Placer le BFR à ses bonnes dates, et la revente après impôt.
- Assembler le tableau complet d'un projet ou d'un remplacement, et décider.
:::

Conventions du chapitre. L'année $0$ est aujourd'hui ; les flux tombent en fin d'année. Le taux d'impôt sur les bénéfices, noté $\tau$, est de $25$ %, et l'impôt est payé l'année du résultat. L'entreprise est bénéficiaire par ailleurs : une perte du projet réduit donc bien son impôt. L'amortissement est linéaire, jusqu'à zéro. Montants et taux sont en euros courants : la hausse des prix est dans les deux, jamais dans un seul.

:::definition id=def-differentiel titre="Le flux différentiel"
L'argent de l'entreprise **avec** le projet, moins l'argent de la même entreprise **sans** lui, année par année. Une somme identique dans les deux cas ne s'écrit pas.
:::

Une dépense déjà faite, et que rien ne rendra, est un **coût irrécupérable**. Elle est dans les deux mondes : elle sort du tableau. De même pour une part de frais communs que l'on « affecte » au projet, si la facture totale ne bouge pas.

:::attention
« Sans » ne veut pas dire « avant ». Sans le projet, le monde continue : un concurrent arrive, un client part, un loyer augmente.
:::

:::exemple titre="Le siège affecté"
Exemple fictif. Les frais fixes d'une usine passeraient de $500$ à $560$ k€ par an avec un nouveau produit. Le comptable en affecte $140$ à ce produit. Quel coût inscrire ?

--- solution ---

1. Avec : $560$. Sans : $500$.
2. Différence : $60$ k€. Les $140$ partagent une facture, ils ne la créent pas.
:::

:::point id=P1 type=nombre reponse="55" unite="k€"
Exemple fictif. Une auberge veut servir des petits-déjeuners. Cuisinier embauché pour cela : $34$ k€ par an. Produits : $21$ k€. Part du loyer de l'auberge affectée aux petits-déjeuners : $12$ k€. Étude de goût, déjà payée : $5$ k€. Quel coût annuel inscrire dans le tableau du projet, en k€ ?
:::

## Ce que l'on perd ailleurs {#S2}

:::definition id=def-opportunite titre="Le coût d'opportunité"
Ce que l'entreprise aurait gagné avec la même ressource, si elle avait refusé le projet. On l'inscrit comme une dépense, chaque année où il est perdu.
:::

Deux formes reviennent sans cesse. Le **loyer perdu** : l'atelier vide que l'on aurait loué. La **marge perdue** : les clients qui quittent un ancien produit pour le nouveau. On dit alors que le nouveau produit **cannibalise** l'ancien. On compte la marge, pas les ventes, car les coûts variables disparaissent avec elles.

:::exemple titre="Avelora, avant impôt"
Exemple fictif, en k€. Le stagiaire compte $400$ par an pendant cinq ans, pour une machine de $1\,000$. L'atelier se louerait $40$ par an. L'ancien yaourt perd $250$ de ventes par an, dont $60$ % de coûts variables. Taux exigé : $10$ %.

--- solution ---

1. Marge perdue : $250 \times 0{,}40 = 100$.
2. Excédent différentiel : $400 - 40 - 100 = 260$.
3. VAN : $260 \times 3{,}791 - 1\,000 = -14$ k€, au lieu de $+516$.
:::

:::attention
Si les clients devaient partir de toute façon, chez un concurrent par exemple, leur marge n'est pas perdue **à cause** du projet. Elle ne s'écrit pas.
:::

:::point id=P2 type=nombre reponse="58" unite="k€"
Exemple fictif. Une fabrique de bols lance des tasses dans un hangar qu'elle louait $2{,}5$ k€ par mois. Elle perdra $80$ k€ de ventes de bols par an, à $35$ % de marge. Combien le projet fait-il perdre ailleurs chaque année, avant impôt, en k€ ?
:::

## L'impôt que l'on ne paie pas {#S3}

L'amortissement ne fait sortir aucun argent. Mais il réduit le bénéfice imposable, donc l'impôt. Le tableau du projet ne contient pas l'amortissement ; il contient l'impôt qu'il évite.

:::propriete id=prop-flux-court titre="Le flux en deux morceaux"
Le flux après impôt est la somme de deux morceaux :

- $\text{excédent} \times (1 - \tau)$ : l'excédent après impôt ;
- $\tau \times \text{amortissement}$ : l'**économie d'impôt**.
:::

:::demonstration de=prop-flux-court
L'impôt est $\tau \times (\text{excédent} - \text{amortissement})$. Le retirer de l'excédent revient à enlever $\tau \times \text{excédent}$, puis à rendre $\tau \times \text{amortissement}$.

Le premier geste laisse $\text{excédent} - \tau \times \text{excédent} = \text{excédent} \times (1 - \tau)$. Le second ajoute $\tau \times \text{amortissement}$. Le flux est la somme des deux. L'amortissement ne reste qu'à un endroit, multiplié par $\tau$.
:::

:::exemple titre="Avelora, après impôt"
Exemple fictif, en k€. Excédent $260$, machine $1\,000$ amortie sur cinq ans, $\tau = 25$ %. Quel flux annuel, et quelle VAN avec la machine seule ?

--- solution ---

1. Amortissement : $200$. Impôt : $0{,}25 \times 60 = 15$. Flux : $245$.
2. Par l'autre chemin : $260 \times 0{,}75 + 0{,}25 \times 200 = 195 + 50 = 245$.
3. VAN : $245 \times 3{,}791 - 1\,000 = -71$ k€.
:::

:::attention
Actualiser le bénéfice net compte la machine deux fois : une fois à l'achat, une fois par son usure.
:::

Une durée d'amortissement plus courte n'augmente pas le total d'impôt évité. Elle l'avance, donc sa valeur d'aujourd'hui monte. Le choix de la durée dépend des règles fiscales du pays.

:::point id=P3 type=nombre reponse="125" unite="k€"
Exemple fictif. Un projet laisse $150$ k€ par an avant impôt. Sa machine, payée $350$ k€, est amortie en ligne droite sur sept ans. Impôt : $25$ %. Quel est le flux annuel après impôt, en k€ ?
:::

## Le stock prêté, la machine revendue {#S4}

:::definition id=def-bfr-projet titre="Le flux de BFR"
Niveau du BFR à la fin de l'année précédente, moins son niveau à la fin de l'année. Un BFR qui monte donne un flux négatif. À la fin du projet, le BFR retombe à zéro et l'argent revient.
:::

Le BFR n'est pas une dépense, c'est un prêt sans intérêts. Il n'est pas gratuit pour autant : $200$ k€ rendus dans cinq ans ne valent que $124$ k€ aujourd'hui, à $10$ %. Il n'a aucun effet sur l'impôt.

:::definition id=def-revente titre="La revente après impôt"
La **valeur au bilan** est le prix d'achat moins les amortissements déjà comptés. Le **gain** est le prix moins cette valeur. L'impôt porte sur lui :

$$\text{revente nette} = \text{prix} - \tau \times \text{gain}.$$

Si le prix est plus bas que la valeur au bilan, le gain est négatif : l'impôt baisse, et la revente nette dépasse le prix.
:::

:::exemple titre="Deux reventes"
Exemple fictif, en k€, impôt de $25$ %. Une machine entièrement amortie est vendue $120$. Une autre, qui vaut $40$ au bilan, est vendue $25$. Que reste-t-il de chaque vente ?

--- solution ---

1. Première : gain $120$, impôt $30$, reste $90$.
2. Seconde : perte $15$, impôt réduit de $3{,}75$, reste $28{,}75$.
:::

:::point id=P4 type=nombre reponse="108" unite="k€"
Exemple fictif. Dernière année d'un projet : le BFR de $70$ k€ est rendu en entier, et la machine, qui vaut encore $8$ k€ au bilan, est vendue $48$ k€. Impôt : $25$ % du gain. Combien ces deux lignes apportent-elles ensemble, en k€ ?
:::

## Vendredi, le tableau entier {#S5}

:::methode titre="Construire le tableau d'un projet"
1. Barrer ce qui ne change pas avec la décision ; ajouter ce que l'on perd ailleurs.
2. Excédent d'une année : ventes moins dépenses payées, moins pertes ailleurs.
3. Résultat imposable : excédent moins amortissement. Impôt : $\tau$ fois ce résultat. Flux ordinaire : excédent moins impôt.
4. Année $0$ : machine et BFR de départ, en négatif.
5. Dernière année : flux ordinaire, plus BFR rendu, plus revente nette.
6. Actualiser, additionner, décider.
:::

Le tableau du yaourt à boire (exemple fictif, en k€) :

| Ligne | Année 0 | Années 1 à 4 | Année 5 |
|---|---|---|---|
| Machine | $-1\,000$ | | |
| BFR | $-200$ | | $+200$ |
| Excédent différentiel | | $+260$ | $+260$ |
| Impôt | | $-15$ | $-15$ |
| Revente nette | | | $+90$ |
| **Flux** | $\mathbf{-1\,200}$ | $\mathbf{+245}$ | $\mathbf{+535}$ |

À $10$ %, la VAN est de $-91$ k€ : on refuse. Les $300$ k€ d'études n'apparaissent nulle part.

:::attention
Ni intérêts ni remboursement d'emprunt dans ce tableau. Le taux exigé rémunère déjà ceux qui apportent l'argent ; retirer les intérêts les paierait deux fois. Le chapitre sur la structure du capital reprendra la question.
:::

:::exemple titre="Remplacer une machine"
Exemple fictif, en k€. Une machine neuve coûte $300$, est amortie sur cinq ans et fait économiser $90$ par an. L'ancienne vaut $40$ au bilan, amortie de $8$ par an pendant cinq ans encore, et se vend $25$. Taux exigé $10$ %, impôt $25$ %. Faut-il remplacer ?

--- solution ---

1. Année $0$ : $-300 + 28{,}75 = -271{,}25$.
2. Amortissement qui change : $60 - 8 = 52$.
3. Flux annuel : $90 \times 0{,}75 + 0{,}25 \times 52 = 80{,}5$.
4. VAN : $80{,}5 \times 3{,}791 - 271{,}25 = +34$ k€. Oui.
:::

:::point id=P5 type=nombre reponse="30" tolerance="1" unite="k€"
Exemple fictif, en k€. Machine de $240$, amortie sur deux ans, sans revente ; BFR de $20$ dès l'année $0$, rendu en année $2$ ; excédent de $170$ par an avant impôt. Impôt $25$ %, taux exigé $10$ %. Quelle est la VAN, à l'unité ? Calculatrice conseillée.
:::

:::finance faits="is_taux_normal_pct,delai_paiement_max_jours"
En France, le taux normal de l'impôt sur les bénéfices des sociétés est de 25 %. Entre entreprises, un client peut en général payer jusqu'à 60 jours après la facture. Un projet qui vend à des magasins doit donc financer jusqu'à deux mois de ventes avant d'être payé : c'est une grande partie de son BFR.
:::

## Comme en entretien {#S6}

Avant tout calcul, une question : « si je dis non, cette ligne change-t-elle ? »

:::exemple titre="Un bénéfice, et pourtant un refus"
Exemple fictif. Une machine de $600$ k€ est amortie sur trois ans. Le projet laisse $10$ k€ de bénéfice net par an. Taux exigé : $10$ %. Lancer ?

--- solution ---

1. **Comment y penser.** Le bénéfice a déjà payé l'usure. Je retrouve le flux, puis je l'actualise.
2. Flux : $10 + 200 = 210$. VAN : $210 \times 2{,}487 - 600 = -78$ k€.
3. **À voix haute.** « Le projet rembourse la machine, à peine plus. Il ne paie pas les trois ans pendant lesquels l'argent aurait rapporté $10$ % ailleurs. »
:::

:::resume
- Flux différentiel : avec le projet, moins sans lui. Le passé est dans les deux mondes, il sort.
- Loyer perdu et marge perdue sont des coûts, même sans facture.
- Flux après impôt : l'excédent après impôt, plus $\tau$ fois l'amortissement.
- BFR : on écrit la variation, et on le récupère à la fin. Son coût est l'attente.
- Revente : l'impôt porte sur le gain, pas sur le prix.
- Pas d'intérêts dans les flux : le taux exigé les compte déjà.
:::

:::references
- [bma-corporate-finance] couvre : les flux différentiels, les coûts irrécupérables, le BFR et la revente dans la VAN, en anglais.
- [vernimmen] couvre : les flux d'un projet d'investissement et l'effet de l'impôt, présentation française.
- [mit-15-401] couvre : le choix des flux pertinents en évaluation de projets, en anglais.
:::
