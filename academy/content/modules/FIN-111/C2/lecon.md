## Une nuit de grêle {#S1}

:::presentation
Un taux d'intérêt ressemble à un prix affiché en vitrine. C'est en réalité un devis : il paie ceux qui ont apporté l'argent, ceux qui ont visité le champ, et la récolte que la grêle détruira chez quelqu'un d'autre. Ce chapitre t'apprend à écrire ce devis ligne par ligne, à trouver le taux qui le couvre exactement, et à voir pourquoi un taux plus haut peut faire perdre de l'argent.
:::

:::objectifs
- Dire ce que coûte aujourd'hui l'argent que l'on prête, sans se tromper de prix.
- Compter l'argent des propriétaires dans le coût d'un crédit.
- Calculer une perte attendue, y compris quand le montant dû va changer.
- Séparer la perte moyenne et la mauvaise année.
- Trouver le taux auquel la banque ne perd ni ne gagne, et prévoir qui part quand on le monte.
:::

Exemple fictif, qui sert dans tout le chapitre. La Caisse des Vergers prête $100$ k€ pour un an à des producteurs. Ils remboursent tout à la récolte. À $5$ %, chacun doit $105$ k€.

:::definition id=def-ressource titre="Le coût de la ressource"
Ce que le même argent rapporterait **aujourd'hui** sans ce crédit ou, si la banque ne l'a pas, ce qu'elle paierait aujourd'hui pour l'emprunter. En anglais : *cost of funds*. Ce n'est pas le prix payé autrefois pour cet argent.
:::

:::exemple titre="La coopérative que l'on ne signe pas"
Exemple fictif. De vieux dépôts coûtent $0{,}5$ %. La banque centrale rémunère à $2$ % l'argent que la Caisse lui laisse. Une coopérative, qui remboursera sans aucun doute, propose $1{,}8$ %. Faut-il signer ?

--- solution ---

1. Je signe : $+1{,}8$, et je paie $0{,}5$ aux déposants.
2. Je ne fais rien : $+2$, et je paie $0{,}5$ aux déposants.
3. Les $0{,}5$ sont dus dans les deux cas. Signer coûte $2 - 1{,}8 = 0{,}2$ % de la somme.
:::

En pratique, on part d'un taux publié. L'**€STR** est un taux au jour le jour en euros, publié chaque jour ouvré par la Banque centrale européenne. L'**Euribor** est un taux de référence en euros pour cinq durées, d'une semaine à douze mois. La banque y ajoute la **marge du crédit**. C'est un taux, pour un seul crédit ; la marge d'intérêt du chapitre précédent est un montant, pour toute la banque.

:::attention
L'écart entre le taux du crédit et celui des vieux dépôts n'est pas un bénéfice. Une partie de cet écart existait déjà, sans aucun client.
:::

:::point id=P1 type=nombre reponse="1.5" unite="k€"
Exemple fictif. Une banque verse $0{,}9$ % à ses déposants. La banque centrale lui rapporte $2{,}4$ %. Un client sûr propose $3$ % pour $250$ k€ sur un an. Que gagne la banque à signer, en k€, par rapport à ne rien faire ?
:::

## Qui a apporté les 100 000 € {#S2}

Les **fonds propres** sont l'argent des propriétaires, apporté par eux ou laissé dans la banque. Une grosse perte efface d'abord cet argent, avant celui des déposants. Les propriétaires attendent donc davantage. Rien ne leur est promis.

:::definition id=def-cout-moyen titre="Le coût moyen de l'argent prêté"
Chaque taux, multiplié par la part du crédit qu'il finance, puis additionné. C'est une moyenne pondérée. Tous les taux sont pris avant impôt.
:::

:::exemple titre="L'argent du houblon"
Exemple fictif. Sur $100$ k€ prêtés, $90$ viennent de dépôts à $2$ %, au prix d'aujourd'hui, et $10$ des propriétaires, qui attendent $12$ %. Que coûte cet argent ?

--- solution ---

1. Déposants : $90 \times 2$ % $= 1{,}8$ k€.
2. Propriétaires : $10 \times 12$ % $= 1{,}2$ k€.
3. Total : $3$ k€, soit $3$ % du crédit.
4. Autre écriture : $2$ % sur tout, plus un supplément de $10$ % $\times\ (12 - 2) = 1$ %. Même total.
:::

