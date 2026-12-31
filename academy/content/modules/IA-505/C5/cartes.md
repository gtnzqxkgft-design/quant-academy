## Un grand, ou trois petits ? {#S1}

:::mission ref=K01 kp=IA-505.C5:vote retour=S3 titre="Un grand, ou trois petits ?"
Le budget de calcul est fixé. Il faut choisir avant ce soir.
--- apres ---
**Plusieurs essais moyens peuvent battre un bon essai.** À une condition : qu'ils se trompent séparément, et moins d'une fois sur deux. Si les trois petits font la même erreur, le grand reprend l'avantage.
:::

:::predire ref=K02 kp=IA-505.C5:etapes titre="Répondre d'un seul coup"
Aucun brouillon. Le curseur clignote.
--- apres ---
**Une chaîne de raisonnement**, ce sont des étapes écrites avant la réponse. Chaque mot écrit est relu pour choisir le suivant : le texte sert de brouillon.
:::

## Écrire les étapes {#S2}

:::exemple ref=K03/3 kp=IA-505.C5:etapes pourquoi_apres=1 titre="Une chaîne de trois étapes"
Trois étapes, chacune juste avec une chance de 0,8.
--- etape but="Les deux premières" ---
$0{,}8 \times 0{,}8 = 0{,}64$.
--- etape but="La troisième" ---
$0{,}64 \times 0{,}8 = 0{,}512$. Des étapes assez fiables donnent une chaîne qui rate presque une fois sur deux. Écrire ses étapes ne suffit donc pas : il faut qu'elles soient faciles, ou corrigées.
:::

:::carte ref=K04 kp=IA-505.C5:etapes titre="Douze petits pas"
Le problème est long, le modèle est patient.
:::

:::manipuler ref=K05 kp=IA-505.C5:etapes modele=fonction famille=exponentielle u0=100 taux=-0.2 x=1 x_min=0 x_max=10 x_pas=1 y_min=0 y_max=100 niveau=40.96 nom_x="étapes" nom_y="tout juste, en %" sans=formule masquer=antecedent titre="La chaîne s'allonge"
Ajoute des étapes. Où la courbe croise-t-elle le niveau ?
--- apres ---
**La chute est rapide, puis ralentit.** Chaque étape retire une part de ce qui restait juste, pas une part du total.
:::

:::carte ref=K06 kp=IA-505.C5:etapes lire=def-chaine titre="Et s'il se relit ?"
Il s'arrête, revient en arrière, et corrige une ligne.
:::

:::carte ref=K07 kp=IA-505.C5:etapes titre="Cent étapes, de tête"
Pas de calculatrice. Une bonne approximation suffit.
:::

:::piege ref=K08 kp=IA-505.C5:etapes confiance=oui titre="« Interdisons les longs »"
Le tableau de bord n'a que deux barres.
--- apres ---
Comment le savoir vraiment ? **Prends les mêmes questions, et impose deux longueurs au hasard.** L'écart mesure alors l'effet de la longueur, pas celui de la difficulté.
:::

:::recap refs=P1,K03/1 kp=IA-505.C5:etapes titre="Les étapes"
:::

## Voter entre plusieurs essais {#S3}

:::exemple ref=K09/3 kp=IA-505.C5:vote pourquoi_apres=1 titre="Trois essais, une majorité"
Chaque essai est juste avec une chance de 0,9.
--- etape but="Exactement deux justes" ---
$3 \times 0{,}9^2 \times 0{,}1 = 0{,}243$. Le 3 compte les places possibles de l'essai faux.
--- etape but="Trois justes, puis la somme" ---
$0{,}9^3 = 0{,}729$, et $0{,}243 + 0{,}729 = 0{,}972$. Les erreurs passent de 10 % à moins de 3 %.
:::

:::estompe ref=K10 kp=IA-505.C5:vote montrer=0 titre="Quand le vote gagne-t-il ?"
**L'idée** : écrire le gain, puis lire son signe.
--- etape but="Deux justes sur trois" ---
Un seul essai se trompe. Lequel ?
--- etape but="La chance du vote" ---
On ajoute le cas des trois justes.
--- etape but="Le gain, factorisé" ---
On retire la chance d'un seul essai.
--- etape but="Un cas à tester" ---
Un modèle qui se trompe plus souvent qu'il ne réussit.
:::

:::carte ref=K11 kp=IA-505.C5:vote lire=prop-vote titre="Le vote, en code"
Trois essais, cinq, puis autant que tu veux.
:::

:::classer ref=K12 kp=IA-505.C5:vote titre="Quarante et une voix"
Trois modèles, trois façons de se tromper.
:::

:::carte ref=K13 kp=IA-505.C5:vote titre="Le plafond"
On ajoute des essais. Le score monte de moins en moins.
:::

:::estompe ref=K14 kp=IA-505.C5:vote montrer=0 titre="Lire un résultat publié"
**L'idée** : un même gain se dit de plusieurs façons.
--- etape but="En points" ---
Une simple différence.
--- etape but="En erreurs évitées" ---
De quel nombre d'erreurs part-on ?
--- etape but="La décision" ---
Que te manque-t-il pour trancher ?
:::

