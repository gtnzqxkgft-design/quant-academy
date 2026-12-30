## La camionnette {#S1}

:::mission ref=K01 kp=IA-401.C5:reutiliser retour=S3 titre="La camionnette"
Les clés sont sur la table. Le client attend.
--- apres ---
**On n'apprend presque jamais de zéro.** Les réseaux non plus : on prend celui qui sait déjà voir, et on lui apprend le détail qui manque. Avec cent images, on obtient ce qui en demanderait des milliers.
:::

:::predire ref=K02 kp=IA-401.C5:architectures titre="De bouche à oreille"
Vingt étapes, vingt petites erreurs.
--- apres ---
**Garder l'original, n'ajouter que la correction.** Cette idée d'une ligne a permis d'empiler plus de cent couches. Elle se cache dans presque tous les grands modèles.
:::

## Des réseaux profonds {#S2}

:::exemple ref=K03/3 kp=IA-401.C5:architectures figure=raccourci pourquoi_apres=1 titre="Un bloc et son raccourci"
Entrée 4, correction −3.
--- etape but="Le chemin du haut" ---
L'entrée passe telle quelle : 4.
--- etape but="L'addition" ---
$4 - 3 = 1$. Le bloc n'a pas besoin de tout reconstruire. Il apprend seulement ce qu'il faut changer, et s'il n'y a rien à changer, il lui suffit de rendre zéro.
:::

:::carte ref=K04 kp=IA-401.C5:architectures lire=prop-raccourci titre="Une pente qui survit"
Un, plus un peu.
:::

:::estompe ref=K05 kp=IA-401.C5:architectures montrer=0 titre="Un grand, ou deux petits ?"
**L'idée** : comparer les poids, puis la vue.
--- etape but="Le grand filtre" ---
Vingt-cinq points, dix entrées, dix sorties.
--- etape but="Les deux petits" ---
Neuf points, et deux couches.
--- etape but="La vue" ---
Chaque couche de 3 ajoute un point de chaque côté.
:::

:::carte ref=K06 kp=IA-401.C5:architectures titre="Une seule addition"
Tout est dans un signe.
:::

:::carte ref=K07 kp=IA-401.C5:architectures titre="Le nouveau venu"
Il ne sait rien faire. Est-ce qu'il gêne ?
:::

:::carte ref=K09 kp=IA-401.C5:architectures titre="Quatre noms"
Chacun a débloqué une idée.
:::

:::piege ref=K08 kp=IA-401.C5:architectures confiance=oui titre="« Au moins aussi bien »"
Trente couches de plus ne peuvent pas nuire. Il suffit qu'elles ne fassent rien.
--- apres ---
Et avec des raccourcis ? **Ne rien faire devient facile : il suffit de poids nuls.** Le réseau profond peut alors vraiment imiter le petit, puis le dépasser.
:::

:::recap refs=P1,K03/1 kp=IA-401.C5:architectures titre="Les raccourcis"
:::

## Garder le corps, changer la tête {#S3}

:::exemple ref=K10/3 kp=IA-401.C5:reutiliser figure=gel pourquoi_apres=1 titre="Une petite tête"
64 traits, 10 catégories.
--- etape but="Les poids" ---
$64 \times 10 = 640$.
--- etape but="Les biais" ---
Dix de plus : 650. Le corps, lui, peut en contenir des millions. Mais il est gelé : on n'a que 650 nombres à trouver, et quelques centaines d'images suffisent souvent.
:::

:::carte ref=K11 kp=IA-401.C5:reutiliser titre="Quelle part ?"
Presque tout le réseau dort.
:::

:::estompe ref=K12 kp=IA-401.C5:reutiliser montrer=2 titre="Le gel"
**L'idée** : une liste de noms que l'on ne touche pas.
--- etape but="Parcourir" ---
Chaque partie a un nom et un poids.
--- etape but="Le cas ordinaire" ---
On recule de pas × pente.
--- etape but="Le cas gelé" ---
Que rend-on pour une partie gelée ?
:::

:::classer ref=K13 kp=IA-401.C5:reutiliser titre="Que garde-t-on ?"
Six races de chiens, un réseau qui en a vu d'autres.
:::

:::carte ref=K14 kp=IA-401.C5:reutiliser titre="La même préparation"
Il a appris avec des lunettes. Tu les lui retires.
:::

:::piege ref=K15 kp=IA-401.C5:reutiliser confiance=oui titre="« Sans entraînement »"
Le chef de projet vient d'économiser trois mois.
--- apres ---
Combien d'exemples faut-il alors ? **Quelques dizaines par catégorie, souvent.** Commence avec ce que tu as, trace la courbe, et vois si des images de plus l'améliorent.
:::

