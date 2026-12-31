## Trois alarmes, deux fils {#S1}

:::mission ref=K01 kp=IA-506.C4:rare retour=S3 titre="Trois alarmes, deux fils"
Le chantier ferme ce soir. Un troisième fil demanderait de rouvrir le mur.
--- apres ---
**Partager une place coûte peu quand les rencontres sont rares.** Un réseau fait le même choix : il range plus d'idées que de places et accepte quelques confusions. Si les alarmes sonnaient un jour sur deux, le bon montage changerait.
:::

:::predire ref=K02 kp=IA-506.C4:ranger titre="Un neurone, trois sujets"
Tu ouvres un modèle, et tu regardes un seul neurone.
--- apres ---
**Une idée peut être une direction, pas un neurone.** Imagine une flèche qui prend un peu du premier neurone et un peu du deuxième. En regardant un neurone seul, on voit des morceaux de plusieurs flèches.
:::

## Ranger des directions {#S2}

:::exemple ref=K03/3 kp=IA-506.C4:ranger pourquoi_apres=1 titre="Deux flèches se gênent"
A = (0,8 ; 0,6) et B = (−0,8 ; 0,6).
--- etape but="Première place" ---
$0{,}8 \times (-0{,}8) = -0{,}64$.
--- etape but="Deuxième place, puis la somme" ---
$0{,}6 \times 0{,}6 = 0{,}36$, donc $-0{,}64 + 0{,}36 = -0{,}28$. Quand A est active avec une force de 1, on lit $-0{,}28$ sur B, qui n'a rien demandé.
:::

:::predire ref=K04 kp=IA-506.C4:ranger titre="Le triangle"
Deux neurones, trois idées, et un cercle partagé en trois.
--- apres ---
**Effacer les négatifs rend certaines interférences gratuites.** Tant qu'une seule idée est active, le triangle lit juste.
:::

:::estompe ref=K05 kp=IA-506.C4:ranger montrer=0 titre="Deux idées à la fois"
**L'idée** : chaque idée active pousse aussi les lectures des autres.
--- etape but="La lecture de A" ---
Sa force, puis l'effet de B.
--- etape but="La lecture de C" ---
Elle est éteinte, mais deux voisines la poussent.
--- etape but="Le bilan" ---
Compare chaque lecture à la vérité.
:::

:::carte ref=K06 kp=IA-506.C4:ranger lire=def-interference titre="La lecture, en code"
Le triangle, le carré, le pentagone : un seul programme.
:::

:::estompe ref=K07 kp=IA-506.C4:ranger montrer=0 titre="Un minimum inévitable"
**L'idée** : la somme totale a un plancher. La leçon le démontre.
--- etape but="Le plancher" ---
Remplace n par 3.
--- etape but="Les flèches avec elles-mêmes" ---
Cette part n'est pas une gêne.
--- etape but="La moyenne" ---
Partage entre les six couples.
--- etape but="Le verdict" ---
Compare le triangle au plancher.
:::

:::piege ref=K08 kp=IA-506.C4:ranger confiance=oui titre="« Deux neurones, deux idées »"
La phrase est écrite au tableau, soulignée deux fois.
--- apres ---
Que manque-t-il à la phrase ? **La condition.** « Sans aucune gêne » la rend juste pour des flèches lues par produit scalaire.
:::

:::recap refs=P1,K03/1 kp=IA-506.C4:ranger titre="Les directions"
:::

## Ce que la rareté permet {#S3}

:::predire ref=K09 kp=IA-506.C4:rare titre="Toutes à la fois"
Le triangle marchait bien avec une idée. On les allume toutes.
--- apres ---
**Voilà où le rangement casse.** Trois idées présentes, trois lectures nulles. Il faut donc savoir combien de fois ce cas arrive.
:::

:::exemple ref=K10/3 kp=IA-506.C4:rare pourquoi_apres=1 titre="Être tranquille"
Trois autres idées, chacune active une fois sur dix.
--- etape but="Une autre se tait" ---
$1 - 0{,}1 = 0{,}9$.
--- etape but="Les trois se taisent" ---
$0{,}9^3 = 0{,}729$. On multiplie parce que les idées sont supposées sans lien. Si elles arrivaient ensemble, ce calcul serait faux.
:::

:::estompe ref=K11 kp=IA-506.C4:rare montrer=0 titre="Garder ou sacrifier"
**L'idée** : une erreur grave mais rare peut coûter moins qu'une petite erreur fréquente.
--- etape but="Deux actives" ---
Reprends les lectures du triangle.
--- etape but="Trois actives" ---
Que lit-on, et que devrait-on lire ?
--- etape but="La moyenne" ---
Chaque erreur, multipliée par sa chance.
--- etape but="Le choix" ---
Compare les deux erreurs moyennes.
:::

:::carte ref=K12 kp=IA-506.C4:rare lire=prop-bascule titre="Le point de bascule"
Le même calcul, pour n'importe quelle chance.
:::

:::manipuler modele=fonction famille=affine ref=K13 kp=IA-506.C4:rare titre="Combien d'idées dans la couche ?" m=0.02 p=0 x=100 x_min=0 x_max=1000 x_pas=50 y_min=0 y_max=20 nom_x="idées rangées" nom_y="actives à la fois" niveau=8 sans=formule,racines masquer=antecedent
Ajoute des idées. Quand la couche est-elle pleine ?
--- apres ---
**La rareté fait la capacité.** Avec des idées deux fois plus rares, on en rangerait deux fois plus pour la même gêne. C'est une moyenne : certains textes en allument bien davantage.
:::

