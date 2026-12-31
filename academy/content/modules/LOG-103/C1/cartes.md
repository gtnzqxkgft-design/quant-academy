## Un seul renfort {#S1}

:::mission ref=K01 kp=LOG-103.C1:goulot retour=S4 titre="Sept heures, un renfort"
Grosse journée dans un entrepôt inventé. Une personne de plus se présente, prête à aider. Tu choisis son poste.
--- apres ---
**Un renfort n'augmente les départs que s'il aide l'étape la plus lente.** Ailleurs, il fait grandir une pile. Et une fois cette étape renforcée, une autre prend sa place : on recompte.
:::

:::predire ref=K02 kp=LOG-103.C1:pointe titre="La matinée déborde"
Personne ne traîne. Pourtant, une file se forme.
--- apres ---
**Un petit écart, répété chaque heure, fait une longue file.** L'équipe n'est pas en faute : il arrive plus de travail qu'elle ne peut en faire passer.
:::

## Six étapes, d'une porte à l'autre {#S2}

:::carte ref=K03 kp=LOG-103.C1:etapes titre="Suis la palette"
Une **palette** est un plateau, souvent en bois, chargé de cartons. Le **quai** est la porte où le camion se colle. Entre deux quais, il y a tout un chemin.
:::

:::classer ref=K04 kp=LOG-103.C1:etapes titre="Trois scènes"
Tu te promènes avec un carnet. Regarde ce que font les gens, et pour qui.
:::

:::predire ref=K05 kp=LOG-103.C1:etapes titre="L'étape qui ne bouge pas"
Cinq étapes déplacent ou vérifient quelque chose. La sixième est différente.
--- apres ---
**Le stockage se remplit, les autres étapes font passer.** Sur ton plan, écris un nombre d'emplacements dans sa case, et un nombre par heure dans les cinq autres.
:::

:::exemple ref=K06/3 kp=LOG-103.C1:etapes pourquoi_apres=1 titre="Soixante palettes par jour"
Chaque palette reste vingt jours. Combien d'emplacements faut-il ?
--- etape but="Ce qui est présent" ---
Les arrivées des vingt derniers jours sont encore là.
--- etape but="Le calcul" ---
$60 \times 20 = 1\,200$ emplacements occupés. Garder les palettes moins longtemps en libère.
:::

:::piege ref=K07 kp=LOG-103.C1:etapes confiance=oui titre="Le quai fermé"
Une porte est bloquée depuis l'aube. L'équipe des départs te regarde.
--- apres ---
**Le stock sépare l'entrée de la sortie.** Pour les départs d'aujourd'hui, regarde d'abord préparation, contrôle et chargement. L'entrée compte pour les jours suivants.
:::

:::carte ref=K08 kp=LOG-103.C1:etapes titre="Entre deux cases"
Tu as dessiné six cases sur une feuille. Il manque quelque chose entre elles.
:::

:::recap refs=P1,K06/1 kp=LOG-103.C1:etapes titre="Une erreur, puis des places"
:::

## Combien par heure ? {#S3}

:::predire ref=K09 kp=LOG-103.C1:capacite titre="« On fait 480 »"
Il l'a dit avec assurance. Tu voudrais l'écrire sur ton plan.
--- apres ---
**La capacité d'une étape, c'est ce qu'elle peut faire passer en un temps donné.** Elle s'écrit avec deux unités : quoi, et par combien de temps.
:::

:::estompe ref=K10 kp=LOG-103.C1:capacite montrer=0 titre="Des lignes aux colis"
**L'idée** : change une seule chose à la fois.
--- etape but="Toute l'équipe" ---
Pars du rythme d'une personne.
--- etape but="La bonne unité" ---
Combien de lignes faut-il pour remplir un colis ?
--- etape but="La journée" ---
Le même travail recommence chaque heure.
:::

:::exemple ref=K11/3 kp=LOG-103.C1:capacite pourquoi_apres=1 titre="Quatre palettes par heure"
Chaque palette porte 50 colis. Le quai travaille 6 heures.
--- etape but="Des palettes aux colis" ---
$4 \times 50 = 200$ colis par heure.
--- etape but="De l'heure à la durée" ---
$200 \times 6 = 1\,200$ colis.
:::

:::piege ref=K12 kp=LOG-103.C1:capacite confiance=oui titre="Dix minutes de chronomètre"
Tu as mesuré avec soin. Il faut maintenant annoncer un total.
--- apres ---
**Un rythme court ne se prolonge pas tel quel.** Prévoir la journée sur un sprint pousse les gens à courir, donc à se tromper et à se blesser.
:::

:::manipuler ref=K13 kp=LOG-103.C1:capacite modele=fonction famille=affine m=25 p=0 x=2 x_min=0 x_max=10 x_pas=1 y_min=0 y_max=250 niveau=150 nom_x="personnes au contrôle" nom_y="colis par heure" sans=formule masquer=antecedent titre="Ajoute une personne, puis une autre"
Chacune a sa table et travaille au même rythme.
:::

