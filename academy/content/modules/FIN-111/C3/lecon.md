## Assez, mais pas tout de suite {#S1}

:::presentation
Un vendredi soir, une banque ferme. Aucun de ses clients n'a cessé de rembourser. L'État dont elle détient les titres paie comme prévu. Mercredi encore, elle possédait $60$ millions de plus qu'elle ne devait. Que s'est-il passé en deux jours ? Ce chapitre suit une banque fictive, Nuvelle, heure par heure, du bon côté du guichet : le sien.
:::

:::objectifs
- Dire si une banque est liquide, si elle est solvable, et pourquoi ce sont deux questions.
- Calculer ce que vaut un titre sûr quand les taux montent.
- Suivre les fonds propres d'une banque obligée de vendre vite.
- Expliquer pourquoi on peut courir retirer son argent d'une banque saine, et ce qui arrête la file.
:::

Mercredi soir, Banque Nuvelle (exemple fictif) possède $54$ M€ de réserves, $180$ de titres et $546$ de crédits, soit $780$. Elle doit $720$ à ses déposants. Fonds propres : $60$ M€. Dans tout le chapitre, on ne compte ni impôt, ni frais, ni intérêts des dépôts. Pour payer, une banque vide ses réserves, puis vend des titres, puis des crédits, juste ce qu'il faut. Une perte est comptée le jour de la vente.

:::definition id=def-deux-questions titre="Liquide, solvable"
- **Liquide** (*liquid*) : pouvoir payer ce qui est réclamé **maintenant**, avec ce qu'on a ou ce qu'on peut trouver à temps.
- **Solvable** (*solvent*) : posséder plus que ce que l'on doit, **en tout**.

Dans la vie courante, « un client solvable » veut dire « qui paiera ». Ici, le mot est plus étroit : il ne parle que de cette différence.
:::

:::exemple titre="Deux banques, un lundi"
Exemples fictifs, en M€. Lundi, chacune doit rendre $40$ sans pouvoir rien vendre d'ici là. A possède $1\,000$, dont $10$ de réserves, et doit $930$. B possède $1\,000$, dont $200$ de réserves, et doit $1\,030$.

--- solution ---

1. A : $10$ ne couvre pas $40$. Elle n'est pas liquide. Pourtant $1\,000 - 930 = 70$ : elle est solvable.
2. B : $200$ couvre $40$, elle est liquide. Mais $1\,000 - 1\,030 = -30$ : elle n'est plus solvable.
:::

:::attention
Les fonds propres ne sont pas une réserve d'argent. Ils disent combien la banque possède de plus qu'elle ne doit, pas sous quelle forme. Un virement, lui, part des réserves, et de nulle part ailleurs.
:::

:::point id=P1 type=nombre reponse="15" unite="M€"
Exemple fictif, en M€. Une banque possède $870$ et doit $845$. On apprend que $40$ M€ de crédits ne lui seront jamais remboursés. Combien lui manque-t-il pour rembourser tout ce qu'elle doit, en M€ ?
:::

## Des titres sûrs, et 18 millions de moins {#S2}

Nuvelle a payé ses titres d'État $180$ M€. À ce prix, ils rapportent $1$ % par an et versent tout en une fois, dans trois ans. Mais les taux ont monté : un titre neuf, aussi sûr, rapporte $4{,}6$ % par an. Au premier chapitre, un titre à taux fixe « attendait » : une hausse des taux ne change pas ses intérêts. Elle change son prix de revente.

:::propriete id=prop-prix-titre titre="Le prix d'un titre à versement unique"
Un titre verse $F$ dans $n$ ans. Un acheteur qui exige un taux $r$ par an paie $P = \dfrac{F}{(1 + r)^n}$.
:::

:::demonstration de=prop-prix-titre
**Idée.** L'acheteur compare avec un placement au taux $r$.

1. Il paie $P$. Après un an au taux $r$, il veut $P(1 + r)$. Après deux ans, $P(1 + r)^2$.
2. Après $n$ ans, il veut $P(1 + r)^n$.
3. Le titre lui donne $F$ ce jour-là. Donc $P(1 + r)^n = F$, et on divise.
:::

:::exemple titre="De 180 à 162"
Quel est le prix de vente des titres de Nuvelle, si un acheteur exige $4{,}6$ % par an ?

--- solution ---

1. Somme versée à la fin : $180 \times 1{,}01^3 \approx 185{,}45$ M€.
2. Prix : $185{,}45 / 1{,}046^3 \approx 162{,}05$ M€.
3. La baisse est d'environ $18$ M€, soit $10$ %. L'État paiera pourtant chaque euro promis.
:::

Plus l'attente est longue, plus la baisse est forte. Pour la même hausse des taux, un titre qui verse dans un an perd $3{,}4$ %. Un titre qui verse dans dix ans perd $29{,}5$ %.

