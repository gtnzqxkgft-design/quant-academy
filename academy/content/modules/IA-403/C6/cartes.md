## Le petit et le géant {#S1}

:::mission ref=K01 kp=IA-403.C6:interpoler retour=S2 titre="Lequel pour lundi ?"
Deux modèles trient des demandes de clients. Un seul partira en service. Les nombres sont inventés.
--- apres ---
**Zéro erreur à l'entraînement n'est ni une preuve, ni une faute.** Un modèle peut passer par tous ses exemples et rester bon ailleurs. Ce qui compte, c'est la solution choisie parmi toutes celles qui passent, et l'erreur mesurée sur du neuf.
:::

:::predire ref=K02 kp=IA-403.C6:courbe titre="Où est le danger ?"
Tu lances dix entraînements, du plus petit au plus gros.
--- apres ---
**L'erreur peut monter, puis redescendre.** Le pic se trouve vers l'endroit où le modèle a juste assez de paramètres pour passer par tous les points. On appelle cette forme une **double descente**.
:::

## Passer par tous les points {#S2}

:::carte ref=K04 kp=IA-403.C6:interpoler titre="Des étiquettes tirées au sort"
Un chat étiqueté « camion », un avion étiqueté « grenouille ».
:::

:::exemple ref=K03/3 kp=IA-403.C6:interpoler pourquoi_apres=1 titre="Combien d'étiquettes fausses ?"
La moitié des étiquettes est tirée au sort, parmi cinq classes.
--- etape but="Celles qui tombent juste" ---
Une sur cinq : $50 / 5 = 10\,\%$.
--- etape but="Les fausses" ---
$50 - 10 = 40\,\%$. Un modèle à zéro erreur d'entraînement a donc retenu 40 % d'étiquettes fausses.
:::

:::carte ref=K05 kp=IA-403.C6:interpoler titre="Le voisin le plus proche"
**Interpoler**, c'est redonner exactement la réponse de chaque exemple connu.
:::

:::classer ref=K07 kp=IA-403.C6:interpoler titre="Deux erreurs, un verdict"
Trois modèles, trois bulletins.
:::

:::piege ref=K06 kp=IA-403.C6:interpoler confiance=oui titre="« Il récite, donc il est mauvais »"
Un collègue montre le zéro du doigt.
--- apres ---
Qu'est-ce qui sépare réciter et prédire ? **L'erreur sur des exemples neufs, avec les vraies étiquettes.** Mélanger les étiquettes montre autre chose : l'entraînement reste près de zéro erreur, alors que l'erreur sur le neuf monte au niveau du hasard. Le zéro d'entraînement ne prouve donc rien.
:::

:::recap refs=P1,K03/1 kp=IA-403.C6:interpoler titre="Passer par tous les points"
:::

## Lire une double descente {#S3}

:::classer ref=K10 kp=IA-403.C6:courbe titre="Avant, au seuil, après"
Le **seuil d'interpolation** : la taille où le modèle réussit à passer par tous ses exemples.
:::

:::carte ref=K11 kp=IA-403.C6:courbe titre="Arrêté trop tôt"
Ton budget de calcul s'arrête à 40 paramètres.
:::

:::carte ref=K13 kp=IA-403.C6:courbe titre="Pourquoi un pic ?"
Dix points, dix paramètres, un peu de bruit.
:::

:::estompe ref=K12 kp=IA-403.C6:courbe montrer=0 titre="La deuxième descente, à la main"
**L'idée** : le bruit se partage.
--- etape but="Une colonne" ---
Un seul poids porte tout le bruit.
--- etape but="Quatre colonnes" ---
Les poids sont égaux.
--- etape but="L'erreur sur du neuf" ---
Quatre petits carrés.
--- etape but="La suite" ---
Compare avec le premier résultat.
:::

:::exemple ref=K08/3 kp=IA-403.C6:courbe pourquoi_apres=1 titre="Onze paramètres de trop"
30 exemples, 41 paramètres.
--- etape but="Le haut" ---
$41 - 1 = 40$.
--- etape but="Le bas, puis la division" ---
$41 - 30 - 1 = 10$, donc $40 / 10 = 4$. Tout près du seuil, le bas devient minuscule : voilà le pic.
:::

:::carte ref=K09 kp=IA-403.C6:courbe lire=prop-amplification titre="Les deux côtés du pic"
Une seule fonction, deux formules en miroir.
:::

:::piege ref=K14 kp=IA-403.C6:courbe confiance=oui titre="« Il suffit de grossir »"
La phrase fait rêver les vendeurs de calcul.
--- apres ---
Quand le géant gagne-t-il ? **Quand le signal est dispersé sur beaucoup de colonnes.** S'il tient dans dix colonnes connues, un petit modèle bien choisi suffit. On essaie les deux côtés du pic.
:::

:::recap refs=P2,K08/1 kp=IA-403.C6:courbe titre="La courbe"
:::

## La plus petite solution {#S4}