:::piege ref=K15 kp=IA-505.C5:vote confiance=oui titre="« 37 sur 40 »"
Presque tous les essais se rejoignent.
--- apres ---
Comment en faire une vraie confiance ? **Range des questions corrigées par niveau d'accord, puis compte les réponses justes dans chaque groupe.** Tu sauras ce que valent 37 voix pour ce modèle, sur ces questions.
:::

:::recap refs=P2,K09/1 kp=IA-505.C5:vote titre="Le vote"
:::

## Trier avec un vérificateur {#S4}

:::exemple ref=K16/3 kp=IA-505.C5:verifier pourquoi_apres=1 titre="Un seul suffit"
Trois essais, chacun juste avec une chance de 0,3.
--- etape but="Tout rater" ---
$0{,}7^3 = 0{,}343$.
--- etape but="Le reste" ---
$1 - 0{,}343 = 0{,}657$. Un vote entre oui et non aurait fait pire qu'un seul essai. Avec un contrôle exact, la chance fait plus que doubler.
:::

:::carte ref=K17 kp=IA-505.C5:verifier titre="Une erreur populaire"
La mauvaise réponse sort plus souvent que la bonne.
:::

:::carte ref=K18 kp=IA-505.C5:verifier titre="Trier dans l'ordre"
Cinq gestes mélangés sur la table.
:::

:::carte ref=K19 kp=IA-505.C5:verifier lire=prop-tri titre="Un contrôle qui se trompe"
Quelques fausses réponses passent la porte.
:::

:::estompe ref=K20 kp=IA-505.C5:verifier montrer=0 titre="Quand plus d'essais font pire"
**L'idée** : chercher ce qui gagne à tous les coups.
--- etape but="Aucun trompeur" ---
Deux tirages, deux fois la même condition.
--- etape but="Garder une juste" ---
Il reste un mauvais cas à retirer.
--- etape but="Dix essais" ---
Quel essai bat tous les autres ?
:::

:::piege ref=K21 kp=IA-505.C5:verifier confiance=oui titre="« 95 % de chaque côté »"
La fiche du vérificateur est très convaincante.
--- apres ---
Que faire ? **Ajouter un second contrôle, qui se trompe autrement.** S'il est aussi fiable et indépendant du premier, on passe d'une chance sur deux à 95 %.
:::

:::recap refs=P3,K16/1 kp=IA-505.C5:verifier titre="Le vérificateur"
:::

## Apprendre d'un groupe d'essais {#S5}

:::exemple ref=K22/3 kp=IA-505.C5:groupe pourquoi_apres=1 titre="Mieux que le groupe ?"
Cinq essais de la même question, un seul juste.
--- etape but="La moyenne" ---
$1/5 = 0{,}2$.
--- etape but="Les avantages" ---
Le juste : $1 - 0{,}2 = 0{,}8$. Chaque faux : $0 - 0{,}2 = -0{,}2$. Leur somme est nulle. On rend le premier plus probable, et les autres un peu moins.
:::

:::carte ref=K23 kp=IA-505.C5:groupe titre="Huit sur huit, tous faux"
La question vient d'un concours bien trop dur.
:::

:::carte ref=K24 kp=IA-505.C5:groupe lire=def-avantage titre="À la même échelle"
Un groupe facile, un groupe difficile, un seul réglage.
:::

:::classer ref=K25 kp=IA-505.C5:groupe titre="Qui distribue les points ?"
Trois devoirs, trois contrôles possibles.
:::

:::piege ref=K26 kp=IA-505.C5:groupe confiance=oui titre="« Il raisonne juste »"
La courbe du score grimpe, page après page.
--- apres ---
Que peut-il apprendre de faux ? **Une étape fausse qui tombe souvent sur le bon résultat.** Elle est récompensée comme une étape juste, et elle échouera sur une question un peu différente.
:::

:::recap refs=P4,K22/1 kp=IA-505.C5:groupe titre="Le groupe"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-505.C5:etapes titre="« Pourquoi des étapes ? »"
Elle attend une raison, pas une mode.
--- apres ---
Ajoute la limite : **« Si chaque étape rate une fois sur dix, douze étapes sans relecture échouent le plus souvent. »** Un nombre montre que tu sais quand l'idée casse.
:::

:::predire ref=K28 kp=IA-505.C5:vote titre="« Et mille essais ? »"
Le budget est ouvert sur la table.
--- apres ---
Propose une mesure : **« Je trace le score à 1, 3, 10 et 40 essais, et je m'arrête quand un essai de plus coûte plus que les erreurs qu'il évite. »**
:::

:::carte ref=K29 kp=IA-505.C5:verifier titre="« Voter ou vérifier ? »"
Il veut un choix, et sa condition.
:::

:::carte ref=K30 kp=IA-505.C5:groupe titre="« En deux phrases ? »"
Elle a posé son stylo.
:::

:::recap refs=K09/2,K22/2 kp=IA-505.C5:vote titre="Avant de partir"
:::
