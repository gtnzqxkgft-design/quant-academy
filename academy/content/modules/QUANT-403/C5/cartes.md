## Le rebond qui ruine {#S1}

:::mission ref=K01 kp=QUANT-403.C5:retour retour=S6 titre="Une bonne nouvelle, sauf pour lui"
Que possède-t-il ? Que doit-il ?
--- apres ---
Daniel et Moskowitz ont étudié ces **retournements brutaux** : ils viennent après une chute du marché, quand il est agité, et pendant le rebond.
:::

:::predire ref=K02 kp=QUANT-403.C5:retour titre="Huit contre quarante-cinq"
Les deux groupes montent. Et toi ?
--- apres ---
Une stratégie « neutre » peut perdre plus que le marché ne gagne.
:::

## Une forme dangereuse {#S2}

:::estompe ref=K03 kp=QUANT-403.C5:retour montrer=0 titre="Deux mois, dix ans"
**L'idée** : chaque perte porte sur ce qui reste.
--- etape but="Le premier mois" ---
80 % de 100.
--- etape but="Le deuxième" ---
La moitié du reste.
--- etape but="Le chemin du retour" ---
Rapporte au capital restant.
:::

:::classer ref=K04 kp=QUANT-403.C5:retour titre="Trois formes"
Cherche le mois qui domine les autres.
:::

:::piege ref=K05 kp=QUANT-403.C5:retour confiance=oui titre="Même ratio, même risque ?"
Que se passe-t-il le pire jour ?
--- apres ---
Deux ratios de Sharpe égaux disent-ils tout ? Non : regarde aussi la pire perte et l'asymétrie.
:::

:::carte ref=K06 kp=QUANT-403.C5:retour titre="Mesurer la forme"
Un cube garde le signe.
:::

:::recap refs=P1,K07/1 kp=QUANT-403.C5:retour titre="Deux mois de rebond"
:::

## Pourquoi les perdantes bondissent {#S3}

:::predire ref=K08 kp=QUANT-403.C5:cause titre="Au bord de la faillite"
Que reste-t-il aux actionnaires ?
--- apres ---
Plus la dette est lourde, plus l'action **amplifie** le moindre espoir.
:::

:::estompe ref=K09 kp=QUANT-403.C5:cause montrer=0 figure=dettes titre="Dix pour cent, ou deux cents ?"
**L'idée** : la dette ne bouge pas, tout le reste va aux actionnaires.
--- etape but="Avant" ---
Actifs moins dettes.
--- etape but="Après" ---
Mêmes dettes, plus d'actifs.
--- etape but="La hausse" ---
Le gain, rapporté au départ.
:::

:::manipuler ref=K11 kp=QUANT-403.C5:cause modele=fonction famille=affine m=-0.5 p=2 x=0 x_min=0 x_max=10 x_pas=1 y_min=-3 y_max=3 nom_x="hausse du marché" nom_y="ton gain" unite_x=% unite_y=% sans=formule masquer=racines titre="Quand le marché remonte"
Fais monter le marché, point par point.
:::

:::carte ref=K12 kp=QUANT-403.C5:cause titre="Trois moments"
Où sont les perdantes les plus fragiles ?
:::

:::carte ref=K13 kp=QUANT-403.C5:cause titre="Une alerte, en Python"
Deux conditions réunies.
:::

:::recap refs=P2,K10/1 kp=QUANT-403.C5:cause titre="Avec une dette"
:::

## Réduire à temps {#S4}

:::predire ref=K14 kp=QUANT-403.C5:reduction titre="Au hasard, ou pas ?"
Pense aux semaines qui entourent un krach.
--- apres ---
On ne prévoit pas la perte. On voit venir **l'agitation**.
:::

:::estompe ref=K15 kp=QUANT-403.C5:reduction montrer=0 titre="Quatre fois moins"
**L'idée** : la taille se règle avant le mois.
--- etape but="La taille" ---
Voulue ÷ mesurée.
--- etape but="La perte" ---
Taille × résultat.
--- etape but="Le chemin du retour" ---
Depuis 90, pas depuis 60.
:::

:::piege ref=K17 kp=QUANT-403.C5:reduction confiance=oui titre="Des pertes minuscules"
Quel jour choisit-il sa taille ?
--- apres ---
Un résultat trop beau est-il une bonne nouvelle ? C'est d'abord une raison de chercher l'erreur de date.
:::

:::carte ref=K18 kp=QUANT-403.C5:reduction titre="Réduire, jamais emprunter"
Au plus la taille normale.
:::

:::exemple ref=K16/2 kp=QUANT-403.C5:reduction pourquoi_apres=1 titre="Un mois à −28 %"
Volatilité voulue 10 %, mesurée 35 %.
--- etape but="La taille" ---
$10 \div 35 \approx 0{,}29$.
--- etape but="La perte" ---
$0{,}29 \times (-28) \approx -8$ %.
--- etape but="La comparaison" ---
Vingt points sauvés, ce mois-là.
:::

:::recap refs=P3,K16/1 kp=QUANT-403.C5:reduction titre="Deux mois réduits"
:::

## Une règle honnête {#S5}

:::predire ref=K19 kp=QUANT-403.C5:honnete titre="Sauf en mars 2009"
Quand cette ligne a-t-elle été écrite ?
--- apres ---
Une bonne règle s'écrit **sans connaître** la date de l'accident.
:::

:::estompe ref=K20 kp=QUANT-403.C5:honnete montrer=0 titre="Vingt-cinq, ou cinq ?"
**L'idée** : comparer là où l'on a choisi, puis ailleurs.
--- etape but="Où l'on a choisi" ---
Avant et après la règle.
--- etape but="Ailleurs" ---
Le même calcul.
--- etape but="L'annonce" ---
Quelle période est encore neuve ?
:::

:::classer ref=K22 kp=QUANT-403.C5:honnete titre="Trois périodes, trois travaux"
Régler, choisir, juger.
:::

:::carte ref=K23 kp=QUANT-403.C5:honnete titre="Quatre seuils, un résultat"
Pic isolé, ou plateau ?
:::

:::recap refs=P4,K21/1 kp=QUANT-403.C5:honnete titre="Ce que coûte la réduction"
:::

## Comme en entretien {#S6}

:::carte ref=K26 kp=QUANT-403.C5:reduction lire=def-reduction titre="Un mois, dans l'ordre"
Mesurer d'abord.
:::

:::carte ref=K24 kp=QUANT-403.C5:retour titre="Avec un levier de trois"
Trois fois la perte, un seul capital.
:::

:::carte ref=K25 kp=QUANT-403.C5:cause titre="Un mélange qui amortit"
Qui possède les perdantes ?
:::

:::piege ref=K27 kp=QUANT-403.C5:retour confiance=oui titre="Dix ans tranquilles"
Combien d'accidents attendais-tu en dix ans ?
--- apres ---
L'absence d'accident prouve-t-elle la sécurité ? Pas quand l'accident est rare par nature.
:::

:::carte ref=K28 kp=QUANT-403.C5:cause titre="Ne plus vendre les ruines"
Que gagnes-tu, que perds-tu ?
:::

:::carte ref=K29 kp=QUANT-403.C5:honnete titre="La question de l'investisseur"
Le pire est-il derrière nous ?
:::

:::recap refs=K30/1,K30/2 kp=QUANT-403.C5:retour titre="Deux mois de suite"
:::
