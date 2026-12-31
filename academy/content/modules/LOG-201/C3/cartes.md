## Quatre jours d'attente {#S1}

:::mission ref=K01 kp=LOG-201.C3:marge retour=S2 titre="Il en reste 80"
Tu tiens le stock d'un magasin de vélos. L'étagère baisse, et le téléphone du fournisseur est devant toi.
--- apres ---
**Commander pour la moyenne, c'est accepter de manquer une fois sur deux.** Le niveau où l'on commande contient deux morceaux : ce que l'on attend, et une marge pour ce qui s'en écarte.
:::

:::predire ref=K02 kp=LOG-201.C3:prix titre="Quatre points de plus"
Le stock de sécurité est la marge gardée contre l'imprévu. Ton directeur la trouve trop mince.
--- apres ---
**Les derniers points de service sont les plus chers.** Pour couvrir des cas plus rares, il faut aller chercher des demandes plus fortes.
:::

## Une marge au-dessus de la moyenne {#S2}

:::predire ref=K03 kp=LOG-201.C3:marge titre="D'un jour à quatre"
L'écart-type dit de combien les ventes s'éloignent d'habitude de leur moyenne.
--- apres ---
**Les variances s'ajoutent, pas les écarts-types.** Un jour fort compense parfois un jour faible. L'écart-type de $n$ jours sans lien est celui d'un jour, multiplié par $\sqrt{n}$.
:::

:::estompe ref=K04 kp=LOG-201.C3:marge montrer=0 titre="Du café pour neuf jours"
**L'idée** : prévois la moyenne, puis protège-toi des écarts.
--- etape but="Ce que l'on attend" ---
Les ventes d'un jour, répétées.
--- etape but="Ce qui peut varier" ---
Prends la racine du nombre de jours.
--- etape but="Le niveau où l'on commande" ---
Réunis les deux morceaux.
:::

:::exemple ref=K05/3 kp=LOG-201.C3:marge pourquoi_apres=1 titre="Vingt-cinq jours d'attente"
L'écart-type d'un jour est de 12 boîtes.
--- etape but="L'écart-type de l'attente" ---
$12 \times \sqrt{25} = 60$ boîtes.
--- etape but="La marge" ---
$1{,}65 \times 60 = 99$ boîtes.
:::

:::piege ref=K06 kp=LOG-201.C3:marge confiance=oui titre="Le fournisseur plus lointain"
Il est moins cher. Il faut seulement l'attendre plus longtemps.
--- apres ---
**La marge suit la racine du délai.** La demande moyenne de l'attente, elle, est bien multipliée par quatre : ce sont deux morceaux différents du stock.
:::

:::carte ref=K07 kp=LOG-201.C3:marge titre="Des boîtes qui n'ont pas servi"
Le camion se gare. Tu comptes ce qui reste sur l'étagère.
:::

:::recap refs=P1,K05/1 kp=LOG-201.C3:marge titre="La marge, encore une fois"
:::

## Quand le camion aussi est irrégulier {#S3}

:::predire ref=K08 kp=LOG-201.C3:delai titre="Anna ou Bruno"
Même produit, même prix. Il faut choisir un fournisseur.
--- apres ---
**Un délai long mais sûr se prévoit ; un délai qui bouge se couvre.** L'irrégularité du fournisseur se paie dans ton propre entrepôt.
:::

