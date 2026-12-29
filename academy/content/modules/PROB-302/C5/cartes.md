## Le policier et le voleur {#S1}

:::mission ref=K01 kp=PROB-302.C5:endogene retour=S7 titre="Le policier et le voleur"
Des milliers de villes, un coefficient très net. Que prouve-t-il ?
--- apres ---
Une régression mesure un lien, pas une cause. Pour passer de l'un à l'autre, il faut savoir d'où viennent les variations de $x$.
:::

:::predire ref=K02 kp=PROB-302.C5:omise titre="Les camions rouges"
Faut-il envoyer moins de pompiers ?
--- apres ---
Une **variable oubliée** agit sur $y$ et suit $x$. Son effet est attribué à $x$, qui n'y est pour rien.
:::

## La variable oubliée {#S2}

:::exemple ref=K03/1 kp=PROB-302.C5:omise pourquoi_apres=1 titre="Combien de trop ?"
L'effet de $z$ vaut 6. Quand $x$ monte de 1, $z$ monte de 0,1.
--- etape but="Le chemin caché" ---
$x$ monte de 1, donc $z$ monte de 0,1.
--- etape but="Son effet" ---
$6 \times 0{,}1 = 0{,}6$ : c'est le biais.
:::

:::estompe ref=K04 kp=PROB-302.C5:omise montrer=0 titre="Modèle court, modèle long"
**L'idée** : la différence entre les deux modèles est le biais.
--- etape but="Le biais" ---
$5 - 3 = 2$.
--- etape but="Le lien" ---
$2 \div 4 = 0{,}5$.
--- etape but="En pourcentage" ---
$2 \div 3 \approx 66{,}7$ %.
:::

:::classer ref=K05 kp=PROB-302.C5:omise titre="Trop haut, trop bas ?"
Souvent, on ne connaît pas le biais, mais on connaît son sens.
:::

:::manipuler modele=fonction famille=affine m=4 p=3 x=0 x_min=-1 x_max=1 x_pas=0.25 y_min=-2 y_max=8 nom_x="lien avec x" nom_y="coefficient affiché" sans=formule,racines ref=K06 kp=PROB-302.C5:omise titre="Un effet qui disparaît"
Au centre, aucun lien : on lit la vraie pente.
--- apres ---
« Aucun effet » peut vouloir dire : deux effets qui se cachent l'un l'autre.
:::

:::recap refs=P1,K03/2 kp=PROB-302.C5:omise titre="Effet, fois lien"
:::

## Que faut-il ajouter ? {#S3}

:::carte ref=K07 kp=PROB-302.C5:controle titre="Le nouveau poste"
Une variable très liée au salaire. Trop liée ?
:::

:::carte ref=K28/1 kp=PROB-302.C5:controle figure=deux-chemins lire=def-controle titre="Deux chemins"
La formation agit deux fois.
:::

:::classer ref=K09 kp=PROB-302.C5:controle titre="Ajouter, ou pas ?"
Dessine les flèches avant de répondre.
:::

:::piege ref=K08 kp=PROB-302.C5:controle confiance=oui titre="Bon dossier, mauvais contact ?"
Dix mille employés, un lien très net.
--- apres ---
Avant de lire un résultat, demande qui a été retiré de l'échantillon, et pourquoi.
:::

:::recap refs=P2,K28/2 kp=PROB-302.C5:controle titre="Effet total"
:::

## Les variables jumelles {#S4}

:::predire ref=K10 kp=PROB-302.C5:jumelles titre="À l'unisson"
Deux voix, un seul son.
--- apres ---
C'est la **multicolinéarité** : pour séparer deux effets, il faut des moments où une seule variable bouge.
:::

:::carte ref=K11/1 kp=PROB-302.C5:jumelles lire=prop-vif titre="Mesurer la ressemblance"
On explique une variable par les autres.
:::

