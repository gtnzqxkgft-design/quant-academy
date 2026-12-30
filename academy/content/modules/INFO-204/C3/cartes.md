## Plus haut, plus bas {#S1}

:::mission ref=K01 kp=INFO-204.C3:encadrer retour=S2 titre="Plus haut, plus bas"
Un jeu de trajet en train. Et la méthode qui donne le taux d'une obligation.
--- apres ---
**Encadrer, couper, recommencer.** Dix coupes divisent l'intervalle par mille, et dix de plus par un million. Un ordinateur trouve ainsi le zéro de n'importe quelle fonction continue.
:::

:::predire ref=K02 kp=INFO-204.C3:ramener titre="Il ne connaît que zéro"
La bibliothèque sait faire une seule chose, très bien.
--- apres ---
**Ce que l'on a, moins ce que l'on veut.** Presque toutes les questions de finance qui n'ont pas de formule se ramènent à cette soustraction.
:::

## Encadrer une solution {#S2}

:::exemple ref=K03/3 kp=INFO-204.C3:encadrer pourquoi_apres=1 titre="Une moitié à la fois"
Une largeur de 12, coupée quatre fois.
--- etape but="Couper" ---
$12 \to 6 \to 3 \to 1{,}5 \to 0{,}75$.
--- etape but="Écrire" ---
$12 / 2^4 = 0{,}75$. À chaque coupe, on garde la moitié où le signe change : la solution y est encore.
:::

:::carte ref=K05 kp=INFO-204.C3:encadrer titre="Trois lignes suffisent"
Une fonction, deux bouts.
:::

:::carte ref=K04 kp=INFO-204.C3:encadrer lire=prop-signe titre="Un message utile"
Du rouge à l'écran, et une phrase en anglais.
:::

:::estompe ref=K07 kp=INFO-204.C3:encadrer montrer=2 titre="Couper, en code"
**L'idée** : la solution est dans la moitié où le signe change.
--- etape but="Le milieu" ---
La moyenne des deux bouts.
--- etape but="Le choix" ---
Compare le signe en `a` et le signe au milieu.
--- etape but="La répétition" ---
Cinquante fois : il ne reste presque rien.
:::

:::carte ref=K06 kp=INFO-204.C3:encadrer figure=encadrer titre="Mieux que le milieu"
Si un bout est presque à zéro, pourquoi couper au milieu ?
:::

:::piege ref=K08 kp=INFO-204.C3:encadrer confiance=oui titre="« La seule »"
Une réponse nette, en une fraction de seconde.
--- apres ---
Comment savoir s'il y en a d'autres ? **Calcule la fonction sur une grille**, de 0 à 100 par pas de 1, et compte les changements de signe. Puis lance `brentq` sur chacun.
:::

:::recap refs=P1,K03/1 kp=INFO-204.C3:encadrer titre="Encadrer"
:::

## Ramener à zéro {#S3}

:::exemple ref=K09/3 kp=INFO-204.C3:ramener pourquoi_apres=1 titre="Deux ans, un taux"
400 € deviennent 441 € en deux ans.
--- etape but="L'écart à annuler" ---
$400(1+r)^2 - 441$.
--- etape but="Le zéro" ---
$(1+r)^2 = 1{,}1025$, donc $r = 5$ %. Avec dix versements, aucune racine ne suffit : on garde la même fonction, et l'on demande à SciPy.
:::

:::classer ref=K10 kp=INFO-204.C3:ramener titre="Zéro, minimum, ou rien ?"
Avant de choisir un outil, nomme la question.
:::

:::carte ref=K12 kp=INFO-204.C3:ramener titre="Avant de chercher"
Deux appels, pour savoir si la recherche peut commencer.
:::

:::manipuler modele=fonction famille=affine ref=K13 kp=INFO-204.C3:ramener titre="Jusqu'à zéro" m=-4 p=10 x=0 x_min=0 x_max=5 x_pas=0.25 y_min=-10 y_max=12 nom_x="taux, %" nom_y="écart, €" nom_zero="le bon taux" sans=formule masquer=racines
Augmente le taux. Quand ton prix rejoint-il celui du marché ?
--- apres ---
**Un écart, divisé par une pente.** La vraie courbe n'est pas une droite : la méthode de Newton refait donc ce calcul depuis le nouveau point, jusqu'à ne plus bouger.
:::

:::carte ref=K11 kp=INFO-204.C3:ramener titre="Combien d'années ?"
Doubler, tripler, et ne plus jamais chercher la formule.
:::

:::piege ref=K14 kp=INFO-204.C3:ramener confiance=oui titre="« Prix impossible »"
Le message est le même que tout à l'heure. La cause, non.
--- apres ---
Quel réflexe prendre ? **Affiche la fonction aux deux bouts avant de lancer la recherche.** Deux nombres positifs te montrent tout de suite ce qui manque.
:::