Avec $1$ k€ de frais de dossier et de visite, ce crédit coûte donc $104$ k€ à la Caisse : $100$ à rendre, $3$ pour l'argent, $1$ pour le travail.

Dans ce chapitre, le **résultat** est ce qui reste une fois tout le monde payé, propriétaires compris. Les comptes de la banque, eux, n'inscrivent pas en charge ce que les propriétaires attendent : un résultat nul ici leur laisse leurs $12$ %.

:::attention
$2$ % sur la totalité, plus $10$ % $\times\ 12$ %, fait $3{,}2$ % : ce calcul finance $110$ € pour en prêter $100$.
:::

:::point id=P2 type=nombre reponse="4.2" unite="%"
Exemple fictif. Une banque finance ses crédits avec $20$ % de fonds propres, dont les propriétaires attendent $11$ %, et $80$ % de dépôts à $2{,}5$ %. Quel est le coût moyen de l'argent prêté, en % ?
:::

## Trois nombres pour une perte {#S3}

Un client qui ne rembourse plus comme promis est en **défaut**. On dit aussi, plus court, qu'il « tombe ».

:::definition id=def-perte-attendue titre="La perte attendue"
Le produit de trois nombres.

- **Montant exposé** (*exposure at default*, EAD) : ce que le client devra le jour du défaut.
- **Probabilité de défaut** (*probability of default*, PD) : sur cent clients comme lui, combien tombent dans l'année.
- **Part perdue** (*loss given default*, LGD) : la part de la somme due qui ne revient pas.

C'est ce que les défauts coûtent **en moyenne**. En anglais : *expected loss*.
:::

Une **ligne de crédit** est une somme dans laquelle le client puise quand il veut, jusqu'à un plafond. Avant de tomber, un client qui manque d'argent puise dans sa ligne. Le montant exposé dépasse alors la somme utilisée aujourd'hui.

:::exemple titre="La ligne de la productrice de pommes"
Exemple fictif. $300$ k€ ouverts, $120$ utilisés. Selon les archives, un client qui tombe a pris $60$ % de ce qui restait ouvert. Probabilité de défaut : $3$ %. Part perdue : $50$ %.

--- solution ---

1. Montant exposé : $120 + 60$ % $\times\ 180 = 228$ k€.
2. Perte attendue : $228 \times 3$ % $\times\ 50$ % $= 3{,}42$ k€.
3. Avec $120$ on annonçait $1{,}80$, trop peu ; avec $300$, on annonçait $4{,}50$, trop.
:::

:::attention
Ajouter la probabilité de défaut au taux, sans la part perdue, revient à supposer qu'un client qui tombe ne rend rien.
:::

:::point id=P3 type=nombre reponse="1.86" unite="k€"
Exemple fictif. Ligne de crédit de $200$ k€, dont $50$ utilisés. Un client qui tombe a pris $70$ % de ce qui restait ouvert. Probabilité de défaut : $4$ %. Part perdue : $30$ %. Quelle est la perte attendue, en k€ ?
:::

## Neuf bonnes années et une mauvaise {#S4}

À $5$ %, un bon crédit laisse $105 - 104 = 1$ k€. Un crédit dont on perd $40$ % de la somme due ne rend que $63$ k€ : il coûte $104 - 63 = 41$ k€. Il faut quarante et un bons crédits pour en payer un mauvais.

:::definition id=def-mauvaise-annee titre="La moyenne et la mauvaise année"
La perte attendue est la moyenne d'un grand nombre d'années ou de crédits. Elle se met dans le taux. Une **mauvaise année** la dépasse, parfois de très loin : ce sont les fonds propres qui l'encaissent. Des crédits qui ont tendance à tomber ensemble, pour la même raison, sont dits **corrélés**.
:::

Dans les comptes d'une année, les crédits perdus forment le **coût du risque**, vu au chapitre précédent. Il saute d'une année à l'autre ; la perte attendue, elle, reste une moyenne.

:::exemple titre="Une vallée, ou dix"
Exemple fictif. Quatre cents crédits à $5$ %. Dans une seule vallée : neuf années sans défaut, puis une année de grêle où cent producteurs tombent. Dans dix vallées : chaque année, une vallée est touchée, et dix producteurs tombent.

--- solution ---