:::carte ref=K14 kp=IA-506.C4:rare titre="La figure bascule"
Des chercheurs ont observé cela en 2022, dans un très petit réseau.
:::

:::recap refs=P2,K10/1 kp=IA-506.C4:rare titre="La rareté"
:::

## Démêler avec un auto-encodeur {#S4}

:::predire ref=K15 kp=IA-506.C4:demeler titre="Une flèche, plusieurs histoires"
Tu ne vois que le résultat, pas les idées qui l'ont produit.
--- apres ---
**On ajoute une hypothèse : peu d'idées sont actives à la fois.** Puis on regarde des milliers d'exemples, pour trouver des directions qui les décrivent tous avec peu de cases.
:::

:::exemple ref=K16/3 kp=IA-506.C4:demeler pourquoi_apres=1 titre="Le prix d'une description"
Erreur 0,05, pénalité k = 0,1, somme des forces 4.
--- etape but="La pénalité" ---
$0{,}1 \times 4 = 0{,}4$.
--- etape but="Le coût" ---
$0{,}05 + 0{,}4 = 0{,}45$. Le premier morceau demande une copie fidèle. Le second demande peu de cases allumées. L'entraînement cherche un compromis.
:::

:::carte ref=K20 kp=IA-506.C4:demeler titre="L'entraînement, dans l'ordre"
Le grand modèle est figé. On construit un dictionnaire à côté.
:::

:::carte ref=K18 kp=IA-506.C4:demeler lire=def-auto titre="Allumer les cases"
La première moitié de l'auto-encodeur : décrire.
:::

:::piege ref=K19 kp=IA-506.C4:demeler confiance=oui titre="La force écrite"
La case a trouvé la bonne direction. Reste à écrire la bonne force.
--- apres ---
Que retenir ? **La pénalité affaiblit toutes les forces.** Une case qui affiche 0,8 parle ici d'une idée de force 1.
:::

:::estompe ref=K17 kp=IA-506.C4:demeler montrer=0 titre="La case en trop"
**L'idée** : deux descriptions exactes, deux prix.
--- etape but="Deux cases" ---
Additionne les forces, puis applique k.
--- etape but="Une case" ---
Même calcul, une seule force.
--- etape but="Ce que l'on lira" ---
L'entraînement choisit le moins cher.
:::

:::recap refs=P3,K16/1 kp=IA-506.C4:demeler titre="L'auto-encodeur"
:::

## Contrôler l'outil {#S5}

:::exemple ref=K21/3 kp=IA-506.C4:juger pourquoi_apres=1 titre="Ce que la copie garde"
Erreur du modèle : 5 normalement, 10 couche éteinte, 8 couche refaite.
--- etape but="L'écart total" ---
$10 - 5 = 5$.
--- etape but="La part regagnée" ---
$(10 - 8) / 5 = 40\,\%$. Le dictionnaire laisse échapper plus de la moitié de ce qui servait au modèle. Expliquer ses cases n'explique donc pas toute la couche.
:::

:::classer ref=K22 kp=IA-506.C4:juger titre="Trois pannes"
Trois dictionnaires, trois comportements étranges.
:::

:::piege ref=K23 kp=IA-506.C4:juger confiance=oui titre="« 0,99, donc c'est vrai »"
Le chiffre est en gras dans le résumé.
--- apres ---
Que signale aussi l'étude ? **L'accord baisse si la pénalité est extrême, ou si le dictionnaire est trop petit.** Sur un grand modèle, on ne sait pas d'avance si l'on est dans ce cas.
:::

:::carte ref=K24 kp=IA-506.C4:juger lire=def-nom titre="Noter une étiquette"
Un nom sur une case est une prédiction. On peut donc la vérifier.
:::

:::carte ref=K26 kp=IA-506.C4:juger titre="Dix textes sur Paris"
Le nom semble évident.
:::

:::carte ref=K25 kp=IA-506.C4:juger titre="« 10 000 idées »"
Le titre de la présentation est déjà imprimé.
:::

:::recap refs=P4,K21/1 kp=IA-506.C4:juger titre="Le contrôle"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-506.C4:ranger titre="« En deux phrases ? »"
Elle pose son stylo et attend.
--- apres ---
Ajoute un exemple court : **« Trois flèches à 120° dans un plan : juste si une seule est active, faux si deux le sont. »**
:::

:::predire ref=K28 kp=IA-506.C4:rare titre="« Et quand cela ne paie plus ? »"
La question vient juste après ton exemple.
--- apres ---
Pour raisonner, compare deux erreurs moyennes : **se tromper parfois sur toutes les idées, ou en perdre une à chaque fois.** Puis dis ce que tu supposes : des idées sans lien, et de même importance.
:::

:::carte ref=K29 kp=IA-506.C4:demeler titre="« À quoi sert cet outil ? »"
Il veut savoir si tu connais aussi ses limites.
:::

:::carte ref=K30 kp=IA-506.C4:juger titre="« Vous en êtes sûr ? »"
Une banque inventée veut brancher une alerte sur cette case.
:::

:::recap refs=K10/2,K16/2 kp=IA-506.C4:rare titre="Avant de partir"
:::
