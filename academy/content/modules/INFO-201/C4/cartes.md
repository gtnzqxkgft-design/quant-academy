## Le pétrole et l'avion {#S1}

:::mission ref=K01 kp=INFO-201.C4:plusieurs retour=S2 titre="Le pétrole et l'avion"
Le carburant coûte plus cher, et l'action monte.
--- apres ---
Une variable **oubliée** peut inverser une pente. On met donc les deux dans le même calcul.
:::

:::predire ref=K02 kp=INFO-201.C4:plusieurs titre="Deux forces à la fois"
L'une pousse, l'autre freine.
--- apres ---
Chaque coefficient mesure l'effet de **sa** variable quand les autres ne bougent pas.
:::

## Un coefficient par question {#S2}

:::estompe ref=K03 kp=INFO-201.C4:plusieurs montrer=0 titre="Et si seul l'indice bougeait ?"
**L'idée** : une variable à la fois.
--- etape but="L'indice seul" ---
Lis son coefficient.
--- etape but="Le pétrole seul" ---
Dix fois le sien.
--- etape but="Les deux" ---
Additionne les effets.
:::

:::carte ref=K06 kp=INFO-201.C4:plusieurs figure=causes titre="La variable cachée"
Suis les deux chemins qui partent du pétrole.
:::

:::piege ref=K05 kp=INFO-201.C4:plusieurs confiance=oui titre="Plus 0,3 ou moins 0,3 ?"
Qu'est-ce qui reste fixe ?
--- apres ---
Un coefficient a-t-il un sens tout seul ? Non : il dépend des variables qui l'accompagnent.
:::

:::exemple ref=K04/2 kp=INFO-201.C4:plusieurs pourquoi_apres=1 titre="Prévoir avec deux variables"
Modèle : 1,5 + 0,6 × indice + 2 × taux. Indice 5, taux 0,3.
--- etape but="Chaque part" ---
Indice : 3. Taux : 0,6.
--- etape but="Le total" ---
$1{,}5 + 3 + 0{,}6 = 5{,}1$.
:::

:::recap refs=P1,K04/1 kp=INFO-201.C4:plusieurs titre="Constante et deux parts"
:::

## Le tableau s'élargit {#S3}

:::predire ref=K07 kp=INFO-201.C4:construire titre="Combien de colonnes ?"
Soixante lignes, et ?
--- apres ---
Une colonne de 1, puis **une colonne par variable**. `lstsq` rend un coefficient par colonne.
:::

:::carte ref=K08 kp=INFO-201.C4:construire titre="Trois colonnes"
L'ordre des colonnes sera l'ordre des réponses.
:::

:::estompe ref=K09 kp=INFO-201.C4:construire montrer=0 titre="Avec ou sans balcon"
**L'idée** : oui vaut 1, non vaut 0.
--- etape but="Sans balcon" ---
Le dernier terme disparaît.
--- etape but="Avec balcon" ---
Il compte une fois.
--- etape but="La différence" ---
À surface égale.
:::

:::carte ref=K11 kp=INFO-201.C4:construire titre="Du mot au nombre"
Une comparaison donne vrai ou faux.
:::

:::classer ref=K12 kp=INFO-201.C4:construire titre="Le même calcul, chez scikit-learn"
Cette bibliothèque ne tourne pas dans l'application : apprends à la lire.
:::

:::piege ref=K10 kp=INFO-201.C4:construire confiance=oui titre="Un R² de 1"
Compte les coefficients.
--- apres ---
Combien de points faut-il ? Bien plus que de coefficients, sinon la droite recopie les données.
:::

:::recap refs=P2,K14/1 kp=INFO-201.C4:construire titre="Avec un balcon"
:::

## Les colonnes jumelles {#S4}

:::predire ref=K15 kp=INFO-201.C4:jumelles titre="La même surface, deux fois"
En m², et en pieds carrés.
--- apres ---
**Colinéarité** : une colonne se fabrique avec les autres. Les coefficients n'ont plus de sens.
:::

