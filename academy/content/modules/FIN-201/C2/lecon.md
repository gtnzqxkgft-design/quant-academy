## Deux jumelles, une seule verse {#S1}

:::presentation
Deux sociétés ont les mêmes ventes, la même marge et la même croissance. L'une pourra verser près de dix millions l'an prochain ; l'autre en demandera quatre. Le compte de résultat ne le dit pas. Ce chapitre apprend à trouver l'argent que l'activité laisse vraiment à ceux qui l'ont financée : à partir des comptes d'une année passée, puis pour les années à venir. C'est la matière première de toute valorisation.
:::

:::objectifs
- Passer du REX, ou de l'EBITDA, au flux disponible pour l'entreprise.
- Donner le bon signe à la variation du BFR, même quand le BFR est négatif.
- Calculer l'impôt comme si la société n'avait pas de dette, et dire pourquoi.
- Retrouver le même flux depuis le tableau des flux.
- Prévoir des flux à partir d'une croissance, d'une marge et d'une intensité capitalistique.
- Calculer la croissance qu'une activité peut payer seule.
:::

Conventions du chapitre. Les montants sont en millions d'euros, au dixième. Le taux d'impôt, noté $\tau$, est de $25$ %, et l'impôt est payé l'année du résultat. L'**EBITDA** est ce qui reste des ventes après les charges de l'activité, avant l'usure des machines. Le **REX**, résultat d'exploitation, est l'EBITDA moins les dotations aux amortissements.

:::definition id=def-flux titre="Le flux disponible pour l'entreprise"
L'argent que l'activité d'une année laisse à **tous** ses financeurs, banques et actionnaires (*free cash flow to the firm*) :

$$F = REX(1 - \tau) + DA - I - \Delta BFR$$

$DA$ : dotations aux amortissements. $I$ : investissements. $\Delta BFR$ : BFR de fin d'année moins BFR de début d'année.
:::

Chaque terme a sa raison. L'État passe d'abord, et taxe un bénéfice calculé après l'usure. Cette usure n'est versée à personne : on la remet. Les machines achetées et la hausse du BFR, elles, ont bien pris de l'argent. Les intérêts et les dividendes ne sont pas dans la formule : ce sont eux que le flux sert à payer.

:::exemple titre="Le fabricant de trampolines"
Exemple fictif, en M€. EBITDA $40$, dotations $10$, machines $15$, hausse du BFR $8$. Ni dette, ni dividende. De combien la caisse grossit-elle ?

--- solution ---

1. REX : $40 - 10 = 30$. Après impôt : $30 \times 0{,}75 = 22{,}5$.
2. On remet l'usure : $22{,}5 + 10 = 32{,}5$.
3. On retire machines et BFR : $32{,}5 - 15 - 8 = 9{,}5$ M€.
:::

:::attention
On remet la dotation quand on part du **REX**. Quand on part de l'**EBITDA**, on n'y touche pas : elle n'y a jamais été retirée. Elle ne sert alors qu'à calculer l'impôt.
:::

:::point id=P1 type=nombre reponse="23" unite="M€"
Exemple fictif, en M€. REX $44$, dotations $11$, investissements $15$. Le BFR a augmenté de $6$. Impôt : $25$ %. Quel est le flux disponible pour l'entreprise, en M€ ?
:::

## Qui avance l'argent à qui ? {#S2}

Le BFR mesure l'argent que l'activité immobilise : des stocks payés, des factures que les clients n'ont pas encore réglées, moins ce que l'on doit aux fournisseurs et ce que les clients ont payé d'avance.

:::definition id=def-bfr titre="La variation du BFR"
$\Delta BFR$ = BFR à la fin de l'année $-$ BFR au début de l'année. Le flux la **retranche**.

- BFR qui monte : l'activité retient plus d'argent, le flux baisse.
- BFR qui descend : elle en rend, le flux monte.
:::

