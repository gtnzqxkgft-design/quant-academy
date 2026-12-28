## Descendre la page {#S1}

:::presentation
Une société anglaise demande cinq millions de livres à sa banque. Ses comptes tiennent sur trois pages, en anglais, et la réponse est attendue avant 18 h. Une ligne mal traduite, et la banque prête trop, ou refuse un bon client. Ce chapitre apprend à lire ces trois pages **et à en tirer un montant**.
:::

:::objectifs
- Trouver, dans un compte de résultat anglais, la ligne qui répond à la question posée.
- Reconstruire un EBITDA et une dette nette que personne n'a écrits.
- Partager un abonnement payé d'avance entre *revenue* et *deferred income*.
- Distinguer *accrual*, *prepayment* et *provision*.
- Expliquer, ligne à ligne, pourquoi un profit monte pendant que la caisse baisse.
:::

*Jigmoor* est une société fictive : elle envoie des puzzles par la poste, sur abonnement. Ses comptes sont clos le 31 mars 2026, en millions de livres sterling (M£). Dans les tableaux anglais, le point sépare les décimales ; dans le texte français, c'est la virgule.

:::definition id=def-lignes titre="Income statement : le compte de résultat"
L'***income statement*** raconte une année. On part des ventes et l'on retire les charges, dans cet ordre :

- *revenue* : chiffre d'affaires (*turnover* ou *sales* se disent aussi) ;
- *gross profit* : marge brute, une fois payé *cost of sales*, le coût de ce qui est vendu ;
- *operating profit* : résultat d'exploitation, une fois payés la livraison et les bureaux ;
- *profit before tax* : résultat avant impôt, une fois payés les intérêts (*finance costs*) ;
- *profit for the year* : résultat net, une fois payé l'impôt. On dit aussi *net income*, *net profit* ou *the bottom line*.
:::

:::attention
Un nombre entre parenthèses est négatif : *(26.4)* se lit « moins 26,4 ». Et *profit*, tout seul, ne dit pas de quel palier on parle. Pose la question : « *Which profit?* »
:::

:::exemple titre="Trois profits, une seule page"
*Revenue* 48.0 ; *cost of sales* (26.4) ; *distribution costs* (6.2) ; *administrative expenses* (9.4) ; *finance costs* (1.2) ; *tax* (1.2). Quels sont les trois profits cités dans la conversation : *gross*, *operating*, *for the year* ?

--- solution ---
1. *Gross profit* : $48{,}0 - 26{,}4 = 21{,}6$ M£.
2. *Operating profit* : $21{,}6 - 6{,}2 - 9{,}4 = 6{,}0$ M£.
3. *Profit for the year* : $6{,}0 - 1{,}2 - 1{,}2 = 3{,}6$ M£.
:::

:::point id=P1 type=nombre reponse="3.3" unite="M£"
Exemple fictif, en millions de livres. *Revenue* 12.5 ; *cost of sales* (5.0) ; *administrative expenses* (4.2) ; *finance costs* (0.6). Quel est l'*operating profit* ?
:::

:::definition id=def-ebitda titre="EBITDA"
**EBITDA** : *earnings before interest, taxes, depreciation and amortisation*, le résultat avant intérêts, impôt et amortissements.
$$\text{EBITDA} = \textit{operating profit} + \textit{depreciation} + \textit{amortisation}$$

- *Depreciation* : l'usure comptable de ce qui se touche (machines, camions), c'est-à-dire son prix étalé sur ses années de service.
- *Amortisation* : la même chose pour ce qui ne se touche pas (licences, logiciels).

Le français dit « amortissement » pour les deux. L'EBITDA se rapproche de l'**excédent brut d'exploitation** (EBE), sans être calculé tout à fait de la même façon.
:::

Les comptes n'affichent pas toujours l'EBITDA. On cherche alors les deux usures dans les notes, ou dans le tableau des flux de trésorerie. Attention à l'expression « *stated after charging depreciation* » : le profit est donné **une fois** cette charge retirée. Il faut donc la rajouter.

