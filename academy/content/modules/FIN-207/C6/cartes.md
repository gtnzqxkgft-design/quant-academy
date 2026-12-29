## Dix minutes {#S1}

:::mission ref=K01 kp=FIN-207.C6:epreuve retour=S6 titre="Et si plus rien ne bougeait ?"
Il est midi moins dix. Ton modèle est ouvert, presque fini.
--- apres ---
Une case changée, une ligne lue : $1{,}5$ fois la mise, et $1{,}2$ si les acheteurs paient moins. Le modèle ne prédit rien ; il répond vite, et sans se contredire.
:::

:::predire ref=K02 kp=FIN-207.C6:epreuve confiance=oui titre="Cinq ans sans bouger"
Même EBITDA, même prix. Rien ne se passe, en apparence.
--- apres ---
Pendant que rien ne bouge, Tarvenne paie la banque, un peu chaque année.
:::

:::exemple ref=K03 kp=FIN-207.C6:montage pourquoi_apres=2 titre="Le jour de l'achat"
Avant tout calcul, une question simple : qui paie quoi, ce jour-là ?
--- etape but="Le prix des actions" ---
La société vaut $480$. Les actions valent ce qu'il en reste.
--- etape but="Tout ce qu'il faut payer" ---
Les **emplois**.
--- etape but="Le trou" ---
Les **ressources** : la banque, la caisse, et le fonds pour le reste.
:::

:::classer ref=K07 kp=FIN-207.C6:montage titre="Emploi ou ressource ?"
Un seul jour compte : celui de la signature.
--- apres ---
Une ligne oubliée ici fausse tout le reste, jusqu'au rendement.
:::

:::carte ref=K04/1 kp=FIN-207.C6:montage lire=prop-mise figure=emplois-ressources titre="À toi : la mise"
Deux colonnes de même hauteur. Cherche le morceau qui manque.
:::

## Un nouveau bilan {#S2}

:::estompe ref=K05 kp=FIN-207.C6:montage montrer=1 parties=b,c titre="Le soir de l'achat"
La société est la même qu'hier. Son bilan, non.
--- etape but="L'écart d'acquisition" ---
$450 - 150 = 300$ M€, payés en plus du bilan.
--- etape but="Les capitaux propres" ---
La mise, après les frais.
--- etape but="Le total de l'actif" ---
Quatre lignes à additionner.
:::

:::piege ref=K06 kp=FIN-207.C6:montage confiance=oui titre="Les anciens capitaux propres"
--- apres ---
On achète une société avec ses capitaux propres. On ne les compte pas deux fois.
:::

:::carte ref=K08/1 kp=FIN-207.C6:montage lire=def-ecart titre="À toi : l'écart"
Une soustraction, mais dans le bon sens.
:::

:::recap refs=K04/2,K08/2,P1 kp=FIN-207.C6:montage titre="Sans regarder"
:::

## La dette, année après année {#S3}

:::estompe ref=K09 kp=FIN-207.C6:dette montrer=1 parties=b,c titre="L'année 1"
À la main d'abord : tu sauras ce que le tableur doit trouver.
--- etape but="Avant impôt" ---
Intérêts : $300 \times 6$ % $= 18$. Donc $63 - 17 - 18 = 28$ M€.
--- etape but="Après impôt" ---
Il reste les trois quarts.
--- etape but="Pour la banque" ---
Ce qui est vraiment entré, moins ce qui est vraiment sorti.
:::

:::carte ref=K10/1 kp=FIN-207.C6:dette titre="À toi : la caisse disponible"
Quatre nombres, deux signes plus, deux signes moins.
:::

:::piege ref=K11 kp=FIN-207.C6:dette confiance=oui titre="Le serpent"
--- apres ---
Dans un modèle, chaque ligne ne doit dépendre que de lignes déjà calculées.
:::

:::carte ref=K12 kp=FIN-207.C6:dette titre="Le bon ordre"
Cinq lignes, et aucune ne doit attendre celle du dessous.
:::

:::carte ref=K13 kp=FIN-207.C6:dette titre="Pourquoi ce MIN ?"
Pense à la toute dernière année de la dette.
:::

:::carte ref=K14/1 kp=FIN-207.C6:dette titre="À toi : l'année d'après"
Moins de dette, donc moins d'intérêts : c'est l'effet boule de neige.
:::

:::recap refs=K10/2,K14/2,P2 kp=FIN-207.C6:dette titre="Sans regarder"
:::

## Le bilan qui surveille {#S4}

:::carte ref=K15 kp=FIN-207.C6:dette titre="Rembourser, est-ce perdre ?"
Deux nombres, une seule bonne ligne.
:::

