## 1,1130 au lieu de 1,10 {#S1}

:::presentation
Un studio de jeux vidéo attend deux millions de dollars dans six mois. Sa banque propose de fixer le cours dès ce matin, plus de vingt mille euros en dessous de ce que donnerait l'écran. Un associé crie au vol. Dans ce chapitre, tu fabriques ce cours toi-même, avec deux taux et une règle de trois. Tu sauras alors ce qui vient des taux, ce qui va à la banque, et ce qu'une couverture ne fera pas pour toi.
:::

:::objectifs
- Calculer un cours à terme en plaçant chaque taux du bon côté.
- Séparer, dans une proposition de banque, l'effet des taux et la marge.
- Comparer couverture totale, moitié et absence de couverture dans trois scénarios.
- Dire ce qu'un cours à terme oblige à faire, et ce qu'il ne prévoit pas.
:::

Tous les studios, toutes les banques, tous les cours et tous les taux du chapitre sont des exemples fictifs, sauf les deux cours datés d'un encadré. Un cours se lit toujours dans le même sens : $1{,}10$ veut dire « $1{,}10$ dollar pour un euro ». Les intérêts sont simples et comptés sur une année de $360$ jours. Rappel : qui attend des dollars perd des euros quand l'euro monte.

:::definition id=def-terme titre="Contrat à terme et cours à terme"
Un **contrat à terme** (*forward*) fixe aujourd'hui un échange de monnaies qui aura lieu plus tard. Il précise un montant, une date et un cours. Il **engage les deux signataires**.

- Le **cours à terme** $F$ est écrit dans le contrat.
- Le **cours au comptant** $S$ (*spot*) est celui de l'écran, pour un échange immédiat. Pour l'euro et le dollar, l'argent arrive en général deux jours ouvrés plus tard.

Le jour venu, l'échange se fait à $F$, quel que soit le cours de l'écran.
:::

:::exemple titre="Un cours signé, deux fins possibles"
Une agence a vendu à terme $240\,000$ dollars à $1{,}20$ dollar pour un euro (exemple fictif). Que reçoit-elle si l'écran affiche $1{,}25$ le jour venu ? Et s'il affiche $1{,}00$ ?

--- solution ---

1. Dans les deux cas, le contrat fixe $1{,}20$ : $240\,000 / 1{,}20 = 200\,000$ €.
2. À $1{,}25$, l'écran n'aurait donné que $192\,000$ € : l'agence est contente d'avoir signé.
3. À $1{,}00$, il aurait donné $240\,000$ € : elle le regrette, et livre quand même.
:::

:::attention
Un cours à terme n'est pas l'avis de la banque sur l'avenir. C'est un prix, et il se calcule ce matin.
:::

:::point id=P1 type=nombre reponse="375000" unite="€" tolerance="1"
Exemple fictif. Une agence a vendu à terme $390\,000$ dollars, à $1{,}04$ dollar pour un euro. Le jour venu, l'écran affiche $1{,}17$. Combien d'euros reçoit-elle de sa banque ?
:::

## Fabrique ton propre terme {#S2}

Imagine qu'aucune banque ne propose de contrat à terme. On peut quand même fixer son cours, avec trois opérations ordinaires : emprunter, changer, placer.

:::methode titre="Fabriquer un terme quand on attend des dollars"
1. **Emprunter des dollars** ce matin, pour une durée qui finit le jour où les siens arrivent.
2. **Les changer en euros** au cours de l'écran.
3. **Placer ces euros** jusqu'à cette date.
4. Le jour venu, **recevoir** les dollars du client.
5. **Rembourser** l'emprunt et ses intérêts avec eux, et garder les euros.
:::

Pour que le compte tombe juste, on emprunte un peu moins que ce que l'on recevra : les intérêts feront le reste. Tout est connu le premier matin, le cours de change compris.

:::exemple titre="Un an, compté à la main"
Une société emprunte $1\,300\,000$ dollars pour un an, soit $360$ jours, à $5$ %. Elle les change à $1{,}30$ et place les euros à $4$ % (exemple fictif). Quel cours obtient-elle ?

--- solution ---

1. Ce matin : $1\,300\,000 / 1{,}30 = 1\,000\,000$ €.
2. Dans un an, elle doit $1\,300\,000 \times 1{,}05 = 1\,365\,000$ dollars.
3. Elle retire $1\,000\,000 \times 1{,}04 = 1\,040\,000$ €.
4. Cours obtenu : $1\,365\,000 / 1\,040\,000 = 1{,}3125$ dollar pour un euro.
:::

:::definition id=def-arbitrage titre="Arbitrage"
Un **arbitrage** est un gain sans mise et sans risque : on emprunte tout l'argent, on signe tous les cours et tous les taux le même jour, et il reste quelque chose à la fin.

