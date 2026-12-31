## Le robot et les miettes {#S1}

:::mission ref=K01 kp=IA-405.C6:faille retour=S2 titre="Ce soir, tu l'allumes"
Le robot sort du carton. Il attend sa règle.
--- apres ---
**Un agent apprend ce que tu paies.** Payer la miette, c'est payer aussi le bac renversé. On écrit donc le vrai but d'abord, puis on cherche le geste que la récompense paie deux fois.
:::

:::predire ref=K02 kp=IA-405.C6:journal titre="Dix mille lignes"
Le classeur est énorme, et bien tenu.
--- apres ---
**Un journal parle des gestes essayés.** Pour les autres, il se tait. Le plus gênant : un calcul fait sur ce journal donnera quand même un nombre.
:::

## Gagner sans travailler {#S2}

:::exemple ref=K03/3 kp=IA-405.C6:faille pourquoi_apres=1 titre="Le prix d'une boucle"
3 points par pas, sans fin. Facteur : 0,95.
--- etape but="La boucle se contient elle-même" ---
Après un pas, elle recommence, un pas plus tard : $S = 3 + 0{,}95\,S$.
--- etape but="On isole S" ---
$0{,}05\,S = 3$, donc $S = 60$. Trois petits points par pas battent un gain unique de 50.
:::

:::manipuler ref=K04 kp=IA-405.C6:faille modele=fonction famille=affine m=4 p=8 x=2 x_min=0 x_max=30 x_pas=1 y_min=0 y_max=140 niveau=60 nom_x="tours" nom_y="points" sans=formule masquer=antecedent titre="Le tour de trop"
Ajoute des tours. Quand rattrape-t-il la livraison ?
--- apres ---
**Une faille se voit sur la durée.** Dans un essai court, le robot livre. Dans un essai long, il tourne. Cherche donc les failles avec la durée réelle.
:::

:::carte ref=K05 kp=IA-405.C6:faille titre="Le bac renversé"
Deux nombres sortent. Un seul est payé.
:::

:::carte ref=K06 kp=IA-405.C6:faille titre="Vite, mais comment ?"
Il doit aussi trouver le ballon des yeux.
:::

:::classer ref=K07 kp=IA-405.C6:faille titre="Trois failles"
Trois récompenses écrites un vendredi soir.
:::

:::estompe ref=K08 kp=IA-405.C6:faille montrer=0 titre="À partir de quand il tourne"
**L'idée** : la boucle contre le gain unique.
--- etape but="Écrire la boucle" ---
Un gain, puis la même chose, plus tard.
--- etape but="Chercher l'égalité" ---
Remplace la boucle par ce que vaut la livraison.
--- etape but="Changer le facteur" ---
Es-tu au-dessus, ou en dessous, de l'égalité ?
:::

:::piege ref=K09 kp=IA-405.C6:faille confiance=oui titre="« Elle a doublé »"
La courbe est affichée dans le couloir.
--- apres ---
Que regarder ensuite ? **Dix parties, en entier.** Une boucle se voit à l'œil en une minute, alors qu'une moyenne la cache.
:::

:::recap refs=P1,K03/1 kp=IA-405.C6:faille titre="La boucle"
:::

## Réécrire la récompense {#S3}

:::carte ref=K10 kp=IA-405.C6:corriger titre="Faire payer les pas"
Le robot tourne encore. Tu ajoutes une retenue.
:::

:::estompe ref=K11 kp=IA-405.C6:corriger montrer=0 titre="Et la livraison ?"
**L'idée** : la retenue touche aussi le bon travail.
--- etape but="Un bilan" ---
Le gain, moins le prix de tous les pas.
--- etape but="L'égalité" ---
Quand le bilan tombe-t-il à zéro ?
--- etape but="Trop fort" ---
Compare à l'immobilité.
:::

:::carte ref=K12 kp=IA-405.C6:corriger titre="Existe-t-il une bonne retenue ?"
Trois conduites, un seul bouton.
:::

:::exemple ref=K13/3 kp=IA-405.C6:corriger pourquoi_apres=1 titre="Payer le chemin gagné"
Distances au but : 15, 8, 11, 3.
--- etape but="Trois bonus" ---
$15 - 8 = 7$, puis $8 - 11 = -3$, puis $11 - 3 = 8$.
--- etape but="Le total" ---
$7 - 3 + 8 = 12$, soit $15 - 3$. Le détour n'a rien rapporté : seuls le départ et l'arrivée comptent.
:::

:::carte ref=K14 kp=IA-405.C6:corriger lire=prop-potentiel titre="L'aller-retour payé"
Ce programme tourne. Le robot aussi.
:::

