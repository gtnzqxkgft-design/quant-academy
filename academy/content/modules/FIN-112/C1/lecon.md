## La société doit, pas toi {#S1}

:::presentation
Trois associés ouvrent une société un vendredi soir. Trois feuilles attendent leurs signatures : les statuts, une caution pour la banque, un contrat de décors. Chacune peut coûter beaucoup plus que l'argent mis sur la table. Ce chapitre apprend à dire, avant de signer, **qui devra payer, et combien au pire**.
:::

:::objectifs
- Calculer ce qu'un associé peut perdre, avec et sans caution.
- Choisir entre SARL, SAS et SA à partir de ce que le projet demande.
- Dire si une signature engage la société, et contre qui compte une limite de pouvoir.
- Trouver qui peut décider et qui peut bloquer un vote.
- Dire quand un dirigeant peut payer une partie des dettes.
:::

Ce cours apprend à calculer et à poser les bonnes questions ; il ne remplace ni un avocat ni un expert-comptable. Les sociétés et les personnes sont fictives. Les règles sont celles du droit français, vues en décembre 2026 : avant de t'en servir, vérifie-les dans le texte en vigueur.

Nora, Basile et toi ouvrez *Énigmarine*, des salles d'évasion dans un ancien hangar à bateaux. Capital : $40\,000$ €. Nora apporte $45$ %, Basile $30$ %, toi $25$ %, soit $10\,000$ €.

:::definition id=def-societe titre="Société, patrimoine, apport"
Une **société** est une personne aux yeux de la loi : elle possède, elle doit et elle signe en son nom. Son **patrimoine** réunit ses biens et ses dettes.

L'**apport** est ce qu'un associé promet à la société. Il reçoit en échange des **parts**. Dans une société à responsabilité limitée (en anglais, *limited liability*), sa perte s'arrête à cet apport.
:::

Texte : Code de commerce, article L. 223-1 pour la SARL, L. 227-1 pour la SAS, L. 225-1 pour la SA.

:::propriete id=prop-plancher titre="Ce que reçoit un associé à la fin"
La société vend ses biens $B$ et paie ses dettes $D$. Un associé qui détient la fraction $p$ des parts et qui a tout versé reçoit
$$p\,(B - D) \quad \text{si } B > D, \qquad 0 \quad \text{sinon.}$$
:::

:::demonstration de=prop-plancher
**Idée.** On suit l'argent, puis on demande qui doit ce qui manque.

Les créanciers passent avant les associés. Si $B > D$, ils sont tous payés et il reste $B - D$ à partager : l'associé en reçoit la fraction $p$.

Si $B \leq D$, tout part chez les créanciers. Il manque $D - B$, mais cette dette est celle de la société, qui n'a plus rien. L'associé avait déjà tenu sa promesse : on ne lui demande rien, et il ne reçoit rien.
:::

:::exemple titre="Promis et versé"
Tu as promis $25$ % d'un capital de $60\,000$ €, et versé un cinquième de ta promesse. La société ferme : elle doit $300\,000$ € et ne possède que $120\,000$ €. Que te réclame-t-on ?

--- solution ---
1. Ta promesse : $60\,000 \times 0{,}25 = 15\,000$ €. C'est ta limite.
2. Déjà versé : $15\,000 / 5 = 3\,000$ €.
3. On te réclame $15\,000 - 3\,000 = 12\,000$ €. Le trou de $180\,000$ € ne change rien à ce calcul.
:::

