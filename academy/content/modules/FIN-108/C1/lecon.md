## Le mauvais jour {#S1}

:::presentation
Une société peut gagner de l'argent et rater ses salaires. Il suffit que l'argent arrive trois jours trop tard. Ce chapitre suit Estradelle (exemple fictif), qui monte des scènes de concert, pendant treize semaines. Tu vas poser chaque euro au jour où il bouge, trouver le pire soir avant qu'il n'arrive, puis chercher de quoi le passer. À la fin, tu sauras appeler une banque avec quatre phrases utiles.
:::

:::objectifs
- Enchaîner des soldes et repérer le maillon faux.
- Poser un encaissement ou un paiement à la date où le compte bouge, TVA comprise.
- Trouver le premier découvert et le point bas d'une prévision, à la semaine et au jour.
- Mesurer ce qu'un client en retard fait à chaque semaine.
- Choisir un remède selon son montant et sa date.
:::

La lecture et les questions se font sur téléphone. Deux cartes demandent un ordinateur et un tableur. Toutes les sociétés et tous les montants sont inventés. Partout, une entrée d'argent porte un $+$, une sortie un $-$, et un solde s'écrit avec son signe.

:::definition id=def-solde titre="Le solde et sa chaîne"
Le **solde** est ce qu'il y a sur le compte à un instant donné. Un **encaissement** le fait monter, un **décaissement** le fait baisser.

$$\text{fin} = \text{départ} + \text{entrées} - \text{sorties}$$

Le solde de fin d'une semaine est le solde de départ de la suivante. Quand le solde passe sous zéro, le compte est **à découvert**.
:::

:::exemple titre="Deux semaines à la suite"
En k€ (exemple fictif). Lundi matin, le compte est à $44$. Semaine $1$ : $+17$ et $-28$. Semaine $2$ : $+6$ et $-45$. Où finit-il ?

--- solution ---

1. Fin de semaine $1$ : $44 + 17 - 28 = 33$.
2. La semaine $2$ part de $33$ : $33 + 6 - 45 = -6$ k€. Le compte finit à découvert.
3. **Contrôle.** Tout d'un coup : $44 + 23 - 73 = -6$.
:::

:::attention
Un flux de $-39$ k€ dans la semaine, entrées moins sorties, n'est pas un découvert de $39$ k€. C'est la distance parcourue. Pour savoir où l'on arrive, il faut savoir d'où l'on part.
:::

:::point id=P1 type=nombre reponse="37" unite="k€"
Exemple fictif, en k€. Pendant la semaine, il est entré $47$ et il est sorti $61$. Dimanche soir, le compte est à $23$. Combien y avait-il le lundi matin, en k€ ?
:::

## Une facture a trois dates {#S2}

:::definition id=def-dates titre="Facture, échéance, paiement"
- **Date de facture** : le travail est livré et facturé. Le résultat compte la vente.
- **Échéance** : la date à laquelle le client **doit** payer.
- **Date de paiement** : le jour où l'argent arrive sur le compte.

Une prévision de trésorerie utilise la troisième. Quand elle n'est pas encore connue, on l'estime : l'échéance, corrigée des habitudes du client.
:::

Une prévision range ces dates par semaine, du lundi au dimanche. Compte les jours entre le premier lundi et la date, divise par $7$, garde la partie entière, ajoute $1$. Dans un tableur, avec la date en H2 et le premier lundi en K1 : `=ENT((H2-$K$1)/7)+1`. `ENT` (en anglais `INT`) garde la partie entière ; les dollars empêchent K1 de glisser quand on copie la formule.

:::exemple titre="Une facture de début janvier"
La semaine $1$ commence le lundi $4$ janvier. Une facture du $6$ janvier est payable à $30$ jours. Le client a pour habitude de payer $8$ jours après l'échéance. Dans quelle semaine poser l'argent ?

--- solution ---

1. Échéance : $6 + 30 = 36$, et janvier a $31$ jours, donc le $5$ février.
2. Paiement attendu : le $13$ février.
3. Jours depuis le $4$ janvier : $27$ jusqu'au $31$ janvier, plus $13$, donc $40$.
4. $40 = 7 \times 5 + 5$ : cinq semaines finies. L'argent va en semaine $6$.
:::

Certaines lignes du résultat ne passent pas par le compte : l'usure des machines, une vente pas encore payée. Certains mouvements du compte ne passent pas par le résultat : un prêt reçu, son capital rendu. Pour chaque ligne, la question reste la même : le relevé de la banque la montrera-t-il, et quel jour ?

:::finance faits="delai_paiement_defaut_jours,delai_paiement_max_jours"
En France, entre entreprises, le délai est de 30 jours si le contrat ne dit rien. Un contrat peut aller jusqu'à 60 jours après la date de facture, ou 45 jours fin de mois. Des règles particulières existent pour certains secteurs. Règle lue sur le site officiel le 23 décembre 2026.
:::

