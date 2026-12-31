## Trois fils dans le mur {#S1}

:::mission ref=K01 kp=IA-506.C5:reflet retour=S2 titre="Trois fils dans le mur"
Le mur est ouvert. Trois fils, une lampe, une pince isolante.
--- apres ---
**Pour connaître une cause, on change une chose et une seule.** Dans un réseau, le fil est une activation : on la remplace, on relance, on compare les deux sorties. Observer cent fois de plus ne donne pas cette réponse.
:::

:::predire ref=K02 kp=IA-506.C5:echec titre="Un moteur coupé"
Exercice inventé, à haute altitude. Le bruit baisse de moitié.
--- apres ---
**Une pièce doublée semble inutile quand on la coupe seule.** Les réseaux peuvent avoir de tels remplaçants. Un effet nul demande donc un second essai, où l'on coupe aussi le remplaçant.
:::

## Une cause, ou un reflet {#S2}

:::predire ref=K04 kp=IA-506.C5:reflet titre="Cent phrases sur Paris"
Tu as trouvé « le neurone de Paris ». Tu le changes, pour voir.
--- apres ---
**Un effet nul laisse deux explications.** Le neurone est un reflet : il suit Paris, et la suite du réseau ne l'écoute pas. Ou bien il est doublé par un autre, qui fait le travail à sa place. Avant de conclure, coupe aussi les remplaçants possibles.
:::

:::exemple ref=K03/3 kp=IA-506.C5:reflet pourquoi_apres=1 titre="Remplacer, puis soustraire"
Sortie = 4h + 1. On remplace h = 3 par 5.
--- etape but="L'écart de h" ---
$5 - 3 = 2$.
--- etape but="L'effet sur la sortie" ---
$4 \times 2 = 8$. Le 1 ne compte pas : il est dans les deux passages, et la soustraction l'efface. Avec un poids de 0, l'effet serait nul, même si h suivait l'entrée au plus près.
:::

:::carte ref=K05 kp=IA-506.C5:reflet titre="Deux activations, un seul rôle"
Les deux montent avec x. Une seule est écoutée.
:::

:::classer ref=K06 kp=IA-506.C5:reflet titre="Vu, ou changé ?"
Trois comptes rendus d'essai sur le même neurone.
:::

:::carte ref=K07 kp=IA-506.C5:reflet titre="Rien d'autre ne bouge"
Un collègue propose de changer aussi la phrase, « pour varier ».
:::

:::piege ref=K08 kp=IA-506.C5:reflet confiance=oui titre="« 97 %, donc il s'en sert »"
Une phrase lue dans un compte rendu inventé.
--- apres ---
Quel essai compléterait la sonde ? **Changer dans la couche 5 ce que la sonde lit**, puis regarder si la réponse change de ville. La sonde dit où chercher, l'intervention dit si cela sert.
:::

:::recap refs=P1,K03/1 kp=IA-506.C5:reflet titre="Cause ou reflet"
:::

## Remplacer une activation {#S3}

:::predire ref=K09 kp=IA-506.C5:remplacer titre="La Space Needle, deux fois"
Une tour, une ville, et un modèle qui complète la phrase.
--- apres ---
**Une cause se mesure entre deux passages.** On prend une activation de l'un, on la pose dans l'autre, et on regarde vers lequel la réponse se rapproche. Ce geste s'appelle un **remplacement d'activation**.
:::

:::exemple ref=K10/3 kp=IA-506.C5:remplacer pourquoi_apres=1 titre="Quelle part est réparée ?"
Normal : 0,7. Abîmé : 0,2. Une activation remise : 0,6.
--- etape but="La chute" ---
$0{,}7 - 0{,}2 = 0{,}5$.
--- etape but="La remontée" ---
$0{,}6 - 0{,}2 = 0{,}4$.
--- etape but="La part" ---
$0{,}4 / 0{,}5 = 80\,\%$. Diviser par la chute permet de comparer deux phrases qui n'étaient pas tombées d'aussi haut.
:::

:::carte ref=K11 kp=IA-506.C5:remplacer titre="La recherche, pas à pas"
Des centaines d'activations, et une seule question.
:::

:::estompe ref=K15 kp=IA-506.C5:remplacer montrer=0 titre="Un réseau, à la main"
**L'idée** : une activation vient du passage normal, tout le reste du passage abîmé.
--- etape but="Le passage normal" ---
Calcule les deux activations, puis la sortie.
--- etape but="Le remplacement" ---
Une activation change. L'autre reste où elle était.
--- etape but="La part réparée" ---
La remontée, divisée par la chute.
:::

:::carte ref=K12 kp=IA-506.C5:remplacer lire=def-remplacement titre="Le remplacement, en code"
Trois passages, un seul nombre à la fin.
:::

:::manipuler ref=K13 kp=IA-506.C5:remplacer modele=fonction famille=affine m=4 p=-6 x=1 x_min=0 x_max=10 x_pas=0.5 y_min=-10 y_max=36 niveau=8 nom_x="valeur de h" nom_y="écart de score" sans=formule,racines masquer=antecedent titre="Tourner le bouton"
Règle h. Où l'écart atteint-il la ligne ?
--- apres ---
**On peut aussi doser une intervention.** Quand la sortie suit h pas à pas, le rôle de h est plus crédible que sur un seul essai. Sous zéro, c'est la rivale qui gagne.
:::

