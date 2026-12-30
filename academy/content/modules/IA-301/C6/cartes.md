## Vingt questions {#S1}

:::mission ref=K01 kp=IA-301.C6:coupe retour=S2 titre="Vingt questions"
Cent animaux dans la tête de quelqu'un. À toi de jouer.
--- apres ---
**Une bonne question sépare le groupe en deux morceaux plus simples.** On recommence dans chaque morceau. C'est tout l'art de l'arbre de décision, et la machine sait le faire seule.
:::

:::predire ref=K02 kp=IA-301.C6:foret titre="Le bocal de bonbons"
Personne n'a la bonne réponse. Et tous ensemble ?
--- apres ---
**La foule a raison, à une condition : que chacun se trompe à sa façon.** Si tous copient leur voisin, la moyenne ne corrige plus rien.
:::

## Choisir la question {#S2}

:::exemple ref=K03/3 kp=IA-301.C6:coupe pourquoi_apres=1 titre="À quel point est-ce mélangé ?"
7 remboursés, 3 en défaut.
--- etape but="Les parts" ---
$0{,}7$ et $0{,}3$.
--- etape but="L'impureté" ---
$1 - 0{,}49 - 0{,}09 = 0{,}42$. Tire deux dossiers au hasard : c'est la probabilité qu'ils n'aient pas la même étiquette.
:::

:::manipuler modele=fonction famille=trinome ref=K04 kp=IA-301.C6:coupe titre="Le pire mélange" a=-2 b=2 c=0 x=0.1 x_min=0 x_max=1 x_pas=0.05 y_min=0 y_max=0.6 nom_x="part de défauts" nom_y="impureté" sans=racines,delta,formule masquer=sommet
Fais glisser la part de défauts. Où l'impureté est-elle la plus haute ?
--- apres ---
Aux deux bouts, elle est nulle : **un groupe tout bon ou tout mauvais ne pose plus de question.**
:::

:::estompe ref=K05 kp=IA-301.C6:coupe montrer=0 titre="A ou B ?"
**L'idée** : comparer ce qui reste mélangé après chaque question.
--- etape but="La question A" ---
Les deux côtés se ressemblent.
--- etape but="Le côté sûr de B" ---
Y a-t-il un bon parmi eux ?
--- etape but="Le choix" ---
Pèse chaque côté selon sa taille.
:::

:::carte ref=K06 kp=IA-301.C6:coupe lire=def-gini titre="Peser les deux côtés"
Trois dossiers à gauche, un seul à droite.
:::

:::piege ref=K07 kp=IA-301.C6:coupe confiance=oui titre="« Le meilleur arbre »"
Le raisonnement paraît solide. Presque.
--- apres ---
Pourquoi ne pas essayer **tous** les arbres ? **Il y en a beaucoup trop.** On accepte un bon arbre, trouvé vite, plutôt que le meilleur, jamais trouvé.
:::

:::recap refs=P1,K03/1 kp=IA-301.C6:coupe titre="L'impureté"
:::

## Faire pousser l'arbre {#S3}

:::exemple ref=K08/3 kp=IA-301.C6:arbre figure=escalier pourquoi_apres=1 titre="Ce que répond une feuille"
Trois appartements dans la feuille : 300, 320, 370.
--- etape but="La moyenne" ---
$990 / 3 = 330$.
--- etape but="La forme obtenue" ---
Tous les appartements de cette feuille reçoivent 330. Un arbre dessine donc un **escalier** : plat dans chaque feuille, avec un saut à chaque seuil.
:::

:::classer ref=K09 kp=IA-301.C6:arbre figure=arbre titre="Trois clients, un arbre"
Oui à gauche, non à droite. Suis le chemin.
:::

:::carte ref=K10 kp=IA-301.C6:arbre titre="Combien de feuilles ?"
Une question, deux branches. Et ensuite ?
:::

:::carte ref=K11 kp=IA-301.C6:arbre titre="Une boîte par dossier"
Il ne reste plus rien à couper.
:::

:::carte ref=K12 kp=IA-301.C6:arbre titre="Un arbre, en Python"
Attention aux deux limites.
:::

:::piege ref=K13 kp=IA-301.C6:arbre confiance=oui titre="« D'un coup d'œil »"
Le schéma est affiché au mur, tout le monde le comprend.
--- apres ---
Comment le vérifier ? **Fais pousser l'arbre cinq fois, sur cinq tirages.** Si la première question change, méfie-toi des explications que l'on en tire.
:::

:::recap refs=P2,K10/2 kp=IA-301.C6:arbre titre="L'arbre"
:::

## Faire voter une forêt {#S4}