Un BFR peut être négatif : clients et fournisseurs avancent alors plus d'argent que l'activité n'en retient. S'il passe de $-25$ à $-30$, sa variation vaut $-5$, et retrancher $-5$ ajoute $5$. Une telle activité encaisse en grandissant.

:::exemple titre="Piolane et Sentivelle"
Exemple fictif, en M€. En un an, le BFR de Piolane, qui coud des tentes, passe de $44$ à $52{,}8$. Celui de Sentivelle, qui vend des abonnements payés d'avance, passe de $-25$ à $-30$. Quel effet sur chaque flux ?

--- solution ---

1. Piolane : $\Delta BFR = +8{,}8$. Effet sur le flux : $-8{,}8$ M€.
2. Sentivelle : $\Delta BFR = -30 - (-25) = -5$. Effet sur le flux : $+5$ M€.
:::

:::attention
Un flux qui monte n'annonce pas forcément une activité qui va mieux. Quand les ventes reculent, les stocks se vident et rendent leur argent, une seule fois.
:::

:::point id=P2 type=nombre reponse="22" unite="M€"
Exemple fictif, en M€. REX après impôt $18$, dotations $7$, investissements $9$. Le BFR passe de $-15$ à $-21$. Quel est le flux disponible pour l'entreprise, en M€ ?
:::

## Une banque entre dans l'histoire {#S3}

Deux usines identiques ont chacune $60$ M€ de REX. L'une n'a pas de dette et paie $15$ M€ d'impôt. L'autre paie $6$ M€ d'intérêts, donc $0{,}25 \times 54 = 13{,}5$ M€ d'impôt. L'écart de $1{,}5$ M€ vient de la dette, pas de l'usine. Or le flux doit mesurer l'usine.

:::definition id=def-impot titre="Le REX après impôt"
Dans le flux pour l'entreprise, l'impôt est celui d'une société **sans dette** : $\tau \times REX$. Le REX après impôt vaut donc $REX(1 - \tau)$, et non $REX$ moins l'impôt payé.
:::

L'**économie d'impôt** des intérêts existe bel et bien. Elle est comptée dans le taux d'actualisation, au chapitre suivant. L'écrire aussi dans le flux la compterait deux fois.

:::exemple titre="Astrévane, l'année écoulée"
Exemple fictif, en M€. REX $60$, intérêts $6$, impôt payé $13{,}5$, dotations $25$, investissements $35$. BFR : $66$ au début, $75$ à la fin.

--- solution ---

1. REX après impôt : $60 \times 0{,}75 = 45$.
2. Hausse du BFR : $75 - 66 = 9$.
3. Flux : $45 + 25 - 35 - 9 = 26{,}0$ M€.
:::

:::point id=P3 type=nombre reponse="18" unite="M€"
Exemple fictif, en M€. REX $36$, intérêts $8$, impôt payé $7$. Dotations $10$, investissements $14$, hausse du BFR $5$. Impôt : $25$ %. Quel est le flux disponible pour l'entreprise, en M€ ?
:::

Beaucoup de rapports annuels publient un « flux disponible » qui part du flux d'exploitation et retire les investissements. Si les intérêts sont déjà dans ce flux d'exploitation, ce nombre est ce qui reste **après** la banque. Pour revenir au flux pour l'entreprise, on remet les intérêts, diminués de l'impôt qu'ils ont évité.

:::propriete id=prop-deux-chemins titre="Deux chemins, un seul flux"
Notons $E$ le flux d'exploitation et $J$ les intérêts. Si $E$ est calculé après paiement des intérêts, et si l'impôt porte sur le REX moins les intérêts :

$$F = E - I + J(1 - \tau)$$
:::

:::demonstration de=prop-deux-chemins
Le résultat net vaut $(REX - J)(1 - \tau)$, c'est-à-dire $REX(1 - \tau) - J(1 - \tau)$.

Le flux d'exploitation est ce résultat, plus les dotations, moins la hausse du BFR. Ajoutons-lui $J(1 - \tau)$ : les deux termes en $J$ s'annulent, et $E + J(1 - \tau)$ vaut $REX(1 - \tau) + DA - \Delta BFR$.