:::piege ref=K14 kp=IA-506.C5:remplacer confiance=oui titre="« Rangé dans la couche 6 »"
Exemple inventé. Le graphique a un beau pic au milieu.
--- apres ---
Quel mot est sûr ici ? **« Passe par », plutôt que « est rangé dans ».** Pour aller plus loin, on répète l'essai sur les couches d'avant, et sur plusieurs façons d'abîmer la phrase.
:::

:::recap refs=P2,K10/1 kp=IA-506.C5:remplacer titre="La part réparée"
:::

## Suivre les fils {#S4}

:::predire ref=K18 kp=IA-506.C5:chemins titre="Douze fils sur mille"
Tout le reste est figé. La réponse sort quand même.
--- apres ---
**Un circuit se vérifie par deux essais.** Garder le groupe seul montre s'il suffit. Le couper seul montre s'il est indispensable.
:::

:::exemple ref=K16/3 kp=IA-506.C5:chemins pourquoi_apres=1 titre="L'effet qui passe par h"
Poids : x vers h, 2 ; h vers la sortie, 3 ; fil direct, 4. x monte de 5.
--- etape but="Jusqu'à h" ---
$2 \times 5 = 10$.
--- etape but="De h à la sortie" ---
$3 \times 10 = 30$. Le fil direct ajoute 20 de son côté. Pour isoler les 30, on change h et on laisse le fil direct à son ancienne valeur.
:::

:::estompe ref=K17 kp=IA-506.C5:chemins montrer=0 titre="Pourquoi les chemins s'ajoutent"
**L'idée** : on ouvre un chemin à la fois, puis les deux.
--- etape but="Par h seulement" ---
Deux poids à traverser.
--- etape but="Tout droit seulement" ---
h ne bouge pas.
--- etape but="Les deux ensemble" ---
Compare avec les deux réponses d'avant.
--- etape but="Ce qui a servi" ---
Cherche ce que la preuve a vraiment utilisé.
:::

:::carte ref=K19 kp=IA-506.C5:chemins lire=def-effets titre="Deux chemins et un seuil"
La sortie n'est plus une simple addition. Regarde si les deux premiers nombres font encore le troisième.
:::

:::carte ref=K20 kp=IA-506.C5:chemins titre="Combien de temps ?"
La machine est réservée jusqu'à demain matin.
:::

:::piege ref=K21 kp=IA-506.C5:chemins confiance=oui titre="« Aucun rôle »"
La courbe est plate. La réunion se termine.
--- apres ---
Comment les deux effets se montrent-ils ? **On fige un chemin, et l'autre apparaît.** Un total nul peut cacher deux forces opposées.
:::

:::recap refs=P3,K16/1 kp=IA-506.C5:chemins titre="Les chemins"
:::

## Quand le remplacement trompe {#S5}

:::exemple ref=K22/3 kp=IA-506.C5:echec pourquoi_apres=1 titre="Le remplaçant"
La sortie est la plus grande de 7 et 5.
--- etape but="Couper la première" ---
La sortie passe de 7 à 5 : elle baisse de 2.
--- etape but="Couper la seconde, puis les deux" ---
La seconde seule : 0. Les deux ensemble : 7. Or $2 + 0$ ne fait pas 7. Les effets ne s'ajoutent plus, car la sortie n'est plus une somme.
:::

:::carte ref=K23 kp=IA-506.C5:echec titre="Couper un, puis deux"
Le premier essai compare deux activations égales.
:::

:::carte ref=K24 kp=IA-506.C5:echec titre="Mis à zéro"
« On l'a éteint, tout simplement. »
:::

:::estompe ref=K25 kp=IA-506.C5:echec montrer=0 titre="Zéro, ou la moyenne ?"
**L'idée** : l'effet dépend de ce que l'on met à la place.
--- etape but="À zéro" ---
On retire tout h.
--- etape but="À la moyenne" ---
On ne retire que l'écart.
--- etape but="Le choix" ---
Quelle question chaque mesure pose-t-elle ?
:::

:::piege ref=K26 kp=IA-506.C5:echec confiance=oui titre="La tour a déménagé"
Une couche modifiée, une tour qui change de ville.
--- apres ---
Que faut-il encore vérifier ? **Ce qui ne devait pas bouger.** Les autres tours doivent rester à leur place. Une correction se juge sur ses suites, et sur ses dégâts.
:::

:::recap refs=P4,K22/1 kp=IA-506.C5:echec titre="Les pièges de la coupure"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-506.C5:reflet titre="« Cause, ou reflet ? »"
Elle dessine deux ronds et une flèche, puis efface la flèche.
--- apres ---
Donne aussi la limite : **« Si rien ne bouge, je cherche un remplaçant avant de conclure. »**
:::

:::carte ref=K28 kp=IA-506.C5:remplacer titre="« 110 % ? »"
Il a entouré le nombre en rouge.
:::

:::carte ref=K29 kp=IA-506.C5:chemins titre="« Un circuit ? »"
Le mot est dans ton rapport. Elle veut l'essai qui va avec.
:::

:::carte ref=K30 kp=IA-506.C5:echec titre="« On l'enlève ? »"
Le modèle doit maigrir avant la fin du mois.
:::

:::recap refs=K10/2,K16/2 kp=IA-506.C5:remplacer titre="Avant de partir"
:::
