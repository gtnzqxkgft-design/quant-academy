## La tache et la photo {#S1}

:::mission ref=K01 kp=IA-404.C5:aller retour=S2 titre="La tache et la photo"
Un dossier de photos, un ordinateur, et personne pour corriger à ta place.
--- apres ---
**Le bruit fabrique ses propres corrigés.** Tu salis une photo, tu gardes la tache en mémoire, tu demandes de la retrouver. En répétant ce geste à tous les niveaux de saleté, on apprend à remonter d'un écran de neige jusqu'à une image.
:::

:::predire ref=K02 kp=IA-404.C5:score titre="L'écran de neige"
On ne lui laisse qu'une seule réponse.
--- apres ---
**D'un coup, on obtient une moyenne.** Une moyenne de photos n'est pas une photo. En avançant par petits pas, on s'engage peu à peu vers une image précise.
:::

## Sauter à l'étape voulue {#S2}

:::carte ref=K04 kp=IA-404.C5:aller titre="Rétrécir, puis salir"
Une étape de bruit, en deux gestes.
:::

:::estompe ref=K05 kp=IA-404.C5:aller montrer=0 titre="Trois étapes, ou un saut"
**L'idée** : suivre le bruit pas à pas, puis chercher un raccourci.
--- etape but="L'étape 2" ---
L'ancien bruit rétrécit, le nouveau s'ajoute.
--- etape but="L'étape 3" ---
Le même geste, avec un autre bruit.
--- etape but="Le raccourci" ---
Ce qui reste du départ, en un produit.
--- etape but="Le lien" ---
Pose les deux nombres côte à côte.
:::

:::exemple ref=K03/3 kp=IA-404.C5:aller pourquoi_apres=1 titre="Un saut complet"
Part gardée 0,64. Départ 1. Bruit tiré −1.
--- etape but="Les racines" ---
$\sqrt{0{,}64} = 0{,}8$ et $\sqrt{0{,}36} = 0{,}6$.
--- etape but="Le point" ---
$0{,}8 \times 1 + 0{,}6 \times (-1) = 0{,}2$. Les parts sont des variances. Le point, lui, se multiplie par leurs racines.
:::

:::carte ref=K06 kp=IA-404.C5:aller lire=def-gardee titre="Le saut, en code"
Une liste de bruits entre, un seul point sort.
:::

:::manipuler ref=K07 kp=IA-404.C5:aller modele=fonction famille=exponentielle u0=100 taux=-0.2 x=1 x_min=0 x_max=12 x_pas=1 y_min=0 y_max=100 niveau=40.96 nom_x="étape" nom_y="part gardée (%)" sans=formule masquer=antecedent titre="Le départ s'efface"
Avance d'étape en étape. Quand la courbe touche-t-elle la ligne ?
--- apres ---
**La part gardée fond vite, puis lentement.** Chaque étape prend une part de ce qui reste. Elle approche de zéro sans l'atteindre.
:::

:::estompe ref=K08 kp=IA-404.C5:aller montrer=0 titre="Mille étapes, de tête"
**L'idée** : un produit de mille nombres devient une somme.
--- etape but="Le bruit moyen" ---
Une ligne droite a un milieu.
--- etape but="La somme" ---
Mille fois la moyenne.
--- etape but="Ce qui reste" ---
Un produit d'exponentielles est l'exponentielle d'une somme.
:::

:::piege ref=K09 kp=IA-404.C5:aller confiance=oui titre="« 0,00001 »"
Un très petit nombre, dans un article très lu.
--- apres ---
Que mesure ce nombre ? **Le point de départ du retour.** Il dit que l'on peut partir d'un bruit pur sans tricher. La qualité des images se mesure sur les images.
:::

:::recap refs=P1,K03/1 kp=IA-404.C5:aller titre="Le saut direct"
:::

## Deviner le bruit {#S3}

:::predire ref=K10 kp=IA-404.C5:bruit titre="Un point, et un numéro"
Le même point peut raconter deux histoires.
--- apres ---
**Un seul réseau sert à toutes les étapes.** Le numéro lui dit à quel niveau de saleté il travaille.
:::

:::exemple ref=K11/3 kp=IA-404.C5:bruit pourquoi_apres=1 titre="Du bruit au départ"
Part gardée 0,64. Point 2,6. Bruit deviné −1.
--- etape but="Retirer le bruit" ---
$2{,}6 - 0{,}6 \times (-1) = 3{,}2$.
--- etape but="Remettre à l'échelle" ---
$3{,}2 / 0{,}8 = 4$. Le bruit avait poussé vers le bas : le départ est plus haut que le point.
:::

:::carte ref=K12 kp=IA-404.C5:bruit titre="Un tour d'entraînement"
Ce tour sera répété un très grand nombre de fois.
:::

:::carte ref=K13 kp=IA-404.C5:bruit lire=def-perte titre="La perte, en code"
Deux listes de même longueur.
:::

:::carte ref=K14 kp=IA-404.C5:bruit titre="Une petite erreur qui grossit"
Il s'est à peine trompé sur le bruit.
:::

