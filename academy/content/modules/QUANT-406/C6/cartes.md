## « Grâce à quoi ? » {#S1}

:::mission ref=K01 kp=QUANT-406.C6:permuter retour=S2 titre="« Grâce à quoi ? »"
Douze mois de gains. Un silence gêné autour de la table.
--- apres ---
**On comprend un modèle en le testant.** On brouille une information, on déplace une autre, on regarde si cela tient chaque année. Puis on cherche qui paie, et ce qui nous donnerait tort.
:::

:::predire ref=K02 kp=QUANT-406.C6:stable titre="Une fois très fort, ou toujours un peu"
Leur moyenne est presque la même.
--- apres ---
**Une importance se lit année par année.** La moyenne mélange les découvertes et les coups de chance.
:::

## Mélanger pour comprendre {#S2}

:::exemple ref=K03/3 kp=QUANT-406.C6:permuter pourquoi_apres=1 titre="De 50 à 65"
L'erreur vaut 50. On mélange la colonne « tendance » : elle passe à 65.
--- etape but="La hausse" ---
$65 - 50 = 15$.
--- etape but="En proportion" ---
$15 / 50 = 30$ %. Le modèle s'appuyait donc fortement sur la tendance. Aucun réentraînement : on a testé le modèle tel qu'il est.
:::

:::carte ref=K04 kp=QUANT-406.C6:permuter titre="Mélanger, pas effacer"
Mettre des zéros paraît plus simple.
:::

:::carte ref=K05 kp=QUANT-406.C6:permuter titre="La mesure, en Python"
Deux erreurs à calculer. Une seule compte vraiment.
:::

:::carte ref=K06 kp=QUANT-406.C6:permuter titre="L'effet des jumelles"
Une colonne très utile, et voilà sa copie.
:::

:::carte ref=K07 kp=QUANT-406.C6:permuter titre="Sur quels jours ?"
Le calcul marche partout. Son sens, non.
:::

:::piege ref=K08 kp=QUANT-406.C6:permuter confiance=oui titre="« Elle ne sert à rien »"
Zéro. Pas un dixième de point.
--- apres ---
Comment former les familles ? **Regroupe les colonnes dont la corrélation dépasse 0,7**, dans un sens ou dans l'autre. Puis donne à chaque famille un nom que ton chef comprend.
:::

:::recap refs=P1,K03/1 kp=QUANT-406.C6:permuter titre="Le mélange"
:::

## L'effet d'une colonne {#S3}

:::exemple ref=K09/2 kp=QUANT-406.C6:partielle pourquoi_apres=1 titre="Trois jours, une même valeur"
On impose une volatilité de 1 % à trois jours. Le modèle prévoit 1, 2 et 6.
--- etape but="La moyenne" ---
$(1 + 2 + 6) / 3 = 3$ : un point de la courbe.
--- etape but="La suite" ---
On impose 2 %, puis 3 %… Chaque valeur donne un point. La courbe montre ce que le modèle pense de la volatilité, tout le reste gardé.
:::

:::carte ref=K11 kp=QUANT-406.C6:partielle figure=partielle titre="Sous la courbe"
La courbe monte partout. Regarde aussi ce qu'il y a dessous.
:::

:::estompe ref=K10 kp=QUANT-406.C6:partielle montrer=2 titre="Forcer une valeur"
**L'idée** : la même valeur pour tout le monde, et le reste intact.
--- etape but="Les lignes" ---
On les prend toutes.
--- etape but="La moyenne" ---
Des prévisions obtenues.
--- etape but="La ligne modifiée" ---
Comment remplacer une seule colonne ?
:::

:::manipuler modele=fonction famille=trinome ref=K12 kp=QUANT-406.C6:partielle a=-0.02 b=0.12 c=0.05 x=0 x_min=0 x_max=6 x_pas=0.5 y_min=0 y_max=0.3 nom_x="force de la tendance" nom_y="prévision moyenne" sans=racines,delta,formule masquer=sommet titre="Monter, mais pas trop"
Augmente la tendance. Quand la prévision est-elle la plus haute ?
--- apres ---
**La courbe se retourne : une droite ne l'aurait jamais montré.** Avant d'y croire, compte les jours qui se trouvent à droite du sommet.
:::

:::carte ref=K13 kp=QUANT-406.C6:partielle titre="18 ans, et 30 ans d'ancienneté"
Le programme ne proteste pas.
:::

:::piege ref=K14 kp=QUANT-406.C6:partielle confiance=oui titre="« La courbe est plate »"
Une ligne horizontale, bien nette.
--- apres ---
Comment repérer ce cas d'un coup d'œil ? **Trace une courbe fine par jour, sous la moyenne.** Si la moitié monte et l'autre descend, tu as trouvé une interaction.
:::

:::recap refs=P2,K09/1 kp=QUANT-406.C6:partielle titre="L'effet"
:::

## Vrai chaque année ? {#S4}

