## Six points sans rien faire {#S1}

:::mission ref=K01 kp=IA-203.C4:marge retour=S2 titre="Six points de mieux, sans rien toucher"
Tu n'as pas ouvert ton ordinateur de la nuit.
--- apres ---
**Un score a toujours une marge.** Tu sauras la calculer, la réduire, comparer deux versions sur les mêmes questions, et décider sans te faire avoir par la chance.
:::

:::predire ref=K02 kp=IA-203.C4:paires titre="Quatre points d'écart"
L'équipe veut déjà fêter la version B.
--- apres ---
Traduis toujours les points **en questions**. « Deux questions de mieux » ne donne envie à personne d'ouvrir une bouteille.
:::

## La marge d'un score {#S2}

:::carte ref=K03 kp=IA-203.C4:marge titre="Cinq paquets, un seul outil"
Rien ne change, sauf les questions.
:::

:::exemple ref=K04/3 kp=IA-203.C4:marge pourquoi_apres=1 titre="80 % sur quatre cents questions"
La marge : deux fois la racine de $p(1-p) \div n$.
--- etape but="Sous la racine" ---
$0.8 \times 0.2 \div 400 = 0.0004$.
--- etape but="Racine et double" ---
$2 \times 0.02 = 0.04$ : 4 points.
:::

:::carte ref=K05 kp=IA-203.C4:marge titre="La marge en deux lignes"
La même formule, écrite en Python.
:::

:::estompe ref=K06 kp=IA-203.C4:marge montrer=0 titre="80 %, plus ou moins"
**L'idée** : un score est un intervalle, pas un point.
--- etape but="La marge" ---
La racine, puis le double.
--- etape but="Le bas" ---
Enlève la marge.
--- etape but="Le concurrent" ---
Son score sort-il de ton intervalle ?
:::

:::piege ref=K07 kp=IA-203.C4:marge confiance=oui titre="Deux fois plus précis"
Tu as déjà cent questions corrigées.
--- apres ---
Que faire, si 400 questions coûtent trop cher ? **Compare sur les mêmes questions** : un écart entre deux versions se voit bien plus tôt qu'un score exact.
:::

:::recap refs=P1,K04/1 kp=IA-203.C4:marge titre="Les marges"
:::

## Retirer au hasard {#S3}

:::carte ref=K08 kp=IA-203.C4:tirages titre="Mille paquets avec un seul"
Une idée simple, faite pour les ordinateurs.
:::

:::carte ref=K09 kp=IA-203.C4:tirages titre="Avec remise"
On note le numéro, on remet la question dans le sac.
:::

:::carte ref=K10 kp=IA-203.C4:tirages titre="Un tirage"
Le cœur de la méthode tient dans une boucle.
:::

:::exemple ref=K12/3 kp=IA-203.C4:tirages pourquoi_apres=1 titre="Six cents tirages"
On garde les 90 % du milieu.
--- etape but="À enlever" ---
10 % de 600, soit 60 tirages.
--- etape but="De chaque côté" ---
30 en bas, 30 en haut.
:::

:::estompe ref=K11 kp=IA-203.C4:tirages montrer=0 figure=milieu titre="Les 95 % du milieu"
**L'idée** : on coupe les deux bouts, on garde le reste.
--- etape but="Les deux bouts" ---
Ce que tu enlèves, en deux moitiés.
--- etape but="La largeur" ---
D'un bord à l'autre.
--- etape but="En français" ---
Que promet cet intervalle ?
:::

:::piege ref=K13 kp=IA-203.C4:tirages confiance=oui titre="Un million de tirages"
Ton ordinateur le fait pendant ton café.
--- apres ---
Combien de tirages faut-il ? **Mille à dix mille** suffisent presque toujours. Au-delà, tu ne gagnes que des décimales.
:::

:::recap refs=P2,K12/1 kp=IA-203.C4:tirages titre="Les tirages"
:::

## Les mêmes questions {#S4}

:::classer ref=K14 kp=IA-203.C4:paires titre="Qui marque un point ?"
Une question, deux réponses.
:::

:::exemple ref=K15/3 kp=IA-203.C4:paires pourquoi_apres=1 titre="Neuf gagnées, quatre perdues"
Sur 50 questions communes.
--- etape but="La différence" ---
$9 - 4 = 5$ questions.
--- etape but="En points" ---
$5 \div 50 = 0.1$, donc 10 points.
:::