:::piege ref=K15 kp=IA-404.C5:bruit confiance=oui titre="« Moins de 1 »"
Le tableau de bord est au vert.
--- apres ---
Que regarder ensuite ? **La perte étape par étape.** Sous un bruit presque pur, le deviner est facile : le point est presque le bruit. Une bonne moyenne peut cacher des étapes ratées.
:::

:::recap refs=P2,K11/1 kp=IA-404.C5:bruit titre="Le bruit deviné"
:::

## Un pas en arrière {#S4}

:::predire ref=K17 kp=IA-404.C5:retour titre="Seulement une part"
Il a tout deviné. On n'en prend qu'un peu.
--- apres ---
**On suit la direction, pas la destination.** À chaque pas, le réseau revoit un point plus propre et change d'avis si besoin.
:::

:::exemple ref=K16/3 kp=IA-404.C5:retour pourquoi_apres=1 titre="Un pas de retour"
Bruit de l'étape 0,36. Part gardée 0,36. Point 0,76. Bruit deviné 0,8.
--- etape but="Ce que l'on retire" ---
$0{,}36 \times 0{,}8 / 0{,}8 = 0{,}36$. Il reste $0{,}4$.
--- etape but="Ragrandir" ---
$0{,}4 / 0{,}8 = 0{,}5$. L'aller avait multiplié par $\sqrt{0{,}64}$ : on défait ce geste.
:::

:::estompe ref=K18 kp=IA-404.C5:retour montrer=0 titre="Deux chemins, un centre"
**L'idée** : calculer le même centre par le bruit, puis par le départ.
--- etape but="L'aller" ---
Un saut, comme dans la partie d'avant.
--- etape but="Par le bruit" ---
Retirer, puis ragrandir.
--- etape but="Par le départ" ---
Deux poids, deux valeurs.
--- etape but="Comparer" ---
Le réseau a-t-il besoin de deviner les deux ?
:::

:::carte ref=K19 kp=IA-404.C5:retour lire=prop-retour titre="Le pas, en code"
Quatre nombres entrent. Le réseau n'en a fourni qu'un.
:::

:::carte ref=K21 kp=IA-404.C5:retour titre="Combien en remettre ?"
Le centre est connu. Reste sa dispersion.
:::

:::carte ref=K20 kp=IA-404.C5:retour titre="Du bruit à l'image"
Aucune photo sur la table, cette fois.
:::

:::piege ref=K22 kp=IA-404.C5:retour confiance=oui titre="« Une ligne absurde »"
Il a déjà le doigt sur la touche qui efface.
--- apres ---
Peut-on reculer sans hasard ? **Oui, mais avec un autre pas,** calculé pour garder la largeur du nuage. Effacer la ligne sans changer le reste fausse le résultat.
:::

:::recap refs=P3,K16/1 kp=IA-404.C5:retour titre="Le pas de retour"
:::

## De petits pas vers les données {#S5}

:::exemple ref=K23/3 kp=IA-404.C5:score pourquoi_apres=1 titre="Le score, à l'opposé du bruit"
Part gardée 0,36. Bruit deviné −2.
--- etape but="L'écart-type du bruit" ---
$\sqrt{1 - 0{,}36} = 0{,}8$.
--- etape but="Le score estimé" ---
$-(-2) / 0{,}8 = 2{,}5$. Le réseau pense que le bruit a poussé vers le bas, donc que les données sont plus haut. Deviner le bruit, c'est estimer cette direction.
:::

:::carte ref=K24 kp=IA-404.C5:score lire=prop-score titre="Deux données, pas une de plus"
Un monde si petit que la meilleure réponse se calcule.
:::

:::carte ref=K25 kp=IA-404.C5:score titre="0,01, ni l'un ni l'autre"
Les données ne valent que −1 ou +1.
:::

:::piege ref=K26 kp=IA-404.C5:score confiance=oui titre="« Mille, c'est écrit »"
Le nombre est recopié de projet en projet.
--- apres ---
Comment choisir ? **On trace la qualité contre le nombre de pas, sur ses propres données.** Un nuage simple n'a pas les mêmes besoins qu'une grande image.
:::

:::recap refs=P4,K23/1 kp=IA-404.C5:score titre="Score et petits pas"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-404.C5:aller titre="« Pourquoi sauter ? »"
Elle a écrit une chaîne de flèches au tableau.
--- apres ---
En deux phrases : **« Des bruits gaussiens indépendants s'additionnent en un seul bruit gaussien. Un tirage me place donc à l'étape que je veux. »**
:::

:::predire ref=K28 kp=IA-404.C5:bruit titre="« Pourquoi le bruit ? »"
La question paraît simple. Il attend la suite.
--- apres ---
En deux phrases : **« Le bruit et l'image se déduisent l'un de l'autre, mais viser le bruit donne moins de poids aux étapes très bruitées. Je compare les deux choix à l'essai. »**
:::

:::carte ref=K29 kp=IA-404.C5:retour titre="« Et ensuite ? »"
Le réseau a répondu. À toi de faire le pas.
:::

:::carte ref=K30 kp=IA-404.C5:score titre="« Trop lent »"
Le client attend devant une barre qui avance.
:::

:::recap refs=K11/2,K16/2 kp=IA-404.C5:bruit titre="Avant de partir"
:::