:::exemple ref=K15/3 kp=QUANT-406.C6:stable pourquoi_apres=1 titre="Des rangs qui bougent beaucoup"
Cinq colonnes. La somme des carrés des changements de rang vaut 16.
--- etape but="Le calcul" ---
$1 - 16 / 20 = 0{,}2$.
--- etape but="La lecture" ---
Presque aucun accord entre les deux années. Commenter le classement de l'une d'elles, ce serait commenter du hasard.
:::

:::classer ref=K16 kp=QUANT-406.C6:stable titre="Cinq années, trois histoires"
Un nombre par an, pour chaque colonne.
:::

:::carte ref=K18 kp=QUANT-406.C6:stable titre="Sans la plus belle année"
On cache le meilleur souvenir, et l'on recompte.
:::

:::estompe ref=K17 kp=QUANT-406.C6:stable montrer=2 titre="Toujours dans le même sens ?"
**L'idée** : on compte les années d'accord avec l'ensemble.
--- etape but="Le sens général" ---
Le signe du total.
--- etape but="La part" ---
Les années d'accord, sur toutes les années.
--- etape but="L'accord" ---
Comment tester que deux nombres ont le même signe ?
:::

:::carte ref=K19 kp=QUANT-406.C6:stable titre="Pendant la crise"
Une colonne discrète devient soudain la vedette.
:::

:::piege ref=K20 kp=QUANT-406.C6:stable confiance=oui titre="« Le titre de ma lettre »"
Le texte est déjà écrit. Il est même assez bien tourné.
--- apres ---
Que raconter aux clients, alors ? **Les deux ou trois familles présentes chaque année**, et ce qu'elles ont coûté les mauvaises années. C'est moins piquant, et cela tiendra l'an prochain.
:::

:::recap refs=P3,K15/1 kp=QUANT-406.C6:stable titre="La stabilité"
:::

## Raconter sans inventer {#S5}

:::exemple ref=K21/3 kp=QUANT-406.C6:expliquer pourquoi_apres=1 titre="Vingt ans d'ancienneté"
Le poids de l'ancienneté est 0,25. Ce client a 20 ans, la moyenne est de 8.
--- etape but="L'écart" ---
$20 - 8 = 12$ ans de plus que le client moyen.
--- etape but="La contribution" ---
$0{,}25 \times 12 = 3$ points. On peut le lui dire : « votre ancienneté ajoute trois points ».
:::

:::estompe ref=K22 kp=QUANT-406.C6:expliquer montrer=0 titre="À qui revient la hausse ?"
**L'idée** : l'ordre d'arrivée change tout, alors on essaie les deux.
--- etape but="A d'abord" ---
Que change-t-elle, seule ?
--- etape but="A ensuite" ---
Et quand B est déjà là ?
--- etape but="Le partage" ---
On fait la moyenne.
:::

:::classer ref=K23 kp=QUANT-406.C6:expliquer titre="Qui paie ?"
Un gain vient toujours de quelqu'un.
:::

:::carte ref=K24 kp=QUANT-406.C6:expliquer titre="Deux raisons, pas trente"
Un client attend une réponse courte.
:::

:::carte ref=K25 kp=QUANT-406.C6:expliquer titre="Une histoire pour tout"
Un signe « moins » oublié, et une minute de réflexion.
:::

:::piege ref=K26 kp=QUANT-406.C6:expliquer confiance=oui titre="« Venez tous le matin »"
Le lien est réel. Vérifié sur trois ans.
--- apres ---
Comment savoir si c'est une cause ? **Il faut intervenir** : tirer au sort des clients, et leur demander de venir le matin. Un modèle qui observe ne peut pas répondre à cette question.
:::

:::recap refs=P4,K21/1 kp=QUANT-406.C6:expliquer titre="L'explication"
:::

## Comme un quant {#S6}

:::predire ref=K27 kp=QUANT-406.C6:permuter titre="« Qu'utilise-t-il ? »"
Une question simple sur une machine compliquée.
--- apres ---
Prépare un tableau avec **cinq familles et leur importance, année par année**. Il tient sur une feuille, et il répond déjà aux trois questions suivantes.
:::

:::predire ref=K30 kp=QUANT-406.C6:expliquer titre="« Pourquoi continuerait-il ? »"
La question que pose tout investisseur sérieux.
--- apres ---
Termine toujours par **ce qui te ferait changer d'avis**. Un signal d'alarme annoncé d'avance vaut mieux que dix ans de graphiques.
:::

:::carte ref=K28 kp=QUANT-406.C6:partielle titre="« Tout au bout »"
Le recruteur suit la courbe du doigt.
:::

:::carte ref=K29 kp=QUANT-406.C6:stable titre="« Ils changent »"
Deux tableaux, deux années, deux ordres.
:::

:::recap refs=K03/2,K15/2 kp=QUANT-406.C6:permuter titre="Avant de partir"
:::