:::exemple ref=K14/3 kp=IA-301.C6:foret pourquoi_apres=1 titre="Douze avis"
Variance 60. Douze arbres sans rien en commun.
--- etape but="La moyenne" ---
$60 / 12 = 5$.
--- etape but="La condition" ---
Cela ne marche que si leurs erreurs n'ont aucun lien. Dans la vie, douze arbres nourris aux mêmes données se ressemblent un peu.
:::

:::carte ref=K15 kp=IA-301.C6:foret titre="Pourquoi les gêner ?"
On leur cache des colonnes. Exprès.
:::

:::estompe ref=K16 kp=IA-301.C6:foret montrer=2 titre="Le vote"
**L'idée** : chaque arbre répond, puis on compte.
--- etape but="Demander à tous" ---
Une réponse par arbre.
--- etape but="Compter les oui" ---
Vrai compte pour un.
--- etape but="Trancher" ---
Il faut plus de la moitié.
:::

:::exemple ref=K17/3 kp=IA-301.C6:foret pourquoi_apres=1 titre="Des arbres cousins"
Ressemblance 0,2. Variance 40. Huit arbres.
--- etape but="Ce qui reste" ---
$0{,}2 \times 40 = 8$. Aucun nombre d'arbres n'y change rien.
--- etape but="Ce que la moyenne réduit" ---
$0{,}8 \times 40 / 8 = 4$. Au total, 12, au lieu de 40 pour un arbre seul. Pour descendre sous 8, il faut des arbres plus différents.
:::

:::carte ref=K18 kp=IA-301.C6:foret titre="Dix mille arbres"
La courbe est plate depuis longtemps.
:::

:::piege ref=K19 kp=IA-301.C6:foret confiance=oui titre="« Trop d'arbres »"
La phrase ressemble à ce que tu as appris sur les poids.
--- apres ---
Combien en mettre, alors ? **Jusqu'à ce que l'erreur ne bouge plus.** Au-delà, on paie seulement du temps de calcul.
:::

:::recap refs=P3,K17/1 kp=IA-301.C6:foret titre="La forêt"
:::

## S'en servir {#S5}

:::exemple ref=K20/3 kp=IA-301.C6:usage pourquoi_apres=1 titre="Une validation gratuite"
3 000 dossiers, tirés avec remise.
--- etape but="Les absents" ---
37 % de 3 000, soit 1 110 dossiers.
--- etape but="Leur rôle" ---
L'arbre ne les a jamais vus : ils peuvent le noter. En faisant cela pour chaque arbre, la forêt obtient une note honnête, sans mettre un seul dossier de côté.
:::

:::classer ref=K21 kp=IA-301.C6:usage titre="Le bon outil"
Regarde d'abord ce que l'on attend de toi.
:::

:::carte ref=K22 kp=IA-301.C6:usage titre="Trois cents mètres carrés"
Il n'a jamais rien vu de tel.
:::

:::carte ref=K23 kp=IA-301.C6:usage titre="Corriger le reste"
Une autre façon d'assembler des arbres.
:::

:::carte ref=K24 kp=IA-301.C6:usage titre="La foule ou le relais"
Deux équipes d'arbres, deux façons de travailler.
:::

:::carte ref=K25 kp=IA-301.C6:usage titre="Euros et années"
Avec un frein, c'était obligatoire. Et ici ?
:::

:::piege ref=K26 kp=IA-301.C6:usage confiance=oui titre="« Le numéro de dossier »"
La forêt l'a mis tout en haut de sa liste.
--- apres ---
Comment mesurer une importance honnête ? **Mélange la colonne, sur des dossiers jamais vus, et regarde si la note baisse.** Le numéro n'y résiste pas.
:::

:::recap refs=P4,K20/1 kp=IA-301.C6:usage titre="L'usage"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-301.C6:coupe titre="« Sa question ? »"
Deux temps : ce qu'il essaie, ce qu'il garde.
--- apres ---
Précise ensuite, si l'on insiste : **« Le mélange se mesure avec l'impureté de Gini, ou avec l'entropie. »**
:::

:::predire ref=K28 kp=IA-301.C6:arbre titre="« Et s'il grandit ? »"
Il veut la cause et le remède.
--- apres ---
Tu peux ajouter un second remède : **« Ou je le laisse grandir, et j'en fais voter cinq cents. »**
:::

:::carte ref=K29 kp=IA-301.C6:foret titre="« Pourquoi gagne-t-elle ? »"
Pense au bocal de bonbons.
:::

:::carte ref=K30 kp=IA-301.C6:usage titre="« Pour un crédit ? »"
Il y a la note, et il y a le client refusé.
:::

:::recap refs=K14/1,K08/1 kp=IA-301.C6:foret titre="Avant de partir"
:::
