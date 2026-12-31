## Un autocollant {#S1}

:::mission ref=K01 kp=IA-506.C6:mesurer retour=S4 titre="Un jour avant la route"
Scène inventée. Un panneau stop, quatre petits carrés de papier collés dessus. Toi, tu lis encore « stop ».
--- apres ---
**Une précision ordinaire ne dit rien de quelqu'un qui cherche la faille.** On annonce une taille de retouche, on attaque aussi fort que possible, et on compte ce qui tient.
:::

:::predire ref=K02 kp=IA-506.C6:cumuler titre="Moins de 1 %"
Deux photos côte à côte. Tu ne trouves pas la différence.
--- apres ---
**Un cas publié en 2015.** Un réseau voit un panda, avec 57,7 % de confiance. On ajoute à l'image 0,007 fois le signe de la pente de l'erreur. Il répond « gibbon », avec 99,3 % de confiance. Une image ainsi truquée s'appelle un **exemple adverse**.
:::

## La pire petite retouche {#S2}

:::predire ref=K04 kp=IA-506.C6:pousser titre="Un seul point"
Tu as le modèle sous les yeux, et un pinceau très fin.
--- apres ---
**La pente dit dans quel sens pousser.** Il y en a une par entrée. La liste de toutes ces pentes s'appelle le **gradient par rapport à l'entrée**.
:::

:::exemple ref=K03/3 kp=IA-506.C6:pousser pourquoi_apres=1 titre="Trois entrées, trois sens"
Pentes : 5, −2 et 1. Chaque entrée bouge de 0,3 au plus.
--- etape but="Choisir les sens" ---
On baisse la première et la troisième. On monte la deuxième.
--- etape but="Ajouter les baisses" ---
$0{,}3 \times (5 + 2 + 1) = 2{,}4$. Aucune entrée ne gêne une autre : le signe négatif change le sens de la retouche, pas son utilité.
:::

:::estompe ref=K05 kp=IA-506.C6:pousser montrer=0 titre="Rien ne fait pire"
**L'idée** : régler une entrée, puis toutes, puis montrer que l'on est au fond.
--- etape but="Une entrée" ---
Essaie une pente de 3, puis une pente de −3.
--- etape but="Toutes les entrées" ---
Le score est une somme.
--- etape but="Un cas chiffré" ---
Les tailles des pentes, puis le pas.
--- etape but="La limite" ---
Reste-t-il une entrée qui pourrait faire mieux ?
:::

:::carte ref=K06 kp=IA-506.C6:pousser lire=prop-pire titre="L'attaque, en code"
Une ligne manque : celle qui déplace une entrée.
:::

:::estompe ref=K07 kp=IA-506.C6:pousser montrer=0 titre="Attaquer un réseau, à la main"
**L'idée** : remonter de l'erreur jusqu'à l'entrée, puis faire un pas.
--- etape but="Première entrée" ---
Multiplie le long d'un chemin, ajoute les chemins.
--- etape but="Deuxième entrée" ---
Mêmes chemins, d'autres nombres.
--- etape but="Jusqu'à l'erreur" ---
Un maillon de plus dans la chaîne.
--- etape but="Le pas" ---
Déplace les entrées, puis refais tout le calcul du score.
:::

:::piege ref=K08 kp=IA-506.C6:pousser confiance=oui titre="Un grand pas"
La pente est forte. Tu as droit à un déplacement de 1.
--- apres ---
Que s'est-il passé en route ? **En $x = 0{,}5$, le score valait $-0{,}2$ : la réponse avait basculé.** Le grand pas a sauté par-dessus le creux. Sur un modèle courbe, on avance par petits pas, et l'on recalcule la pente à chaque fois.
:::

:::recap refs=P1,K03/1 kp=IA-506.C6:pousser titre="La pire retouche"
:::

## Des milliers de petits riens {#S3}

:::exemple ref=K09/3 kp=IA-506.C6:cumuler pourquoi_apres=1 titre="Cinq mille entrées"
Une simple somme. Pentes de taille 0,2. Chaque entrée bouge de 0,01.
--- etape but="Une entrée" ---
$0{,}2 \times 0{,}01 = 0{,}002$. Presque rien.
--- etape but="Toutes" ---
$5\,000 \times 0{,}002 = 10$. L'œil juge la retouche point par point. Le score, lui, fait la somme.
:::

:::estompe ref=K11 kp=IA-506.C6:cumuler montrer=0 titre="Dirigé contre hasard"
**L'idée** : même taille de retouche, deux façons de choisir les signes.
--- etape but="Dirigé" ---
Tout le monde pousse du même côté.
--- etape but="Une entrée au hasard" ---
La variance est la moyenne des carrés, quand la moyenne est nulle.
--- etape but="Le total au hasard" ---
Une variance par entrée.
--- etape but="Le rapport" ---
Compare deux poussées, dans la même unité.
:::

:::carte ref=K12 kp=IA-506.C6:cumuler titre="Le plus petit pas"
Celui qui attaque veut rester discret. Deux entrées, puis quatre-vingts : compare les résultats.
:::

:::carte ref=K13 kp=IA-506.C6:cumuler titre="Une vraie taille de photo"
Pas de calculatrice. Compte d'abord les zéros.
:::

:::manipuler modele=fonction famille=affine ref=K14 kp=IA-506.C6:cumuler titre="Jusqu'où pousser ?" m=0.4 p=0 x=5 x_min=0 x_max=60 x_pas=1 y_min=0 y_max=24 nom_x="retouche (millièmes)" nom_y="poussée" niveau=12 sans=formule masquer=antecedent
Augmente la retouche. Où la poussée atteint-elle le score ?
--- apres ---
**Le score de départ est une réserve.** Pour une simple somme, un score deux fois plus haut demande une retouche deux fois plus forte. Pour un modèle courbe, cette règle ne tient plus : la pente change en route.
:::