:::attention
Cette baisse ne se voit souvent pas au bilan. Selon les normes suivies et selon son intention, une banque qui compte garder ses titres jusqu'au bout peut les laisser à leur prix d'achat. La perte apparaît le jour où elle vend.
:::

:::point id=P2 type=nombre reponse="53.4" unite="M€" tolerance="0.05"
Exemple fictif. Une banque vient de payer des titres sûrs $60$ M€. Ils rapportent $2$ % par an et versent tout en une fois, dans quatre ans. Aussitôt après, les taux montent : les acheteurs exigent $5$ % par an. Combien valent ces titres aujourd'hui, en M€ ? Arrondis au dixième.
:::

## Payer, vendre, brader {#S3}

Jeudi, les clients retirent $34$ M€. Les réserves baissent de $34$, les dépôts aussi. Les fonds propres ne bougent pas : payer un déposant ne coûte rien. C'est **vendre** pour le payer qui coûte.

:::definition id=def-vente-forcee titre="La vente forcée"
Une **vente forcée** (*fire sale*) : vendre vite, donc à qui veut bien, donc moins cher. L'acheteur sait que le vendeur ne peut pas attendre.
:::

:::propriete id=prop-perte-vente titre="Le prix d'un million trouvé vite"
Pour recevoir $N$ en vendant à une part $v$ de la valeur au bilan, il faut céder $\dfrac{N}{v}$. La perte est $N\left(\dfrac{1}{v} - 1\right)$.
:::

:::demonstration de=prop-perte-vente
**Idée.** On connaît l'argent voulu, on cherche la valeur à céder.

1. Céder $x$ rapporte $v \times x$. On veut $v \times x = N$, donc $x = N / v$.
2. La banque donne $x$ et reçoit $N$. Elle perd $\dfrac{N}{v} - N = N\left(\dfrac{1}{v} - 1\right)$.
3. À $v = 0{,}9$ : un neuvième du montant reçu. À $v = 0{,}6$ : deux tiers.
:::

:::exemple titre="Trois poches, dans l'ordre"
Exemple fictif, en M€. Réserves $30$, titres $100$ (vendus à $95$ %), crédits $200$ (vendus à $80$ %), fonds propres $30$. Les clients retirent $133$.

--- solution ---

1. Réserves : $30$. Il manque $103$.
2. Titres : $95$ reçus, perte $5$. Il manque $8$.
3. Crédits : $8 / 0{,}8 = 10$ cédés, perte $2$.
4. Fonds propres : $30 - 5 - 2 = 23$ M€.
:::

:::attention
Le rabais porte sur ce que l'on cède, pas sur ce que l'on reçoit. Pour toucher $90$ à $90$ %, il faut céder $100$, et non $99$.
:::

:::point id=P3 type=nombre reponse="33" unite="M€"
Exemple fictif, en M€. Une banque a $25$ de réserves et $35$ de fonds propres. Ses clients retirent $73$. Elle vide ses réserves, puis vend des titres à $96$ % de leur valeur, juste ce qu'il faut. Que valent ses fonds propres ensuite, en M€ ?
:::

## Faut-il courir ? {#S4}

:::definition id=def-ruee titre="La ruée"
Une **ruée** (*bank run*) : beaucoup de déposants retirent en même temps, de peur d'arriver trop tard.
:::

Chacun regarde les autres, et deux situations tiennent toutes seules. Si tous restent, partir ne rapporte rien. Si tous partent, rester coûte cher. Aucune des deux ne dit si la banque était saine au départ. Un message faux peut suffire, s'il fait assez peur.

:::exemple titre="Ceux qui restent"
Vendredi soir, $40$ % des dépôts de Nuvelle sont partis. Il reste $426$ M€ de crédits pour $432$ de dépôts. Que touchent les derniers ?

--- solution ---

1. S'ils attendent la fin de tous les crédits : $426 / 432$, soit $98{,}6$ € pour $100$ €.
2. S'il faut tout vendre ce soir à $60$ % : $255{,}6 / 432$, soit $59{,}2$ €.
3. Les premiers partis ont touché $100$ € pour $100$ €.
:::

:::attention
Dire que courir peut être raisonnable, c'est décrire une situation inventée, sans garantie. Ce n'est un conseil pour personne.
:::

:::definition id=def-garantie titre="La garantie des dépôts"
Une promesse, prévue par la loi, de rembourser chaque client d'une banque qui tombe, jusqu'à un **plafond** par client et par banque. Ici, le plafond fictif est de $50$ k€.
:::

Un client couvert, s'il croit à cette promesse, touche la même somme qu'il coure ou non. La garantie agit donc surtout **avant** de servir. Chez Nuvelle, elle couvre $362$ M€ sur $720$ : tous les particuliers, et $50$ k€ sur les $9$ M€ de chaque société.