:::estompe ref=K09 kp=LOG-201.C3:delai montrer=0 titre="Deux sources d'imprévu"
**L'idée** : une variance pour les ventes, une pour le délai.
--- etape but="Les ventes" ---
Nombre de jours × (écart-type d'un jour)².
--- etape but="Le délai" ---
(Ventes d'un jour)² × (écart-type du délai)².
--- etape but="Les deux ensemble" ---
Additionne, puis reviens à des boîtes.
:::

:::manipuler ref=K10 kp=LOG-201.C3:delai modele=fonction famille=affine m=50 p=0 x=1 x_min=0 x_max=5 x_pas=0.5 y_min=0 y_max=250 niveau=150 nom_x="écart-type du délai" nom_y="boîtes d'écart-type" sans=formule masquer=antecedent titre="Un délai de plus en plus irrégulier"
Les ventes ne bougent pas. L'imprévu monte quand même.
:::

:::exemple ref=K11/3 kp=LOG-201.C3:delai pourquoi_apres=1 titre="Soixante ventes par jour"
Ventes : écart-type 25. Délai : 4 jours, écart-type 2 jours.
--- etape but="Les deux variances" ---
Ventes : $4 \times 25^2 = 2\,500$. Délai : $60^2 \times 2^2 = 14\,400$.
--- etape but="L'écart-type total" ---
$\sqrt{16\,900} = 130$ boîtes.
:::

:::piege ref=K12 kp=LOG-201.C3:delai confiance=oui titre="« Livraison en 5 jours »"
C'est écrit, signé, tamponné.
--- apres ---
**Un délai promis n'est pas un délai mesuré.** Note la date de chaque commande et celle de chaque réception : l'écart-type sort de ces deux colonnes.
:::

:::carte ref=K13 kp=LOG-201.C3:delai titre="Tout le calcul, étape par étape"
Une collègue reprend ton tableur demain. Laisse-lui une procédure.
:::

:::recap refs=P2,K11/1 kp=LOG-201.C3:delai titre="Réunir deux imprévus"
:::

## Deux taux de service {#S4}

:::predire ref=K14 kp=LOG-201.C3:taux titre="Quatre clients déçus"
Tu relis le cahier de l'année.
--- apres ---
**Compter des périodes ou compter des clients donne deux nombres.** Même dans une période avec rupture, presque tous les clients avaient été servis avant.
:::

:::classer ref=K15 kp=LOG-201.C3:taux titre="Que compte-t-on ?"
Trois phrases lues dans trois rapports.
:::

:::exemple ref=K16/3 kp=LOG-201.C3:taux pourquoi_apres=1 titre="Quatre boîtes sur huit cents"
On demande 800 boîtes par cycle. Il en manque 4 en moyenne.
--- etape but="La part qui manque" ---
$4 \div 800 = 0{,}5$ %.
--- etape but="La part servie" ---
$100 - 0{,}5 = 99{,}5$ %.
:::

:::piege ref=K17 kp=LOG-201.C3:taux confiance=oui titre="98 % dans le contrat"
Le collègue a trouvé la bonne ligne dans la table des coefficients.
--- apres ---
**Le coefficient règle le service par cycle.** Avec de grosses livraisons, la part servie est en général plus élevée. Lis dans le contrat ce qui est compté, avant d'ouvrir la table.
:::

:::carte ref=K18 kp=LOG-201.C3:taux titre="Traduire un taux en ruptures"
Un pourcentage parle peu à un chef de rayon. Donne-lui un nombre de fois.
:::

:::carte ref=K19 kp=LOG-201.C3:taux titre="Des pâtes et des bougies"
Ils sont sur la même ligne du rapport.
:::

:::recap refs=P3,K16/1 kp=LOG-201.C3:taux titre="La part servie"
:::

## De 95 à 99 %, et les limites du calcul {#S5}

:::predire ref=K20 kp=LOG-201.C3:prix titre="La table des coefficients"
Elle vient de la **loi normale** : une courbe en cloche, où les grands écarts sont de plus en plus rares.
--- apres ---
**Zéro rupture n'est pas un réglage de cette formule.** Chaque marche vers 100 % demande plus de stock que la précédente.
:::

:::estompe ref=K21 kp=LOG-201.C3:prix montrer=0 titre="Chiffrer le passage"
**L'idée** : ne compte que ce que la décision change.
--- etape but="Le stock d'aujourd'hui" ---
Le coefficient de 95 %, fois l'écart-type.
--- etape but="Le supplément" ---
Refais-le à 99 %, puis compare.
--- etape but="Son prix chaque année" ---
Combien coûte une boîte gardée un an ?
:::

:::exemple ref=K22/3 kp=LOG-201.C3:prix pourquoi_apres=1 titre="Deux euros par boîte"
Écart-type de l'attente : 150 boîtes. Garde : 2 € par boîte et par an.
--- etape but="Les boîtes en plus" ---
$(2{,}33 - 1{,}65) \times 150 = 102$ boîtes.
--- etape but="Le coût en plus" ---
$102 \times 2 = 204$ € par an.
:::

:::carte ref=K23 kp=LOG-201.C3:prix titre="Du sérum et des stylos"
Tout est dans la même réserve, avec le même objectif.
:::

:::piege ref=K24 kp=LOG-201.C3:prix confiance=oui titre="La pièce qui ne se vend presque pas"
Le tableur a rempli la case comme les autres.
--- apres ---
**La formule suppose des ventes proches d'une cloche.** Pour une pièce rare, regarde les commandes passées une par une, et demande ce que coûte une machine arrêtée.
:::

:::carte ref=K25 kp=LOG-201.C3:prix titre="Une semaine de canicule"
Les packs d'eau partent depuis lundi.
:::

:::carte ref=K26 kp=LOG-201.C3:prix titre="Le prix d'une rupture"
Le supplément est chiffré. Il manque l'autre côté de la balance.
:::

:::recap refs=P4,K22/1 kp=LOG-201.C3:prix titre="Le supplément, et lui seul"
:::

## Comme en entretien {#S6}

:::carte ref=K27 kp=LOG-201.C3:marge titre="La question simple"
Elle ouvre souvent la discussion. Une phrase suffit.
:::

:::carte ref=K28 kp=LOG-201.C3:taux titre="Un taux annoncé"
Il est écrit en grand sur la diapositive.
:::

:::predire ref=K29 kp=LOG-201.C3:prix titre="« Passez tout à 99 % »"
Le ton est ferme. On attend ta réaction.
--- apres ---
**Transforme un ordre en choix chiffré.** Un prix, un effet, une proposition : la personne en face peut décider, et tu n'as dit ni oui ni non trop vite.
:::

:::carte ref=K30 kp=LOG-201.C3:delai titre="Par où commencer ?"
On te montre deux nombres et une réserve pleine.
:::

:::recap refs=K22/2 kp=LOG-201.C3:prix titre="Avant de partir"
:::
