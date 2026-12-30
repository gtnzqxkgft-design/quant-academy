## Le bonnet rayé {#S1}

:::mission ref=K01 kp=IA-401.C4:filtre retour=S2 titre="Le bonnet rayé"
Mille personnages, un seul porte ce bonnet.
--- apres ---
**Un seul détecteur, promené partout.** Voilà toute l'idée des réseaux qui voient. Elle économise des millions de poids, et elle retrouve l'objet où qu'il soit.
:::

:::predire ref=K02 kp=IA-401.C4:resume titre="Cent caméras"
Cent réponses arrivent en même temps. La question est très simple.
--- apres ---
**Garder le signal le plus fort, oublier l'endroit.** Le réseau fait la même chose, zone par zone, pour ne pas se noyer dans les détails.
:::

## Un filtre qui glisse {#S2}

:::exemple ref=K03/3 kp=IA-401.C4:filtre pourquoi_apres=1 titre="Trois points, un nombre"
Points 8, 3 et 2. Filtre : −1, 0, 1.
--- etape but="Terme à terme" ---
$-8$, $0$ et $2$.
--- etape but="La somme" ---
$2 - 8 = -6$. Le résultat est loin de zéro : la lumière chute de gauche à droite. Sur une zone unie, il serait nul. Ce petit filtre ne voit que les changements.
:::

:::estompe ref=K05 kp=IA-401.C4:filtre montrer=0 figure=glisse titre="Deux positions"
**L'idée** : on pose le filtre, on multiplie, on additionne, on avance.
--- etape but="À gauche" ---
Que des zéros sous le filtre.
--- etape but="À droite" ---
Une colonne de zéros, une colonne de 5.
--- etape but="Comprendre" ---
Quand répond-il fort ?
:::

:::carte ref=K04 kp=IA-401.C4:filtre titre="Jusqu'au bord"
Trop loin, il voit du vide. Trop court, il rate la fin.
:::

:::carte ref=K06 kp=IA-401.C4:filtre titre="Partout le même"
Un seul jeu de poids pour un million de points.
:::

:::carte ref=K07 kp=IA-401.C4:filtre titre="Qui décide ?"
−1, 0, 1. D'où viennent ces nombres ?
:::

:::piege ref=K08 kp=IA-401.C4:filtre confiance=oui titre="« C'est plus moderne »"
Un tableau, des colonnes, un grand projet.
--- apres ---
Quand un filtre a-t-il du sens ? **Quand l'ordre a du sens** : les points d'une image, les secondes d'un son, les lettres d'un mot.
:::

:::recap refs=P1,K03/1 kp=IA-401.C4:filtre titre="Le filtre"
:::

## Tailles et nombre de poids {#S3}

:::exemple ref=K09/3 kp=IA-401.C4:taille pourquoi_apres=1 titre="Compter les positions"
Image de 12, filtre de 5.
--- etape but="La dernière position" ---
Le filtre commence au point 8 et finit au point 12.
--- etape but="Le nombre" ---
8 positions : $12 - 5 + 1$. L'image a perdu quatre points de côté. C'est la première chose à vérifier quand un réseau refuse de démarrer.
:::

:::manipuler modele=fonction famille=affine ref=K14 kp=IA-401.C4:taille titre="L'image qui fond" m=-4 p=28 x=1 x_min=0 x_max=9 x_pas=1 y_min=-10 y_max=30 nom_x="nombre de couches" nom_y="côté de l'image" sans=formule masquer=racines nom_zero="plus rien"
Ajoute des couches. À quel moment l'image a-t-elle disparu ?
--- apres ---
**Six couches, et il reste quatre points.** Voilà pourquoi on ajoute une bordure de zéros.
:::

:::carte ref=K10 kp=IA-401.C4:taille titre="La bonne bordure"
On compense exactement ce que le filtre enlève.
:::

:::carte ref=K11 kp=IA-401.C4:taille lire=prop-taille titre="Bordure et grands pas"
Le filtre saute un point sur deux.
:::

:::carte ref=K12 kp=IA-401.C4:taille titre="Compter les poids"
Un filtre a une hauteur, une largeur et une épaisseur.
:::

:::piege ref=K13 kp=IA-401.C4:taille confiance=oui titre="« Donc neuf »"
Trois fois trois. Qui pourrait dire le contraire ?
--- apres ---
Et plus loin dans le réseau ? **L'épaisseur, c'est le nombre de filtres de la couche précédente.** Après 64 filtres, le suivant a donc 64 épaisseurs.
:::