:::recap refs=P2,K09/1 kp=INFO-204.C3:ramener titre="Ramener à zéro"
:::

## Chercher le plus bas {#S4}

:::exemple ref=K15/3 kp=INFO-204.C3:minimum pourquoi_apres=1 titre="Le fond de la vallée"
Un risque de $4x^2 - 2x + 1$.
--- etape but="La pente nulle" ---
$8x - 2 = 0$.
--- etape but="La part" ---
$x = 0{,}25$. SciPy trouve le même point sans dériver : il compare des hauteurs, et resserre l'intervalle.
:::

:::carte ref=K19 kp=INFO-204.C3:minimum titre="Position et hauteur"
Un résultat, deux nombres.
:::

:::classer ref=K17 kp=INFO-204.C3:minimum titre="Trois champs"
SciPy rend un objet, pas un nombre.
:::

:::carte ref=K16 kp=INFO-204.C3:minimum titre="Et le plus haut ?"
Il n'existe pas de fonction `maximize`.
:::

:::carte ref=K18 kp=INFO-204.C3:minimum titre="Le mélange le plus calme"
Deux actions, et une seule question.
:::

:::carte ref=K20 kp=INFO-204.C3:minimum titre="Contre le mur"
Le fond de la vallée est de l'autre côté de la clôture.
:::

:::piege ref=K21 kp=INFO-204.C3:minimum confiance=oui titre="« La réponse optimale »"
Un graphique, un point rouge, et 97 %.
--- apres ---
Pourquoi choisit-il toujours un extrême ? **Il préfère l'action dont le rendement passé a été surestimé.** On borne les parts, et l'on vérifie que la réponse change peu quand les données changent peu.
:::

:::recap refs=P3,K15/1 kp=INFO-204.C3:minimum titre="Le plus bas"
:::

## Vérifier le solveur {#S5}

:::exemple ref=K22/3 kp=INFO-204.C3:controle pourquoi_apres=1 titre="Remettre dans l'équation"
On cherchait $x^2 = 10$. On te propose 3,1.
--- etape but="Le calcul" ---
$3{,}1 \times 3{,}1 = 9{,}61$.
--- etape but="L'écart" ---
$9{,}61 - 10 = -0{,}39$. Trop loin de zéro : ce n'est pas la solution. Trouver est difficile, vérifier est facile.
:::

:::carte ref=K23 kp=INFO-204.C3:controle titre="success = False"
Il a échoué poliment.
:::

:::estompe ref=K24 kp=INFO-204.C3:controle montrer=0 titre="Deux creux"
**L'idée** : le point d'arrivée dépend du point de départ.
--- etape but="Le choix" ---
Compare les hauteurs, garde la position.
--- etape but="L'écart" ---
La différence des deux hauteurs.
--- etape but="La certitude" ---
Que garantit un calcul qui se termine bien ?
:::

:::carte ref=K25 kp=INFO-204.C3:controle titre="Plusieurs départs"
On lâche des billes à plusieurs endroits.
:::

:::piege ref=K26 kp=INFO-204.C3:controle confiance=oui titre="« Dix décimales »"
Un nombre très long inspire confiance.
--- apres ---
Quel cas vérifier d'abord ? **Un cas dont tu connais la réponse** : une obligation achetée 100 € et remboursée 100 € doit rendre exactement son coupon.
:::

:::recap refs=P4,K22/1 kp=INFO-204.C3:controle titre="Vérifier"
:::

## Comme un quant {#S6}

:::predire ref=K27 kp=INFO-204.C3:ramener titre="« Le taux actuariel ? »"
Une question de cours, posée pour voir si tu as déjà programmé.
--- apres ---
Prépare la suite : « et la volatilité implicite ? » **Même réponse, autre fonction.** Seul le prix calculé change.
:::

:::predire ref=K28 kp=INFO-204.C3:minimum titre="« Tout sur un titre »"
Il montre ton propre graphique du doigt.
--- apres ---
Donne une mesure, par exemple : « avec 1 point de rendement en moins, la part tombe de 97 % à 20 % ». **Une réponse aussi fragile n'est pas une réponse.**
:::

:::carte ref=K29 kp=INFO-204.C3:controle titre="« Comment le savez-vous ? »"
La question revient à chaque entretien, sous une forme ou une autre.
:::

:::carte ref=K30 kp=INFO-204.C3:encadrer titre="« Newton ou Brent ? »"
Deux noms, une seule vraie différence.
:::

:::recap refs=K03/2,K15/2 kp=INFO-204.C3:encadrer titre="Avant de partir"
:::