:::point id=P2 type=nombre reponse="10"
Exemple fictif. Une facture du $20$ janvier est payable à $45$ jours. Le client paie $5$ jours après l'échéance. La semaine $1$ commence le lundi $4$ janvier, et février a $28$ jours. Dans quel numéro de semaine l'argent arrive-t-il ?
:::

## La TVA ne fait que passer {#S3}

:::definition id=def-tva titre="La TVA à reverser"
Un client paie le prix **toutes taxes comprises** (TTC), pas le prix **hors taxes** (HT). La société encaisse donc de la TVA pour l'État. Elle en a versé à ses fournisseurs, et la récupère. **TVA à reverser = TVA des ventes − TVA des achats.** Si l'écart est négatif, c'est l'État qui doit de l'argent à la société, remboursé ou reporté selon le pays.

Dans la prévision, les ventes et les achats s'écrivent en TTC, et la TVA à reverser forme une ligne de plus, à la date où elle part.
:::

:::exemple titre="Deux mois au lieu d'un"
En k€ (exemple fictif), TVA de $20$ %. Ventes $80$ et achats $45$ hors taxes, tout réglé en mai. La TVA de mai est versée en juin. Que fait le compte ?

--- solution ---

1. Mai : $1{,}2 \times 80 - 1{,}2 \times 45 = 96 - 54 = 42$.
2. TVA à reverser : $16 - 9 = 7$. Juin : $-7$.
3. Les deux mois ensemble : $42 - 7 = 35$, et $80 - 45 = 35$. La TVA ne laisse rien derrière elle, sauf un premier mois trop beau.
:::

Selon le pays et le régime de la société, la TVA est due à la date de facture ou à la date d'encaissement. Dans le premier cas, elle peut partir avant que le client n'ait payé. Les salaires, eux, ne portent pas de TVA.

:::finance faits="tva_taux_normal_pct"
En France, le taux normal de la TVA est de 20 %. Une facture de $1\,000$ € hors taxes fait donc entrer $1\,200$ € sur le compte, dont $200$ € attendus par l'État, avant de retirer la TVA payée aux fournisseurs. D'autres taux existent pour certains biens et services.
:::

:::point id=P3 type=nombre reponse="24" unite="k€"
Exemple fictif, en k€, TVA de $20$ %. En mars, une société encaisse $70$ de ventes et paie $25$ d'achats, montants donnés hors taxes. Elle verse aussi $30$ de salaires. La TVA de mars partira en avril. De combien son compte monte-t-il en mars, en k€ ?
:::

## Treize semaines, une seule ligne à lire {#S4}

:::definition id=def-point-bas titre="Premier découvert et point bas"
Le **premier découvert** est la première date où le solde prévu passe sous zéro : il dit **quand** il faudra de l'argent.

Le **point bas** est le solde le plus faible de toute la prévision : il dit **combien** il en faudra. Une prévision qui ne passe pas sous zéro a aussi un point bas. C'est sa marge de sécurité.
:::

Une prévision courante porte sur treize semaines, un trimestre. Une ligne par semaine suffit : départ, flux, fin. Avec les montants signés en colonne I, les numéros de semaine en colonne J et la semaine cherchée en L5, le flux est `=SOMME.SI.ENS(I$2:I$39; J$2:J$39; L5)`. Les dollars gardent les plages en place quand on copie la formule vers le bas. Chaque départ est la fin du dessus. Dans une offre d'emploi en anglais, ce tableau s'appelle *13-week cash flow forecast* : une prévision de trésorerie sur treize semaines.

:::exemple titre="Au mois, à la semaine, au jour"
Un compte (exemple fictif) commence la semaine à $31$ k€. Mardi, il sort $46$. Vendredi, il entre $52$. Que voit-on dans chaque tableau ?

--- solution ---

1. À la semaine : $31 - 46 + 52 = 37$. Rien de rouge.
2. Au jour : mardi soir, $31 - 46 = -15$. Le compte reste là mercredi et jeudi.
3. Vendredi soir : $-15 + 52 = 37$. Le découvert a duré trois soirs, et le tableau des semaines ne le montre pas.
:::

:::attention
Le bon zoom dépend de la question. Le mois donne la tendance. La semaine repère les trous. Autour d'une grosse sortie, les salaires par exemple, il faut descendre au jour.
:::

:::point id=P4 type=nombre reponse="-13" unite="k€"
Exemple fictif, en k€. Le compte commence la semaine à $16$. Mardi, il sort $29$. Mercredi, il entre $8$. Vendredi, il entre $21$. Quel est le point bas de la semaine, en k€ ? Écris le signe.
:::

## Le client paie quinze jours plus tard {#S5}

:::definition id=def-retard titre="Ce que fait un retard"
Un encaissement de montant $M$ glisse d'une date à une autre. Alors :

- avant l'ancienne date, aucun solde ne change ;
- entre l'ancienne date et la nouvelle, chaque solde baisse de $M$ ;
- à partir de la nouvelle date, les soldes redeviennent ceux de départ.
:::

Un retard n'est donc pas une perte. Mais il peut déplacer le point bas, et faire apparaître un découvert là où il n'y en avait pas.

