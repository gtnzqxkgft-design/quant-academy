## Vendu n'est pas encaissé {#S1}

:::presentation
Une entreprise peut gagner de l'argent tous les mois et ne plus pouvoir payer ses salaires. Ce n'est pas un paradoxe : le bénéfice compte ce qui a été livré, le compte en banque compte ce qui est entré. Entre les deux dorment des stocks, des factures en attente et des murs payés d'un coup. Ce chapitre t'apprend à suivre l'argent d'un bout à l'autre, dans les deux sens, et à dire en deux phrases pourquoi un compte est vide. C'est une question classique pour un débutant en banque.
:::

:::objectifs
- Dire, pour chaque opération, si elle touche le résultat, le compte en banque ou les deux.
- Calculer un BFR, le traduire en jours, et savoir s'il prend ou rend de l'argent.
- Passer du résultat net à la variation de trésorerie, ligne par ligne.
- Retrouver la trésorerie nette par un second chemin : le fonds de roulement.
- Calculer une dette nette et le temps qu'il faudrait pour la rembourser.
:::

:::definition id=def-decalage titre="Produit, charge, encaissement, décaissement"
Un **produit** est gagné quand l'entreprise a livré ; une **charge** est comptée quand quelque chose a été consommé. Un **encaissement** et un **décaissement** sont de l'argent qui entre ou qui sort. Les premiers font le résultat, les seconds font la trésorerie.
:::

Une même opération peut toucher l'un, l'autre, ou les deux :

- livrer un client qui paiera plus tard : le résultat seul ;
- encaisser une facture déjà livrée : le compte seul ;
- rembourser un emprunt : le compte seul ; seuls les intérêts sont une charge ;
- constater l'usure d'une machine : le résultat seul ;
- payer le loyer du mois : les deux ;
- payer en décembre le loyer de janvier : le compte seul. C'est une **charge payée d'avance** : elle comptera en janvier, quand le local servira.

:::exemple titre="Une affaire à 60 000 €"
Exemple fictif, en milliers d'euros (k€), TVA laissée de côté. Un grossiste reçoit $100$ de marchandises le 1er janvier et les paie le 1er février. Il les vend $160$ le 1er mars ; le client paie le 1er mai. Que voit-on dans le résultat, et sur le compte ?

--- solution ---

1. Résultat : $160 - 100 = 60$, gagnés le 1er mars.
2. Compte : $-100$ du 1er février au 1er mai, puis $-100 + 160 = 60$.
3. L'affaire est bénéficiaire, et il a pourtant fallu trouver $100$ k€ pendant trois mois.
:::

:::attention
Un emprunt remplit le compte sans être un produit ; un remboursement le vide sans être une charge. Une trésorerie qui monte ne prouve donc pas un bénéfice.
:::

:::point id=P1 type=nombre reponse="171" unite="k€"
Un atelier (exemple fictif) a $210$ k€ de charges dans l'année, dont $32$ k€ de dotations aux amortissements (l'usure du matériel) et $18$ k€ de factures pas encore payées. Il a aussi réglé $11$ k€ de factures de l'an dernier. Combien d'argent est sorti de son compte cette année pour ces charges, en k€ ?
:::

## L'argent qui dort {#S2}

:::definition id=def-bfr titre="Besoin en fonds de roulement (BFR)"
$$\begin{aligned}\text{BFR} = {} & \text{stock} + \text{créances clients} \\ & - \text{dettes fournisseurs} \\ & - \text{dettes fiscales et sociales}.\end{aligned}$$
C'est l'argent que l'activité immobilise en permanence. Le stock et les clients en prennent ; les fournisseurs et l'État, qui attendent d'être payés, en financent une partie.
:::

Une **hausse** du BFR prend de l'argent sur le compte ; une **baisse** en rend. Le BFR peut être négatif : un magasin payé comptant qui règle ses fournisseurs à deux mois est financé par eux, tant que l'activité tient.

:::propriete id=prop-jours titre="Le BFR en jours, et le prix de la croissance"
Sur une année de $360$ jours,
$$\begin{aligned}& \text{jours} = \frac{\text{BFR}}{\text{ventes}} \times 360, \\ & \text{hausse du BFR} \\ & \quad = \frac{\text{jours}}{360} \times \text{hausse des ventes},\end{aligned}$$
si les délais ne changent pas.
:::

:::demonstration de=prop-jours
**Idée.** Un volume divisé par un débit donne une durée.

1. L'entreprise vend $\dfrac{\text{ventes}}{360}$ par jour. Le BFR représente donc $\text{BFR} \div \dfrac{\text{ventes}}{360}$ jours de ventes.
2. À délais constants, le nombre de jours $j$ est fixe : $\text{BFR} = \dfrac{j}{360} \times \text{ventes}$. Si les ventes doublent, le BFR double.
3. Quand les ventes montent, le BFR monte dans la même proportion : la hausse est $\dfrac{j}{360}$ fois la hausse des ventes.
:::

:::exemple titre="Dix jours de moins"
Cadrelune (exemple fictif), grossiste en pièces et outillage de vélo, vend pour $6\,600$ k€ par an. Que rapporterait une baisse de $10$ jours de son BFR ?

