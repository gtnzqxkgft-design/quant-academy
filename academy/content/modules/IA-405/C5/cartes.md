## Une course gagnée {#S1}

:::mission ref=K01 kp=IA-405.C5:graines retour=S5 titre="Une course gagnée"
Deux courbes à l'écran. La réunion est dans dix minutes, et on attend ta décision.
--- apres ---
**Un résultat unique mélange la méthode et la chance.** Avant de comparer deux méthodes, on mesure de combien chacune varie quand on la relance. Un réseau qui apprend de ses propres estimations varie parfois beaucoup.
:::

:::predire ref=K02 kp=IA-405.C5:deborder titre="Une case, ou un réseau"
L'agent rencontre trop de situations pour leur donner une case chacune.
--- apres ---
**C'est une force et un danger.** Le réseau devine des situations qu'il n'a pas vues, car elles partagent ses poids. Pour la même raison, corriger ici dérange là-bas.
:::

## Une correction qui déborde {#S2}

:::exemple ref=K03/3 kp=IA-405.C5:deborder pourquoi_apres=1 titre="La voisine bouge aussi"
Situation vue : $x = 3$, erreur 10. Voisine : $x = 5$.
--- etape but="Le poids" ---
$0{,}1 \times 10 \times 3 = 3$.
--- etape but="La voisine" ---
$3 \times 5 = 15$. La situation vue, elle, n'a bougé que de 9. La voisine bouge davantage, alors que personne ne l'a visitée.
:::

:::estompe ref=K04 kp=IA-405.C5:deborder montrer=0 titre="Il court après sa cible"
**L'idée** : corriger A déplace aussi B, et la cible de A vient de B.
--- etape but="La cible" ---
Le gain, plus la valeur actualisée de B.
--- etape but="L'erreur" ---
Où est A par rapport à sa cible ?
--- etape but="La correction" ---
Un dixième du chemin.
--- etape but="La suite" ---
Où est la cible, maintenant ?
:::

:::carte ref=K06 kp=IA-405.C5:deborder titre="La fuite, en code"
Dix tours à la main, c'est long.
:::

:::estompe ref=K05 kp=IA-405.C5:deborder montrer=0 titre="Démontrer la fuite"
**L'idée** : trouver par quoi chaque tour multiplie $w$.
--- etape but="La cible, en lettres" ---
Remplace B par sa valeur.
--- etape but="L'erreur, en lettres" ---
Mets $w$ en facteur.
--- etape but="Le seuil" ---
Quand l'erreur a-t-elle le même signe que $w$ ?
--- etape but="Le pas" ---
Change-t-il le signe, ou la vitesse ?
:::

:::carte ref=K07 kp=IA-405.C5:deborder lire=prop-fuite titre="Et si l'on visite B ?"
Un seul changement : B reçoit aussi des corrections.
:::

:::piege ref=K08 kp=IA-405.C5:deborder confiance=oui titre="« Presque nulle »"
La courbe d'erreur touche le bas du graphique.
--- apres ---
Quel contrôle faire ? **Jouer des parties entières, et comparer la valeur annoncée au départ aux gains vraiment obtenus.** Ces gains-là ne viennent pas du réseau.
:::

:::recap refs=P1,K03/1 kp=IA-405.C5:deborder titre="Le débordement"
:::

## Rejouer des souvenirs mélangés {#S3}

:::predire ref=K09 kp=IA-405.C5:memoire titre="Rouge, puis bleue"
Deux salles, deux façons d'en sortir, un seul réseau.
--- apres ---
**Première cause d'instabilité : des exemples qui se suivent se ressemblent.** Le réseau s'ajuste au présent et perd le reste. Il faudrait lui remontrer la salle rouge de temps en temps.
:::

:::manipuler ref=K10 kp=IA-405.C5:memoire modele=fonction famille=exponentielle u0=80 taux=-0.5 x=1 x_min=0 x_max=8 x_pas=1 y_min=0 y_max=90 niveau=5 nom_x="corrections en bleu" nom_y="valeur restante" sans=formule masquer=antecedent titre="Ce qui reste de la rouge"
Ajoute des corrections dans la bleue. Quand ne reste-t-il que 5 ?
--- apres ---
**L'oubli va vite quand rien ne rappelle le passé.** Quelques exemples de la rouge, glissés au milieu des autres, suffisent souvent à le freiner.
:::

:::exemple ref=K11/3 kp=IA-405.C5:memoire pourquoi_apres=1 titre="21 exemples, ou 4 ?"
21 exemples voisins, avec une corrélation de 0,2.
--- etape but="Le bas" ---
$1 + 20 \times 0{,}2 = 5$.
--- etape but="Le compte réel" ---
$21 / 5 = 4{,}2$. Vingt et un pas à la suite renseignent à peine plus que quatre pas pris au hasard, loin les uns des autres.
:::

:::carte ref=K12 kp=IA-405.C5:memoire lire=def-memoire titre="Une mémoire qui déborde"
Une expérience : la situation, l'action, le gain, la situation suivante. Ici, un numéro la remplace.
:::

:::carte ref=K13 kp=IA-405.C5:memoire titre="Un tour complet"
Vivre, ranger, rejouer.
:::