:::recap refs=P2,K10/1 kp=IA-401.C5:reutiliser titre="Le corps et la tête"
:::

## Ajuster en douceur {#S4}

:::exemple ref=K16/3 kp=IA-401.C5:ajuster pourquoi_apres=1 titre="Deux vitesses"
Pas de la tête 0,5. Le corps avance cinq fois moins vite. Poids 3, pente 4.
--- etape but="Le pas du corps" ---
$0{,}5 / 5 = 0{,}1$.
--- etape but="Le nouveau poids" ---
$3 - 0{,}1 \times 4 = 2{,}6$. Avec le pas de la tête, il serait tombé à 1. Le corps a appris sur des millions d'images : on le bouge avec précaution.
:::

:::carte ref=K17 kp=IA-401.C5:ajuster titre="Du début à la fin"
Cinq gestes. Le quatrième sauve le projet.
:::

:::carte ref=K18 kp=IA-401.C5:ajuster titre="Pourquoi attendre ?"
Tout est prêt. On pourrait tout lancer maintenant.
:::

:::carte ref=K20 kp=IA-401.C5:ajuster titre="Un pas de trop"
Le même poids, la même pente, deux pas.
:::

:::piege ref=K21 kp=IA-401.C5:ajuster confiance=oui titre="« Ça ira plus vite »"
Un seul nombre changé dans le réglage. Il fallait gagner du temps.
--- apres ---
Comment l'éviter ? **Note toujours le résultat de la tête seule.** Si l'ajustement fait moins bien, tu reviens en arrière.
:::

:::recap refs=P3,K16/1 kp=IA-401.C5:ajuster titre="L'ajustement"
:::

## Quand réutiliser ? {#S5}

:::exemple ref=K23/3 kp=IA-401.C5:choisir pourquoi_apres=1 titre="Une fois suffit"
2 000 images, 50 millièmes de seconde, 10 passages.
--- etape but="Un passage" ---
$2\,000 \times 0{,}05 = 100$ secondes.
--- etape but="L'économie" ---
Neuf passages évités : 900 secondes. Le corps gelé donne toujours les mêmes traits : on les range dans un tableau, et la tête s'entraîne en un clin d'œil. Attention : cela interdit de fabriquer de nouvelles variantes à chaque passage.
:::

:::classer ref=K22 kp=IA-401.C5:choisir titre="Trois projets"
Combien d'images ? Et quelle ressemblance ?
:::

:::manipuler modele=fonction famille=affine ref=K19 kp=IA-401.C5:choisir titre="Le prix de zéro" m=0.04 p=50 x=100 x_min=0 x_max=1500 x_pas=50 y_min=40 y_max=110 nom_x="nombre d'images" nom_y="bonnes réponses (%)" niveau=90 sans=formule,racines masquer=antecedent
Ajoute des images. Quand atteint-on 90 % en partant de zéro ?
--- apres ---
**Réutiliser, c'est acheter des images qu'on n'a pas.** Cette droite est inventée. En vrai, la courbe monte vite, puis s'aplatit.
:::

:::carte ref=K24 kp=IA-401.C5:choisir titre="Avant de l'utiliser"
Un fichier, un bouton « télécharger ».
:::

:::carte ref=K25 kp=IA-401.C5:choisir titre="Est-ce grâce à lui ?"
93 %. Tout le monde applaudit.
:::

:::piege ref=K26 kp=IA-401.C5:choisir confiance=oui titre="« Des millions de photos »"
Il a tout vu : des plages, des chiens, des gâteaux.
--- apres ---
Que faire dans ce cas ? **Cherche un réseau entraîné sur des images proches.** Il en existe pour les satellites et la médecine. Sinon, garde seulement les premières couches.
:::

:::recap refs=P4,K23/1 kp=IA-401.C5:choisir titre="Le choix"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-401.C5:architectures titre="« Les raccourcis ? »"
Pense aux vingt personnes et à leur message.
--- apres ---
Écris la formule en parlant : **sortie = entrée + correction.** Puis sa pente : un, plus quelque chose.
:::

:::predire ref=K28 kp=IA-401.C5:reutiliser titre="« Deux cents photos »"
C'est la question la plus fréquente du chapitre.
--- apres ---
Termine par la suite logique : **« Si la validation progresse encore, je dégèle les dernières couches, avec un pas dix fois plus petit. »**
:::

:::carte ref=K29 kp=IA-401.C5:ajuster titre="« Pourquoi plus petit ? »"
On retouche un tableau de maître.
:::

:::carte ref=K30 kp=IA-401.C5:choisir titre="« Dans quel cas, non ? »"
Celui qui connaît la limite connaît l'outil.
:::

:::recap refs=K04/2,K11/2 kp=IA-401.C5:reutiliser titre="Avant de partir"
:::
