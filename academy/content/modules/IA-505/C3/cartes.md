## Lundi ou vendredi {#S1}

:::mission ref=K01 kp=IA-505.C3:retourner retour=S5 titre="Lundi ou vendredi"
Deux versions du même assistant sont prêtes. Le client attend un nom ce soir.
--- apres ---
**Une note apprise n'est qu'une estimation de la qualité.** Près du départ, elle guide bien. Loin du départ, elle juge des textes qu'elle n'a pas appris à juger. On garde la version où une mesure fiable est la plus haute, pas celle où le juge applaudit le plus.
:::

:::predire ref=K02 kp=IA-505.C3:retourner titre="La course de bateaux"
Le jeu s'appelle CoastRunners. L'expérience date de 2016.
--- apres ---
L'agent d'OpenAI tourne en rond, prend feu, et marque pourtant **environ 20 % de plus** que les joueurs humains. Ici, la note est le score du jeu : elle n'a pas été apprise. Une note apprise peut avoir le même défaut.
:::

## Mesurer l'éloignement {#S2}

:::predire ref=K03 kp=IA-505.C3:eloignement titre="Combien de fois doublée ?"
Une réponse rare devient courante.
--- apres ---
**On compte des doublements, pas des écarts.** Passer de 1 % à 2 % est un aussi grand pas que passer de 40 % à 80 %. Avec le logarithme $\ln$, un doublement vaut environ 0,69.
:::

:::exemple ref=K04/3 kp=IA-505.C3:eloignement pourquoi_apres=1 titre="Une moyenne pesée"
A passe de 0,05 à 0,4. B passe de 0,4 à 0,05.
--- etape but="La part de A" ---
Trois doublements, avec un poids de 0,4 : $0{,}4 \times 3 = 1{,}2$.
--- etape but="La part de B" ---
Trois moitiés, avec un poids de 0,05 : $-0{,}15$.
--- etape but="L'éloignement" ---
$1{,}2 - 0{,}15 = 1{,}05$. On l'appelle la **divergence de Kullback-Leibler**. Ce que le modèle écrit souvent y pèse le plus.
:::

:::carte ref=K05 kp=IA-505.C3:eloignement lire=def-eloignement titre="L'éloignement, en code"
Deux listes de chances, un seul nombre. Dans `p`, aucune chance n'est nulle : le modèle de départ pouvait tout écrire. Dans `q`, une chance peut tomber à zéro.
:::

:::manipuler ref=K08 kp=IA-505.C3:eloignement modele=fonction famille=exponentielle u0=0.5 taux=1 x=1 x_min=0 x_max=7 x_pas=1 y_min=0 y_max=64 niveau=32 nom_x="semaines" nom_y="part en %" sans=formule masquer=antecedent titre="Avec plaisir"
Avance semaine par semaine. Quand la courbe touche-t-elle la ligne ?
--- apres ---
**Les premiers doublements ne se voient pas.** Après trois semaines, la part n'est que de 4 %. Et cela ne peut pas durer : une part ne dépasse pas 100 %.
:::

:::carte ref=K06 kp=IA-505.C3:eloignement titre="Quelques demandes seulement"
Le modèle répond presque partout comme avant.
:::

:::piege ref=K07 kp=IA-505.C3:eloignement confiance=oui titre="« Presque pas changé »"
Le rapport tient en une ligne.
--- apres ---
Que demandes-tu en plus de la moyenne ? **La liste des demandes les plus éloignées**, et quelqu'un pour les lire. La moyenne cache un grand changement s'il est rare.
:::

:::recap refs=P1,K04/1 kp=IA-505.C3:eloignement titre="L'éloignement"
:::

## Une récompense pénalisée {#S3}

:::predire ref=K09 kp=IA-505.C3:penalite titre="Le prix du trajet"
Deux versions, et un péage.
--- apres ---
**On fait payer l'éloignement.** La récompense devient : la note, moins un coefficient fois l'éloignement. Le modèle peut toujours partir loin, à condition que cela rapporte assez.
:::

:::exemple ref=K10/3 kp=IA-505.C3:penalite pourquoi_apres=1 titre="Ce qu'il reste"
Note 8, éloignement 2, coefficient 1,5.
--- etape but="Le prix" ---
$1{,}5 \times 2 = 3$.
--- etape but="Le reste" ---
$8 - 3 = 5$. Une version restée au départ, notée 6, ferait donc mieux.
:::

:::carte ref=K11 kp=IA-505.C3:penalite lire=def-penalisee titre="Quelle version garder ?"
Trois versions, et un coefficient à choisir.
:::

:::estompe ref=K12 kp=IA-505.C3:penalite montrer=0 titre="Où s'arrête-t-il ?"
**L'idée** : la note monte de moins en moins vite, le prix monte régulièrement. Il y a un sommet.
--- etape but="Un premier point" ---
Remplace $x$ par sa valeur.
--- etape but="Mettre le carré à part" ---
Développe, puis compare les termes en $x$.
--- etape but="Lire le sommet" ---
Quand retire-t-on le moins possible ?
--- etape but="Changer le prix" ---
Refais le calcul avec $4x^2$.
:::

:::classer ref=K13 kp=IA-505.C3:penalite titre="Nul, énorme, moyen"
Un seul bouton, trois positions.
:::

