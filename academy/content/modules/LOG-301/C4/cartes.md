## Deux camions se croisent {#S1}

:::mission ref=K01 kp=LOG-301.C4:tableau retour=S2 titre="Un coup de klaxon"
Les deux chauffeurs se connaissent. Ils se saluent d'un appel de phares, et chacun continue tout droit.
--- apres ---
**Le meilleur plan de chacun n'est pas le meilleur plan de tous.** Ce problème a été posé dès 1941 : des usines, des villes, un seul produit, qui livre qui ? Il se résout à la main, avec un tableau et des échanges. Il sert encore tous les jours, pour des palettes, des plannings ou des lits d'hôpital.
:::

:::predire ref=K02 kp=LOG-301.C4:depart titre="Chacun appelle son préféré"
Huit heures. Les téléphones sonnent en même temps. Chaque responsable de magasin connaît le bon numéro.
--- apres ---
**Une ressource limitée transforme mon choix en ton problème.** Tant que le stock suffit, « le moins cher pour chacun » est juste. Dès qu'il manque, il faut décider ensemble qui cède.
:::

## Le tableau des routes {#S2}

:::estompe ref=K03 kp=LOG-301.C4:tableau montrer=0 titre="Lignes et colonnes"
**L'idée** : les départs en lignes, les arrivées en colonnes.
--- etape but="Tout ce qui part de Nord" ---
Une ligne entière.
--- etape but="Tout ce qui arrive à Val" ---
Une colonne entière.
--- etape but="Ce qui ne part pas" ---
Une colonne de plus, et le compte est juste.
:::

:::piege ref=K04 kp=LOG-301.C4:tableau confiance=oui titre="La réserve de trop"
Hier, il restait des palettes. Aujourd'hui, il en manque. Il recopie le tableau d'hier.
--- apres ---
**L'imaginaire se place du côté où il manque quelqu'un.** Trop de stock : un magasin fictif. Trop de demande : un dépôt fictif. Relis ce que « livre » ce dépôt : c'est la liste des clients à prévenir.
:::

:::exemple ref=K05/3 kp=LOG-301.C4:tableau pourquoi_apres=1 titre="Ce que coûte la réserve"
Stocks : 25 et 60. Demande : 65. Garder une palette coûte 4 €.
--- etape but="Ce qui reste" ---
$85 - 65 = 20$ palettes.
--- etape but="En euros" ---
$20 \times 4 = 80$ €. Si garder coûte plus cher dans un dépôt que dans l'autre, la colonne « réserve » a deux tarifs différents. Le programme choisit alors aussi où laisser dormir le stock.
:::

:::carte ref=K06 kp=LOG-301.C4:tableau lire=def-transport titre="Ligne ou colonne ?"
Un tableau de tarifs, deux marges. Toutes les limites du modèle y sont écrites.
:::

:::predire ref=K07 kp=LOG-301.C4:tableau titre="Pas de demi-palette"
On a promis au chapitre 1 de surveiller les virgules. Les voici, ou pas.
--- apres ---
**Certains problèmes donnent des nombres entiers sans qu'on le demande.** Celui-ci en fait partie. Dès qu'on ajoute un camion à remplir ou un dépôt à ouvrir, cette chance disparaît.
:::

:::carte ref=K08 kp=LOG-301.C4:tableau titre="La route enneigée"
La barrière est baissée jusqu'en mars. Il faut le dire au programme.
:::

:::recap refs=P1,K05/1 kp=LOG-301.C4:tableau titre="Ce qui reste"
:::

## Un premier plan {#S3}

:::carte ref=K09 kp=LOG-301.C4:depart titre="En commençant par le coin"
La recette la plus rapide du monde. Elle ne lit même pas les tarifs.
:::

:::estompe ref=K10 kp=LOG-301.C4:depart montrer=0 titre="Le meilleur morceau d'abord"
**L'idée** : la case la moins chère, le plus possible. Puis la suivante.
--- etape but="La première case" ---
Le stock, ou le besoin ? Le plus petit des deux.
--- etape but="Quand Sud s'épuise" ---
Val est déjà servi.
--- etape but="La fin" ---
Ce qui manque vient d'où il en reste.
:::