1. Une vallée, année calme : $+400$ k€. Année de grêle : $300 - 100 \times 41 = -3\,800$ k€.
2. Moyenne sur dix ans : $(9 \times 400 - 3\,800) / 10 = -20$ k€ par an.
3. Dix vallées : $390 - 10 \times 41 = -20$ k€, tous les ans.
4. Même perte moyenne. Mais dans la vallée unique, l'année de grêle, il rentre $300 \times 105 + 100 \times 63 = 37\,800$ k€. Les déposants ($36\,720$) et les frais ($400$) passent d'abord : des $4\,000$ k€ des propriétaires, il reste $680$. Ils en ont perdu $83$ %.
:::

:::attention
La perte attendue n'est pas la pire perte. Neuf années sans défaut ne prouvent pas que le taux est bon.
:::

:::point id=P4 type=nombre reponse="-50" unite="k€"
Exemple fictif. Cinq années sur six, une banque gagne $120$ k€ sur ses crédits. La sixième, elle perd $900$ k€. Quel est son résultat moyen par an, en k€, avec son signe ?
:::

## Le taux juste {#S5}

On prête $1$ € pour un an. On note $r$ le taux du crédit, $f$ le coût de l'argent et des frais, $p$ la probabilité de défaut et $\ell$ la part perdue.

:::propriete id=prop-taux titre="Le taux juste"
On suppose un crédit d'un an, un défaut qui survient au moment de rendre, une part perdue $\ell$ comptée sur la somme due, et un grand nombre de crédits semblables. Alors la banque ne gagne ni ne perd, en moyenne, quand
$$1 + r = \dfrac{1 + f}{1 - p\,\ell}$$
Ce taux juste s'appelle aussi le **taux d'équilibre**.
:::

:::demonstration de=prop-taux
**Idée.** Écrire ce qui revient en moyenne, puis l'égaler à ce que le crédit coûte.

1. Le client doit $1 + r$. Il rend tout avec la probabilité $1 - p$. Sinon, il rend $(1 - \ell)(1 + r)$.
2. En moyenne, il revient $(1 - p)(1 + r) + p(1 - \ell)(1 + r) = (1 + r)(1 - p\,\ell)$.
3. Le crédit coûte $1 + f$. L'équilibre s'écrit $(1 + r)(1 - p\,\ell) = 1 + f$. Comme $p\,\ell < 1$, on peut diviser.
4. En développant : $r = f + p\,\ell + r\,p\,\ell$. L'addition $f + p\,\ell$ oublie le dernier morceau, la perte sur les intérêts.
:::

:::exemple titre="Petit risque, gros risque"
Exemple fictif. Argent et frais : $4$ %. Le houblon : $2{,}5$ % de défaut, $40$ % de part perdue. Un verger tout neuf : $20$ % de défaut, $60$ % de part perdue.

--- solution ---

1. Houblon : $1{,}04 / 0{,}99 \approx 1{,}0505$, donc $5{,}05$ %. L'addition donne $5$.
2. Verger neuf : $1{,}04 / 0{,}88 \approx 1{,}1818$, donc $18{,}18$ %. L'addition donne $16$.
3. L'addition suffit pour un ordre de grandeur quand le risque est petit. Quand il est gros, il faut diviser.
:::

Le devis du houblon, en % du crédit : argent $2{,}0$, supplément des propriétaires $1{,}0$, frais $1{,}0$, perte attendue $1{,}05$. Total : $5{,}05$. Dans un contrat « Euribor plus marge », si la banque se procure son argent au taux Euribor, la marge paie tout sauf la première ligne.

:::point id=P5 type=nombre reponse="5.18" unite="%" tolerance="0.005"
Exemple fictif. Argent et frais : $3{,}6$ %. Probabilité de défaut : $5$ %. Part perdue : $30$ % de la somme due. Quel est le taux juste, en %, au centième ?
:::

## Monter le prix, perdre les bons {#S6}

:::definition id=def-selection titre="L'antisélection"
Une banque qui ne sait pas distinguer ses clients leur demande à tous le même prix. Trop élevé pour les prudents, il les fait partir ; les risqués, qui ne trouvent pas mieux, restent. Ceux qui signent sont alors plus dangereux que la moyenne de départ. En anglais : *adverse selection*.
:::