:::estompe ref=K16 kp=IA-203.C4:paires montrer=0 titre="Douze contre quatre"
**L'idée** : seules les questions où elles diffèrent comptent.
--- etape but="Où elles diffèrent" ---
Les gagnées et les perdues.
--- etape but="L'écart" ---
En points, sur cent questions.
--- etape but="Et par hasard ?" ---
Pense à une pièce de monnaie.
:::

:::carte ref=K17 kp=IA-203.C4:paires titre="Le compteur de points"
Deux listes de notes, dans le même ordre.
:::

:::carte ref=K18 kp=IA-203.C4:paires titre="Toutes pour B"
La chance peut-elle suffire ?
:::

:::piege ref=K19 kp=IA-203.C4:paires confiance=oui titre="Lundi et mardi"
Six points d'écart, sur de vraies questions.
--- apres ---
Comment le savoir ? **Fais répondre A aux questions de mardi.** Dix minutes de calcul, et le doute disparaît.
:::

:::recap refs=P3,K15/1 kp=IA-203.C4:paires titre="Le duel"
:::

## Décider {#S5}

:::manipuler ref=K20 kp=IA-203.C4:decider modele=fonction famille=affine m=50 p=100 x=0 x_min=0 x_max=10 x_pas=1 y_min=0 y_max=620 nom_x="jours" nom_y="questions corrigées" niveau=400 sans=formule,racines masquer=antecedent titre="Jusqu'à quatre cents"
Avance jour après jour.
:::

:::exemple ref=K21/3 kp=IA-203.C4:decider pourquoi_apres=1 titre="Quatre-vingts réglages"
Aucun ne change rien, mais le test se trompe 5 fois sur 100.
--- etape but="La part" ---
$0.05 \times 80 = 4$.
--- etape but="La leçon" ---
Quatre fausses victoires à attendre. Rejoue la gagnante sur des questions neuves.
:::

:::carte ref=K23 kp=IA-203.C4:decider titre="Une comparaison honnête"
La première étape se fait avec un stylo.
:::

:::estompe ref=K22 kp=IA-203.C4:decider montrer=0 titre="Un point de mieux, trois fois le prix"
**L'idée** : prouvé ne veut pas dire rentable.
--- etape but="Le surcoût" ---
La différence de prix, sur dix mille questions.
--- etape but="Le gain" ---
Un point, en réponses.
--- etape but="La décision" ---
Que vaut une bonne réponse, pour toi ?
:::

:::carte ref=K24 kp=IA-203.C4:decider titre="Stop, elle gagne !"
Tu regardes le compteur, encore et encore.
:::

:::carte ref=K25 kp=IA-203.C4:decider titre="Pas prouvé"
Trois mots souvent mal compris.
:::

:::piege ref=K26 kp=IA-203.C4:decider confiance=oui titre="Cent mille questions"
Cette fois, le hasard n'y est pour rien.
--- apres ---
Quelle question poser d'abord ? **« À partir de quel écart changerions-nous ? »** Écris la réponse avant de lancer le test.
:::

:::recap refs=P4,K21/1 kp=IA-203.C4:decider titre="La décision"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-203.C4:marge titre="Plus ou moins ?"
Trois mots, et le silence.
--- apres ---
Retiens un repère : avec **cent questions**, la marge est d'environ dix points au milieu de l'échelle, et de six points vers 90 %.
:::

:::predire ref=K28 kp=IA-203.C4:paires titre="Deux points de mieux"
Ton chef a déjà la main sur le bouton.
--- apres ---
Propose la suite : **trois cents questions de plus**, ou une mise en ligne pour une petite partie des utilisateurs.
:::

:::carte ref=K29 kp=IA-203.C4:tirages titre="Et la formule ?"
La personne en face a fait des statistiques.
:::

:::piege ref=K30 kp=IA-203.C4:decider confiance=oui titre="+4, devant tout le monde"
Les diapositives sont déjà prêtes.
--- apres ---
Pourquoi tenir bon ? Si le chiffre redescend le mois suivant, **c'est ta parole qui baisse**, pas seulement le score.
:::

:::recap refs=K12/2,K15/2 kp=IA-203.C4:decider titre="Avant de lire les erreurs"
:::