:::piege ref=K11 kp=LOG-301.C4:depart confiance=oui titre="Un euro, quelle aubaine"
Quatre cases seulement. Il a déjà posé son crayon sur la première.
--- apres ---
**Un bon choix maintenant peut coûter cher plus tard.** Avant de prendre une case, regarde ce qu'elle laisse aux autres. Cette idée revient partout, des échecs aux finances d'une ville.
:::

:::exemple ref=K12/3 kp=LOG-301.C4:depart pourquoi_apres=1 titre="Croiser, ou ne pas croiser"
15 palettes partout. Dépôt 1 : 3 et 4 €. Dépôt 2 : 6 et 9 €.
--- etape but="Sans croiser" ---
$3 + 9 = 12$ € par paire de palettes.
--- etape but="En croisant" ---
$4 + 6 = 10$ €. On gagne 2 € par paire, soit 30 € en tout. Il a suffi de comparer deux sommes. Aucun des quatre tarifs, pris seul, ne le laissait voir.
:::

:::carte ref=K13 kp=LOG-301.C4:depart titre="La recette, en Python"
Huit lignes. Elles prennent, elles retirent, elles additionnent.
:::

:::predire ref=K14 kp=LOG-301.C4:depart titre="Mille routes"
Une carte de France couverte de traits. Le plan en garde quelques-uns.
--- apres ---
**Compter les routes utilisées est un contrôle en dix secondes.** Trop de routes, et tu sais qu'un meilleur plan existe, ou qu'il y en a un aussi bon et plus simple.
:::

:::recap refs=P2,K12/1 kp=LOG-301.C4:depart titre="Peu de routes, bien choisies"
:::

## Échanger en boucle {#S4}

:::predire ref=K15 kp=LOG-301.C4:boucle titre="Lille, Lyon, et retour"
Six cents kilomètres dans un sens. Six cents dans l'autre. Le même ciment.
--- apres ---
**On ne change jamais une seule livraison.** En déplacer une oblige à en déplacer trois autres, pour que tout le monde garde son compte. L'art est de choisir les quatre bonnes.
:::

:::estompe ref=K16 kp=LOG-301.C4:boucle montrer=0 titre="Réveiller la réserve"
**L'idée** : Sud a des palettes qui dorment, et il est moins cher pour Val.
--- etape but="Pour une palette" ---
Un tarif remplacé par un autre.
--- etape but="Jusqu'où ?" ---
Une des quatre quantités arrive à zéro.
--- etape but="Le nouveau total" ---
Le gain d'une palette, autant de fois que de palettes.
:::

:::exemple ref=K17/3 kp=LOG-301.C4:boucle pourquoi_apres=1 titre="Une boucle à quatre tarifs"
On ajoute des routes à 2 € et 9 €. On en allège deux à 7 € et 10 €. Vingt palettes.
--- etape but="Par palette" ---
$17 - 11 = 6$ € économisés.
--- etape but="En tout" ---
$20 \times 6 = 120$ €. Une des deux routes ajoutées coûte 9 €, presque autant que la plus chère. Prise seule, personne ne l'aurait choisie. Dans la boucle, elle paie sa place.
:::

:::manipuler ref=K18 kp=LOG-301.C4:boucle modele=fonction famille=affine m=-1 p=280 x=0 x_min=0 x_max=5 x_pas=1 y_min=272 y_max=282 niveau=276 nom_x="palettes déplacées" nom_y="coût en euros" sans=formule masquer=antecedent titre="Faire tourner la boucle"
Une palette à la fois fait le tour des quatre cases.
:::

:::carte ref=K19 kp=LOG-301.C4:boucle lire=def-boucle titre="La méthode du feutre"
Un tableau imprimé, un feutre, et une matinée devant toi.
:::