:::exemple titre="Les vingt qui restent"
Exemple fictif. Cent producteurs : $80$ prudents ($1$ % de défaut) et $20$ risqués ($8{,}5$ %). Part perdue : $40$ %. La Caisse passe de $5$ à $6$ %, et la voisine offre $5{,}5$ % aux prudents, qui partent tous.

--- solution ---

1. Si personne ne partait : $106 \times 0{,}99 = 104{,}94$, soit $94$ k€ pour cent crédits.
2. Avec les vingt risqués : $106 \times 0{,}966 \approx 102{,}40$, soit $20 \times (102{,}40 - 104) = -32$ k€.
3. Le taux juste pour ces vingt-là : $1{,}04 / 0{,}966 \approx 1{,}0766$, donc $7{,}66$ %.
:::

Quand le prix ne suffit plus, il reste quatre réponses : une garantie, un montant plus petit, une assurance, ou un refus. Avec une garantie qui ramène la part perdue de $40$ à $20$ %, le taux du houblon descend de $5{,}05$ à $4{,}52$ %.

:::point id=P6 type=nombre reponse="5" unite="%"
Exemple fictif. Une banque a $70$ clients prudents ($2$ % de défaut) et $30$ risqués ($7$ %), avec des crédits de même taille. Elle monte son taux, et $50$ prudents s'en vont. Quel est le défaut moyen des clients qui restent, en % ?
:::

## Comme en entretien {#S7}

Devant un crédit, pose les lignes dans cet ordre : l'argent, les propriétaires, les frais, la perte attendue. Puis demande qui signera à ce prix.

:::exemple titre="La nuit de grêle, dernière réponse"
« Un impayé sur quarante, on ne le sentira pas. » Que réponds-tu au directeur commercial ?

--- solution ---

1. **Comment y penser.** Un bon crédit laisse $1$ k€, le mauvais en coûte $41$. Trente-neuf bons ne suffisent pas : l'année finit à $-2$ k€.
2. **À voix haute.** « À cinq pour cent, il me faut quarante et un bons crédits pour en payer un mauvais, et j'en ai trente-neuf. Je demande $5{,}05$ %, ou je garde cinq pour cent avec une garantie qui fait rendre au moins soixante-cinq mille euros à celui qui tombe. »
3. **D'où vient ce 65.** Les trente-neuf autres laissent $39$ k€ : le crédit manqué ne doit pas coûter davantage, donc $104 - 39 = 65$ k€ doivent revenir.
:::

:::exemple titre="L'assurance contre la grêle"
Exemple fictif. L'assurance coûte $0{,}3$ % du crédit à la productrice, et ramène la part perdue de $40$ à $15$ %. Probabilité de défaut : $2{,}5$ %. Argent et frais : $4$ %. À proposer ?

--- solution ---

1. **Comment y penser.** Comparer le total payé, pas le seul taux. $1{,}04 / 0{,}99625 \approx 1{,}0439$ : $4{,}39 + 0{,}30 = 4{,}69$ %, contre $5{,}05$.
2. **À voix haute.** « L'assurance coûte trois dixièmes et en fait gagner plus de six. Je propose le crédit assuré. »
:::

:::resume
- Le coût de l'argent est celui d'aujourd'hui, pas celui payé hier.
- Les fonds propres se paient : chaque taux compte pour la part qu'il finance.
- Perte attendue : montant exposé $\times$ probabilité de défaut $\times$ part perdue.
- Une même moyenne peut cacher une année qui emporte l'essentiel de l'argent des propriétaires.
- Taux juste : $1 + r = (1 + f) / (1 - p\,\ell)$. L'addition suffit quand le risque est petit.
- Un taux unique et trop haut garde les clients risqués. Ensuite : garantie, montant, assurance, ou refus.
:::

:::references
- [mi-corporate-banking] couvre : le métier de la banque de financement et l'analyse d'un dossier de crédit ; site qui vend des formations, en anglais. Les calculs de taux sont construits ici sur des exemples fictifs.
- [bce-estr] couvre : l'€STR, taux au jour le jour en euros publié chaque jour ouvré, en anglais.
- [emmi-euribor] couvre : l'Euribor, taux de référence en euros pour cinq durées d'une semaine à douze mois, en anglais.
- [damodaran-ratings] couvre : une table qui associe une note de crédit à un écart de taux ; sociétés américaines, en anglais.
:::