:::carte ref=K14 kp=LOG-103.C1:capacite titre="150 contre 45"
Deux chefs d'équipe comparent leurs chiffres devant la machine à café.
:::

:::recap refs=P2,K11/1 kp=LOG-103.C1:capacite titre="Charger, décharger"
:::

## L'étape qui décide pour les autres {#S4}

:::estompe ref=K16 kp=LOG-103.C1:goulot montrer=0 titre="Le renfort au contrôle"
**L'idée** : l'étape la plus lente fixe le rythme des départs. On l'appelle le **goulot**, comme celui d'une bouteille.
--- etape but="Le poste renforcé" ---
Qui travaille là, maintenant ?
--- etape but="Le nouveau goulot" ---
Compare de nouveau les trois capacités.
--- etape but="Le vrai gain" ---
Les départs avant, les départs après.
:::

:::exemple ref=K15/3 kp=LOG-103.C1:goulot pourquoi_apres=1 titre="60, 40 et 110"
Préparation, contrôle, chargement, en colis par heure. La durée : 6 heures.
--- etape but="Le goulot" ---
Le plus petit des trois est 40, au contrôle.
--- etape but="Les départs" ---
$40 \times 6 = 240$ colis, au mieux.
:::

:::piege ref=K17 kp=LOG-103.C1:goulot confiance=oui titre="Une personne à la préparation"
Le poste paraît débordé, et tu veux aider.
--- apres ---
**Accélérer avant le goulot remplit l'allée, pas le camion.** Accélérer après lui ne change rien non plus : ce poste attend déjà des colis.
:::

:::carte ref=K18 kp=LOG-103.C1:goulot titre="Sans aucun chiffre"
Premier jour. Tu marches lentement, du quai d'arrivée au quai de départ.
:::

:::carte ref=K19 kp=LOG-103.C1:goulot titre="L'écran noir"
Au contrôle, plus rien ne s'affiche. Ailleurs, tout le monde travaille.
:::

:::carte ref=K20 kp=LOG-103.C1:goulot titre="Déplacer au lieu d'embaucher"
Pas de budget. Quelqu'un de la préparation sait aussi contrôler.
:::

:::recap refs=P3,K15/1 kp=LOG-103.C1:goulot titre="Trois postes, une limite"
:::

## Le jour où tout arrive {#S5}

:::estompe ref=K21 kp=LOG-103.C1:pointe montrer=0 titre="La file monte, puis descend"
**L'idée** : chaque heure, compare ce qui arrive et ce qui passe.
--- etape but="La montée" ---
L'écart d'une heure, puis de trois.
--- etape but="La descente" ---
Le goulot garde son rythme, les arrivées ralentissent.
--- etape but="L'heure de fin" ---
Combien d'heures pour tout vider, et à partir de quand ?
:::

:::exemple ref=K22/3 kp=LOG-103.C1:pointe pourquoi_apres=1 titre="75 arrivent, 55 passent"
Cela dure 6 heures.
--- etape but="Chaque heure" ---
$75 - 55 = 20$ commandes de plus dans la file.
--- etape but="À la fin" ---
$20 \times 6 = 120$ commandes attendent.
:::

:::piege ref=K23 kp=LOG-103.C1:pointe confiance=oui titre="« On a de la marge »"
Le total est rassurant. Le chef range déjà sa feuille.
--- apres ---
**Un total de journée cache les heures.** Fais une ligne par heure : arrivées, traitées, en attente. La pointe se voit alors d'un coup d'œil.
:::

:::carte ref=K24 kp=LOG-103.C1:pointe titre="Seize heures cinquante"
Une commande tombe. Le chauffeur a déjà mis sa veste.
:::

:::carte ref=K25 kp=LOG-103.C1:pointe titre="Quatorze heures, 360 colis"
Le camion ne t'attendra pas. Qui mets-tu au contrôle ?
:::

:::carte ref=K26 kp=LOG-103.C1:pointe titre="« Je peux le conduire »"
Il est volontaire, et il manque du monde.
:::

:::recap refs=P4,K22/1 kp=LOG-103.C1:pointe titre="Ce qui attend encore"
:::

## Comme en entretien {#S6}

:::carte ref=K27 kp=LOG-103.C1:etapes titre="Une feuille blanche"
La personne en face pose un stylo devant toi et attend.
:::

:::predire ref=K28 kp=LOG-103.C1:goulot titre="Une seule embauche"
La question semble demander un poste. Elle teste une méthode.
--- apres ---
**Cherche où le travail attend avant de dépenser.** Puis annonce la suite : une fois ce poste renforcé, tu regarderas lequel limite à son tour.
:::

:::carte ref=K29 kp=LOG-103.C1:capacite titre="Un nombre pour demain"
On attend un total, et ce qui pourrait le faire mentir.
:::

:::carte ref=K30 kp=LOG-103.C1:pointe titre="La promotion"
Le service commercial vient de prévenir. Il est dix-sept heures.
:::

:::recap refs=K22/2 kp=LOG-103.C1:pointe titre="Avant de partir"
:::