:::exemple titre="L'EBITDA de Jigmoor, par deux chemins"
*Operating profit* 6.0 ; *depreciation* 2.0 ; *amortisation* 0.8. Rangées par nature, ses autres charges d'exploitation sont : matières 14,0, personnel 9,8, autres 15,4. Retrouve l'EBITDA des deux façons.

--- solution ---
1. Par le bas : $6{,}0 + 2{,}0 + 0{,}8 = 8{,}8$ M£.
2. Par le haut : $48{,}0 - 14{,}0 - 9{,}8 - 15{,}4 = 8{,}8$ M£.
3. Les deux chemins se rejoignent. C'est la vérification la plus rapide quand on a les deux présentations.
:::

:::point id=P2 type=nombre reponse="5.8" unite="M£"
Exemple fictif. « *Operating profit was £4.1m, after charging depreciation of £1.3m and amortisation of £0.4m.* » Quel est l'EBITDA ?
:::

## Payé d'avance, dû plus tard {#S2}

L'argent et le service ne passent pas toujours le même jour. Les comptes suivent le **service** : une vente compte quand on a livré, une charge quand on a consommé.

:::definition id=def-differe titre="Deferred income"
***Deferred income*** (produits constatés d'avance) : l'argent est encaissé, le service reste à rendre. C'est une dette au bilan. À mesure que l'on livre, elle diminue et devient *revenue*. Aux États-Unis, on écrit *deferred revenue*.
:::

:::exemple titre="Une cliente, douze boîtes"
Le 1er janvier, une cliente paie $36$ livres pour douze boîtes, une par mois. Que disent les comptes au 31 mars ?

--- solution ---
1. Une boîte vaut $36 / 12 = 3$ livres.
2. Trois boîtes sont parties : *revenue*, $3 \times 3 = 9$ livres.
3. Neuf restent dues : *deferred income*, $36 - 9 = 27$ livres.
4. En caisse : $36$ livres, depuis le premier jour.
:::

:::point id=P3 type=nombre reponse="49" unite="livres"
Exemple fictif. Le 1er novembre, un client paie d'avance $84$ livres pour douze mois de service, novembre compris. Clôture le 31 mars. Combien reste-t-il en *deferred income* ?
:::

:::definition id=def-accrual titre="Accrual, prepayment, provision"
- ***Accrual*** ou *accrued expense* (charge à payer) : consommé, pas encore facturé. Une dette.
- ***Prepayment*** (charge constatée d'avance) : payé, pas encore utilisé. Un actif.
- ***Provision*** : une dette probable, dont le montant ou la date reste incertain.
:::

:::attention
Dans un compte de résultat américain, *provision for income taxes* n'est pas une dette incertaine. C'est l'impôt sur le bénéfice de l'année.
:::

:::exemple titre="La facture qui arrive trop tard"
Le livreur facture tous les trois mois : $90\,000$ livres pour mars, avril et mai. Clôture le 31 mars. Qu'inscrit-on ?

--- solution ---
1. Un mois est consommé : $90\,000 / 3 = 30\,000$ livres.
2. On inscrit une charge de $30\,000$ livres et une dette du même montant, en *accruals*.
3. La caisse ne bouge pas : rien n'est encore payé.
4. Avril et mai compteront dans l'exercice suivant.
:::

:::point id=P4 type=nombre reponse="24" unite="k£"
Exemple fictif. Une entreprise de nettoyage enverra en mai une facture de $36$ k£ pour février, mars et avril, à parts égales. Clôture le 31 mars. Quel montant inscrit-on en *accruals* ?
:::

## Ce que Jigmoor doit {#S3}

:::definition id=def-liabilities titre="Assets, liabilities, equity"
Le ***balance sheet*** (bilan) est une photo prise à une date. On l'appelle aussi *statement of financial position*.

- *Assets* : l'actif, ce que la société possède et ce qu'on lui doit.
- *Liabilities* : les dettes, provisions comprises, et rien d'autre.
- *Equity* : les capitaux propres, la part des actionnaires.

$$\textit{assets} = \textit{liabilities} + \textit{equity}$$

Le **passif** français réunit *liabilities* **et** *equity*. *Trade receivables* : créances clients. *Trade payables* : dettes envers les fournisseurs. *Inventories* : stocks.
:::

Chez Jigmoor, *total assets* vaut 45,6 M£, et *total liabilities* 31,2 M£. La différence, 14,4 M£, est *equity*. Écrire « passif : 31,2 » fait disparaître les actionnaires ; écrire « dettes : 45,6 » en invente quatorze millions.

:::point id=P5 type=nombre reponse="18.2" unite="M£"
Exemple fictif, en millions de livres. *Total assets* : 27.5. *Total equity* : 9.3. Combien vaut *total liabilities* ?
:::

:::definition id=def-net-debt titre="Net debt et leverage"
***Net debt*** (dette nette) : ce qui est dû à des prêteurs, moins la caisse.
$$\textit{net debt} = \textit{non-current borrowings} + \textit{current borrowings} - \textit{cash}$$

*Current* signifie « à régler dans les douze mois », et non « actuel ».

***Leverage*** (levier d'endettement) : *net debt* divisé par EBITDA. On l'écrit *2.05x* et l'on dit *two point oh five times*.
:::

Ni les fournisseurs ni les abonnés n'ont prêté d'argent. *Trade payables* et *deferred income* restent donc dehors. Un contrat de prêt peut en décider autrement, et y ajouter par exemple les locations de longue durée : sa définition l'emporte sur celle du manuel.

:::exemple titre="Combien la banque peut-elle prêter ?"
*Borrowings* : 19.5 *non-current*, 1.5 *current*. *Cash* : 3.0. EBITDA : 8,8 M£. Règle de la banque : « *Net debt must not exceed 2.5 times EBITDA.* » Combien Jigmoor peut-elle encore emprunter et dépenser, si son EBITDA ne change pas ?

--- solution ---
1. Dette nette : $19{,}5 + 1{,}5 - 3{,}0 = 18{,}0$ M£, soit $18{,}0 / 8{,}8 \approx 2{,}05$ fois l'EBITDA.
2. Plafond : $2{,}5 \times 8{,}8 = 22{,}0$ M£.
3. Il reste $22{,}0 - 18{,}0 = 4{,}0$ M£.
4. Tant que l'argent emprunté dort en caisse, la dette nette ne bouge pas. C'est la dépense qui la fait monter.
:::

:::point id=P6 type=nombre reponse="12" unite="M£"
Exemple fictif, en millions de livres. *Borrowings, non-current* : 14.0. *Borrowings, current* : 2.5. *Trade payables* : 6.0. *Cash* : 4.5. Quelle est la dette nette ?
:::

## Où sont passés les 3,6 ? {#S4}

:::definition id=def-flux titre="Cash flow statement"
Le ***cash flow statement*** (tableau des flux de trésorerie) explique comment la caisse a bougé dans l'année. Il part souvent du profit, puis le corrige :

- *depreciation* et *amortisation* : rajoutées, car elles n'ont rien fait sortir ;
- un **actif** autre que la caisse qui monte (*inventories*, *receivables*) : entre parenthèses, l'argent est bloqué ;
- une **dette** qui monte (*payables*, *deferred income*) : sans parenthèses, l'argent est resté.

***Free cash flow*** (flux de trésorerie disponible) : l'argent de l'activité, moins les achats d'équipement.
:::

:::attention
*Increase in receivables (1.0)* : le mot décrit la créance, qui monte. Le signe décrit la caisse, qui ne reçoit rien. Lis les deux séparément.
:::

:::exemple titre="De 3,6 de profit à 0,4 de moins en caisse"
*Profit for the year* 3.6 ; *depreciation and amortisation* 2.8 ; *increase in receivables* (1.0) ; *increase in inventories* (0.8) ; *increase in trade payables* 0.5 ; *increase in deferred income* 0.6 ; *purchase of equipment* (3.4) ; *repayment of borrowings* (1.5) ; *dividends paid* (1.2). Reconstruis la variation de la caisse.

--- solution ---
1. Argent de l'activité : $3{,}6 + 2{,}8 - 1{,}0 - 0{,}8 + 0{,}5 + 0{,}6 = 5{,}7$ M£.
2. *Free cash flow* : $5{,}7 - 3{,}4 = 2{,}3$ M£.
3. Après la banque et les actionnaires : $2{,}3 - 1{,}5 - 1{,}2 = -0{,}4$ M£.
4. La caisse passe de 3,4 à 3,0 M£.
:::

:::point id=P7 type=nombre reponse="5.3" unite="M£"
Exemple fictif, en millions de livres. *Profit for the year* 5.0 ; *depreciation* 1.8 ; *increase in inventories* (2.1) ; *increase in trade payables* 0.6. Combien d'argent l'activité a-t-elle laissé ?
:::

:::finance sans_donnees="exemple fictif : comptes de Jigmoor, exercice clos le 31 mars 2026"
Un prêteur ne se fait rembourser ni avec un profit, ni avec un EBITDA, mais avec de l'argent. Jigmoor affiche $8{,}8$ M£ d'EBITDA et $2{,}3$ M£ de *free cash flow*. Entre les deux : les intérêts, l'impôt, les stocks, les clients qui tardent et les machines. Voilà pourquoi une banque lit le ratio d'endettement **et** le tableau des flux.
:::

## Deux pays, deux présentations {#S5}

:::definition id=def-us titre="Lire une page américaine"
| Royaume-Uni | États-Unis | France |
|---|---|---|
| *revenue*, *turnover* | *revenue*, *sales* | chiffre d'affaires |
| *cost of sales* | *cost of goods sold* | coût des ventes |
| *distribution costs* et *administrative expenses* | *selling, general and administrative* (SG&A) | frais commerciaux et généraux |
| *operating profit* | *operating income* | résultat d'exploitation |
| *tax* | *provision for income taxes* | impôt sur le bénéfice |
| *profit for the year* | *net income* | résultat net |
| *deferred income* | *deferred revenue* | produits constatés d'avance |
:::

Ces correspondances sont les plus courantes, pas les seules : chaque société choisit une partie de ses intitulés. La place de la ligne dans la page aide autant que son nom.

:::exemple titre="La même marge ?"
*Oddfold*, société américaine fictive, en millions de dollars : *revenue* 60, *operating income* 11, dont *depreciation and amortization* de 4 déjà retirée. Jigmoor : EBITDA de 8,8 sur 48,0 de ventes. Laquelle garde la plus grande part de ses ventes ?

--- solution ---
1. $11 / 60 \approx 18{,}3$ % et $8{,}8 / 48{,}0 \approx 18{,}3$ %. L'égalité est trompeuse : le premier nombre a déjà payé l'usure, l'autre non.
2. EBITDA d'Oddfold : $11 + 4 = 15$, soit $15 / 60 = 25$ % des ventes.
3. *Like with like*, Oddfold garde $25$ % et Jigmoor $18{,}3$ %.
:::

## Comme en entretien {#S6}

Quand un recruteur te montre une ligne en anglais, réponds dans cet ordre : ce qu'elle **mesure**, le **nombre** qu'elle change, puis la **décision** qui en dépend. Tu peux maintenant ouvrir les comptes anglais d'une société que tu ne connais pas et dire, ligne par ligne, ce qu'elle gagne, ce qu'elle doit et ce qu'elle peut encore emprunter.

:::resume
- *Gross*, *operating*, *for the year* : trois profits, trois paliers de la même page.
- EBITDA = *operating profit* + *depreciation* + *amortisation*. Il faut les **deux** usures.
- *Deferred income* : encaissé, pas encore livré. *Accrual* : consommé, pas encore facturé. Les deux sont des dettes ; ni l'une ni l'autre n'est un emprunt.
- *Liabilities* : les dettes seules. Passif : *liabilities* et *equity* ensemble.
- *Net debt* = emprunts *non-current* + *current* − *cash*. Elle monte quand on dépense, pas quand on emprunte.
- *Increase in receivables (1.0)* : la créance monte, l'argent n'est pas entré.
- Avant de comparer deux marges, vérifie qu'elles partent du même palier.
:::

:::references
- [openstax-finance] couvre : la lecture en anglais des trois états financiers, du compte de résultat au tableau des flux de trésorerie.
- [mit-15-401] couvre : le vocabulaire anglais de la finance, à l'oral.
:::