:::point id=P4 type=nombre reponse="57.6" unite="€"
Exemple fictif. Après une ruée, il reste à une banque $240$ M€ de crédits et $250$ M€ de dépôts à rendre. Elle vend tous ses crédits ce soir, à $60$ % de leur valeur. Que touchent les déposants restants pour $100$ € de dépôt, en € ?
:::

:::point id=P5 type=nombre reponse="241" unite="M€"
Exemple fictif. Une banque a $20\,000$ particuliers avec $12$ k€ chacun, et $25$ sociétés avec $8$ M€ chacune. Une garantie couvre chaque client jusqu'à $40$ k€. Quel montant de dépôts couvre-t-elle en tout, en M€ ?
:::

## Deux filets {#S5}

:::definition id=def-dernier-ressort titre="Le prêteur en dernier ressort"
Une banque centrale peut prêter à une banque solvable qui manque d'argent tout de suite. Elle demande un intérêt et une **garantie** : des crédits laissés en gage, comptés sous leur valeur. Rien à voir avec la garantie des dépôts, qui protège les clients. On l'appelle le **prêteur en dernier ressort** (*lender of last resort*).
:::

:::exemple titre="Le même vendredi, avec un prêt"
Il manque $72$ M€ à Nuvelle après la vente de ses titres. La banque centrale les prête, et compte les crédits en garantie à $80$ % (exemple fictif).

--- solution ---

1. Garantie à laisser : $72 / 0{,}8 = 90$ M€ de crédits. Ils restent à Nuvelle.
2. Le prêt ajoute $72$ d'argent et $72$ de dette : rien ne change dans les fonds propres.
3. Seule la vente des titres a coûté : $60 - 18 = 42$ M€.
:::

:::attention
Un prêt donne du temps, pas des fonds propres. Si les crédits de Nuvelle ne valaient que $480$, elle posséderait $714$ pour $720$ de dettes : aucun prêt ne comblerait les $6$ M€ qui manquent.
:::

Pour éviter d'en arriver là, un surveillant fixe des minimums, avant la crise. C'est le dernier chapitre du module.

:::point id=P6 type=nombre reponse="22" unite="M€"
Exemple fictif, en M€. Une banque a $28$ de fonds propres. Pour payer ses clients, elle vend tous ses titres : ils valaient $60$ au bilan et rapportent $54$. Il lui manque encore $40$, que la banque centrale lui prête. Que valent ses fonds propres ce soir, sans compter les intérêts, en M€ ?
:::

## Comme en entretien {#S6}

Devant une banque en difficulté, pose deux questions avant tout calcul : peut-elle payer aujourd'hui ? Possédait-elle assez avant de vendre ?

:::exemple titre="« Nous pouvons payer tout le monde »"
« Nous possédons $780$, nous devons $720$ », dit la directrice de Nuvelle. En deux jours, $40$ % des dépôts sont réclamés. Que lui réponds-tu ?

--- solution ---

1. **Comment y penser.** Réclamé : $288$ M€. Les réserves en paient $54$. Les titres en rapportent $162$ et en font perdre $18$. Il manque $72$ : on cède $120$ de crédits, et l'on perd $48$. Fonds propres : $60 - 18 - 48 = -6$ M€.
2. **À voix haute.** « Nous possédions assez, mais pas tout de suite. Ce n'est pas un client qui nous a fait tomber, c'est la vitesse à laquelle il a fallu vendre. »
:::

Quatre vendredis soir possibles pour Nuvelle, en M€, selon la part des dépôts retirée :

| Retiré | Réserves | Reçu des titres | Reçu des crédits | Fonds propres |
|---|---|---|---|---|
| $7{,}5$ % | $54$ | $0$ | $0$ | $60$ |
| $20$ % | $54$ | $90$ | $0$ | $50$ |
| $30$ % | $54$ | $162$ | $0$ | $42$ |
| $40$ % | $54$ | $162$ | $72$ | $-6$ |

Le coussin disparaît à $279$ M€ de retraits, soit $38{,}75$ % des dépôts.

:::resume
- Liquide : payer aujourd'hui. Solvable : posséder plus que l'on ne doit.
- Un titre sûr à taux fixe perd de la valeur quand les taux montent, d'autant plus que l'attente est longue.
- Pour recevoir $N$ à une part $v$ de la valeur, céder $N / v$.
- Dans une ruée, chacun peut avoir raison de courir, et tous y perdent.
- La garantie retire une raison de courir. Le prêt de la banque centrale évite de brader. Aucun des deux ne remplace des fonds propres.
:::

:::finance sans_donnees="Aucune donnée réelle : Banque Nuvelle, les prix de vente forcée, le plafond de garantie et les taux sont inventés pour les calculs."
Devant une banque qui tombe, un analyste cherche une date : manquait-il quelque chose **avant** la première vente, ou seulement après ?
:::

:::references
- [openstax-finance] couvre : la valeur actuelle d'une somme future et la baisse du prix d'un titre à taux fixe quand les taux montent. Le récit de la ruée et tous ses nombres sont construits ici.
:::