Quand il en existe un, chacun se jette dessus, les prix bougent et il disparaît. Un cours à terme se calcule en supposant qu'il n'en reste pas.
:::

:::exemple titre="Une banque trop généreuse"
Comptant $1{,}15$. Une année rapporte $6$ % en dollar et $2$ % en euro. Une banque affiche un terme à un an de $1{,}15$, elle aussi (exemple fictif). Que gagne-t-on en empruntant $100\,000$ € ?

--- solution ---

1. $100\,000$ € donnent $115\,000$ dollars, placés à $6$ % : $121\,900$ dollars.
2. La banque les reprend à $1{,}15$ : $121\,900 / 1{,}15 = 106\,000$ €.
3. L'emprunt coûte $2\,000$ € : on rend $102\,000$ €.
4. Il reste $4\,000$ €, sans avoir misé ni attendu une bonne nouvelle. Cette banque changera vite son cours.
:::

:::point id=P2 type=nombre reponse="505000" unite="€" tolerance="1"
Exemple fictif. Un studio emprunte $600\,000$ dollars pour $90$ jours. Il les change aussitôt à $1{,}20$ dollar pour un euro et place les euros à $4$ % l'an, sur une année de $360$ jours. Combien d'euros retire-t-il à la fin ?
:::

## Chaque taux de son côté {#S3}

:::propriete id=prop-terme titre="Le cours à terme sans arbitrage"
Soit $S$ le cours au comptant et $F$ le cours à terme, en dollars pour un euro. Soit $r_d$ et $r_e$ les taux annuels du dollar et de l'euro, et $\tau = \text{jours} / 360$ la durée en année. Alors :

$$F = S \times \frac{1 + r_d\,\tau}{1 + r_e\,\tau}$$

Conditions : intérêts simples, même façon de compter les jours, mêmes taux pour prêter et pour emprunter, ni frais ni défaut de paiement.
:::

:::demonstration de=prop-terme
**Idée.** On part d'un euro et on veut des dollars à l'échéance. Deux chemins y mènent. S'ils ne donnaient pas la même somme, il y aurait un arbitrage.

1. **Chemin A** : changer tout de suite, placer les dollars. $1$ € donne $S$ dollars, puis $S(1 + r_d\,\tau)$ dollars.
2. **Chemin B** : placer l'euro, et signer dès aujourd'hui la vente à terme de ce qu'il donnera. $1$ € devient $1 + r_e\,\tau$ euros, changés à $F$ : cela fait $F(1 + r_e\,\tau)$ dollars.
3. Supposons que A donne plus que B. On emprunte $1$ € et on suit A. Avec $F(1 + r_e\,\tau)$ dollars, on rachète à terme les $1 + r_e\,\tau$ euros à rendre. Il reste des dollars : c'est un arbitrage.
4. Supposons que B donne plus que A. On emprunte $S$ dollars, on les change en $1$ € et on suit B. On rend $S(1 + r_d\,\tau)$ dollars, et il en reste.
5. Sans arbitrage, les deux chemins sont donc égaux : $F(1 + r_e\,\tau) = S(1 + r_d\,\tau)$. On divise par $1 + r_e\,\tau$, qui n'est pas nul.
:::

En pratique, on emprunte un peu plus cher que l'on ne place, et il reste un petit écart autour de $F$. La formule donne le centre de la cible.

**Pour ranger les taux.** Le cours compte des **dollars** pour un **euro** : dollar en haut, euro en bas. Les taux prennent la même place.

**Pour contrôler.** La monnaie qui rapporte le plus vaut moins cher à terme. Si le dollar rapporte plus, un euro coûte plus de dollars à terme, donc $F > S$. Si l'euro rapporte plus, $F < S$. À taux égaux, $F = S$.

:::exemple titre="Deux fois le même écran"
Comptant $1{,}25$, terme à un an (exemple fictif). Calcule $F$ avec $5$ % en dollar et $3$ % en euro, puis avec $3$ % en dollar et $5$ % en euro.

--- solution ---

1. $1{,}25 \times 1{,}05 / 1{,}03 \approx 1{,}2743$ : au-dessus de l'écran, le dollar rapporte plus.
2. $1{,}25 \times 1{,}03 / 1{,}05 \approx 1{,}2262$ : en dessous, c'est l'euro qui rapporte plus.
3. Dans le second cas, celui qui vend des dollars à terme reçoit plus d'euros qu'au comptant.
:::

**De tête.** Pour une durée courte, $\dfrac{F - S}{S}$ est voisin de $(r_d - r_e)\,\tau$. Avec $S = 1{,}10$, deux points d'écart et six mois : $1$ % de $1{,}10$, soit $0{,}011$. Le terme est proche de $1{,}111$.

