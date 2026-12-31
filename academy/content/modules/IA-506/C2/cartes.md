## La belle carte {#S1}

:::mission ref=K01 kp=IA-506.C2:hasard retour=S3 titre="La belle carte"
La démonstration est jolie : le chien s'allume en rouge, le fond reste bleu. Le devis est sur la table.
--- apres ---
**Une explication doit dépendre de ce qu'elle explique.** Détruis le modèle : si la carte tient, c'est un signal d'alarme. On regarde alors quelles couches ont été détruites, et comment. Si elle change, il reste à vérifier qu'elle dit vrai.
:::

:::predire ref=K02 kp=IA-506.C2:comparer titre="Deux outils, deux coupables"
Le client attend une raison. Tu as deux écrans devant toi.
--- apres ---
**Deux outils peuvent répondre à deux questions.** « Et si le revenu bougeait à peine ? » « Et si les dettes disparaissaient ? » On écrit la question de chacun, puis on fait ce changement-là sur le modèle.
:::

## Une carte de pentes {#S2}

:::exemple ref=K03/3 kp=IA-506.C2:saillance pourquoi_apres=1 titre="Traverser deux étages"
$h = 3x - 2y$, puis un score de $4h$, au point $x = 3$, $y = 1$.
--- etape but="Le neurone est-il allumé ?" ---
$9 - 2 = 7$ : oui, il transmet.
--- etape but="La pente" ---
Un pas de x ajoute 3 à $h$, donc $3 \times 4 = 12$ au score. Fais-le pour chaque pixel : tu obtiens une carte de saillance. L'ensemble de ces pentes s'appelle le gradient.
:::

:::carte ref=K06 kp=IA-506.C2:saillance lire=def-saillance titre="Les chemins allumés"
Deux neurones, deux entrées, un score.
:::

:::carte ref=K05 kp=IA-506.C2:saillance titre="De la pente à la part"
Une pente forte sur une entrée minuscule pèse peu.
:::

:::estompe ref=K08 kp=IA-506.C2:saillance montrer=0 titre="Le total tombe-t-il juste ?"
**L'idée** : calculer la même hausse de deux façons.
--- etape but="Le score" ---
Le neurone, puis le dernier étage.
--- etape but="Tout augmenter de 10 %" ---
Sans constante, que fait le score ?
--- etape but="La part de y" ---
Sa pente, multipliée par sa valeur.
--- etape but="Comparer" ---
Une seule hausse, écrite de deux façons.
:::

:::piege ref=K04 kp=IA-506.C2:saillance confiance=oui titre="Le pixel noir"
Sur la carte, ce coin est éteint.
--- apres ---
Pousse une porte déjà ouverte : rien ne bouge. **Cela ne dit pas que la porte est inutile.** La carte suivante met des nombres sur cette idée.
:::

:::estompe ref=K07 kp=IA-506.C2:saillance montrer=0 titre="La règle échoue"
**L'idée** : comparer un petit pas et un effacement.
--- etape but="Le petit pas" ---
Le score est-il sous le plafond ?
--- etape but="L'effacement" ---
Le score avant, puis le score après.
--- etape but="Une autre référence" ---
Refais le calcul, avec le plafond.
--- etape but="Le verdict" ---
La pente a-t-elle vu ce rôle ?
:::

:::recap refs=P1,K03/1 kp=IA-506.C2:saillance titre="La pente"
:::

## Le test des poids au hasard {#S3}

:::predire ref=K09 kp=IA-506.C2:hasard titre="On casse le réseau"
Une équipe a fait cet essai sur un réseau d'images. La carte du gradient, elle, change.
--- apres ---
La carte qui tenait s'appelle Guided Backprop. **Dans cet essai, elle suit surtout l'image.** L'article d'Adebayo et de ses coauteurs, en 2018, propose ce test comme un contrôle de cohérence.
:::

:::carte ref=K10 kp=IA-506.C2:hasard titre="Un seul exemplaire"
Ce qui est détruit ne revient pas.
:::

:::exemple ref=K11/3 kp=IA-506.C2:hasard pourquoi_apres=1 titre="Combien par hasard ?"
600 pixels, 60 gardés par chaque carte.
--- etape but="La chance d'un pixel" ---
$60 / 600 = 0{,}1$ d'être gardé par l'autre carte.
--- etape but="Les 60 ensemble" ---
$60 \times 0{,}1 = 6$ pixels communs, sans aucun lien. En voir 50 après destruction serait donc un très mauvais signe pour l'outil.
:::

:::carte ref=K12 kp=IA-506.C2:hasard titre="Deux cartes, un nombre"
« Elles se ressemblent », dit quelqu'un. Combien ?
:::

:::estompe ref=K13 kp=IA-506.C2:hasard montrer=0 titre="Le modèle contraire"
**L'idée** : changer la sortie, et suivre la carte à la main.
--- etape but="Le total" ---
Sans les signes.
--- etape but="Une part" ---
Une pente sans son signe, sur le total.
--- etape but="Le modèle inversé" ---
Un nouveau modèle, un nouveau total.
--- etape but="La leçon" ---
Compare avec la première carte.
:::

:::classer ref=K15 kp=IA-506.C2:hasard titre="Trois comptes rendus"
Trois stagiaires ont fait le test. Lis avant de signer.
:::

:::piege ref=K14 kp=IA-506.C2:hasard confiance=oui titre="« Un article l'a montré »"
La phrase est sur une diapositive, sans nuance.
--- apres ---
Un article sur les détecteurs d'objets, en 2023, cite même un test reformulé que cet outil réussit. **Un échec peut venir de l'outil ou du test.** On dit donc quel test, et quelles couches.
:::

:::recap refs=P2,K11/1 kp=IA-506.C2:hasard titre="Le test"
:::

