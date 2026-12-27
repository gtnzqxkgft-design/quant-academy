## Deux questions, deux colonnes {#S1}

:::presentation
Prêter, livrer à crédit, acheter un entrepôt, reprendre un atelier : chacune de ces décisions commence par la même question. Que possède cette entreprise, et avec l'argent de qui ? La réponse tient en deux colonnes, le bilan. Ce chapitre t'apprend à le lire comme un prêteur : ranger un élément au bon endroit, retrouver une ligne qui manque, suivre une opération et reconstituer un emprunt que personne ne t'a signalé. Tu ne tiendras aucune écriture. Un comptable le fait ; toi, tu lis ce qu'il en reste, et tu décides.
:::

:::objectifs
- Ranger un élément à l'actif ou au passif, et distinguer ce qui reste (immobilisations) de ce qui tourne (stock, créances, banque).
- Trouver un poste manquant avec l'égalité actif = capitaux propres + dettes.
- Dire ce qui revient aux propriétaires, et ne pas le confondre avec l'argent disponible.
- Suivre une opération : quels postes bougent, de combien, dans quel sens.
- Retrouver, avec deux bilans, l'argent emprunté et la part d'un achat payée par la banque.
:::

Cadrelune, grossiste en pièces et outillage de vélo, nous suit dans tout le module. C'est un exemple fictif, comme toutes les entreprises de ce chapitre. Les comptes sont en milliers d'euros, notés k€ : $680$ k€ font $680\,000$ €.

:::definition id=def-bilan titre="Bilan, actif, passif"
Le **bilan** est une photo prise à une date. À gauche, l'**actif** : ce que l'entreprise possède et sait chiffrer. À droite, le **passif** : d'où vient l'argent qui l'a payé. Une partie vient des propriétaires, ce sont les **capitaux propres** ; l'autre vient de gens qu'il faudra payer, ce sont les **dettes**.
:::

Attention au mot passif : dans la langue courante, on dit « avoir un passif » pour « avoir des dettes ». Au bilan, le passif est toute la colonne de droite, capitaux propres compris.

:::definition id=def-postes titre="Les familles de postes"
À l'actif :

- une **immobilisation** sert plusieurs années : bâtiment, machine, véhicule, logiciel ;
- le reste **tourne** et redevient de l'argent en quelques mois : le **stock**, acheté pour être revendu ou consommé, puis les **créances clients**, ce que les clients doivent encore, puis la **banque**.

Au passif :