:::estompe ref=K16 kp=INFO-201.C4:jumelles montrer=0 titre="Trois réponses, une prévision"
**L'idée** : l'un compense l'autre.
--- etape but="Deux et zéro" ---
Le partage le plus simple.
--- etape but="Cinq et moins trois" ---
Calcule les deux parts.
--- etape but="Cent et ?" ---
La somme ne change pas.
:::

:::manipuler ref=K20 kp=INFO-201.C4:jumelles modele=fonction famille=affine m=-1 p=2 x=1 x_min=0 x_max=8 x_pas=1 niveau=-3 y_min=-6 y_max=3 nom_x="premier coefficient" nom_y="second coefficient" sans=formule,racines masquer=antecedent titre="Glisser sans rien changer"
Toutes ces paires prévoient pareil.
:::

:::carte ref=K17 kp=INFO-201.C4:jumelles titre="Demander le rang"
Combien de colonnes apportent du nouveau ?
:::

:::piege ref=K19 kp=INFO-201.C4:jumelles confiance=oui titre="Plus 4,1 et moins 3"
Deux indices presque identiques.
--- apres ---
Peut-on lire ces deux nombres séparément ? Non : seule leur somme est solide.
:::

:::exemple ref=K21/2 kp=INFO-201.C4:jumelles pourquoi_apres=1 titre="Le prix d'une presque-jumelle"
Une colonne expliquée par les autres avec un $R^2$ de 0,5.
--- etape but="Ce qui lui est propre" ---
$1 - 0{,}5 = 0{,}5$.
--- etape but="Le facteur" ---
$1 \div 0{,}5 = 2$ : la variance de son coefficient double.
:::

:::recap refs=P3,K21/1 kp=INFO-201.C4:jumelles titre="Le facteur d'inflation"
:::

## Comparer ce qui se compare {#S5}

:::predire ref=K22 kp=INFO-201.C4:echelle titre="15 € contre 40 €"
Par quoi, au juste ?
--- apres ---
On compare des effets **par écart type**, jamais par unité.
:::

:::estompe ref=K23 kp=INFO-201.C4:echelle montrer=0 figure=regles titre="Une même règle pour tous"
**L'idée** : compter en écarts types.
--- etape but="55 m²" ---
15 au-dessus de la moyenne.
--- etape but="Un pas de surface" ---
Dix mètres carrés.
--- etape but="Un pas d'étage" ---
Deux étages.
:::

:::carte ref=K24 kp=INFO-201.C4:echelle titre="Standardiser"
Retirer, puis diviser.
:::

:::piege ref=K25 kp=INFO-201.C4:echelle confiance=oui titre="De meilleures prévisions ?"
La règle a changé. Et les points ?
--- apres ---
Que gagne-t-on à standardiser ? Une lecture, pas une prévision.
:::

:::recap refs=P4,K26/1 kp=INFO-201.C4:echelle titre="La valeur d'un écart type"
:::

## Comme un quant {#S6}

:::carte ref=K27 kp=INFO-201.C4:construire lire=def-multi titre="Dans l'ordre"
Que vérifies-tu avant d'estimer ?
:::

:::carte ref=K28 kp=INFO-201.C4:plusieurs titre="Toutes choses égales"
Retirer l'indice des deux côtés.
:::

:::carte ref=K13 kp=INFO-201.C4:construire titre="Qui ajoute la constante ?"
Deux outils, deux habitudes.
:::

:::carte ref=K18 kp=INFO-201.C4:jumelles titre="Une copie déguisée"
$2x + 1$, est-ce nouveau ?
:::

:::piege ref=K29 kp=INFO-201.C4:jumelles confiance=oui titre="Reconnaître des jumelles"
Regarde les coefficients.
--- apres ---
Les prévisions préviennent-elles ? Non : elles restent bonnes. Seuls les coefficients s'affolent.
:::

:::recap refs=K30/1,K30/2 kp=INFO-201.C4:plusieurs titre="La pente de la variable seule"
:::