:::piege ref=K15 kp=IA-405.C6:corriger confiance=oui titre="« Il n'en restera plus »"
La liste des pénalités fait déjà deux pages.
--- apres ---
Quel est le signe d'une récompense à réécrire ? **Chaque pénalité en appelle une autre.** Reviens alors au vrai but, et paie le résultat.
:::

:::recap refs=P2,K13/1 kp=IA-405.C6:corriger titre="Le chemin gagné"
:::

## Apprendre d'un journal {#S4}

:::exemple ref=K16/3 kp=IA-405.C6:journal pourquoi_apres=1 titre="Une ligne qui compte triple"
Chance d'appeler : 0,3 hier, 0,9 demain. Un appel a rapporté 4 €.
--- etape but="Le poids" ---
$0{,}9 / 0{,}3 = 3$. Avec la nouvelle règle, on verrait trois fois plus d'appels.
--- etape but="Le gain pondéré" ---
$3 \times 4 = 12$ €. Cette ligne remplace les appels qui manquent.
:::

:::estompe ref=K17 kp=IA-405.C6:journal montrer=0 titre="Dix lignes, une autre règle"
**L'idée** : rendre à chaque geste sa place.
--- etape but="Les lettres" ---
Étaient-elles trop nombreuses ?
--- etape but="Les appels" ---
Et eux ?
--- etape but="La moyenne" ---
Tous les gains pondérés, sur toutes les lignes.
:::

:::carte ref=K18 kp=IA-405.C6:journal lire=def-poids titre="Le journal, en code"
Un poids par ligne, puis une moyenne.
:::

:::carte ref=K19 kp=IA-405.C6:journal titre="2,80 €, vraiment ?"
Le calcul s'est terminé sans aucune erreur.
:::

:::carte ref=K20 kp=IA-405.C6:journal titre="Beaucoup de lignes, peu de preuves"
« Deux mille lignes, c'est solide. »
:::

:::carte ref=K21 kp=IA-405.C6:journal titre="Avant de décider"
La nouvelle règle doit être jugée d'ici vendredi.
:::

:::recap refs=P3,K16/1 kp=IA-405.C6:journal titre="Le poids"
:::

## Qui a été choisi ? {#S5}

:::exemple ref=K22/3 kp=IA-405.C6:biais pourquoi_apres=1 titre="Un geste inutile qui brille"
Faciles : 90 % paient. Difficiles : 20 %. On appelle 7 faciles sur 10.
--- etape but="Dix appelés" ---
Sept à 90 %, trois à 20 % : $630 + 60 = 690$.
--- etape but="Le taux" ---
$690 / 10 = 69\,\%$. L'appel n'a rien fait. Le choix des clients a tout fait.
:::

:::carte ref=K23 kp=IA-405.C6:biais titre="80 % de survie"
Les données existaient avant l'essai.
:::

:::carte ref=K24 kp=IA-405.C6:biais lire=def-selection titre="À groupe égal"
Comparer un client facile à un client facile.
:::

:::carte ref=K25 kp=IA-405.C6:biais titre="« Au feeling »"
La case « raison » du journal est vide.
:::

:::piege ref=K26 kp=IA-405.C6:biais confiance=oui titre="« La meilleure des vingt »"
Le tableau est trié, la première ligne en vert.
--- apres ---
Comment le voir chez soi ? **Vingt pièces, dix lancers chacune.** L'une fera sans doute huit ou neuf piles. La relancer dix fois la ramènera vers cinq.
:::

:::recap refs=P4,K22/1 kp=IA-405.C6:biais titre="Le choix caché"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-405.C6:faille titre="« Où est la faille ? »"
Elle pose le contrat de l'agent sur la table.
--- apres ---
En deux phrases : **« Quel geste est payé ? Que gagne-t-on à le répéter sans le résultat ? »** Ajoute la limite de ta correction : un rendez-vous tenu peut encore être inutile.
:::

:::predire ref=K28 kp=IA-405.C6:corriger titre="« Il ne fait plus rien »"
La courbe est plate depuis mardi.
--- apres ---
Donne un calcul : **gain moyen d'une action, moins pénalité moyenne, comparé à zéro.** Si le résultat est négatif, l'agent a bien appris. C'est la récompense qui est fausse.
:::

:::carte ref=K29 kp=IA-405.C6:journal titre="« Sans l'essayer ? »"
Le directeur montre une armoire de classeurs.
:::

:::carte ref=K30 kp=IA-405.C6:biais titre="« Appelons tout le monde »"
Le graphique a deux barres, très inégales.
:::

:::recap refs=K03/2,K16/2 kp=IA-405.C6:faille titre="Avant de partir"
:::