--- solution ---

1. Un jour de ventes : $\dfrac{6\,600}{360} \approx 18{,}3$ k€.
2. Dix jours : environ $183$ k€ de plus sur le compte.
3. Cette somme arrive **une seule fois** : l'an prochain, à délais égaux, le compte ne gagne rien de plus.
:::

:::attention
Les créances contiennent la TVA, les ventes du compte de résultat non. Pour un délai de paiement des clients, mets les deux dans la même unité : $\dfrac{1\,130}{6\,600 \times 1{,}2} \times 360 \approx 51$ jours, et non $62$.
:::

:::finance faits="delai_paiement_defaut_jours,delai_paiement_max_jours,thermador_bfr_2025_pct_ca,thermador_stock_2025_jours"
En France, entre professionnels, le délai de paiement est de $30$ jours si rien n'est écrit, et de $60$ jours au plus après la date de facture par contrat, sauf exceptions (page officielle lue en décembre 2026). Thermador, société cotée qui distribue du matériel pour le bâtiment, annonce fin 2025 un BFR de $39{,}8$ % de ses ventes et $203$ jours de stock, calculés selon sa propre méthode. Beaucoup de stock est ici un choix : livrer vite. Un nombre de jours se juge avec le métier, jamais seul.
:::

:::point id=P2 type=nombre reponse="21" unite="k€"
Au bilan d'un fabricant de bougies (exemple fictif, en k€), d'une fin d'année à l'autre : stock de $90$ à $120$, créances clients de $150$ à $135$, dettes fournisseurs de $110$ à $100$, dettes fiscales et sociales de $30$ à $34$. De combien son BFR a-t-il varié, en k€ ? Écris un nombre négatif s'il a baissé.
:::

## Du résultat à la trésorerie {#S3}