:::estompe ref=K16 kp=IA-403.C6:minimale montrer=0 titre="Démontrer : la plus courte"
**L'idée** : une droite entière de solutions. L'une d'elles est la plus proche de zéro.
--- etape but="Un candidat" ---
On le cherche dans la direction de l'exemple.
--- etape but="Sa taille" ---
La somme des carrés de ses deux poids.
--- etape but="Une rivale" ---
Regarde l'écart entre les deux.
--- etape but="La conclusion" ---
Un angle droit, et un théorème connu.
:::

:::exemple ref=K15/3 kp=IA-403.C6:minimale pourquoi_apres=1 titre="Trouver les poids"
$2 w_1 + 4 w_2 = 50$.
--- etape but="Le multiplicateur" ---
$2^2 + 4^2 = 20$, et $50 / 20 = 2{,}5$.
--- etape but="Les poids" ---
$2{,}5 \times 2 = 5$ et $2{,}5 \times 4 = 10$. Vérifie : $2 \times 5 + 4 \times 10 = 50$.
:::

:::carte ref=K17 kp=IA-403.C6:minimale lire=prop-petite titre="Autant de colonnes qu'on veut"
Le même calcul, quelle que soit la taille.
:::

:::manipuler ref=K18 kp=IA-403.C6:minimale modele=fonction famille=exponentielle u0=80 taux=-0.5 x=0 x_min=0 x_max=8 x_pas=1 y_min=0 y_max=80 niveau=5 nom_x="pas de descente" nom_y="erreur" sans=formule masquer=antecedent titre="Descendre vers zéro"
Avance pas à pas. Quand l'erreur passe-t-elle à 5 ?
--- apres ---
**L'erreur tend vers zéro, sans pénalité.** La descente finit sur une solution exacte. Il y en a une infinité : reste à savoir laquelle.
:::

:::carte ref=K19 kp=IA-403.C6:minimale titre="Deux départs, deux arrivées"
Aucun tirage, aucune pénalité.
:::

:::piege ref=K20 kp=IA-403.C6:minimale confiance=oui titre="« Elle trouve la plus petite »"
La phrase est presque juste.
--- apres ---
Et pour un réseau profond ? **La preuve ne passe pas telle quelle** : la réponse n'y est plus linéaire en les poids. L'idée guide, elle ne démontre pas.
:::

:::recap refs=P3,K15/1 kp=IA-403.C6:minimale titre="La plus petite solution"
:::

## Ce que les bornes n'expliquent pas {#S5}

:::exemple ref=K21/3 kp=IA-403.C6:bornes pourquoi_apres=1 titre="Une promesse vide"
$\ln k = 3200$, cent exemples.
--- etape but="Sous la racine" ---
$3200 / 200 = 16$.
--- etape but="L'écart promis" ---
$\sqrt{16} = 4$. « L'écart est d'au plus 4 » est vrai, et vide : un écart entre deux erreurs ne dépasse pas 1.
:::

:::carte ref=K22 kp=IA-403.C6:bornes titre="Estimer de tête"
Sans calculatrice, au tableau.
:::

:::carte ref=K23 kp=IA-403.C6:bornes titre="De dix à un million"
Où la promesse cesse-t-elle d'être utile ?
:::

:::carte ref=K24 kp=IA-403.C6:bornes lire=prop-aveugle titre="L'argument, dans l'ordre"
Cinq phrases sont tombées par terre.
:::

:::carte ref=K25 kp=IA-403.C6:bornes titre="« Donc elle est fausse »"
Un étudiant referme son cahier.
:::

:::piege ref=K26 kp=IA-403.C6:bornes confiance=oui titre="« Grâce à la pénalité »"
L'explication est simple, et elle rassure.
--- apres ---
Où chercher le reste ? **Dans les données, et dans la façon d'apprendre.** Une borne utile devrait regarder l'une des deux. Pour les grands réseaux, l'explication complète reste une question ouverte.
:::

:::recap refs=P4,K21/1 kp=IA-403.C6:bornes titre="Les bornes"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-403.C6:interpoler titre="« Zéro erreur, vraiment ? »"
Elle a entouré le zéro au stylo rouge.
--- apres ---
Ajoute la limite : **« Ce test ne sert qu'une fois ou presque. »** À force de choisir la taille du modèle sur le même test, on finit par s'y adapter.
:::

:::predire ref=K28 kp=IA-403.C6:courbe titre="« Montrez-moi le seuil »"
Deux courbes sur une feuille, sans légende.
--- apres ---
Donne aussi la réserve : **un pic net n'est pas garanti.** Une pénalité bien réglée peut l'effacer, et peu de bruit peut le rendre discret.
:::

:::carte ref=K29 kp=IA-403.C6:minimale titre="« Implicite ? »"
Il attend une phrase, pas un cours.
:::

:::carte ref=K30 kp=IA-403.C6:bornes titre="« Et la théorie ? »"
La dernière question, posée debout.
:::

:::recap refs=K08/2,K21/2 kp=IA-403.C6:courbe titre="Avant de partir"
:::