:::point id=P1 type=nombre reponse="12" unite="k€"
Une SARL ferme avec $90$ k€ (milliers d'euros) de biens pour $150$ k€ de dettes, toutes au même rang. Elle doit $20$ k€ à un fournisseur. Combien reçoit-il ?
:::

:::finance sans_donnees="exemple fictif : 25 % des parts, 300 k€ de dettes"
Trace ce que tu reçois en fonction de la valeur des biens : zéro jusqu'à $300$ k€, puis une droite qui monte. Cette ligne coudée est celle d'une option d'achat, un contrat des marchés. L'associé profite de la hausse et laisse aux créanciers le bas de la courbe. Voilà pourquoi une banque regarde de près une société qui possède à peine plus qu'elle ne doit : ses associés ont peu à perdre en pariant.
:::

## La feuille de la banque {#S2}

La banque connaît cette courbe. Avant de prêter, elle demande souvent à quelqu'un de rester derrière la société.

:::definition id=def-caution titre="Caution"
Une **caution** est une personne qui promet au créancier de payer si le débiteur ne paie pas. Son contrat s'appelle un cautionnement ; dans la vie courante, on dit aussi « signer une caution ».

- Caution **simple** : elle peut exiger que le créancier poursuive d'abord le débiteur.
- Caution **solidaire** : le créancier peut venir directement chez elle, et pour toute la somme garantie.
:::

Quand une personne physique, toi par exemple, signe une caution, elle écrit elle-même le montant maximal qu'elle promet, en lettres et en chiffres (Code civil, article 2297). La banque propose souvent le prêt entier, parfois plus, pour couvrir les intérêts. Ce nombre se discute : plus bas, c'est un **plafond**. Celle qui paie se retourne ensuite contre le débiteur (article 2308) et contre les autres cautions, chacune pour sa part (article 2312). Elle court alors le risque que ni l'un ni les autres ne puissent payer.

:::propriete id=prop-caution titre="La perte d'un associé qui s'est porté caution"
Tu as versé un apport $A$ et signé une caution solidaire pour tout un prêt $P$. La société ferme sans rien laisser aux associés, et la banque reçoit $r$. Avant tout recours, et sans compter les intérêts ni les frais, tu perds
$$A + (P - r).$$
Si la caution a un plafond, remplace $P - r$ par le plafond dès qu'il est plus petit.
:::

:::demonstration de=prop-caution
**Idée.** Deux poches, donc deux pertes à additionner.

Dans la société, tu perds $A$, puisqu'il ne reste rien après les dettes. En dehors, tu as promis de payer ce que la société ne rend pas à la banque : $P - r$. Un plafond limite cette promesse, sans toucher à l'apport.
:::

:::exemple titre="La feuille posée devant toi"
Apport de $10\,000$ €, prêt de $150\,000$ €. La société ferme avec $60\,000$ € pour $240\,000$ € de dettes, prêt compris, au même rang. Que perds-tu avec une caution solidaire pour tout le prêt, sans caution, et avec un plafond de $30\,000$ € ?

--- solution ---
1. La société paie un quart de chaque dette. La banque reçoit $150\,000 / 4 = 37\,500$ €.
2. Il lui manque $150\,000 - 37\,500 = 112\,500$ €.
3. Avec la caution : $10\,000 + 112\,500 = 122\,500$ €. Sans elle : $10\,000$ €.
4. Avec le plafond : $10\,000 + 30\,000 = 40\,000$ €.
:::

:::attention
« Nous sommes trois, je paierai le tiers » : non. Face à la banque, chaque caution solidaire répond de tout. Le partage se fait ensuite, entre vous, si les autres ont de quoi payer.
:::

:::point id=P2 type=nombre reponse="46" unite="k€"
Tu as mis $6$ k€ dans une SARL et signé une caution solidaire pour un prêt de $90$ k€, « dans la limite de $40$ k€, tout compris ». Elle ferme, la banque récupère $35$ k€, les associés rien. Combien perds-tu en tout ?
:::

## Trois façons de commander {#S3}

:::definition id=def-formes titre="SARL, SAS, SA"
- **SARL** (société à responsabilité limitée) : un gérant ; au moins un cinquième du capital en argent versé à la création ; la loi fixe l'essentiel des règles de vote.
- **SAS** (société par actions simplifiée) : un président ; au moins la moitié versée ; les associés écrivent librement la plupart de leurs règles.
- **SA** (société anonyme) : un conseil d'administration et un directeur général ; au moins la moitié versée ; capital d'au moins $37\,000$ € ; la loi fixe l'essentiel.

En SAS et en SA, les parts s'appellent des **actions**. L'associé d'une SA s'appelle un **actionnaire**. Une SA peut aussi s'organiser autrement, avec un directoire et un conseil de surveillance : on ne traite ici que le cas du conseil d'administration.
:::

Ces montants viennent des fiches de service-public.fr sur la SARL, la SAS et la SA, vues en décembre 2026. La liberté de la SAS a une limite : quand les associés votent, les statuts ne peuvent pas laisser passer une décision avec moins de la majorité des voix exprimées (Code de commerce, article L. 227-9 ; Cour de cassation, assemblée plénière, 15 novembre 2024, n° 23-16.670).

:::attention
Il existe une **société en nom collectif**. Ses associés répondent de toutes les dettes, chacun pour le tout, une fois que la société n'a pas répondu à une demande officielle (Code de commerce, article L. 221-1). « Société » ne veut donc pas dire « protégé ».
:::

:::point id=P3 type=nombre reponse="42000" unite="€"
Vous créez une SAS au capital de $84\,000$ €, tout en argent. Combien devez-vous verser, au minimum, à la création ?
:::

## Qui a le droit de signer ? {#S4}

Nora est gérante. Les statuts disent : « Au-delà de $30\,000$ €, la gérante demande l'accord des associés. » Elle signe seule un sous-marin de décor à $80\,000$ €. La société doit le payer en entier.

:::definition id=def-inopposable titre="Représenter, tiers, inopposable"
Le **dirigeant** représente la société : quand il signe en son nom, c'est elle qui s'engage. Un **tiers** est celui qui traite avec elle : client, banque, fournisseur.

Une règle **inopposable** à un tiers ne compte pas contre lui. Elle reste valable entre ceux qui l'ont écrite.
:::

Les limites écrites dans les statuts sont inopposables aux tiers : article L. 223-18 du Code de commerce pour la SARL, L. 227-6 pour la SAS, L. 225-56 pour la SA. Sans cette règle, il faudrait relire les statuts d'un client avant chaque vente.

:::exemple titre="Trois questions devant une signature"
Le directeur technique d'Énigmarine a un pouvoir écrit jusqu'à $5\,000$ €. Il montre ce papier à un vendeur, puis commande $12\,000$ € de miroirs. Énigmarine doit-elle payer ?

--- solution ---
1. **Au nom de qui ?** D'Énigmarine.
2. **D'où vient le pouvoir ?** D'un papier signé par la gérante, pas de la loi.
3. **Qui a posé la limite ?** Ce même papier, que le vendeur a lu. Il savait que le pouvoir s'arrêtait à $5\,000$ €. Énigmarine peut refuser (Code civil, article 1156).
:::

:::attention
Dans une SA à conseil d'administration, garantir la dette d'une autre société demande l'accord du conseil. C'est **la loi** qui le dit. Sans cet accord, la caution ne compte pas contre la SA, et c'est la banque qui perd (Code de commerce, article L. 225-35 ; Cour de cassation, chambre commerciale, 31 mars 2021, n° 19-13.974). N'étends pas cette règle à une SAS ou à une SARL.
:::

:::point id=P4 type=nombre reponse="26000" unite="€"
La gérante d'une SARL, limitée à $10\,000$ € par les statuts, commande seule un éclairage à $26\,000$ € pour la société. Combien le vendeur peut-il réclamer à la société ?
:::

## Voter, bloquer {#S5}

:::definition id=def-majorites titre="Les barres à franchir"
Dans une SARL créée après août 2005 :

- **approuver les comptes** demande plus de la moitié des parts ;
- **changer les statuts** demande au moins deux tiers des parts présentes ou représentées.

Dans une SA, changer les statuts demande deux tiers des **voix exprimées**, avec au moins un quart des actions présentes ou représentées à la première convocation. On suppose ici qu'une action donne une voix.

Une **minorité de blocage** est assez grande pour empêcher les autres d'atteindre les deux tiers.
:::

Textes : Code de commerce, articles L. 223-29 et L. 223-30 pour la SARL, L. 225-96 pour la SA. Trois précisions pour la SARL. Changer les statuts demande aussi une présence minimale : un quart des parts à la première convocation, un cinquième à la seconde. Si une première assemblée ne réunit pas assez de voix, les comptes peuvent être approuvés lors d'une seconde, à la majorité des votes, sauf si les statuts l'excluent. Enfin, aucune majorité ne peut obliger un associé à promettre plus qu'il n'a promis.

:::propriete id=prop-blocage titre="Bloquer, c'est dépasser le tiers"
Parmi $n$ voix comptées, un groupe est sûr de bloquer un changement des statuts si, et seulement si, il détient **plus** de $\frac{n}{3}$ voix.
:::

:::demonstration de=prop-blocage
**Idée.** On ne compte pas les « non » : on compte ce qu'ils laissent aux « oui ».

Le groupe a $v$ voix. Les autres en ont au plus $n - v$. Le changement échoue à coup sûr quand $n - v < \frac{2n}{3}$, c'est-à-dire quand $v > \frac{n}{3}$. Si $v \leq \frac{n}{3}$, les autres ont au moins deux tiers des voix : s'ils votent tous oui, le changement passe. Un tiers tout rond ne suffit donc pas.
:::

:::exemple titre="Qui bloque chez Énigmarine ?"
Nora $45$ %, Basile $30$ %, toi $25$ %, tous présents. Qui peut empêcher seul un changement des statuts ?

--- solution ---
1. Un tiers fait environ $33{,}3$ %.
2. Nora a $45$ % : elle bloque. Sans elle, il reste $30 + 25 = 55$ %.
3. Basile a $30$ %, toi $25$ % : ni l'un ni l'autre ne bloquez seul.
:::

:::point id=P5 type=nombre reponse="301" unite="parts"
Une SARL récente a $900$ parts, toutes présentes. Combien de parts faut-il, au moins, pour bloquer à coup sûr un changement des statuts ?
:::

## Quand le dirigeant paie aussi {#S6}

:::definition id=def-faute titre="Faute de gestion"
Quand une société est en **liquidation**, elle s'arrête et l'on vend ses biens. S'il manque de l'argent, un juge peut en mettre **tout ou partie** à la charge du dirigeant si :

- il a commis une **faute de gestion** ;
- cette faute a **contribué** au manque.

Une simple négligence ne suffit pas. Le montant ne dépasse pas le manque.
:::

Texte : Code de commerce, article L. 651-2. Un pari raisonnable qui échoue n'est pas une faute : on juge la décision avec ce que le dirigeant savait ce jour-là.

:::exemple titre="Un plafond, pas une addition"
Une société liquidée doit $300$ k€ et possède $120$ k€. Le juge retient une faute qui a creusé le manque et en met $40$ % à la charge du gérant. Combien paie-t-il ?

--- solution ---
1. Le manque : $300 - 120 = 180$ k€. C'est le plafond.
2. La part décidée : $180 \times 0{,}4 = 72$ k€.
3. Les autres $108$ k€ restent perdus pour les créanciers.
:::

:::point id=P6 type=nombre reponse="135" unite="k€"
Une SARL liquidée possède $75$ k€ et doit $210$ k€. Le juge retient une faute de gestion qui a creusé le manque. Combien peut-il mettre à la charge du gérant, au plus ?
:::

## Comme en entretien {#S7}

Devant une question de ce genre, trois phrases dans l'ordre : **qui** doit, **jusqu'à combien**, et **quelle signature** changerait la réponse. Tu peux maintenant écrire la première pièce de ton dossier d'entreprise : sa forme, qui signe pour elle, qui peut bloquer, et ce que chacun perd au pire.

:::resume
- La société doit ses dettes. Sans autre signature, l'associé d'une SARL, d'une SAS ou d'une SA perd au plus l'apport qu'il a **promis**, versé ou non.
- Une caution solidaire ajoute à cette perte tout ce qui manque à la banque, jusqu'au montant écrit sur la feuille.
- SARL : un cinquième versé, un gérant. SAS : la moitié, un président, des règles sur mesure. SA : la moitié, $37\,000$ € au moins, un conseil. En nom collectif, chaque associé répond de tout.
- Une limite écrite dans les statuts compte entre associés, pas contre un tiers. Une limite posée par la loi, comme l'accord du conseil avant la caution d'une SA, compte aussi contre lui.
- Changer les statuts : deux tiers. Bloquer : plus d'un tiers. Demande à chaque fois « deux tiers de quoi ? »
- Le dirigeant paie si une faute de gestion a creusé le manque, et pas plus que ce manque.
:::

:::references
- [vernimmen] couvre : le financement de l'entreprise par ses associés et par ses prêteurs. Les règles de droit de ce chapitre n'y sont pas à chercher : elles se lisent dans le Code de commerce et le Code civil, article par article, sur le site public Légifrance.
:::