:::definition id=def-caf titre="Capacité d'autofinancement"
$$\begin{aligned}& \text{capacité d'autofinancement} \\ & = \text{résultat net} + \text{dotations}.\end{aligned}$$
C'est l'argent que l'année a produit, avant toute variation du BFR (forme simple, sans provisions ni ventes de matériel).
:::

:::propriete id=prop-passage titre="Du résultat à la trésorerie"
$$\begin{aligned}& \text{variation de trésorerie} \\ & = \text{résultat net} + \text{dotations} \\ & \quad - \text{hausse du BFR} - \text{investissement} \\ & \quad + \text{emprunts reçus} - \text{remboursements} \\ & \quad - \text{dividendes}.\end{aligned}$$
:::

:::demonstration de=prop-passage
**Idée.** Corriger le résultat de tout ce qui n'a pas la même date que l'argent, puis ajouter ce que le résultat ne voit pas.

1. Les dotations ont réduit le résultat sans sortir du compte : on les remet.
2. Le résultat compte des ventes non encaissées, des achats non payés et pas ce qui dort en stock. La somme de ces décalages est la hausse du BFR : on la retire.
3. L'investissement, les emprunts, les remboursements et les dividendes bougent le compte sans être ni produit ni charge : on les ajoute avec leur signe.
:::

:::exemple titre="Cadrelune en 2024"
Exemple fictif, en k€ : résultat net $237$, dotations $120$, BFR de $600$ à $740$, investissement $100$, remboursements $110$, dividendes $45$. La trésorerie était de $248$. Que vaut-elle à la fin ?

--- solution ---

1. Argent produit par l'année : $237 + 120 = 357$.
2. Pris par le BFR : $740 - 600 = 140$. Il reste $217$.
3. Décisions de l'année : $217 - 100 - 110 - 45 = -38$.
4. Trésorerie finale : $248 - 38 = 210$ k€, exactement la ligne du bilan.
:::

:::attention
Ne retranche pas la dotation : elle est **déjà** retirée du résultat. Ne compte pas les intérêts une seconde fois non plus.
:::

:::point id=P3 type=nombre reponse="10" unite="k€"
Un torréfacteur (exemple fictif, en k€) : résultat net $52$, dotations $30$, hausse du BFR $24$, investissement $70$, emprunt nouveau $40$, remboursements $18$, aucun dividende. De combien sa trésorerie varie-t-elle, en k€ ? Écris un nombre négatif si elle baisse.
:::

## Deux chemins vers le même nombre {#S4}

:::definition id=def-fr titre="Fonds de roulement"
$$\begin{aligned}& \text{fonds de roulement} \\ & = \text{capitaux propres} + \text{emprunts} \\ & \quad - \text{immobilisations}.\end{aligned}$$
C'est l'argent patient qui reste pour l'activité, une fois payés les murs et les machines.
:::

:::propriete id=prop-tresorerie-nette titre="Le second chemin"
$$\begin{aligned}& \text{trésorerie nette} \\ & = \text{banque} - \text{découvert} \\ & = \text{fonds de roulement} - \text{BFR}.\end{aligned}$$
:::

:::demonstration de=prop-tresorerie-nette
**Idée.** Regrouper autrement les postes d'un bilan juste.

1. À gauche du bilan : immobilisations, stock, créances, banque. À droite : capitaux propres, emprunts, découvert, dettes d'exploitation. Les deux colonnes sont égales.
2. Mets d'un côté l'argent long moins les immobilisations : c'est le fonds de roulement. Mets de l'autre le stock et les créances moins les dettes d'exploitation : c'est le BFR.
3. Il reste la banque moins le découvert. Comme les colonnes sont égales, ce reste vaut exactement le fonds de roulement moins le BFR.
:::

:::exemple titre="Cadrelune fin 2025, par les deux chemins"
Exemple fictif, en k€ : capitaux propres $1\,378$, emprunts $800$, immobilisations $1\,140$, BFR $1\,098$, banque $20$, découvert $80$. La trésorerie nette est-elle la même par les deux chemins ?

--- solution ---

1. Par le compte : $20 - 80 = -60$.
2. Par le fonds de roulement : $1\,378 + 800 - 1\,140 = 1\,038$, puis $1\,038 - 1\,098 = -60$.
3. Les deux chemins se rejoignent. Le second explique le premier : l'argent long a grandi, mais moins vite que le besoin.
:::

:::definition id=def-dette-nette titre="Dette nette"
$$\begin{aligned}\text{dette nette} = {} & \text{emprunts} + \text{découvert} \\ & - \text{banque}.\end{aligned}$$
Divisée par la capacité d'autofinancement, elle donne un nombre d'**années** pour rembourser, si tout l'argent produit y passait. Divisée par l'EBE, elle donne un nombre de **fois**, qui sert à comparer des entreprises.
:::

Pour Cadrelune fin 2025 : $800 + 80 - 20 = 860$ k€ de dette nette. Avec $465$ k€ de capacité d'autofinancement, il faudrait $\dfrac{860}{465} \approx 1{,}85$ an ; rapportée à $600$ k€ d'EBE, la dette fait $1{,}43$ fois.

:::point id=P4 type=nombre reponse="-30" unite="k€"
Au bilan d'un imprimeur (exemple fictif, en k€) : immobilisations $540$, capitaux propres $410$, emprunts $230$, BFR $130$. Quelle est sa trésorerie nette, en k€ ? Écris un nombre négatif s'il est à découvert.
:::

## Comme en entretien {#S5}

Ces questions se règlent toutes de la même façon : suivre l'opération dans le résultat, puis sur le compte, puis dans le bilan, et vérifier que les deux colonnes montent d'autant.

:::exemple titre="Une vente à crédit de 10"
Une entreprise vend à crédit pour $10$ k€, sans aucun coût, et paie tout de suite $25$ % d'impôt. Que deviennent le résultat, la trésorerie et le bilan ?

--- solution ---

1. **Comment y penser.** La vente compte tout de suite, l'argent viendra plus tard, mais l'impôt est déjà payé.
2. Résultat : $10 - 2{,}5 = 7{,}5$. Trésorerie : $-2{,}5$.
3. Bilan : créances $+10$, banque $-2{,}5$, donc $+7{,}5$ à gauche ; capitaux propres $+7{,}5$ à droite.
4. **À voix haute.** « Le résultat gagne sept et demi et la trésorerie perd deux et demi, parce que l'on paie l'impôt d'un argent pas encore reçu. »
:::

:::exemple titre="Pourquoi Cadrelune est à découvert"
En 2025, Cadrelune (exemple fictif) gagne $285$ k€ et sa trésorerie nette perd $270$ k€. Où est passé l'argent ?

--- solution ---

1. **Comment y penser.** Partir du résultat et descendre, sans sauter de ligne.
2. $285 + 180 - 358 - 640 + 440 - 120 - 57 = -270$ k€.
3. **À voix haute.** « L'entreprise gagne de l'argent, mais son stock et ses clients en ont pris trois cent cinquante-huit mille euros, et l'entrepôt deux cent mille de plus que l'emprunt. Je commencerais par les délais des clients et le stock : dix jours de moins rendraient plus de cent quatre-vingt mille euros. »
:::

:::resume
- Le résultat compte ce qui est livré et consommé ; la trésorerie compte ce qui entre et ce qui sort.
- BFR = stock + créances − dettes fournisseurs − dettes fiscales et sociales. Quand il monte, il prend de l'argent.
- À délais constants, le BFR grandit comme les ventes : la croissance se finance avant de rapporter.
- Résultat + dotations − hausse du BFR − investissement + emprunts − remboursements − dividendes = variation de trésorerie.
- Trésorerie nette = fonds de roulement − BFR : le second chemin qui contrôle le premier.
- Dette nette = emprunts + découvert − banque ; en années avec la capacité d'autofinancement, en fois avec l'EBE.
:::

:::references
- [vernimmen] couvre : le BFR, le fonds de roulement, la trésorerie nette et la capacité d'autofinancement.
- [openstax-finance] couvre : le passage du résultat aux flux de trésorerie ; manuel gratuit, en anglais.
- [service-public-delais-paiement] couvre : les délais de paiement entre professionnels en France.
- [thermador-annuel-2025] couvre : les délais de stock et le BFR publiés par la société pour 2025.
:::