:::carte ref=K17 kp=FIN-207.C6:dette titre="Quelles lignes bougent ?"
Vingt millions partent à la banque.
:::

:::piege ref=K16 kp=FIN-207.C6:dette confiance=oui titre="Toujours moins dix"
--- apres ---
Un écart qui ne change jamais est né le premier jour. Un écart qui grandit se répète chaque année.
:::

## Revendre {#S5}

:::exemple ref=K18 kp=FIN-207.C6:sortie pourquoi_apres=1 titre="Cinq ans plus tard"
Les ventes ont grandi de $5$ % par an, comme prévu.
--- etape but="La part du fonds" ---
Le prix, moins la dette, plus la caisse.
--- etape but="Le multiple" ---
Comparé à la mise de départ.
:::

:::carte ref=K19/1 kp=FIN-207.C6:sortie lire=prop-sortie titre="À toi : le multiple"
Toujours dans le même ordre : la banque, puis le fonds.
:::

:::manipuler ref=K20 kp=FIN-207.C6:sortie modele=fonction famille=affine m=8 p=-180 x=60 x_min=20 x_max=80 x_pas=2.5 niveau=200 nom_x="EBITDA de l'année 5" nom_y="part du fonds" unite_x="M€" unite_y="M€" sans=formule masquer=antecedent titre="Jusqu'où peut-on tomber ?"
Fais baisser l'EBITDA, et cherche le point où le fonds retrouve juste sa mise.
:::

:::fichier nom=tarvenne-lbo.xlsx ref=K25 kp=FIN-207.C6:sortie titre="Ton premier LBO complet" corrige=tarvenne-lbo-corrige.xlsx
Sur ordinateur. Remplis « Achat », puis « Calcul », de haut en bas. Le bilan doit tomber juste chaque année. Garde « Contrôles » pour la fin.
--- apres ---
Un achat, une dette, cinq bilans et un rendement, reliés entre eux. Dans « Scénarios », quatre avenirs t'attendent : change les hypothèses, et note ce que tu lis.
:::

:::recap refs=K19/2,P3 kp=FIN-207.C6:sortie titre="Sans regarder"
:::

## Comme en entretien {#S6}

:::exemple ref=K21 kp=FIN-207.C6:epreuve pourquoi_apres=2 titre="Le scénario de l'associée"
Croissance à zéro. Tout le reste est inchangé.
--- etape but="Le prix" ---
Même EBITDA, même multiple.
--- etape but="La part du fonds" ---
La dette, elle, a bougé.
--- etape but="Le multiple" ---
Comparé à $200$ M€.
:::

:::piege ref=K22 kp=FIN-207.C6:epreuve confiance=oui titre="« On ne perd rien »"
--- apres ---
Un rendement se juge avec son risque, jamais tout seul.
:::

:::predire ref=K24 kp=FIN-207.C6:epreuve confiance=oui titre="Quatre points de marge"
De $15$ à $11$ % : sur une feuille, cela ne se voit presque pas.
--- apres ---
Le levier grossit les petites déceptions autant que les petites réussites.
:::

:::estompe ref=K23 kp=FIN-207.C6:epreuve montrer=1 parties=b titre="La promesse faite à la banque"
Bien avant la revente, quelqu'un d'autre surveille l'EBITDA.
--- etape but="Le ratio" ---
$\frac{291}{44} \approx 6{,}6$ fois.
--- etape but="La suite" ---
Compare à la limite du contrat.
:::

:::carte ref=K31/1 kp=FIN-207.C6:epreuve titre="À toi : rien ne grandit"
D'autres sociétés, le même calme plat.
:::

:::predire ref=K29 kp=FIN-207.C6:montage confiance=oui titre="« Cinq minutes et une feuille »"
Le recruteur retourne son sablier.
--- apres ---
La suite s'enchaîne : dette, revente, multiple.
:::

:::carte ref=K30 kp=FIN-207.C6:sortie titre="De tête"
Quatre petites opérations. Écris la mise en premier.
:::

:::pont ref=K28 kp=FIN-207.C6:epreuve domaine=physique titre="Le pont, le vent et la foule"
Les ingénieurs font aussi des scénarios.
:::

:::carte ref=K26 kp=FIN-207.C6:epreuve figure=quatre-scenarios titre="L'associée revient"
Midi pile. Elle a son manteau sur le bras.
:::

:::carte ref=K27 kp=FIN-207.C6:epreuve titre="Relis ce candidat"
Trois phrases, une seule erreur.
:::

:::recap refs=K31/2,P4,K14/3 kp=FIN-207.C6:epreuve titre="Sans regarder"
:::