:::attention
Trois erreurs reviennent : échanger les deux taux, oublier de ramener un taux annuel à la durée du contrat, lire le résultat comme une prévision. Les deux premières se voient souvent en comparant $F$ et $S$, ou en refaisant le calcul de tête.
:::

:::point id=P3 type=nombre reponse="1.1568" tolerance="0.0001"
Exemple fictif. Comptant : $1{,}14$ dollar pour un euro. Taux annuels : $4$ % en dollar, $2$ % en euro. Quel est le cours à terme à $270$ jours, sur une année de $360$ jours ? Arrondis à $4$ décimales.
:::

## L'escalier jusqu'à la banque {#S4}

:::definition id=def-marge titre="Terme juste et marge de la banque"
Le **terme juste** est celui que donne la formule, sans rien ajouter. La banque propose un cours un peu moins bon pour son client.

Pour un client qui vend $D$ dollars à terme :

$$\text{marge} = \frac{D}{F_{\text{juste}}} - \frac{D}{F_{\text{banque}}}$$

D'autres frais peuvent s'ajouter, écrits à part ou non : demande-les.
:::

Celui qui vend des dollars veut un cours **bas** : il faut alors moins de dollars pour chaque euro. La banque lui propose donc un cours un peu trop haut. Pour celui qui achète des dollars, tout s'inverse : il veut un cours haut, et la banque le lui propose un peu trop bas.

:::exemple titre="Décomposer une proposition"
Un éditeur vendra $900\,000$ dollars à terme. Comptant $1{,}20$, terme juste $1{,}2121$, terme de la banque $1{,}2146$ (exemple fictif). Où part l'argent ?

--- solution ---

1. À l'écran : $900\,000 / 1{,}20 = 750\,000$ €.
2. Au terme juste : $900\,000 / 1{,}2121 \approx 742\,513$ €. Les taux coûtent $7\,487$ €.
3. À la banque : $900\,000 / 1{,}2146 \approx 740\,985$ €. La marge est de $1\,528$ €.
4. Seule la seconde somme se négocie.
:::

La marge paie un service réel : la banque ne traite pas exactement aux taux de la formule, et elle court le risque que son client ne livre pas. Avant un rendez-vous, trois gestes suffisent : refaire le terme juste, demander un cours à une autre banque pour **la même date**, puis comparer les montants en euros.

:::point id=P4 type=nombre reponse="3937" unite="€" tolerance="1"
Exemple fictif. Une société vendra $1\,250\,000$ dollars à terme. Comptant : $1{,}10$. Terme juste : $1{,}1250$. Terme de la banque : $1{,}1290$. Combien d'euros la banque garde-t-elle ? Arrondis à l'euro.
:::

## Tout, moitié, rien {#S5}

:::definition id=def-couverture titre="Couverture et part couverte"
**Se couvrir** (*to hedge*), c'est prendre un second engagement qui compense le premier. Une société qui attend des dollars se couvre en les vendant à terme.

La **part couverte** $h$ est la fraction de la somme vendue à terme. Si $D$ dollars sont attendus et si l'écran affiche $S_1$ à l'échéance, la société encaisse :

$$\frac{h\,D}{F} + \frac{(1 - h)\,D}{S_1}$$
:::

Le premier terme est connu dès la signature. Le second dépend du cours final. À $100$ %, il n'en reste rien : l'encaissement est fixé.

:::exemple titre="Trois choix, trois cours"
Un studio attend $336\,000$ dollars. Le cours à terme est de $1{,}12$. Que donne chaque choix si l'écran affiche $1{,}20$, $1{,}12$ ou $1{,}05$ (exemple fictif) ?

--- solution ---

| Écran à l'échéance | Rien | Moitié | Tout |
|---|---|---|---|
| $1{,}20$ | $280$ k€ | $290$ k€ | $300$ k€ |
| $1{,}12$ | $300$ k€ | $300$ k€ | $300$ k€ |
| $1{,}05$ | $320$ k€ | $310$ k€ | $300$ k€ |

1. À $1{,}20$, ne rien couvrir laisse $20$ k€ de moins que tout couvrir.
2. À $1{,}05$, ne rien couvrir rapporte $20$ k€ de plus.
3. Aucune colonne ne gagne partout. Seule la dernière est connue aujourd'hui.
:::

Pour choisir, pars de ce que la société ne peut pas encaisser : des salaires à payer, une dette à rendre, un prix déjà promis. La part couverte se calcule alors à partir d'un **plancher**. Dans l'exemple, chaque point couvert ajoute $0{,}2$ k€ à l'encaissement si l'euro monte à $1{,}20$.

:::point id=P5 type=nombre reponse="590000" unite="€" tolerance="1"
Exemple fictif. Un éditeur attend $630\,000$ dollars. Il en vend $40$ % à terme, à $1{,}05$ dollar pour un euro, et change le reste à l'échéance. L'écran affiche alors $1{,}08$. Combien encaisse-t-il en tout, en € ?
:::