:::piege ref=K14 kp=IA-405.C5:memoire confiance=oui titre="« Gardons tout »"
Le disque est grand, et presque vide.
--- apres ---
Pourquoi le passé gêne-t-il ? **Les vieilles expériences viennent d'une ancienne conduite.** L'agent d'aujourd'hui ne va plus aux mêmes endroits. Il s'entraînerait surtout sur des situations qu'il ne rencontre plus.
:::

:::recap refs=P2,K11/1 kp=IA-405.C5:memoire titre="La mémoire"
:::

## La cible qui bouge {#S4}

:::predire ref=K15 kp=IA-405.C5:cible titre="Le tir qui déplace la cible"
Tu vises bien. Pourtant, l'écart ne se réduit pas.
--- apres ---
**Deuxième cause : le réseau fournit la cible qu'il poursuit.** On en garde donc une copie gelée, appelée réseau cible. Elle donne les cibles, et on la remplace de temps en temps.
:::

:::exemple ref=K16/3 kp=IA-405.C5:cible pourquoi_apres=1 titre="Demander à la copie"
Gain 3, actualisation 0,9. La copie donne 20 et 15. Le réseau en cours donne 30.
--- etape but="La meilleure suite, selon la copie" ---
$0{,}9 \times 20 = 18$.
--- etape but="La cible" ---
$3 + 18 = 21$. Le 30 du réseau en cours ne sert pas : il changera à la prochaine correction, et la cible avec lui.
:::

:::carte ref=K18 kp=IA-405.C5:cible lire=def-copie titre="Geler, corriger, recopier"
Deux boucles : une pour les copies, une pour les corrections.
:::

:::estompe ref=K17 kp=IA-405.C5:cible montrer=0 titre="Quand la copie ne suffit pas"
**L'idée** : refaire le cas de A et B, avec une cible gelée.
--- etape but="Avant la recopie" ---
La cible ne bouge plus. A la rejoint.
--- etape but="Après la recopie" ---
La copie contient une nouvelle valeur.
--- etape but="Le verdict" ---
Compare les deux arrivées.
:::

:::carte ref=K19 kp=IA-405.C5:cible titre="La plus haute note"
Aucune des deux actions ne rapporte quoi que ce soit.
:::

:::carte ref=K20 kp=IA-405.C5:cible titre="Celui qui choisit, celui qui note"
**Troisième cause : le maximum retient les erreurs heureuses.** Un concours a parfois deux jurys.
:::

:::classer ref=K21 kp=IA-405.C5:cible titre="Trois agents malades"
Un remède au mauvais endroit coûte des jours de calcul.
:::

:::recap refs=P3,K16/1 kp=IA-405.C5:cible titre="La cible"
:::

## Une seule course ne prouve rien {#S5}

:::exemple ref=K22/3 kp=IA-405.C5:graines pourquoi_apres=1 titre="Quatre victoires sur quatre"
Une **graine** est le nombre qui fixe les tirages au hasard d'un entraînement. Ici, A gagne sur 4 graines.
--- etape but="Si les deux se valent" ---
Une chance sur deux, à chaque graine.
--- etape but="Les quatre à la suite" ---
$1/2^4 = 0{,}0625$. C'est rare, sans être exceptionnel. Avec une seule graine, « A gagne » arrive une fois sur deux.
:::

:::carte ref=K23 kp=IA-405.C5:graines titre="Combien de parties ?"
L'article sur le programme d'échecs Giraffe le rappelle : une partie entière livre moins de 2 bits d'information. Un bit répond à une question par oui ou non.
:::

:::carte ref=K25 kp=IA-405.C5:graines lire=def-graine titre="L'écart et son flou"
Un rapport proche de 0 ne dit presque rien. Plus il est grand, plus l'écart se distingue du hasard.
:::

:::piege ref=K24 kp=IA-405.C5:graines confiance=oui titre="« 900 contre 760 »"
Le tableau est en première page.
--- apres ---
Que demander d'autre ? **Le temps passé à régler chaque méthode.** Une nouveauté réglée pendant un mois, contre une ancienne laissée telle quelle : l'écart mesure aussi ce mois de travail.
:::

:::carte ref=K26 kp=IA-405.C5:graines titre="Le protocole"
Tu l'écris avant le premier lancer.
:::

:::recap refs=P4,K22/1 kp=IA-405.C5:graines titre="Les graines"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-405.C5:deborder titre="« Pourquoi diverge-t-il ? »"
Elle pose son stylo et attend un mécanisme.
--- apres ---
Un petit cas vaut mieux qu'un long discours : **« A vaut $w$, B vaut $2w$, je ne corrige que A : chaque tour multiplie $w$ par $1 + \alpha(2\gamma - 1)$. »** Ajoute le remède : corriger aussi B.
:::

:::carte ref=K28 kp=IA-405.C5:memoire titre="« Et en mémoire ? »"
Pas de calculatrice. Des puissances de dix suffisent.
:::

:::carte ref=K29 kp=IA-405.C5:cible titre="« Trois causes »"
Il compte sur ses doigts.
:::

:::carte ref=K30 kp=IA-405.C5:graines titre="« Vous concluez ? »"
Le tableau tient sur deux lignes.
:::

:::recap refs=K16/2,K23/2 kp=IA-405.C5:cible titre="Avant de partir"
:::