On retire $I$ des deux côtés : à droite, on lit la définition de $F$.
:::

Pour Astrévane : $56{,}5 - 35 + 6 \times 0{,}75 = 26{,}0$ M€. Même nombre, autre chemin.

:::attention
Certaines sociétés rangent les intérêts payés dans les flux de **financement**. Le flux d'exploitation ne les a alors pas retirés : on ne les remet pas. On enlève seulement l'économie d'impôt, $\tau \times$ intérêts, car l'impôt payé en a profité. Avant toute recette, on cherche où sont les intérêts.
:::

:::point id=P4 type=nombre reponse="32" unite="M€"
Exemple fictif, en M€. Flux d'exploitation $64$, après paiement de $12$ d'intérêts. Achats d'immobilisations : $41$. Impôt : $25$ %. Quel est le flux disponible pour l'entreprise, en M€ ?
:::

## Prévoir sans se contredire {#S4}

:::definition id=def-hypotheses titre="Les trois hypothèses d'une prévision"
- **Croissance** des ventes : elle donne les ventes de chaque année.
- **Marge** : le REX en part des ventes.
- **Intensité capitalistique** : les investissements et le BFR qu'il faut pour un euro de ventes.
:::

Tout part des ventes. Le REX, les dotations et les investissements suivent les ventes de l'année. Le BFR aussi, mais le flux ne paie que sa **hausse** : la part du BFR multipliée par les ventes **en plus**.

:::exemple titre="Astrévane, trois années"
Exemple fictif, en M€. Ventes de $500$, puis $+20$ %, $+10$ %, $+5$ %. En part des ventes : REX $12$ %, dotations $5$ %, investissements $6$ %, BFR $15$ %.

--- solution ---

Avant le BFR, il reste $12 \times 0{,}75 + 5 - 6 = 8$ % des ventes.

1. Ventes $600$ : $48 - 0{,}15 \times 100 = 33{,}0$.
2. Ventes $660$ : $52{,}8 - 0{,}15 \times 60 = 43{,}8$.
3. Ventes $693$ : $55{,}44 - 0{,}15 \times 33 = 50{,}5$.

La croissance ralentit et le flux monte : il y a moins de BFR nouveau à payer.
:::

:::methode titre="Relire une prévision"
- Une ligne figée alors que les ventes montent : qui l'explique ?
- Des investissements égaux aux dotations et des ventes qui grandissent sans fin : l'usine ne suit pas.
- Un gain de BFR compté chaque année : un niveau ne change qu'une fois.
- Un flux prolongé par un taux de croissance : la hausse du BFR, elle, ne suit pas ce taux.
:::

:::point id=P5 type=nombre reponse="5.1" tolerance="0.05" unite="M€"
Exemple fictif. Les ventes passent de $250$ à $280$ M€. En part des ventes : REX $10$ %, dotations $4$ %, investissements $7$ %, BFR $25$ %. Impôt : $25$ %. Quel est le flux disponible pour l'entreprise cette année-là, en M€, au dixième ?
:::

## Samedi, chez le notaire {#S5}

Piolane et Sentivelle vendent chacune pour $100$ M€ et prévoient $+20$ %. Après impôt, dotations et investissements, il reste à chacune $4$ % des ventes, soit $4{,}8$ M€. Le BFR de Piolane vaut $44$ % des ventes : sa hausse prend $8{,}8$ M€, et le flux tombe à $-4{,}0$. Celui de Sentivelle vaut $-25$ % : il apporte $5{,}0$ M€, et le flux monte à $9{,}8$.

À croissance nulle, les deux verseraient $4$ M€. Et si les ventes reculaient de $10$ %, Piolane verserait $8{,}0$ M€ contre $1{,}1$ pour Sentivelle : le BFR joue alors dans l'autre sens.

