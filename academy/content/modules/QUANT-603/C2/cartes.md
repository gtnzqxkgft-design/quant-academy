## Le rétroviseur {#S1}

:::mission ref=K01 kp=QUANT-603.C2:glissant retour=S2 figure=saut titre="Quatre semaines trop tard"
La tempête est finie quand l'alarme sonne.
--- apres ---
Une moyenne regarde derrière elle. Plus elle regarde loin, plus elle réagit **tard**.
:::

:::predire ref=K02 kp=QUANT-603.C2:glissant titre="12, 12, 30"
Le marché a bondi. Et ton indicateur ?
--- apres ---
Une **fenêtre glissante** mélange le présent et le passé récent.
:::

## La fenêtre qui glisse {#S2}

:::estompe ref=K03 kp=QUANT-603.C2:glissant montrer=0 titre="Un saut devient une pente"
**L'idée** : chaque soir, un vieux jour sort, un nouveau entre.
--- etape but="Un jour" ---
Trois vieux, un nouveau.
--- etape but="Deux jours" ---
Moitié, moitié.
--- etape but="Tout le chemin" ---
Quand le dernier vieux jour sort-il ?
:::

:::carte ref=K04 kp=QUANT-603.C2:glissant titre="Programmer la fenêtre"
Une tranche de liste, déplacée chaque jour.
:::

:::exemple ref=K26/3 kp=QUANT-603.C2:glissant pourquoi_apres=1 titre="Quinze jours sur soixante-quinze"
Fenêtre de 75 jours. Saut de 10 % à 20 %, il y a 15 jours.
--- etape but="La part remplie" ---
$15 \div 75 = 0{,}2$.
--- etape but="Le chemin fait" ---
$10 + 0{,}2 \times 10 = 12$ %.
:::

:::carte ref=K27 kp=QUANT-603.C2:glissant titre="La même, en un mot"
pandas sait faire rouler une fenêtre.
:::

:::piege ref=K05 kp=QUANT-603.C2:glissant confiance=oui titre="L'alarme sans retard"
Zéro jour de retard, sur dix ans d'historique.
--- apres ---
Peut-on supprimer le retard en décalant la courbe ? Sur le papier, oui. En vrai, il faudrait connaître demain.
:::

:::recap refs=P1,K26/1 kp=QUANT-603.C2:glissant titre="Une partie du chemin"
:::

## Vite, ou sûr ? {#S3}

:::predire ref=K06 kp=QUANT-603.C2:retard titre="Deux alarmes"
L'une est pressée, l'autre prudente.
--- apres ---
Toute alarme échange du **retard** contre des **fausses alertes**.
:::

:::manipuler ref=K08 kp=QUANT-603.C2:retard modele=fonction famille=affine m=0.5 p=10 x=0 x_min=0 x_max=40 x_pas=1 y_min=0 y_max=32 nom_x="jours depuis le saut" nom_y="moyenne (%)" niveau=18 sans=formule,racines masquer=antecedent titre="La lente remontée"
Chaque jour, un demi-point.
:::

:::carte ref=K10 kp=QUANT-603.C2:retard titre="Chronométrer l'alarme"
Du départ à l'alerte.
:::

:::estompe ref=K09 kp=QUANT-603.C2:retard montrer=0 titre="Combien coûte chaque erreur ?"
**L'idée** : mettre un prix sur le retard, un prix sur les fausses alertes.
--- etape but="La courte" ---
Trois jours, vingt départs pour rien.
--- etape but="La longue" ---
Douze jours, un seul départ.
--- etape but="Changer un prix" ---
Refais les deux totaux.
:::

:::piege ref=K11 kp=QUANT-603.C2:retard confiance=oui titre="Dix ans sans erreur"
On te la vend comme la meilleure du marché.
--- apres ---
Une alarme qui ne se trompe jamais est-elle bonne ? Demande d'abord en combien de temps elle réagit.
:::

:::recap refs=P2,K07/1 kp=QUANT-603.C2:retard titre="Le temps d'atteindre la ligne"
:::

## Le seau {#S4}

:::predire ref=K12 kp=QUANT-603.C2:cumul titre="Goutte à goutte"
Trois petits écarts, dans le même sens.
--- apres ---
Un petit écart qui **dure** en dit plus qu'un grand écart d'un jour.
:::

:::estompe ref=K13 kp=QUANT-603.C2:cumul montrer=0 titre="Il se vide, il se remplit"
**L'idée** : hier, plus l'écart, moins la tolérance.
--- etape but="Deux jours" ---
Un seau a un fond.
--- etape but="Le troisième" ---
Il se remplit.
--- etape but="Le quatrième" ---
N'oublie pas ce qu'il contient.
:::

:::carte ref=K14 kp=QUANT-603.C2:cumul titre="Le seau en code"
Une ligne fait tout le travail.
:::

:::carte ref=K16 kp=QUANT-603.C2:cumul titre="Un fond au seau"
Imagine un an de très beau temps.
:::

:::piege ref=K17 kp=QUANT-603.C2:cumul confiance=oui figure=seau titre="Depuis quand ?"
L'alarme sonne ce soir.
--- apres ---
Le jour de l'alarme est-il le jour de la rupture ? Non : remonte jusqu'au dernier fond.
:::

:::recap refs=P3,K15/1 kp=QUANT-603.C2:cumul titre="Le jour du débordement"
:::

## Une moyenne, ou deux ? {#S5}

:::predire ref=K18 kp=QUANT-603.C2:chow titre="54, ou 4"
Couper l'histoire en deux, est-ce utile ?
--- apres ---
Le **test de Chow** mesure ce que l'on gagne à couper à une date donnée.
:::

:::estompe ref=K19 kp=QUANT-603.C2:chow montrer=0 titre="Le score, pas à pas"
**L'idée** : la baisse d'erreur, comparée au bruit d'un jour.
--- etape but="Avant" ---
Des écarts, au carré.
--- etape but="La baisse" ---
Une moyenne, puis deux.
--- etape but="Le score" ---
Combien de fois le bruit ?
:::

:::carte ref=K21 kp=QUANT-603.C2:chow titre="Chow en code"
La fonction `erreur` est déjà prête.
:::

:::classer ref=K24 kp=QUANT-603.C2:chow titre="Quel outil ?"
Trois questions différentes.
:::

:::piege ref=K23 kp=QUANT-603.C2:chow confiance=oui titre="La meilleure de toutes les dates"
Ton ordinateur les a toutes essayées.
--- apres ---
Un seuil prévu pour un essai vaut-il pour cent essais ? Non : le meilleur de cent monte tout seul.
:::

:::recap refs=P4,K20/1 kp=QUANT-603.C2:chow titre="Le score de Chow"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=QUANT-603.C2:cumul titre="« Morte, ou malchanceuse ? »"
Il faut répondre sans hésiter.
:::

:::carte ref=K22 kp=QUANT-603.C2:cumul lire=def-surveiller titre="La surveillance"
Cinq gestes, dans l'ordre.
:::

:::carte ref=K29 kp=QUANT-603.C2:chow titre="Une condition oubliée"
Le calcul est juste. Le cadre, moins.
:::

:::carte ref=K30 kp=QUANT-603.C2:cumul titre="Deux nombres pour juger"
La date vraie, la date de l'alarme.
:::

:::recap refs=K28/1,K28/2 kp=QUANT-603.C2:retard titre="La facture des fausses alertes"
:::
