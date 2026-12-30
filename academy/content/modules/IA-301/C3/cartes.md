## Cent trente pour cent {#S1}

:::mission ref=K01 kp=IA-301.C3:chance retour=S2 titre="Cent trente pour cent"
Le directeur du crédit relit deux fois l'écran.
--- apres ---
**Un score peut aller partout. Une chance reste entre 0 et 1.** La régression logistique calcule un score, comme une droite, puis l'écrase dans cet intervalle.
:::

:::predire ref=K02 kp=IA-301.C3:perte titre="Deux météos"
Tu es trempé. Il faut noter les deux.
--- apres ---
On mesure la **surprise** : très faible quand tu avais dit « presque sûr » et que c'est arrivé, énorme quand tu avais dit « presque impossible ».
:::

## Du score à la chance {#S2}

:::exemple ref=K03/3 kp=IA-301.C3:chance pourquoi_apres=1 titre="Le score d'abord"
Score : $2x - 6$, pour x = 4.
--- etape but="Multiplier" ---
$2 \times 4 = 8$.
--- etape but="Décaler" ---
$8 - 6 = 2$. Le score est positif : plutôt « oui ». C'est la droite que tu connais. La nouveauté vient après.
:::

:::carte ref=K04 kp=IA-301.C3:chance titre="La cote"
Comme chez les parieurs : combien pour, combien contre.
:::

:::classer ref=K05 kp=IA-301.C3:chance figure=sigmoide titre="Trois scores"
Place chaque score sur la courbe en S.
:::

:::carte ref=K06 kp=IA-301.C3:chance titre="La courbe en S"
Une ligne de Python. Tu la reverras dans les réseaux de neurones.
:::

:::piege ref=K07 kp=IA-301.C3:chance confiance=oui titre="« Il remboursera »"
0,9 s'affiche en vert.
--- apres ---
Comment vérifier un « 0,9 » ? **Prends cent clients à 0,9 et compte.** S'ils sont quatre-vingt-dix à rembourser, le modèle dit vrai.
:::

:::recap refs=P1,K04/2 kp=IA-301.C3:chance titre="Score et chance"
:::

## La surprise {#S3}

:::estompe ref=K08 kp=IA-301.C3:perte montrer=0 titre="Quatre-vingt-dix pour cent, et raté"
**L'idée** : chercher la chance donnée à ce qui est arrivé.
--- etape but="Ce qui est arrivé" ---
Il n'a pas remboursé.
--- etape but="La surprise" ---
Lis-la dans la petite table.
--- etape but="Et avec plus d'assurance ?" ---
Plus on était sûr du contraire…
:::

:::carte ref=K09 kp=IA-301.C3:perte lire=def-logloss titre="La perte, en Python"
Deux cas : c'est arrivé, ou pas.
:::

:::exemple ref=K10/3 kp=IA-301.C3:perte pourquoi_apres=1 titre="Une pente connue"
Chance annoncée 0,6. Réponse vraie 1. x = 20.
--- etape but="L'écart" ---
$0{,}6 - 1 = -0{,}4$.
--- etape but="Fois x" ---
$-0{,}4 \times 20 = -8$. C'est la même règle que pour la droite : erreur fois x. La pente est négative, donc on augmente le poids : le modèle n'y croyait pas assez.
:::

:::carte ref=K11 kp=IA-301.C3:perte titre="Pourquoi pas le carré ?"
Regarde les deux bouts de la courbe en S : ils sont plats.
:::

:::carte ref=K12 kp=IA-301.C3:perte titre="Zéro chance"
« Jamais », avait dit le modèle.
:::

:::piege ref=K13 kp=IA-301.C3:perte confiance=oui titre="« Aucune importance »"
Une courbe monte. L'autre ne bouge pas.
--- apres ---
Quand faut-il suivre la perte, et pas le compte des erreurs ? **Dès que quelqu'un se sert de la chance annoncée**, par exemple pour fixer un taux.
:::

:::recap refs=P2,K10/1 kp=IA-301.C3:perte titre="La perte"
:::

## La frontière {#S4}

:::exemple ref=K14/3 kp=IA-301.C3:frontiere pourquoi_apres=1 titre="Où tout bascule"
Score : $0{,}25 x - 2$.
--- etape but="Le point d'équilibre" ---
On cherche $0{,}25 x = 2$.
--- etape but="La limite" ---
$x = 2 / 0{,}25 = 8$. Avant 8, « non ». Après 8, « oui ». La sigmoïde ne change pas cette limite : elle dit seulement à quel point on est sûr.
:::