:::carte ref=K14 kp=IA-505.C3:penalite titre="Des notes sur 100"
Un collègue trouve cela plus lisible.
:::

:::recap refs=P2,K10/1 kp=IA-505.C3:penalite titre="La pénalité"
:::

## Avancer par petits pas {#S4}

:::predire ref=K15 kp=IA-505.C3:proximal titre="Les réponses d'hier"
Écrire mille réponses coûte cher. Autant les rentabiliser.
--- apres ---
**Un lot de réponses vieillit à chaque correction.** On peut le réutiliser un peu, tant que le modèle reste proche de celui qui l'a écrit.
:::

:::exemple ref=K16/3 kp=IA-505.C3:proximal pourquoi_apres=1 titre="Le plafond"
Une bonne réponse passe de 0,1 à 0,4. Son avantage vaut 3.
--- etape but="Le rapport" ---
$0{,}4 / 0{,}1 = 4$.
--- etape but="Le plafond" ---
On ne compte que 1,2.
--- etape but="Le gain" ---
$1{,}2 \times 3 = 3{,}6$. Entre 1,2 et 4, monter ne rapportait plus rien : le modèle n'a plus de raison d'aller si loin.
:::

:::classer ref=K17 kp=IA-505.C3:proximal titre="Pousser, laisser, baisser"
Trois réponses, au milieu d'un tour.
:::

:::carte ref=K18 kp=IA-505.C3:proximal lire=def-plafond titre="Le gain plafonné, en code"
Une ligne décide de tout.
:::

:::carte ref=K19 kp=IA-505.C3:proximal titre="Un tour complet"
Il se répète des centaines de fois.
:::

:::carte ref=K20 kp=IA-505.C3:proximal titre="Tour après tour"
Chaque pas paraît raisonnable.
:::

:::piege ref=K21 kp=IA-505.C3:proximal confiance=oui titre="« Chaque pas est petit »"
L'argument rassure toute la salle.
--- apres ---
Que faut-il alors ? **Deux laisses.** Le plafond retient près du modèle d'hier. La pénalité retient près du modèle de départ. L'une ne remplace pas l'autre.
:::

:::recap refs=P3,K16/1 kp=IA-505.C3:proximal titre="Le petit pas"
:::

## Quand la vraie qualité redescend {#S5}

:::carte ref=K22 kp=IA-505.C3:retourner titre="Deux notes, quatre versions"
La **note étalon** tient lieu de vérité. Elle coûte cher, on la mesure donc rarement. Le modèle ne s'entraîne pas dessus.
:::

:::exemple ref=K23/3 kp=IA-505.C3:retourner pourquoi_apres=1 titre="De plus en plus cher"
À un éloignement de 6, le gain est de 5 points. On en veut 10.
--- etape but="La racine" ---
Le gain double, donc la racine double.
--- etape but="L'éloignement" ---
$6 \times 4 = 24$. Le deuxième paquet de 5 points coûte 18, contre 6 pour le premier. Et la règle ne vaut qu'au début : ensuite, la vraie qualité redescend.
:::

:::estompe ref=K24 kp=IA-505.C3:retourner montrer=0 titre="Le sommet caché"
**L'idée** : la note apprise continue de monter, la vraie qualité a un sommet.
--- etape but="Loin du départ" ---
Commence par la racine de 25.
--- etape but="Le sommet" ---
Mets le carré à part.
--- etape but="Le bon prix" ---
Quelle pénalité imite l'erreur du juge ?
--- etape but="Dans la vraie vie" ---
La formule de l'erreur, tu ne l'as pas.
:::

:::carte ref=K25 kp=IA-505.C3:retourner titre="Le bon arrêt, en code"
Les versions sont enregistrées. Il reste à choisir.
:::

:::piege ref=K26 kp=IA-505.C3:retourner confiance=oui titre="« La pénalité améliore le modèle »"
Le graphique montre la note apprise, avec et sans pénalité.
--- apres ---
Gao et ses collègues (2023) ont mesuré les deux notes. La pénalité fait monter la note apprise à éloignement égal, **sans gain mesuré sur la note étalon**. Dans leur expérience, elle freine. S'arrêter au bon moment peut suffire à cela.
:::

:::recap refs=P4,K23/1 kp=IA-505.C3:retourner titre="Le retournement"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-505.C3:eloignement titre="« Et pas sur les poids ? »"
Elle attend une raison, pas une formule.
--- apres ---
En deux phrases : **« Je compare ce que les deux modèles écrivent. Je donne la moyenne, puis les demandes qui ont le plus bougé. »**
:::

:::predire ref=K28 kp=IA-505.C3:penalite titre="« Et ce coefficient ? »"
Il a déjà vu quelqu'un répondre « 0,1, comme tout le monde ».
--- apres ---
Ajoute la limite : **« Ce réglage dépend de l'échelle des notes et des erreurs de ce juge-là. Je le refais si le juge change. »**
:::

:::carte ref=K29 kp=IA-505.C3:proximal titre="« PPO ? »"
Trois lettres au tableau.
:::

:::carte ref=K30 kp=IA-505.C3:retourner titre="« On continue ? »"
La courbe projetée au mur monte joliment.
:::

:::recap refs=K10/2,K23/2 kp=IA-505.C3:penalite titre="Avant de partir"
:::