:::piege ref=K10 kp=IA-506.C6:cumuler confiance=oui titre="« Mille photos bruitées »"
Le rapport est propre, le tableau est tout vert.
--- apres ---
De combien se trompe-t-il ? **Pour une simple somme de 10 000 entrées de même pente, la pire retouche pousse cent fois plus fort que l'écart-type du hasard.** Son test mesure la résistance aux poussières, pas à quelqu'un.
:::

:::recap refs=P2,K09/1 kp=IA-506.C6:cumuler titre="La somme"
:::

## Mesurer la résistance {#S4}

:::predire ref=K17 kp=IA-506.C6:mesurer titre="Zéro réussite"
Ton attaque a tourné toute la nuit. Elle n'a rien trouvé.
--- apres ---
**Une attaque donne un plafond.** Chaque photo qu'elle renverse est perdue, c'est sûr. Celles qui tiennent attendent peut-être une meilleure attaque.
:::

:::classer ref=K16 kp=IA-506.C6:mesurer titre="Trois panneaux"
Range chacun d'après sa marge.
:::

:::exemple ref=K15/3 kp=IA-506.C6:mesurer pourquoi_apres=1 titre="Compter ce qui tient"
500 photos, 450 bien lues, 200 qui basculent.
--- etape but="Ce qui reste" ---
$450 - 200 = 250$ photos bien lues sous attaque.
--- etape but="La part" ---
$250 / 500 = 50\,\%$, contre 90 % sans attaque. On divise par toutes les photos, pour comparer les deux précisions sur la même base.
:::

:::carte ref=K18 kp=IA-506.C6:mesurer lire=def-robuste titre="La précision robuste, en code"
Pour une simple somme, la pire baisse est connue. La mesure est donc exacte.
:::

:::carte ref=K19 kp=IA-506.C6:mesurer titre="Entre l'attaque et la preuve"
L'une montre des échecs. L'autre garantit des réussites.
:::

:::piege ref=K20 kp=IA-506.C6:mesurer confiance=oui titre="« Le problème est réglé »"
La courbe de l'attaque est plate. La salle applaudit.
--- apres ---
Comment attaquer sans pente ? **On peut essayer beaucoup de retouches et garder la pire, ou calculer la pente sur un modèle voisin, sans arrondi.** Une défense se juge face à quelqu'un qui la connaît.
:::

:::recap refs=P3,K15/1 kp=IA-506.C6:mesurer titre="La mesure"
:::

## Se défendre, et à quel prix {#S5}

:::predire ref=K21 kp=IA-506.C6:defendre titre="La forme ou la teinte ?"
Des exemples propres, bien rangés, sans un seul autocollant.
--- apres ---
**Un modèle prend ce qui l'aide, solide ou non.** Pour qu'il préfère un indice solide, on peut lui montrer des photos attaquées pendant l'entraînement.
:::

:::estompe ref=K23 kp=IA-506.C6:defendre montrer=0 titre="Le prix, à la main"
**L'idée** : mesurer chaque indice deux fois, sans attaque et avec.
--- etape but="La teinte attaquée" ---
Une petite valeur, une retouche plus grande qu'elle.
--- etape but="Son modèle" ---
Combien de panneaux gardent le bon signe ?
--- etape but="La forme attaquée" ---
Une grande valeur, la même retouche.
--- etape but="Le prix" ---
Compare sur les photos que personne n'a touchées.
:::

:::carte ref=K22 kp=IA-506.C6:defendre titre="Apprendre sous attaque"
Deux adversaires dans la même boucle.
:::

:::carte ref=K24 kp=IA-506.C6:defendre lire=def-entrainement titre="L'erreur au pire, en code"
Un seul changement par rapport à l'erreur habituelle.
:::

:::exemple ref=K25/3 kp=IA-506.C6:defendre pourquoi_apres=1 titre="Le prix en heures"
5 heures d'ordinaire. 4 passages d'attaque avant chaque correction.
--- etape but="Une correction" ---
4 passages pour attaquer, 1 pour corriger : 5 en tout.
--- etape but="L'ensemble" ---
$5 \times 5 = 25$ heures. L'attaque est à refaire à chaque tour, car les poids ont changé : l'ancienne retouche n'est peut-être plus la pire.
:::

:::piege ref=K26 kp=IA-506.C6:defendre confiance=oui titre="« Quelles que soient les données »"
Un tableau, une expérience, une grande conclusion.
--- apres ---
Que faudrait-il pour convaincre ? **D'autres données, et une mesure de ce que chaque indice apporte.** Une expérience montre qu'un prix existe quelque part. Elle ne montre pas qu'il existe partout.
:::

:::recap refs=P4,K25/1 kp=IA-506.C6:defendre titre="La défense"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-506.C6:pousser titre="« Vous connaissez le modèle »"
Elle dessine une boîte, avec une flèche qui entre.
--- apres ---
Ajoute la suite : **« J'avance dans le sens qui fait monter l'erreur, par petits pas, sans dépasser la retouche permise. »** Tu montres ainsi que tu connais la limite du grand pas.
:::

:::carte ref=K28 kp=IA-506.C6:cumuler titre="« Invisible, vraiment ? »"
Il plisse les yeux devant les deux images.
:::

:::carte ref=K29 kp=IA-506.C6:mesurer titre="« Robuste, oui ou non ? »"
Une question fermée, qui attend un nombre.
:::

:::carte ref=K30 kp=IA-506.C6:defendre titre="« On l'installe ? »"
Deux versions, un seul serveur.
:::

:::recap refs=K03/2,K19/2 kp=IA-506.C6:mesurer titre="Avant de partir"
:::
