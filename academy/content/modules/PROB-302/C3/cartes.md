## Deux variables inutiles ? {#S1}

:::mission ref=K01 kp=PROB-302.C3:groupe retour=S6 titre="Deux variables inutiles ?"
Le logiciel affiche deux lignes sans étoile. Ton chef veut simplifier le modèle.
--- apres ---
Un tableau de régression répond à des questions précises. Il faut savoir laquelle on lui pose : un coefficient, un groupe, ou une prévision.
:::

:::predire ref=K02 kp=PROB-302.C3:student titre="Grand, ou sûr ?"
Deux coefficients, deux marges.
--- apres ---
On ne juge pas un coefficient à sa taille, mais à sa distance à zéro, comptée en erreurs types.
:::

## Un coefficient {#S2}

:::carte ref=K04/3 kp=PROB-302.C3:student lire=prop-t titre="Compter en erreurs types"
Une seule division.
:::

:::carte ref=K03 kp=PROB-302.C3:student titre="Le test, du début à la fin"
La statistique, les degrés de liberté, le seuil.
:::

:::carte ref=K07 kp=PROB-302.C3:student titre="Un seuil qui bouge"
Deux études, deux seuils.
:::

:::classer ref=K08 kp=PROB-302.C3:student titre="Trois statistiques"
Près de zéro, ou loin ?
:::

:::carte ref=K05 kp=PROB-302.C3:student titre="La bonne hypothèse"
Zéro n'est pas toujours la bonne question.
:::

:::exemple ref=K06/2 kp=PROB-302.C3:student pourquoi_apres=1 titre="Tester une autre valeur"
Coefficient 2,6, erreur type 0,3. Est-il compatible avec 2 ?
--- etape but="L'écart" ---
$2{,}6 - 2 = 0{,}6$.
--- etape but="En erreurs types" ---
$0{,}6 \div 0{,}3 = 2$.
:::

:::piege ref=K09 kp=PROB-302.C3:student confiance=oui titre="« Aucun effet »"
La phrase est déjà dans le rapport.
--- apres ---
« On n'a rien trouvé » et « il n'y a rien » sont deux phrases différentes. La fourchette les sépare.
:::

:::recap refs=P1,K04/2 kp=PROB-302.C3:student titre="La distance à zéro"
:::

## Une fourchette {#S3}

:::estompe ref=K11 kp=PROB-302.C3:fourchette montrer=0 titre="Construire l'intervalle"
**L'idée** : une marge, retirée puis ajoutée.
--- etape but="La marge" ---
$2{,}04 \times 0{,}5 = 1{,}02$.
--- etape but="En bas" ---
$1{,}5 - 1{,}02 = 0{,}48$.
--- etape but="En haut" ---
$1{,}5 + 1{,}02 = 2{,}52$.
:::

:::classer ref=K13 kp=PROB-302.C3:fourchette titre="Dedans ou dehors ?"
Un intervalle, trois tests.
:::

:::carte ref=K12/3 kp=PROB-302.C3:fourchette lire=def-ic titre="La borne prudente"
Celle que l'on regarde avant de payer.
:::

:::piege ref=K14 kp=PROB-302.C3:fourchette confiance=oui titre="95 % de quoi ?"
Une phrase lue dans un vrai style de rapport.
--- apres ---
Mieux connaître une moyenne ne rend pas les individus plus semblables.
:::

:::recap refs=P2,K12/2 kp=PROB-302.C3:fourchette titre="Bornes basses"
:::

## Un groupe {#S4}

:::predire ref=K20 kp=PROB-302.C3:groupe titre="L'armoire"
Deux déménageurs, une armoire.
--- apres ---
Retirer un porteur, ou retirer les deux : ce sont deux expériences différentes, donc deux tests.
:::

:::estompe ref=K15 kp=PROB-302.C3:groupe montrer=0 titre="La météo sert-elle ?"
**L'idée** : ce que gagne chaque variable, comparé au bruit.
--- etape but="Le gain par variable" ---
$(120 - 100) \div 2 = 10$.
--- etape but="Le bruit" ---
$100 \div 50 = 2$.
--- etape but="Le rapport" ---
$10 \div 2 = 5$.
:::

:::carte ref=K17 kp=PROB-302.C3:groupe titre="Un signe impossible"
Que peut faire le grand modèle, au pire ?
:::

:::carte ref=K18 kp=PROB-302.C3:groupe titre="Dans quel ordre ?"
Cinq étapes, une seule logique.
:::

:::carte ref=K16/3 kp=PROB-302.C3:groupe lire=prop-f titre="Le test F"
Un gain par variable, divisé par un bruit.
:::

:::carte ref=K19 kp=PROB-302.C3:groupe titre="Quand les tests se contredisent"
En apparence seulement.
:::

:::carte ref=K22/1 kp=PROB-302.C3:groupe titre="Un groupe d'une seule variable"
Le lien entre les deux tests.
:::

:::recap refs=P3,K16/2 kp=PROB-302.C3:groupe titre="Gain et bruit"
:::

## Une prévision {#S5}

:::predire ref=K23 kp=PROB-302.C3:prevoir titre="Le prix moyen, ou ton prix"
Même surface, deux questions.
--- apres ---
On connaît mieux une moyenne qu'un individu, même avec beaucoup de données.
:::

:::manipuler modele=fonction famille=trinome a=0.1 b=-1 c=6.5 x=0 x_min=0 x_max=10 x_pas=1 y_min=0 y_max=8 nom_x="x" nom_y="variance" sans=formule,racines,delta,sommet ref=K10 kp=PROB-302.C3:prevoir titre="Où prévoit-on le mieux ?"
Déplace le point de prévision.
--- apres ---
Plus on s'éloigne du centre des données, plus la moindre erreur de pente compte.
:::

:::carte ref=K24 kp=PROB-302.C3:prevoir lire=prop-prevoir titre="Deux incertitudes"
Celle de la droite, puis celle du point.
:::

:::piege ref=K26 kp=PROB-302.C3:prevoir figure=hors-donnees confiance=oui titre="Très loin des données"
Les points s'arrêtent à 4 %. La question porte sur 12 %.
--- apres ---
Une formule calcule une marge partout, même là où elle n'a plus de sens.
:::

:::recap refs=P4,K25/1 kp=PROB-302.C3:prevoir titre="Additionner les variances"
:::

## Comme un quant {#S6}

:::carte ref=K28 kp=PROB-302.C3:student titre="Un alpha à vendre"
Le commercial montre 0,30 % par mois.
:::

:::carte ref=K27 kp=PROB-302.C3:fourchette titre="Couvrir un fonds"
Un bêta estimé n'est pas un bêta connu.
:::

:::carte ref=K21/1 kp=PROB-302.C3:groupe titre="Le modèle entier"
La dernière ligne du tableau.
:::

:::carte ref=K29/1 kp=PROB-302.C3:groupe titre="La pêche aux étoiles"
On ajoute des variables au hasard.
:::

:::carte ref=K30 kp=PROB-302.C3:student titre="Retirer pour améliorer ?"
Deux $R^2$, deux réponses.
:::

:::recap refs=K21/2,K22/2 kp=PROB-302.C3:groupe titre="Deux F de tête"
:::