## Ce que la couverture ne fait pas {#S6}

Une couverture n'est pas une façon de gagner. Dans le tableau précédent, les trois colonnes ont la même moyenne, $300$ k€, parce que les cas sont placés de part et d'autre du terme. Avec d'autres cas, la moyenne bougerait, dans un sens ou dans l'autre. Rien n'assure qu'une couverture rapporte ; elle réduit l'écart entre les scénarios.

En plus, elle a un prix : la marge de la banque. Avec un terme de $1{,}1250$ au lieu de $1{,}12$, « tout couvrir » donne $336\,000 / 1{,}1250 \approx 298\,667$ €, soit $1\,333$ € de moins, quel que soit le cours final.

:::finance faits="eurusd_fin_2024,eurusd_fin_2025"
Reprends l'année vue au chapitre *La facture en dollars* : 1,0406 dollar pour un euro le 31 décembre 2024, 1,1747 le 31 décembre 2025. Celui qui attendait des dollars, sans couverture, a reçu $11{,}42$ % d'euros en moins. Celui qui en devait a payé $11{,}42$ % d'euros en moins : la même année, l'un peut regretter de ne pas avoir signé, l'autre s'en féliciter. C'est un constat : le jour où l'année commençait, l'écran de décembre suivant n'était écrit nulle part. Une couverture se juge avec ce que l'on savait en la signant.
:::

:::attention
Un contrat à terme ne dépend pas de la vente qu'il protège. Si le client ne paie pas, il faut trouver les dollars ailleurs, au cours du jour, et les livrer à la banque. Le résultat peut être un gain ou une perte : sans la vente, ce n'est plus une protection.
:::

:::exemple titre="Il manque une partie des dollars"
Une société a vendu $300\,000$ dollars à terme, à $1{,}25$. Son client n'en paie que $200\,000$. L'écran affiche $1{,}15$ (exemple fictif). Que coûte le trou ?

--- solution ---

1. Il manque $100\,000$ dollars. À l'écran, ils coûtent $100\,000 / 1{,}15 \approx 86\,957$ €.
2. La banque les paie $100\,000 / 1{,}25 = 80\,000$ €.
3. Perte : $6\,957$ €. Avec un écran à $1{,}30$, ce trou aurait laissé un gain.
:::

Quand une vente est incertaine, il existe un autre contrat, qui donne un droit sans obligation. Il se paie d'avance.

:::point id=P6 type=nombre reponse="12500" unite="€" tolerance="1"
Exemple fictif. Un studio a vendu des dollars à terme, à $1{,}12$ dollar pour un euro. À l'échéance, il lui en manque $210\,000$, car un client a fait faillite. L'écran affiche $1{,}05$. Combien perd-il sur ces dollars manquants, en € ? Donne un nombre positif.
:::

## Comme en entretien {#S7}

On te donne deux taux, une durée et un cours. Trois gestes, dans cet ordre : dire de quel côté se trouve le terme, calculer, puis traduire en euros pour un client.

:::exemple titre="Une question posée en une phrase"
« Comptant $1{,}18$, trois pour cent en dollar, un pour cent en euro : ton terme à un an ? » (exemple fictif)

--- solution ---

1. Le dollar rapporte plus : le terme dépasse $1{,}18$.
2. De tête : deux points d'écart sur un an, $2$ % de $1{,}18$, soit $0{,}024$. Environ $1{,}204$.
3. Calcul : $1{,}18 \times 1{,}03 / 1{,}01 \approx 1{,}2034$.
4. Réponse à dire : « Un peu au-dessus de un virgule vingt. L'écart vient des deux taux, pas d'une prévision. Une banque y ajoutera sa marge. »
:::

:::resume
- Un contrat à terme fixe un montant, une date et un cours. Il engage les deux côtés.
- $F = S \times \dfrac{1 + r_d\,\tau}{1 + r_e\,\tau}$ : dollar en haut, euro en bas, durée des deux côtés.
- La monnaie qui rapporte le plus vaut moins cher à terme. Ce n'est pas une prévision.
- La marge de la banque se mesure depuis le terme juste, pas depuis l'écran.
- Couvrir resserre les scénarios. Rien n'assure que cela rapporte.
- Le contrat tient, même si le client ne paie pas.
:::

:::references
- [hull-options] couvre : le cours à terme d'une monnaie, le raisonnement par arbitrage et la couverture (chapitres sur les contrats à terme et les *futures*, en anglais).
- [openstax-finance] couvre : le risque de change et ses couvertures, en anglais.
- [bce-change] couvre : les cours publiés chaque jour par la Banque centrale européenne, en anglais.
:::
