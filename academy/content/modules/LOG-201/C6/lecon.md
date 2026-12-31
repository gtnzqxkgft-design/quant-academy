## Cinquante gourdes de plus {#S1}

:::presentation
Une petite hausse en magasin peut devenir une énorme commande à la fabrique, puis un trou la semaine suivante. Ce chapitre rejoue cette vague étage par étage, cherche ce qui la grossit, et chiffre les remèdes. Tous les nombres sont inventés.
:::

:::objectifs
- Calculer la commande d'un étage qui règle son stock sur la demande reçue.
- Rejouer quatre étages de commandes, sur deux semaines.
- Reconnaître l'effet des lots, des promotions et des pénuries.
- Proposer deux remèdes, avec leur coût.
:::

## Une petite hausse, une grosse commande {#S2}

:::definition id=def-fouet titre="Coup de fouet"
Les commandes varient plus que les ventes, et l'écart grandit quand on s'éloigne du client final. On dit aussi : amplification des commandes.
:::

:::propriete id=prop-commande titre="La commande d'un étage"
Un étage garde $n$ semaines de la dernière demande reçue. Son stock est au bon niveau, et il est livré dans la semaine. Si la demande passe de $a$ à $b$, il commande $b + n \times (b - a)$ : il remplace $b$, puis ajuste son stock.

La règle vaut tant que le résultat n'est pas négatif. Après une forte baisse, l'étage commande 0 et garde un surplus à écouler : de 100 à 60 avec $n = 2$, le calcul donne $-20$, donc rien. Son stock n'est plus au bon niveau, et la formule ne s'applique plus tant qu'il ne l'a pas retrouvé.
:::

:::attention
C'est un modèle simple. En vrai, un étage peut lisser ses prévisions, attendre sa livraison ou refuser de suivre une hausse. La taille de la vague change alors, et il faut refaire le calcul avec sa vraie règle.
:::

:::point id=P1 type=nombre reponse="45" unite="gourdes"
Une boutique garde deux semaines de ventes en stock, et ce stock est au bon niveau. Ses ventes passent de 30 à 35 gourdes par semaine. Combien en commande-t-elle cette semaine-là ?
:::

## Quatre étages, une seule hausse {#S3}

:::propriete id=prop-etages titre="La hausse, d'étage en étage"
Si chacun garde $n$ semaines de ce qu'on lui demande, chaque étage multiplie la hausse par $1 + n$. Après $m$ étages, une hausse $h$ devient $h \times (1 + n)^m$ la première semaine.
:::

:::exemple titre="De 100 à 105, sur deux semaines"
Les ventes passent de 100 à 105, puis y restent. Quatre étages gardent chacun une semaine de ce qu'on leur demande. Que commande chacun ?

--- solution ---

Semaine 1 : la boutique 110, le grossiste 120, le distributeur 140, la fabrique 180.

Semaine 2 : la boutique 105. Le grossiste voit 105 après 110 : $105 - 5 = 100$. Le distributeur voit 100 après 120 : $100 - 20 = 80$. La fabrique voit 80 après 140 : $80 - 60 = 20$.

De 180 à 20, alors que les ventes n'ont pas bougé entre les deux semaines.
:::

:::methode titre="Rejouer une vague"
1. Noter la demande reçue par le premier étage, avant et maintenant.
2. Calculer sa commande : remplacer, puis ajuster le stock.
3. Donner cette commande à l'étage suivant, comme demande reçue.
4. Recommencer jusqu'à la fabrique, puis passer à la semaine suivante.
:::

:::point id=P2 type=nombre reponse="56" unite="gourdes"
Les ventes montent de 7 gourdes. Chaque étage double la hausse qu'il reçoit. De combien monte la commande après trois étages ?
:::

## Lots, promotions, pénuries {#S4}

:::propriete id=prop-causes titre="Ce qui grossit la vague"
La prévision en cascade : chacun prévoit à partir de la commande de son voisin. Les lots : on groupe pour payer moins de transport. Les promotions : on achète d'avance. Les pénuries : on demande plus que son besoin pour être servi.
:::

:::exemple titre="Une pénurie qui se nourrit elle-même"
Un fabricant ne sert que la moitié de chaque commande. Un magasin a besoin de 70 cartons. Que commande-t-il, et que voit le fabricant ?

--- solution ---

Il commande $70 \div 0{,}5 = 140$ cartons. Le fabricant voit une demande deux fois plus grande que le besoin. S'il agrandit son usine sur ce chiffre, il risque de voir les commandes disparaître quand il pourra enfin les servir.
:::

:::point id=P3 type=nombre reponse="90" unite="cartons"
Un magasin vend 15 cartons par semaine et ne commande qu'une fois toutes les 6 semaines. De combien de cartons est sa commande ?
:::

## Montrer les vraies ventes {#S5}

:::propriete id=prop-partage titre="Avec les ventes partagées"
Si chaque étage garde $n$ semaines des ventes du magasin, il ajoute $n \times h$ à la hausse, au lieu de la multiplier. Après $m$ étages, la hausse de la première semaine vaut $h \times (1 + m \times n)$.
:::

:::methode titre="Choisir un remède"
1. Comparer les commandes aux ventes en magasin.
2. Trouver la cause : prévision en cascade, lots, promotion ou pénurie.
3. Choisir le remède de cette cause : partager les ventes, livrer plus petit, garder un prix stable, servir selon les ventes passées.
4. Calculer ce qu'il retire, puis ce qu'il coûte.
:::

:::exemple titre="Deux remèdes et leur coût"
Une vague coûte 50 000 € par an. Partager les ventes coûte 8 000 € et retire 30 % de ce coût. Livrer plus souvent coûte 18 000 € et en retire 40 %. Que proposer ?

--- solution ---

Partager : $15\,000 - 8\,000 = 7\,000$ € de gain net. Livrer : $20\,000 - 18\,000 = 2\,000$ €. On commence par le partage. Avant d'ajouter le second remède, on mesure la vague qui reste : les deux gains ne s'additionnent pas forcément.
:::

:::attention
Partager ses ventes donne du pouvoir à celui qui les lit. Un accord écrit sur l'usage des chiffres, et une part du gain pour celui qui les montre, font partie du remède.
:::

:::point id=P4 type=nombre reponse="135" unite="€"
Une livraison coûte 45 €. Un magasin passe d'une à quatre livraisons par mois. Combien paie-t-il de plus chaque mois ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Nos commandes ont bondi de 40 %. Que faites-vous ? »"
On sépare la commande et la vente, puis on cherche la cause, puis on décide.

--- solution ---

« Je regarde d'abord les ventes en magasin sur la même période. Si elles ont monté de 5 %, le reste vient des stocks, d'une remise ou d'une peur de manquer. Je sers alors la hausse avec des heures supplémentaires, sans embaucher, et je demande à voir les ventes chaque semaine. » L'exemple est fictif.
:::

## Récapitulatif {#S7}

:::resume
- Une commande remplace les ventes et ajuste un stock.
- Si chacun se règle sur la commande reçue, la hausse se multiplie.
- Lots, promotions et pénuries créent des vagues sans client de plus.
- Partager les ventes réduit la vague sans l'effacer.
- Un remède vise une cause, et il se paie.
:::

:::references
- [lee-coup-de-fouet] couvre : l'amplification des commandes d'un étage à l'autre. En anglais.
- [mit-esd-260j] couvre : prévision, stocks et transport, vus par un responsable. En anglais.
:::