## Une droite autour d'un cas {#S4}

:::exemple ref=K16/3 kp=IA-506.C2:locale pourquoi_apres=1 titre="Interroger les voisins"
On ne voit pas l'intérieur du modèle. On peut seulement l'interroger : 8 d'un côté, 48 de l'autre, à 2 de distance chacun.
--- etape but="La hausse" ---
$48 - 8 = 40$.
--- etape but="La distance" ---
$2 + 2 = 4$. La pente vaut $40 / 4 = 10$. Cette droite remplace le modèle, près du dossier seulement.
:::

:::estompe ref=K17 kp=IA-506.C2:locale montrer=0 titre="Un cas, deux signes"
**L'idée** : garder le cas, changer la largeur.
--- etape but="Petite largeur" ---
Deux réponses du modèle, puis la distance.
--- etape but="Grande largeur" ---
La même méthode, un peu plus loin.
--- etape but="Le point de bascule" ---
Divise par $2h$ avant de chercher.
--- etape but="Le désaccord" ---
Qui a tort ?
:::

:::estompe ref=K18 kp=IA-506.C2:locale montrer=0 titre="Deux entrées, trois voisins"
**L'idée** : une seule droite, qui se trompe le moins possible, surtout de près.
--- etape but="La première équation" ---
Rassemble les $a$, les $b$, puis les nombres.
--- etape but="La première pente" ---
Élimine $b$.
--- etape but="L'erreur qui reste" ---
Le modèle, moins la droite.
--- etape but="Ce qu'elle rate" ---
Compare 3, 1 et 12.
:::

:::carte ref=K20 kp=IA-506.C2:locale lire=prop-ajuste titre="L'ajustement, en code"
Trois voisins ou mille : toujours deux équations.
:::

:::manipuler ref=K19 kp=IA-506.C2:locale modele=fonction famille=affine m=0.4 p=20 x=10 x_min=0 x_max=250 x_pas=10 y_min=0 y_max=120 niveau=80 nom_x="versement (€)" nom_y="score annoncé" sans=formule,racines masquer=antecedent titre="« Versez, et ce sera oui »"
Augmente le versement. Où la droite atteint-elle 80 ?
--- apres ---
Le vrai modèle, inventé lui aussi, **plafonne à 60**. Le client verse, et reste refusé. Avant de donner un conseil tiré d'une droite, on interroge le modèle au point d'arrivée.
:::

:::piege ref=K21 kp=IA-506.C2:locale confiance=oui titre="« Dix mille voisins »"
Le nombre est écrit en gras dans le rapport.
--- apres ---
Comment mesurer la fidélité ? **Tire des voisins neufs, et fais la moyenne des erreurs au carré.** Compare-la à l'erreur d'une droite plate. Si le gain est faible, l'explication décrit la droite, pas le modèle.
:::

:::recap refs=P3,K16/1 kp=IA-506.C2:locale titre="La droite locale"
:::

## Deux explications, un seul cas {#S5}

:::exemple ref=K22/3 kp=IA-506.C2:comparer pourquoi_apres=1 titre="Effacer, pour voir"
Score : $8x + 5y$, plafonné à 14, avec $x = 2$ et $y = 1$. Effacer x, c'est le remplacer par une référence, ici 0.
--- etape but="Avant" ---
$16 + 5 = 21$, ramené à 14.
--- etape but="Après" ---
Il reste 5 : le score baisse de 9. La pente, elle, valait 0. Deux questions différentes, deux réponses justes.
:::

:::estompe ref=K23 kp=IA-506.C2:comparer montrer=0 titre="Deux innocents"
**L'idée** : effacer seul, puis à deux.
--- etape but="Un seul" ---
Le score reste-t-il au plafond ?
--- etape but="Les deux" ---
Que reste-t-il dans la formule ?
--- etape but="L'oubli" ---
Compare tes deux résultats.
:::

:::carte ref=K24 kp=IA-506.C2:comparer lire=def-effacer titre="L'effacement, en code"
Une copie, une case à zéro, une mesure.
:::

:::carte ref=K25 kp=IA-506.C2:comparer titre="Combien de temps ?"
Sans calculatrice. Une carte de pentes, elle, demande un aller et un retour dans le réseau.
:::

:::piege ref=K26 kp=IA-506.C2:comparer confiance=oui titre="« Elles sont d'accord »"
Deux graphiques côte à côte, presque identiques.
--- apres ---
Quand l'accord rassure-t-il ? **Quand les deux méthodes ont des défauts différents.** L'arbitre commun est un cas fabriqué, dont on connaît la vraie cause : aucune des deux méthodes ne l'a choisie.
:::

:::recap refs=P4,K22/1 kp=IA-506.C2:comparer titre="La comparaison"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-506.C2:saillance titre="« Que montre-t-elle ? »"
Il fait glisser une image colorée vers toi.
--- apres ---
Un exemple chiffré aide : **« Un score plafonné à 9 a une pente nulle, et pourtant, mettre l'entrée à zéro le fait tomber à 2. »**
:::

:::predire ref=K28 kp=IA-506.C2:hasard titre="« Donc c'est fiable ? »"
Elle a lu ton compte rendu, et elle sourit.
--- apres ---
Une méthode utile : **pour juger un test, invente un mauvais outil qui le réussirait.** S'il existe, il faut un second test.
:::

:::carte ref=K29 kp=IA-506.C2:locale titre="« Quelle largeur ? »"
La question vient du service des risques.
:::

:::carte ref=K30 kp=IA-506.C2:comparer titre="« Elles se contredisent »"
Une carte de pentes et un effacement. Le client arrive dans dix minutes.
:::

:::recap refs=K11/2,K22/2 kp=IA-506.C2:hasard titre="Avant de partir"
:::