:::propriete id=prop-autofinance titre="La croissance que l'activité paie seule"
Une société garde $m > 0$ € pour $100$ € de ventes, après impôt, dotations et investissements. Son BFR vaut $b$ € pour $100$ € de ventes. Ces parts ne changent pas. Si $b > m$, son flux est nul pour une croissance des ventes égale à

$$g = \frac{m}{b - m}$$

Au-delà, il lui faut un emprunt ou un apport. Si $b \leq m$, en particulier si le BFR est négatif, une croissance positive ne rend pas le flux négatif.
:::

:::demonstration de=prop-autofinance
Partons de $100$ € de ventes, et ajoutons-en $x$. Il reste $\dfrac{m}{100}(100 + x)$. La hausse du BFR prend $\dfrac{b}{100}x$. Le flux vaut donc

$$\frac{m(100 + x) - bx}{100} = m - \frac{(b - m)x}{100}$$

Si $b > m$, il est nul pour $x = \dfrac{100m}{b - m}$ : c'est $\dfrac{m}{b - m}$ en part des ventes. Si $b \leq m$, le terme en $x$ ne retire rien, et le flux reste au moins égal à $m$.
:::

Pour Piolane : $\dfrac{4}{44 - 4} = 10$ %.

Un flux négatif n'est pas un verdict. C'est une mise : elle se juge à ce qu'elle rapportera, comparé à un placement de même risque.

:::point id=P6 type=nombre reponse="12.5" tolerance="0.05" unite="%"
Exemple fictif. Après impôt, dotations et investissements, une société garde $5$ % de ses ventes. Son BFR vaut $45$ % des ventes. Quelle croissance des ventes peut-elle payer seule, en % ?
:::

:::finance faits="thermador_ca_2025_keur,thermador_bfr_2025_pct_ca,thermador_resultat_net_2025_keur"
Thermador Groupe distribue du matériel pour le bâtiment. En 2025 : $501\,744$ k€ de ventes, un BFR d'exploitation de $39{,}8$ % des ventes, un résultat net part du groupe de $44\,056$ k€. À part constante, $10$ % de ventes en plus demanderaient $20{,}0$ M€ de BFR, soit $45$ % de ce résultat net. C'est un calcul de lecture, pas une prévision.
:::

## Comme en entretien {#S6}

Avant de calculer, deux questions : « de quelle ligne est-ce que je pars ? » et « qui n'a pas encore été payé ? »

:::exemple titre="Un délai de plus chez les fournisseurs"
Exemple fictif. Une société achète pour $180$ M€ par an, régulièrement. Elle paiera ses fournisseurs un mois plus tard. Que devient son flux ?

--- solution ---

1. **Comment y penser.** La dette fournisseurs monte d'un mois d'achats : $180 \div 12 = 15$ M€. L'année suivante, elle reste à ce niveau : plus d'effet.
2. **Comment le dire.** « Le flux gagne quinze millions une seule fois. Je ne prolonge pas ce gain dans mes prévisions. »
:::

:::resume
- $F = REX(1 - \tau) + DA - I - \Delta BFR$ : ce que l'activité laisse aux banques et aux actionnaires.
- Depuis l'EBITDA, on ne remet pas la dotation.
- Un BFR négatif qui se creuse apporte de l'argent.
- L'impôt du flux ignore la dette ; son avantage est compté dans le taux.
- Depuis le flux d'exploitation après intérêts : on retire $I$, on remet les intérêts après impôt.
- Prévoir : les parts suivent les ventes, le BFR ne compte que les ventes en plus.
- Croissance payée seule : $m / (b - m)$, quand $b$ dépasse $m$.
:::

:::references
- [vernimmen] couvre : les flux de trésorerie disponibles et leur usage dans la valorisation, présentation française.
- [bma-corporate-finance] couvre : le flux disponible d'une entreprise et sa prévision, en anglais.
- [thermador-annuel-2025] couvre : les ventes, le BFR d'exploitation et le résultat net de Thermador Groupe en 2025.
:::