:::exemple titre="Un trou qui change de place"
Soldes prévus en fin de semaine, en k€ (exemple fictif) : $21$ ; $58$ ; $49$ ; $17$ ; $33$. Un client de $55$, attendu en semaine $2$, paiera en semaine $4$. Quel est le nouveau point bas ?

--- solution ---

1. Semaines touchées : la $2$ et la $3$. La $4$ se lit après le paiement.
2. $58 - 55 = 3$ et $49 - 55 = -6$.
3. Nouvelle ligne : $21$ ; $3$ ; $-6$ ; $17$ ; $33$. Le point bas passe de $17$ en semaine $4$ à $-6$ en semaine $3$.
:::

Dans un tableur, on change une date et les formules font le reste. Si l'on supprime la ligne, tous les soldes suivants baissent, jusqu'au bout : on a prévu une perte.

:::point id=P5 type=nombre reponse="-3" unite="k€"
Exemple fictif, en k€. Une prévision donne $19$ à la fin de la semaine $3$ et $31$ à la fin de la semaine $4$. Un client de $22$, attendu en semaine $3$, paiera en semaine $4$. Quel sera le solde à la fin de la semaine $3$, en k€ ? Écris le signe.
:::

## Le même trou, vu trois semaines plus tôt {#S6}

:::definition id=def-leviers titre="Matelas et remèdes"
Le **matelas** est la somme que l'on veut garder sur le compte pour absorber une surprise. Il faut donc trouver **trou + matelas**, avant la date du trou.

- **Acompte** : une partie de la facture, payée d'avance.
- **Avancer un encaissement** : un client accepte de payer plus tôt.
- **Décaler un paiement** : un fournisseur accepte d'attendre.
- **Découvert autorisé** : la banque accepte un solde négatif, jusqu'à un montant et une date.
:::

Les trois premiers changent le solde. Le quatrième change la limite. Un découvert de quelques jours coûte peu en intérêts ; ce qui fait mal, c'est de le découvrir le matin où les salaires partent.

:::exemple titre="Trois idées, deux dates"
Solde prévu le $18$ : $-26$ k€ (exemple fictif). On veut garder $6$ k€. Un client avance $15$ k€ au $16$. Un fournisseur de $12$ k€, prévu le $17$, attendra le $30$. Un autre, de $20$ k€, prévu le $21$, attendra aussi. Que manque-t-il ?

--- solution ---

1. À trouver : $26 + 6 = 32$ k€.
2. Avant le $18$ : $15$ du client, $12$ du premier fournisseur, soit $27$.
3. Le second devait être payé le $21$ : il ne change rien au $18$.
4. Il manque $32 - 27 = 5$ k€.
:::

Décaler un paiement demande une vérification de plus : à sa nouvelle date, l'argent doit être là. Et une nouvelle vente n'est pas un remède immédiat. Elle commence en général par des achats, et son client paie plus tard.

:::point id=P6 type=nombre reponse="40" unite="%"
Exemple fictif. Le solde prévu le $25$ est de $-24$ k€. On veut y garder $6$ k€. Un client doit $75$ k€ le mois suivant. Quel acompte lui demander avant le $25$, en % de sa facture ?
:::

:::attention
Trois erreurs reviennent dans les prévisions : ranger l'argent à la date de la facture, lire seulement le solde de la fin du mois, oublier la TVA. Chacune rend le tableau plus rassurant que le compte.
:::

## Comme en entretien {#S7}

En entretien, on te donne des montants et des délais en désordre. Trois gestes, dans cet ordre : dater chaque flux, enchaîner les soldes, puis dire le résultat avec un jour, un montant et une durée.

:::exemple titre="Une question posée en deux phrases"
« Une société a $14$ k€ lundi soir. Mardi elle paie $31$ k€, jeudi elle reçoit $40$ k€. Tout va bien ? » (exemple fictif)

--- solution ---

1. Mardi soir : $14 - 31 = -17$ k€. Jeudi soir : $-17 + 40 = 23$ k€.
2. Réponse à dire : « La semaine finit à $+23$. Mais mardi et mercredi, il manque dix-sept mille euros. Je décale le paiement de deux jours, ou je préviens la banque lundi. »
:::

Une personne qui recrute écoute autant l'ordre que les nombres. Un bon chiffre sans date laisse la banque, et le jury, avec une question de plus.

:::resume
- Solde de fin = solde de départ + encaissements − décaissements. La fin devient le départ suivant.
- On pose un flux à la date où le compte bouge, pas à la date de facture.
- La TVA encaissée est rendue plus tard, après déduction de celle des achats.
- Premier découvert : quand. Point bas : combien. Au besoin, on descend au jour.
- Un retard baisse tous les soldes entre l'ancienne date et la nouvelle, puis disparaît.
- À trouver = trou + matelas, avant la date du trou.
:::

:::references
- [service-public-delais-paiement] couvre : les délais de paiement entre entreprises en France.
- [bpifrance-tva] couvre : le principe de la TVA, celle que l'on encaisse et celle que l'on déduit.
- [afte] couvre : le métier de trésorier d'entreprise (page d'accueil).
:::
