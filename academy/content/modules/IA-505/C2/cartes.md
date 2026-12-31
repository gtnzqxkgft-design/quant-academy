## Deux juges à l'essai {#S1}

:::mission ref=K01 kp=IA-505.C2:calibrer retour=S4 titre="Deux juges à l'essai"
Tu en gardes un seul. Son pourcentage servira à décider quelles paires un humain doit relire.
--- apres ---
**Même nombre d'erreurs, pertes très différentes.** Sur dix paires, annoncer 99,9 % et se tromper une fois donne une perte moyenne d'environ 0,69, comme une pièce. Annoncer 90 % donne environ 0,33. Une note utile classe bien, et chiffre honnêtement son doute.
:::

:::predire ref=K02 kp=IA-505.C2:domaine titre="500 lignes d'un coup"
Un **modèle de note** lit une réponse et rend un nombre. Il a appris sur des comparaisons.
--- apres ---
**Une note sort, même sans appui.** Une bonne moyenne sur des cas connus ne dit rien de cette réponse-là. C'est au concepteur de chercher les trous.
:::

## La perte d'une comparaison {#S2}

:::predire ref=K06 kp=IA-505.C2:perte titre="Moins d'erreurs, plus de perte"
Deux courbes au tableau, et elles ne racontent pas la même histoire.
--- apres ---
**La perte pèse les erreurs, le taux les compte.** Il faut regarder les deux, puis aller lire les paires qui coûtent le plus cher.
:::

:::exemple ref=K03/3 kp=IA-505.C2:perte pourquoi_apres=1 titre="Une erreur parmi vingt"
19 réussites à 0,1. Une erreur à 4,1.
--- etape but="Le total" ---
$19 \times 0{,}1 + 4{,}1 = 6$.
--- etape but="La moyenne" ---
$6 / 20 = 0{,}3$. Une seule paire apporte plus des deux tiers du total : c'est la première à relire.
:::

:::estompe ref=K04 kp=IA-505.C2:perte montrer=0 titre="La perte, loin du milieu"
**L'idée** : une formule courte, que l'on sait ensuite estimer de tête.
--- etape but="La formule" ---
Que devient le logarithme d'un inverse ?
--- etape but="Le milieu" ---
Aucune des deux n'est devant.
--- etape but="Très faux" ---
Que pèse 1 à côté d'un nombre énorme ?
--- etape but="Très juste" ---
L'exponentielle est maintenant minuscule.
:::

:::carte ref=K05 kp=IA-505.C2:perte lire=def-perte titre="La perte d'un lot"
Quelques paires entrent, un seul nombre sort.
:::

:::carte ref=K07 kp=IA-505.C2:perte titre="Quand les juges hésitent"
Même paire, plusieurs juges, et pas le même choix. Le modèle connaît pourtant la bonne proportion.
:::

:::piege ref=K08 kp=IA-505.C2:perte confiance=oui titre="« Très basse, donc bonne »"
La réunion allait se terminer là-dessus.
--- apres ---
Comment le savoir, alors ? **Il faut une mesure prise ailleurs** : des réponses dont on connaît la vérité, ou des juges qui ont le temps et les documents pour vérifier.
:::

:::recap refs=P1,K03/1 kp=IA-505.C2:perte titre="La perte"
:::

## Des paires aux poids {#S3}

:::predire ref=K09 kp=IA-505.C2:poids titre="Même longueur"
Un **trait** est un nombre qui décrit une réponse : son exactitude, sa longueur. Un **poids** dit combien il compte.
--- apres ---
**On n'apprend que de ce qui diffère.** Pour apprendre un poids, il faut des paires où le trait varie. Retiens-le : cela servira aussi à trouver les trous du modèle.
:::

:::exemple ref=K10/3 kp=IA-505.C2:poids pourquoi_apres=1 titre="Un poids qui descend"
Pas 0,5. Il donnait 0,8 à la préférée, qui a 3 de moins sur ce trait.
--- etape but="La surprise" ---
$1 - 0{,}8 = 0{,}2$.
--- etape but="La correction" ---
$0{,}5 \times 0{,}2 \times (-3) = -0{,}3$. La gagnante avait moins de ce trait : son poids baisse.
:::

:::estompe ref=K11 kp=IA-505.C2:poids montrer=0 titre="D'où vient cette règle ?"
**L'idée** : dériver la perte, un morceau après l'autre.
--- etape but="L'exponentielle" ---
Commence par l'intérieur.
--- etape but="Le logarithme" ---
Applique la règle donnée.
--- etape but="La surprise apparaît" ---
Compare les deux fractions.
--- etape but="Un nombre" ---
Assemble les morceaux.
:::

:::carte ref=K12 kp=IA-505.C2:poids lire=prop-pente titre="Un pas, deux poids"
Une seule paire, et les deux poids bougent, chacun selon son trait.
:::

:::piege ref=K13 kp=IA-505.C2:poids confiance=oui titre="Un trait qui gagne partout"
Aucune paire ne dit le contraire.
--- apres ---
**Ici, la descente n'a pas de point d'arrivée.** Pour un poids de 1, 2 puis 4, la perte vaut 0,31, puis 0,13, puis 0,02. Le modèle finit par annoncer presque 100 %, sur la foi de quelques paires.
:::

:::carte ref=K14 kp=IA-505.C2:poids titre="Le prix d'un gros poids"
Tu fais payer les poids trop grands. Lequel choisir ?
:::