:::recap refs=P2,K09/1 kp=IA-401.C4:taille titre="Les tailles"
:::

## Résumer une zone {#S4}

:::exemple ref=K15/3 kp=IA-401.C4:resume pourquoi_apres=1 titre="Le plus fort gagne"
Zone : 4, 9, 0 et 5.
--- etape but="Le résumé" ---
9.
--- etape but="Ce qu'on a perdu" ---
Trois nombres, et l'endroit exact du 9. Ce qu'on a gagné : une image quatre fois plus légère, et la certitude que le motif est là, quelque part dans la zone.
:::

:::estompe ref=K16 kp=IA-401.C4:resume montrer=0 titre="Huit sur huit"
**L'idée** : une zone de quatre points devient un seul nombre.
--- etape but="Le côté" ---
Une zone prend deux points.
--- etape but="La part" ---
Dans les deux sens à la fois.
--- etape but="Les poids" ---
Y a-t-il quelque chose à régler ?
:::

:::carte ref=K17 kp=IA-401.C4:resume titre="Un point plus loin"
Le chat a bougé d'un point. Le réseau s'en aperçoit-il ?
:::

:::carte ref=K18 kp=IA-401.C4:resume titre="Par groupes"
Les groupes se suivent, sans se chevaucher.
:::

:::carte ref=K19 kp=IA-401.C4:resume titre="Une moyenne par filtre"
La dernière étape avant la réponse.
:::

:::piege ref=K20 kp=IA-401.C4:resume confiance=oui titre="« À leur place »"
Deux yeux, un nez, une bouche. Le compte y est.
--- apres ---
Et si la position compte vraiment ? **On résume moins, ou l'on garde les coordonnées.** Pour lire un texte ou guider un robot, c'est indispensable.
:::

:::recap refs=P3,K15/1 kp=IA-401.C4:resume titre="La mise en commun"
:::

## Empiler {#S5}

:::exemple ref=K21/3 kp=IA-401.C4:champ figure=champ pourquoi_apres=1 titre="Voir plus large"
Deux couches, avec des filtres de 5.
--- etape but="Une couche" ---
5 points.
--- etape but="Deux couches" ---
$5 + 4 = 9$. Chaque point de la seconde couche regarde cinq points de la première, qui regardent chacun cinq points de l'image. Sur le dessin, avec des filtres de 3, on voit la même chose.
:::

:::carte ref=K22 kp=IA-401.C4:champ titre="Sans filtre"
Et si chaque neurone regardait toute l'image ?
:::

:::classer ref=K23 kp=IA-401.C4:champ titre="Qui voit quoi ?"
La vue s'élargit d'étage en étage.
:::

:::carte ref=K24 kp=IA-401.C4:champ titre="Un petit réseau"
Filtrer, résumer, recommencer.
:::

:::carte ref=K25 kp=IA-401.C4:champ titre="Plus petit, plus épais"
224 points et 3 couleurs à l'entrée. 7 points et 512 filtres à la sortie.
:::

:::piege ref=K26 kp=IA-401.C4:champ confiance=oui titre="« Dans tous les autres »"
Le directeur est enthousiaste. Le communiqué est prêt.
--- apres ---
Comment s'en assurer ? **Cache une partie de l'image, et regarde si la réponse change.** Si le réseau se fie à un coin sans patient, tu le sauras.
:::

:::recap refs=P4,K21/1 kp=IA-401.C4:champ titre="L'empilement"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-401.C4:filtre titre="« Pourquoi une convolution ? »"
Deux propriétés des images suffisent à répondre.
--- apres ---
Donne un ordre de grandeur : **« Cent neurones ordinaires sur une image de 28 : 78 400 poids. Cent filtres de 5 : 2 500. »**
:::

:::predire ref=K28 kp=IA-401.C4:taille titre="« Taille de sortie ? »"
De tête, et sans hésiter.
--- apres ---
Écris ensuite la formule complète : **taille, plus deux bordures, moins le filtre, divisé par l'avance, plus 1.**
:::

:::carte ref=K29 kp=IA-401.C4:resume titre="« La mise en commun ? »"
Pense aux cent caméras.
:::

:::carte ref=K30 kp=IA-401.C4:champ titre="« Un visage ? »"
Neuf points pour reconnaître un visage. Vraiment ?
:::

:::recap refs=K12/2,K22/2 kp=IA-401.C4:champ titre="Avant de partir"
:::