- les **capitaux propres** : le capital versé par les propriétaires, les **réserves** (les bénéfices passés laissés dans l'entreprise) et le résultat de l'année ;
- les **dettes financières** : emprunts et découverts, envers une banque, avec un intérêt ;
- les **dettes d'exploitation**, nées du travail de tous les jours : fournisseurs, salaires, cotisations, taxes.
:::

Voici le bilan de Cadrelune au 31 décembre 2024.

| Actif (k€) | | Passif (k€) | |
|---|--:|---|--:|
| Immobilisations | $680$ | Capitaux propres | $1\,150$ |
| Stock | $700$ | Emprunts | $480$ |
| Créances clients | $840$ | Dettes fournisseurs | $620$ |
| Banque | $210$ | Dettes fiscales et sociales | $180$ |
| **Total** | $2\,430$ | **Total** | $2\,430$ |

Tout ce qui compte pour l'entreprise n'est pas au bilan. Les salariés n'y sont pas : ils n'appartiennent à personne. Une réputation gagnée soi-même non plus : personne ne sait la chiffrer. Un bien loué n'y figure pas dans les comptes d'une société française prise seule ; seul son loyer se verra, dans les charges.

:::attention
Une créance et une dette sont les deux bouts de la même facture. Un atelier qui a reçu $4\,000$ € de pièces sans payer a une **dette** ; le grossiste qui les a livrées a une **créance**. Demande-toi toujours qui doit, et à qui.
:::

:::finance sans_donnees="exemple fictif : un dépôt de 1 500 € vu du bilan d'une banque"
Une banque a un bilan, elle aussi, et il se lit dans le même sens. Le prêt qu'elle accorde est à son actif, car quelqu'un lui doit de l'argent. Le dépôt d'un client est à son passif : si tu déposes $1\,500$ €, elle te les doit. En entretien, « où se trouve un dépôt au bilan d'une banque ? » sert à voir si l'on raisonne ou si l'on récite.
:::

:::point id=P1 type=nombre reponse="50" unite="k€"
Un club de sport (exemple fictif, en k€) possède un minibus, $24$, du matériel, $11$, et $9$ en banque. Ses membres lui doivent encore $6$ de cotisations. Il doit $14$ à sa banque. Quel est le total de son actif, en k€ ?
:::

## Le poste qui manque {#S2}

:::propriete id=prop-egalite titre="L'égalité du bilan"
À toute date, $\text{actif} = \text{capitaux propres} + \text{dettes}$.
:::

:::demonstration de=prop-egalite
**Idée.** Les deux colonnes décrivent le même argent, une fois par ce qu'il est devenu, une fois par celui qui l'a apporté.

1. Tout ce que l'entreprise possède a été payé avec de l'argent venu de quelque part.
2. Cet argent est soit dû à quelqu'un, soit non. La part due forme les dettes.
3. On appelle capitaux propres le reste : $\text{capitaux propres} = \text{actif} - \text{dettes}$. On ajoute les dettes des deux côtés, et l'égalité est là.
:::

Avec trois nombres et une égalité, il suffit d'en connaître deux. C'est le premier contrôle de quelqu'un qui reçoit un dossier : additionner les deux colonnes avant de croire quoi que ce soit.

:::exemple titre="Un stock illisible"
Un magasin de skis (exemple fictif, en k€) a un agencement de $84$, $16$ en banque et un stock illisible. En face : capitaux propres $75$, emprunt $50$, fournisseurs $43$. Que vaut le stock ?

--- solution ---

1. La colonne complète est celle de droite : $75 + 50 + 43 = 168$.
2. L'actif vaut donc aussi $168$.
3. On retire ce que l'on connaît : $168 - 84 - 16 = 68$ k€ de stock.
:::

:::propriete id=prop-variation titre="Ce qui fait bouger les capitaux propres"
D'une fin d'année à la suivante,
$$\begin{aligned}\text{arrivée} = {} & \text{départ} + \text{résultat} \\ & - \text{dividendes} + \text{apports}.\end{aligned}$$
Le **résultat** est le bénéfice, ou la perte si le nombre est négatif ; les **dividendes** sont l'argent versé aux propriétaires ; un **apport** est l'argent qu'ils ajoutent.
:::

:::demonstration de=prop-variation
**Idée.** Chercher ce qui change « actif moins dettes ».

1. Emprunter, rembourser, acheter ou encaisser une facture : deux postes bougent et l'écart entre l'actif et les dettes reste le même (section suivante).
2. Gagner de l'argent fait monter l'actif sans dette nouvelle : l'écart grandit du résultat.
3. Verser un dividende fait sortir de l'argent sans effacer de dette : l'écart diminue. Un apport fait l'inverse.
4. Le résultat est donc égal à la variation des capitaux propres, dividendes remis et apports retirés.
:::

Pour Cadrelune en 2025 : $1\,150 + 285 - 57 = 1\,378$ k€. Le bénéfice de $285$ est resté dans l'entreprise, sauf $57$ de dividendes.

:::attention
Les capitaux propres ne sont pas de l'argent disponible. Fin 2025, Cadrelune a $1\,378$ k€ de capitaux propres et $20$ k€ en banque : l'argent des propriétaires est dans l'entrepôt, le stock et les créances.
:::

Les capitaux propres sont un matelas. Une société possède $800$ k€, dont $400$ de stock, et doit $640$ (exemple fictif) : il reste $160$ aux propriétaires. Si $40$ % du stock ne vaut plus rien, ces $160$ disparaissent. Au-delà, les capitaux propres deviennent **négatifs** : l'entreprise doit plus qu'elle ne possède, et ce sont ses créanciers qui perdent.

:::point id=P2 type=nombre reponse="35" unite="k€"
Une auto-école (exemple fictif) possède en tout $96$ k€. Elle doit $41$ k€ à sa banque, $8$ k€ à ses fournisseurs et $12$ k€ de taxes et de cotisations. Que valent ses capitaux propres, en k€ ?
:::

## Une opération bouge deux postes {#S3}

:::propriete id=prop-quatre-cas titre="Les quatre cas"
Une opération touche toujours deux postes au moins.

- **Deux postes d'actif** : un échange. Payer une machine comptant, encaisser une facture. Le total ne change pas.
- **Deux postes de passif** : une dette en remplace une autre. Le total ne change pas.
- **Un poste de chaque côté, en hausse** : emprunter, acheter à crédit. Les deux colonnes montent.
- **Un poste de chaque côté, en baisse** : rembourser, payer un fournisseur. Les deux colonnes baissent.
:::

:::demonstration de=prop-quatre-cas
**Idée.** Partir d'un bilan juste et déplacer une même somme sur deux postes. Exemple fictif, en k€ : actif $500$, capitaux propres $300$, dettes $200$ ; une opération de $40$.

1. Deux postes du même côté : l'un prend la somme, l'autre la perd. Le total de cette colonne ne change pas, l'autre colonne n'a pas bougé.
2. Un poste de chaque côté en hausse : les deux totaux montent d'autant, $540 = 300 + 240$.
3. Un poste de chaque côté en baisse : les deux totaux baissent d'autant, $460 = 300 + 160$.
4. Dans les quatre cas, l'égalité reste vraie. On peut donc la vérifier après chaque opération, sans tenir de journal.
:::

:::exemple titre="Un mois chez un menuisier"
Le bilan d'un menuisier (exemple fictif) totalise $240$ k€. Il emprunte $60$, achète une raboteuse $35$ payée avec le compte, reçoit $14$ de bois à payer plus tard et rembourse $9$. Quel est le nouveau total, en k€ ?

--- solution ---

1. Emprunt : la banque et la dette montent, $+60$.
2. Raboteuse : la banque perd ce que gagnent les immobilisations, $0$.
3. Bois à crédit : le stock et la dette montent, $+14$.
4. Remboursement : la banque et la dette baissent, $-9$.
5. Total : $240 + 60 + 14 - 9 = 305$ k€.
:::

Une opération courante, elle, enrichit les propriétaires : vendre plus cher que ce que l'on a payé. Un magasin (exemple fictif) vend comptant $8$ k€ des pièces achetées $5$ k€. La banque prend $8$, le stock perd $5$ : l'actif gagne $3$. Personne ne les a prêtés, ils vont donc aux capitaux propres. C'est le bénéfice, et le chapitre suivant montre comment il se calcule sur une année entière.

:::attention
Un emprunt n'enrichit pas. Le jour où la banque verse $200$ k€, l'actif monte de $200$ et les dettes aussi. L'entreprise est plus grosse, pas plus riche.
:::

:::point id=P3 type=nombre reponse="334" unite="k€"
Le bilan d'un garage (exemple fictif) totalise $310$ k€. Il achète un pont élévateur $40$ k€ : $16$ payés tout de suite avec l'argent du compte, le reste emprunté. Quel est le nouveau total, en k€ ?
:::

## Avec quel argent ? {#S4}

Un bilan est une photo. Deux bilans montrent le départ et l'arrivée, jamais le film. Entre les deux, un poste a pu monter et descendre.

:::propriete id=prop-emprunt titre="L'emprunt caché"
D'un bilan à l'autre, pour le poste « emprunts »,
$$\begin{aligned}& \text{emprunt nouveau} \\ & = \text{variation du poste} \\ & \quad + \text{remboursements}.\end{aligned}$$
:::

:::demonstration de=prop-emprunt
**Idée.** Deux mouvements seulement touchent ce poste.

1. Un emprunt nouveau le fait monter, un remboursement le fait baisser : $\text{arrivée} = \text{départ} + \text{emprunt nouveau} - \text{remboursements}$.
2. On isole l'emprunt nouveau : $\text{emprunt nouveau} = (\text{arrivée} - \text{départ}) + \text{remboursements}$.
:::

:::exemple titre="Qui a payé la machine ?"
Une scierie (exemple fictif, en k€) achète une machine à $200$. Ses emprunts passent de $120$ à $200$ et elle a remboursé $30$ dans l'année. Quelle part la banque a-t-elle payée ?

--- solution ---

1. Variation des emprunts : $200 - 120 = 80$.
2. Emprunt neuf : $80 + 30 = 110$.
3. Part de la banque : $\dfrac{110}{200} = 55$ % du prix.
4. Les $90$ restants sont sortis du compte de la scierie.
:::

La même idée vaut pour tous les postes. Les immobilisations montent avec les achats et baissent avec l'usure, que le bilan enlève chaque année sous le nom de **dotation**. Pour retrouver un investissement, on ajoute donc la dotation à la hausse visible du poste.

Toutes les sources d'argent n'ont pas la même patience. Des cotisations se paient sous quelques jours, une facture sous quelques semaines, un emprunt sur des années. Le capital, lui, n'a pas de date de remboursement. D'où une règle de prudence : ce qui servira longtemps se paie avec de l'argent qui reste longtemps. Un entrepôt payé avec un découvert, c'est un entrepôt qu'il faudra peut-être vendre dans trois mois.

:::point id=P4 type=nombre reponse="155" unite="k€"
Au bilan d'un transporteur (exemple fictif), les emprunts passent de $420$ à $510$ k€ en un an. Il a remboursé $65$ k€ pendant l'année. Combien a-t-il emprunté de neuf, en k€ ?
:::

## Comme en entretien {#S5}

Une bonne réponse a trois temps : l'idée, le calcul, puis deux phrases que l'on peut dire à voix haute.

:::exemple titre="La limite de la banque"
En 2025, Cadrelune (exemple fictif) achète son entrepôt $640\,000$ €. Sa banque ne prête jamais plus de $70$ % du prix. Au bilan, les emprunts passent de $480\,000$ à $800\,000$ €, et $120\,000$ € ont été remboursés dans l'année. La limite est-elle respectée ?

--- solution ---

1. **Comment y penser.** La hausse de $320\,000$ € est ce qui reste après les remboursements.
2. Emprunt neuf : $320\,000 + 120\,000 = 440\,000$ €.
3. Limite : $0{,}7 \times 640\,000 = 448\,000$ €. Le prêt représente $68{,}75$ % du prix.
4. **À voix haute.** « La banque a prêté quatre cent quarante mille euros, juste sous sa limite. La hausse des emprunts ne montre que trois cent vingt mille, parce que des remboursements ont eu lieu la même année. »
:::

:::exemple titre="Le résultat que personne ne donne"
En un an, les capitaux propres d'une société (exemple fictif) passent de $500$ à $560$ k€. Elle a versé $30$ k€ de dividendes et reçu $50$ k€ d'apports. Quel est son résultat ?

--- solution ---

1. **Comment y penser.** Trois mouvements touchent les capitaux propres ; on en connaît deux.
2. $560 = 500 + R - 30 + 50$, donc $R = 40$ k€.
3. **À voix haute.** « Les capitaux propres ont pris soixante mille euros, mais l'entreprise n'en a gagné que quarante : le reste vient des associés, une fois les dividendes déduits. »
:::

:::resume
- À gauche, ce que l'entreprise possède ; à droite, d'où vient l'argent. $\text{Actif} = \text{capitaux propres} + \text{dettes}$, à toute date.
- Une immobilisation reste, le stock et les créances tournent. Une créance m'appartient, une dette est à rendre.
- Les capitaux propres disent ce qui revient aux propriétaires, pas ce qu'il y a sur le compte. Ils encaissent les pertes en premier.
- Une opération bouge deux postes au moins. Emprunter grossit l'entreprise sans l'enrichir ; vendre avec un bénéfice l'enrichit.
- Une variation cache deux mouvements : emprunt nouveau = variation + remboursements.
- Ce qui sert longtemps se paie avec de l'argent qui reste longtemps.
:::

:::references
- [vernimmen] couvre : le bilan et les capitaux propres dans la présentation française, lus par un financier.
- [openstax-finance] couvre : le bilan et ses liens avec le compte de résultat ; manuel gratuit, en anglais.
- [damodaran-comptabilite] couvre : une lecture des comptes du point de vue de celui qui décide, pas de celui qui les tient ; en anglais.
:::