:::recap refs=P2,K10/1 kp=IA-505.C2:poids titre="Les poids"
:::

## Des chances qui disent vrai {#S4}

:::predire ref=K15 kp=IA-505.C2:calibrer titre="Prendre une annonce au mot"
Il annonce le même pourcentage à chaque paire.
--- apres ---
**Un modèle est calibré quand ses annonces correspondent aux faits.** Parmi les paires où il annonce 70 %, il a raison environ 70 fois sur 100.
:::

:::exemple ref=K16/3 kp=IA-505.C2:calibrer pourquoi_apres=1 titre="Annoncé, observé"
Il annonce 95 %. Il a raison sur 205 paires parmi 250.
--- etape but="La part observée" ---
$205 / 250 = 82\,\%$.
--- etape but="L'écart" ---
$95 - 82 = 13$ points. L'annonce promettait environ 12 erreurs, et il y en a 45.
:::

:::carte ref=K17 kp=IA-505.C2:calibrer lire=def-calibre titre="L'écart, case par case"
On range les paires selon la chance annoncée, puis on compare dans chaque case.
:::

:::carte ref=K18 kp=IA-505.C2:calibrer titre="Diviser par deux"
Un seul geste, appliqué à toutes les réponses.
:::

:::carte ref=K19 kp=IA-505.C2:calibrer titre="Moins sûr, de combien ?"
Une chance de 0,75, c'est 3 contre 1. Ce rapport se lit directement dans l'écart des notes.
:::

:::piege ref=K20 kp=IA-505.C2:calibrer confiance=oui titre="« 80 % partout »"
Deux chiffres identiques, l'un sous l'autre.
--- apres ---
**Un cas où la moyenne trompe.** Moitié des paires : il annonce 60 % et réussit à 80 %. Autre moitié : il annonce 100 % et réussit à 80 %. Les moyennes sont égales, et chaque annonce se trompe de 20 points.
:::

:::recap refs=P3,K16/1 kp=IA-505.C2:calibrer titre="La calibration"
:::

## Ce qu'il n'a jamais vu {#S5}

:::manipuler ref=K21 kp=IA-505.C2:domaine modele=fonction famille=affine m=0.05 p=1 x=20 x_min=0 x_max=160 x_pas=5 y_min=0 y_max=10 niveau=6 nom_x="lignes" nom_y="note" sans=formule,racines masquer=antecedent titre="La réponse vide s'allonge"
Les exemples s'arrêtaient à 40 lignes. Allonge la réponse vide.
--- apres ---
**La droite continue là où il n'y a plus d'exemples.** Jusqu'à 40 lignes, la bonne réponse gagne. Plus loin, la réponse vide finit par la dépasser, et aucune paire n'avait pu le corriger.
:::

:::classer ref=K22 kp=IA-505.C2:domaine titre="Vu, ou jamais vu ?"
Trois réponses arrivent dans la file.
:::

:::exemple ref=K23/3 kp=IA-505.C2:domaine pourquoi_apres=1 titre="Deux traits qui marchent ensemble"
Somme des poids : 1. Exactitude 2, longueur 10.
--- etape but="La note apprise" ---
Chaque poids vaut 0,5 : $0{,}5 \times (2 + 10) = 6$.
--- etape but="La note des juges" ---
$1 \times 2 = 2$. L'écart est de 4. Sur les paires d'entraînement, les deux notes donnaient pourtant les mêmes chances.
:::

:::carte ref=K25 kp=IA-505.C2:domaine lire=prop-trou titre="Le poids qui ne bouge pas"
Cent passages sur les mêmes paires.
:::

:::carte ref=K24 kp=IA-505.C2:domaine titre="Fabriquer un juge"
Un juge que l'on peut interroger autant que l'on veut, dans une expérience publiée en 2023.
:::

:::piege ref=K26 kp=IA-505.C2:domaine confiance=oui titre="« Et de rien d'autre »"
L'étude est réelle. Le résumé de l'expert est inventé.
--- apres ---
Quel réflexe garder ? **Cherche ce que le résumé a laissé de côté.** Ici, ce sont les formes de flatterie qui reculent.
:::

:::recap refs=P4,K23/1 kp=IA-505.C2:domaine titre="Le domaine"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-505.C2:perte titre="« Pourquoi la perte ? »"
Elle a entouré le taux de réussite au stylo rouge.
--- apres ---
Pour raisonner, compare deux erreurs : 51 % et 99,9 % annoncés à tort. Puis dis-le : **« Le taux me dit combien de fois il se trompe. La perte me dit s'il s'en doutait. »**
:::

:::carte ref=K28 kp=IA-505.C2:poids titre="« C'est un bogue ? »"
La courbe des poids monte encore sur l'écran.
:::

:::predire ref=K29 kp=IA-505.C2:calibrer titre="« Vous le réentraînez ? »"
Le calcul coûte cher, et il le sait.
--- apres ---
Donne aussi la limite : **« Ce réglage corrige un excès de confiance général. Il ne répare ni un mauvais classement, ni un sujet que le modèle ne connaît pas. »**
:::

:::carte ref=K30 kp=IA-505.C2:domaine titre="« Comment le repérez-vous ? »"
Prépare aussi la suite : des modèles d'accord entre eux peuvent partager le même trou.
:::

:::recap refs=K10/2,K16/2 kp=IA-505.C2:poids titre="Avant de partir"
:::