:::manipuler modele=fonction famille=affine ref=K15 kp=IA-301.C3:frontiere titre="Le revenu qui fait basculer" m=0.1 p=-4 x=10 x_min=0 x_max=80 x_pas=2 y_min=-5 y_max=5 nom_x="revenu (× 100 €)" nom_y="score" nom_zero="on bascule" sans=formule masquer=racines
Fais glisser le revenu. Le score passe du négatif au positif.
--- apres ---
Loin de la limite, le modèle est sûr. **Tout près, il hésite** : c'est là qu'une personne doit relire le dossier.
:::

:::estompe ref=K16 kp=IA-301.C3:frontiere figure=frontiere montrer=0 titre="Deux mesures, une droite"
**L'idée** : le score dit le côté, sa taille dit l'assurance.
--- etape but="Le score" ---
Remplace les deux mesures.
--- etape but="Le côté" ---
Positif, ou négatif ?
--- etape but="L'assurance" ---
Le score est-il grand ?
:::

:::carte ref=K17 kp=IA-301.C3:frontiere titre="Trois clients d'un coup"
Une matrice, un vecteur, trois réponses.
:::

:::carte ref=K18 kp=IA-301.C3:frontiere titre="Le trésor au centre"
Une droite, un anneau. Rien à faire ?
:::

:::piege ref=K19 kp=IA-301.C3:frontiere confiance=oui titre="« L'âge compte plus »"
Deux poids dans un tableau, et une conclusion rapide.
--- apres ---
Comment comparer, alors ? **Mets les colonnes à l'échelle avant l'entraînement.** Les poids se lisent ensuite « par écart-type ».
:::

:::recap refs=P3,K14/1 kp=IA-301.C3:frontiere titre="La frontière"
:::

## S'en servir {#S5}

:::exemple ref=K20/3 kp=IA-301.C3:usage pourquoi_apres=1 titre="Trois étiquettes"
Scores après l'exponentielle : 5, 3 et 2.
--- etape but="La somme" ---
$5 + 3 + 2 = 10$.
--- etape but="Les parts" ---
$5/10 = 50$ %, puis 30 % et 20 %. Avec deux étiquettes, on retombe sur la sigmoïde. C'est ainsi qu'un modèle de langage choisit le mot suivant, parmi des milliers.
:::

:::carte ref=K21 kp=IA-301.C3:usage titre="« Non », à tout le monde"
Un modèle poli, et tout à fait inutile.
:::

:::carte ref=K22 kp=IA-301.C3:usage titre="Dit-il vrai ?"
On compte, tout simplement.
:::

:::carte ref=K23 kp=IA-301.C3:usage titre="L'étiquette gagnante"
Trois animaux, trois scores.
:::

:::carte ref=K24 kp=IA-301.C3:usage titre="Toujours plus sûr"
Zéro erreur, et les poids montent, montent.
:::

:::carte ref=K25 kp=IA-301.C3:usage titre="« Pourquoi moi ? »"
Il a droit à une réponse claire.
:::

:::piege ref=K26 kp=IA-301.C3:usage confiance=oui titre="« C'est une régression »"
Le nom est trompeur, et la question tombe en entretien.
--- apres ---
D'où vient ce nom ? **On fait une régression, une droite, sur le logarithme de la cote.** La chance, elle, s'en déduit.
:::

:::recap refs=P4,K22/2 kp=IA-301.C3:usage titre="L'usage"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-301.C3:chance titre="« Une simple droite ? »"
Il fait semblant de ne pas savoir.
--- apres ---
Ajoute, si l'on t'en laisse le temps : **« Et un seul client très riche ferait pencher toute la droite. »**
:::

:::predire ref=K28 kp=IA-301.C3:perte titre="« Sans formule »"
La formule, il la connaît déjà.
--- apres ---
Termine par ton exemple : **« Deux météos se trompent. Celle qui avait dit 1 % perd bien plus que celle qui avait dit 40 %. »**
:::

:::carte ref=K29 kp=IA-301.C3:frontiere titre="« 0,7, ça veut dire quoi ? »"
Lire un poids, à voix haute, sans se tromper.
:::

:::carte ref=K30 kp=IA-301.C3:usage titre="« Vous commencez par quoi ? »"
Une phrase, et la raison.
:::

:::recap refs=K20/2,K22/3 kp=IA-301.C3:usage titre="Avant de partir"
:::
