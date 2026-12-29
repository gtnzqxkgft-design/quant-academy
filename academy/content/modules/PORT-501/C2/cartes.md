## Un jeu gagnant {#S1}

:::mission ref=K01 kp=PORT-501.C2:kelly retour=S6 titre="La pièce truquée pour toi"
Tu as l'avantage. Reste à ne pas le gâcher.
--- apres ---
Savoir quoi acheter ne suffit pas : la **taille** de chaque mise décide de ce qu'il en reste.
:::

:::predire ref=K02 kp=PORT-501.C2:exces titre="Plus 50, moins 50"
Fais les deux étapes, l'une après l'autre.
--- apres ---
Plus une mise secoue ton argent, plus elle le freine. Ce frottement est au centre du chapitre.
:::

## Le même risque pour chacun {#S2}

:::predire ref=K03 kp=PORT-501.C2:cible titre="Le calme et l'agité"
Un même montant ne donne pas un même risque.
--- apres ---
La taille est **inversement proportionnelle** à la volatilité.
:::

:::estompe ref=K04 kp=PORT-501.C2:cible montrer=0 titre="Viser 10 % de volatilité"
**L'idée** : régler le montant, pas le marché.
--- etape but="La part" ---
Volatilité visée, sur volatilité de l'actif.
--- etape but="Le montant" ---
Une part du fonds.
--- etape but="Quand tout s'agite" ---
Refais le calcul.
:::

:::carte ref=K07 kp=PORT-501.C2:cible lire=prop-cible titre="Une règle, et un plafond"
Que se passe-t-il quand la volatilité devient minuscule ?
:::

:::piege ref=K06 kp=PORT-501.C2:cible confiance=oui titre="Un an de calme"
D'où vient ce nombre de 4 % ?
--- apres ---
Un risque mesuré est-il un risque contrôlé ? Pas tout à fait : il vient du passé. D'où le plafond.
:::

:::recap refs=P1,K05/1 kp=PORT-501.C2:cible titre="Deux positions"
:::

## Partir de la perte {#S3}

:::predire ref=K08 kp=PORT-501.C2:budget titre="Combien d'actions ?"
Commence par la fin : ce que tu acceptes de perdre.
--- apres ---
Taille = perte acceptée ÷ perte par action.
:::

:::estompe ref=K09 kp=PORT-501.C2:budget montrer=0 titre="Risquer 0,5 %"
**L'idée** : de la perte vers le montant.
--- etape but="La perte acceptée" ---
Un demi pour cent.
--- etape but="Le nombre d'actions" ---
Combien perd une action, à la sortie ?
--- etape but="Le montant" ---
Au prix d'achat.
:::

:::piege ref=K11 kp=PORT-501.C2:budget figure=saut confiance=oui titre="L'ordre de vente automatique"
Qui est là pour acheter, ce matin ?
--- apres ---
Un ordre de vente limite-t-il toujours la perte ? Non : le cours peut sauter par-dessus.
:::

:::estompe ref=K13 kp=PORT-501.C2:budget montrer=0 titre="Trois fois le même portefeuille"
**L'idée** : la corrélation change tout.
--- etape but="Indépendantes" ---
Additionne les carrés.
--- etape but="Ensemble" ---
Elles perdent le même jour.
--- etape but="En sens contraire" ---
L'une rembourse l'autre, en partie.
:::

:::recap refs=P2,K10/1 kp=PORT-501.C2:budget titre="Deux nombres d'actions"
:::

## La mise de Kelly {#S4}

:::predire ref=K14 kp=PORT-501.C2:kelly titre="Trois joueurs"
Imagine une petite série de pertes pour chacun.
--- apres ---
Une mise trop petite avance lentement. Une mise trop grande recule.
:::

:::estompe ref=K15 kp=PORT-501.C2:kelly montrer=0 titre="Quand le gain dépasse la perte"
**L'idée** : l'avantage, divisé par le gain.
--- etape but="Le gain moyen" ---
Ce que rapporte 1 € misé.
--- etape but="La mise" ---
Applique la formule.
--- etape but="Moins de chance" ---
Deux nombres changent.
:::

:::manipuler ref=K17 kp=PORT-501.C2:kelly modele=fonction famille=trinome a=-2 b=8 c=0 x=0 x_min=0 x_max=5 x_pas=0.5 y_min=-12 y_max=10 nom_x="levier" nom_y="croissance" unite_y=% sans=racines,delta,sommet,formule titre="La colline"
Monte, puis dépasse le sommet.
:::

:::carte ref=K19 kp=PORT-501.C2:kelly lire=prop-kelly titre="Simuler une fortune"
Chaque tour multiplie ce qui reste.
:::

:::exemple ref=K16/1 kp=PORT-501.C2:kelly pourquoi_apres=1 titre="Calculer une mise"
Chance de gagner : 0,65. Gain pour 1 € misé : 0,7 €.
--- etape but="La chance de perdre" ---
$1 - 0{,}65 = 0{,}35$.
--- etape but="Divisée par le gain" ---
$0{,}35 \div 0{,}7 = 0{,}5$.
--- etape but="La mise" ---
$0{,}65 - 0{,}5 = 0{,}15$, soit 15 % de ce que l'on a.
:::

:::recap refs=P3,K18/1 kp=PORT-501.C2:kelly titre="Une mise, un levier"
:::

## Miser trop {#S5}

:::piege ref=K20 kp=PORT-501.C2:exces confiance=oui titre="Le plus grand gain moyen"
Imagine 100 tours, tout misé à chaque fois.
--- apres ---
Le gain moyen suffit-il pour choisir ? Non : il mélange un cas fabuleux et des milliers de ruines.
:::

:::predire ref=K21 kp=PORT-501.C2:exces titre="Deux fois la bonne mise"
Repense à la colline.
--- apres ---
Miser trop coûte bien plus cher que miser trop peu.
:::

:::estompe ref=K22 kp=PORT-501.C2:exces montrer=0 figure=colline titre="Trois leviers"
**L'idée** : un gain qui suit $L$, un frottement qui suit $L^2$.
--- etape but="Au sommet" ---
Remplace $L$ par 2.
--- etape but="Au double" ---
Attention au carré.
--- etape but="À la moitié" ---
Compare avec le sommet.
:::

:::classer ref=K26 kp=PORT-501.C2:exces titre="Trois mises"
Place chacune par rapport à 20 %, puis à 40 %.
:::

:::carte ref=K24 kp=PORT-501.C2:exces titre="Une estimation trop belle"
Recalcule le bon levier.
:::

:::recap refs=P4,K23/1 kp=PORT-501.C2:exces titre="Deux croissances"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=PORT-501.C2:kelly titre="De l'estimation à la limite"
Quatre gestes, dans l'ordre.
:::

:::carte ref=K27/1 kp=PORT-501.C2:cible titre="Une mauvaise journée ordinaire"
De l'année au jour, avec une racine.
:::

:::carte ref=K28 kp=PORT-501.C2:budget titre="Dix budgets égaux"
Compte les vrais paris.
:::

:::carte ref=K29/1 kp=PORT-501.C2:budget titre="Le risque d'un panier"
La corrélation se cache sous la racine.
:::

:::carte ref=K30 kp=PORT-501.C2:exces titre="La théorie et les clients"
Qui peut supporter ce chemin ?
:::

:::recap refs=K18/2,K18/3 kp=PORT-501.C2:kelly titre="Deux derniers leviers"
:::