:::estompe ref=K12 kp=PROB-302.C5:jumelles montrer=0 titre="Une marge qui explose"
**L'idée** : le facteur, sa racine, puis la marge.
--- etape but="Le facteur" ---
$1 \div 0{,}04 = 25$.
--- etape but="Sa racine" ---
$\sqrt{25} = 5$.
--- etape but="La marge" ---
$5 \times 0{,}1 = 0{,}5$.
:::

:::carte ref=K13 kp=PROB-302.C5:jumelles titre="Ce qui résiste"
Tout n'est pas perdu.
:::

:::piege ref=K14 kp=PROB-302.C5:jumelles confiance=oui titre="La règle du 10"
Une règle que l'on applique sans réfléchir.
--- apres ---
Retirer une cause commune soigne le tableau, pas la vérité.
:::

:::recap refs=P3,K11/2 kp=PROB-302.C5:jumelles titre="Deux facteurs"
:::

## Quand x n'est pas innocent {#S5}

:::classer ref=K15 kp=PROB-302.C5:endogene titre="Trois sources"
Le même mal, trois origines.
:::

:::carte ref=K16/1 kp=PROB-302.C5:endogene lire=prop-attenuation titre="Un thermomètre qui tremble"
$x$ n'est connu qu'à peu près.
:::

:::carte ref=K17 kp=PROB-302.C5:endogene titre="Et si c'est y ?"
Même bruit, autre endroit.
:::

:::carte ref=K18 kp=PROB-302.C5:endogene titre="Le prix des roses"
Cent jours, une pente étonnante.
:::

:::recap refs=P4,K16/2 kp=PROB-302.C5:endogene titre="Tiré vers zéro"
:::

## Un coup de pouce du hasard {#S6}

:::predire ref=K19 kp=PROB-302.C5:instrument titre="La loterie"
Le hasard a fait une partie du travail.
--- apres ---
Un **instrument** est une poussée extérieure sur $x$, sans lien avec les causes cachées.
:::

:::estompe ref=K20 kp=PROB-302.C5:instrument montrer=0 titre="L'effet de la formation"
**L'idée** : comparer les deux effets du tirage.
--- etape but="Sur le salaire" ---
$2\,040 - 2\,000 = 40$ €.
--- etape but="Sur la participation" ---
$0{,}5 - 0{,}1 = 0{,}4$.
--- etape but="Le rapport" ---
$40 \div 0{,}4 = 100$ €.
:::

:::classer ref=K22 kp=PROB-302.C5:instrument figure=instrument titre="Trois candidats"
$u$ : les causes que l'on ne voit pas.
:::

:::carte ref=K21/1 kp=PROB-302.C5:instrument lire=prop-iv titre="Un rapport de deux effets"
Une seule division.
:::

:::carte ref=K23 kp=PROB-302.C5:instrument titre="Les doubles moindres carrés"
Deux régressions, dans le bon ordre.
:::

:::piege ref=K24 kp=PROB-302.C5:instrument confiance=oui titre="Une toute petite poussée"
L'instrument est tiré au sort. Cela suffit-il ?
--- apres ---
Un instrument doit être propre, **et** assez fort.
:::

:::recap refs=P5,K21/2 kp=PROB-302.C5:instrument titre="Deux rapports"
:::

## Comme un quant {#S7}

:::carte ref=K26 kp=PROB-302.C5:omise titre="Le talent, ou le facteur ?"
Un alpha très flatteur.
:::

:::carte ref=K29/1 kp=PROB-302.C5:jumelles titre="Mieux ensemble que séparés"
Deux indices, un seul risque bien mesuré.
:::

:::carte ref=K27 kp=PROB-302.C5:endogene titre="Prévoir, ou décider ?"
La question à poser avant toutes les autres.
:::

:::carte ref=K25 kp=PROB-302.C5:instrument titre="La condition invisible"
Le jury demande : « et comment le savez-vous ? »
:::

:::recap refs=K30/2,K03/3 kp=PROB-302.C5:omise titre="Retirer le biais"
:::