:::piege ref=K20 kp=LOG-301.C4:boucle confiance=oui titre="Neuf euros, c'est trop"
Il a surligné le tarif en rouge. Il attend que tu lui donnes raison.
--- apres ---
**Juge une route par ce qu'elle permet.** Elle peut coûter cher et libérer un quai, un camion ou un dépôt qui vaut bien plus. Couper la ligne la plus chère d'un budget pose le même problème.
:::

:::recap refs=P3,K17/1 kp=LOG-301.C4:boucle titre="Le tour des quatre cases"
:::

## La route de trop {#S5}

:::predire ref=K21 kp=LOG-301.C4:surcout titre="La seizième palette"
Baie rappelle. Il lui en faudrait une de plus, si ce n'est pas trop demander.
--- apres ---
**Un prix rendu, c'est le coût de la palette suivante.** Il permet de répondre au client tout de suite, avec un vrai chiffre, au lieu d'une moyenne qui ne correspond à aucun camion.
:::

:::estompe ref=K22 kp=LOG-301.C4:surcout montrer=0 titre="Cinq prix sur la carte"
**L'idée** : demande-toi ce que changerait une palette de plus, à cet endroit précis.
--- etape but="À Sud" ---
Elle évite un voyage à 9 €, contre un à 7.
--- etape but="À Val" ---
Le transport, plus la palette elle-même.
--- etape but="À Île" ---
Servie par un dépôt qui a du stock.
:::

:::carte ref=K23 kp=LOG-301.C4:surcout lire=def-surcout titre="Six euros pour cinq"
Tu peux avoir la même chose ailleurs, un peu moins cher.
:::

:::exemple ref=K24/3 kp=LOG-301.C4:surcout pourquoi_apres=1 titre="Deux euros de trop"
Tarif 6 €. La palette vaut 4 € au dépôt, et 8 € rendue.
--- etape but="Arrivée au magasin" ---
$6 + 4 = 10$ €.
--- etape but="Ce qu'elle vaut là-bas" ---
$10 - 8 = 2$ € de surcoût. Pour que la route serve, il faudrait un tarif de 4 €. Voilà un chiffre à donner au transporteur : « à 4 €, nous passons par vous ».
:::

:::piege ref=K25 kp=LOG-301.C4:surcout confiance=oui titre="Cinquante centimes de moins"
Le transporteur a appelé lui-même pour l'annoncer. Il est content de lui.
--- apres ---
**Un effort insuffisant ne change rien, un effort suffisant change tout.** Dis-lui combien il manque : c'est plus utile que « merci, on va voir ».
:::

:::carte ref=K26 kp=LOG-301.C4:surcout titre="Zéro tout rond"
La route est vide, et pourtant elle ne coûterait rien de plus.
:::

:::recap refs=P4,K24/1 kp=LOG-301.C4:surcout titre="De combien est-elle trop chère ?"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=LOG-301.C4:tableau titre="« Nous avons trop de stock »"
Une phrase de tous les jours. Il faut en faire une colonne.
--- apres ---
**Un personnage fictif, c'est une astuce de modélisation reconnue.** Nomme-la, et dis tout de suite ce que représente son tarif.
:::

:::carte ref=K28 kp=LOG-301.C4:depart titre="« Le plus proche, non ? »"
C'est ce que tout le monde fait. C'est peut-être ce que fait ton interlocuteur.
:::

:::piege ref=K29 kp=LOG-301.C4:boucle confiance=oui titre="« Sans logiciel »"
Il te tend une carte et un feutre. Ce n'est pas une plaisanterie.
--- apres ---
**Une méthode que l'on sait faire à la main est une méthode que l'on a comprise.** Et les équipes croient plus facilement un échange qu'elles ont vu sur une carte.
:::

:::carte ref=K30 kp=LOG-301.C4:surcout titre="« Laquelle fermer ? »"
La direction veut supprimer une route. Elle a déjà une idée.
:::

:::recap refs=K24/2 kp=LOG-301.C4:surcout titre="Encore un surcoût"
:::
