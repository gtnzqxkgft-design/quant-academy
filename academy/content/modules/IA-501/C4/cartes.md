## Deux tasses {#S1}

:::mission ref=K01 kp=IA-501.C4:comparer retour=S2 titre="Deux tasses"
Deux tasses fumantes, un carnet, un crayon.
--- apres ---
**On compare mieux que l'on ne note.** Les grands modèles apprennent nos goûts ainsi : deux réponses, un choix, des milliers de fois. De ces choix, on tire un score, puis une direction.
:::

:::predire ref=K02 kp=IA-501.C4:tricher titre="Payé au mot"
Le contrat est signé. Il commence lundi.
--- apres ---
**Un modèle suit sa récompense à la lettre.** Si les juges aiment les réponses longues, il délaie. Tu vas apprendre à le voir, et à corriger la récompense plutôt que le modèle.
:::

## Comparer deux réponses {#S2}

:::exemple ref=K03/3 kp=IA-501.C4:comparer pourquoi_apres=1 titre="De la force à la chance"
A a une force de 9, B une force de 1.
--- etape but="La somme" ---
$9 + 1 = 10$.
--- etape but="La chance de A" ---
$9 / 10 = 0{,}9$. B garde une chance sur dix : les gens ne choisissent pas toujours pareil, et le modèle en tient compte.
:::

:::carte ref=K06 kp=IA-501.C4:comparer lire=def-force titre="Des scores aux chances"
Un score peut être négatif. Une chance, non.
:::

:::carte ref=K04 kp=IA-501.C4:comparer titre="52 accords sur 100"
Deux juges sérieux, bien payés.
:::

:::carte ref=K05 kp=IA-501.C4:comparer titre="La récolte"
Mille paires à juger d'ici vendredi.
:::

:::classer ref=K07 kp=IA-501.C4:comparer titre="Le bon juge"
Trois paires de réponses attendent.
:::

:::manipuler modele=fonction famille=affine ref=K19 kp=IA-501.C4:comparer titre="Une matinée de juge" m=2 p=30 x=10 x_min=0 x_max=140 x_pas=1 y_min=0 y_max=320 nom_x="comparaisons" nom_y="minutes" niveau=240 sans=formule,racines masquer=antecedent
Ajoute des comparaisons. Où finissent les quatre heures ?
--- apres ---
**Une préférence coûte du temps humain.** Mille paires, c'est environ dix matinées. On choisit donc les paires où le modèle hésite : ce sont les plus instructives.
:::

:::piege ref=K08 kp=IA-501.C4:comparer confiance=oui titre="« 90 % préfèrent A »"
Le graphique est écrasant.
--- apres ---
Que fais-tu quand il s'agit de faits ? **Tu donnes aux juges le document source, et le temps de vérifier.** Sinon, ils notent l'assurance.
:::

:::recap refs=P1,K03/1 kp=IA-501.C4:comparer titre="La comparaison"
:::

## Une perte tirée d'un choix {#S3}

:::carte ref=K09 kp=IA-501.C4:perte titre="99 %, et raté"
Il en était certain.
:::

:::exemple ref=K10/3 kp=IA-501.C4:perte figure=surprise pourquoi_apres=1 titre="Apprendre de la surprise"
Il donnait 0,2 à A. A gagne. Le pas vaut 3.
--- etape but="La surprise" ---
$1 - 0{,}2 = 0{,}8$.
--- etape but="La correction" ---
$3 \times 0{,}8 = 2{,}4$. S'il avait donné 0,9, il n'aurait bougé que de 0,3. Il apprend surtout là où il se trompe.
:::

:::estompe ref=K12 kp=IA-501.C4:perte montrer=0 titre="Deux scores, à la main"
**L'idée** : la même règle, un pas après l'autre.
--- etape but="Le départ" ---
Aucune des deux n'est devant.
--- etape but="La correction" ---
L'une monte, l'autre descend.
--- etape but="La suite" ---
Est-il encore aussi surpris ?
:::

:::estompe ref=K11 kp=IA-501.C4:perte montrer=2 titre="La perte, en code"
**L'idée** : une chance, puis un logarithme.
--- etape but="La forme" ---
1 divisé par 1 plus quelque chose.
--- etape but="Le logarithme" ---
Une chance proche de 1 donne une perte proche de 0.
--- etape but="L'exposant" ---
Quel signe, pour que p monte avec d ?
:::

:::carte ref=K13 kp=IA-501.C4:perte titre="Aussi bonnes l'une que l'autre"
Le juge ferme les yeux et choisit.
:::

:::carte ref=K15 kp=IA-501.C4:perte titre="Six réponses, combien de duels ?"
Un tournoi où tout le monde se rencontre une fois.
:::

:::piege ref=K14 kp=IA-501.C4:perte confiance=oui titre="« Presque nulle »"
La courbe touche le bas du graphique.
--- apres ---
Quel est le bon repère ? **La perte d'un deuxième juge humain, sur les mêmes paires.** Un modèle qui fait beaucoup mieux que lui a triché.
:::

:::recap refs=P2,K10/1 kp=IA-501.C4:perte titre="La perte"
:::

## Préférer directement {#S4}

:::exemple ref=K16/3 kp=IA-501.C4:direct pourquoi_apres=1 titre="Avant, après"
A : de 0,1 à 0,5. B : de 0,4 à 0,2.
--- etape but="Chacune par rapport au départ" ---
A est multipliée par 5, B par 0,5.
--- etape but="La marge" ---
$5 / 0{,}5 = 10$. A n'est que 2,5 fois plus probable que B, mais elle partait de loin. C'est ce chemin que l'on récompense.
:::

:::carte ref=K17 kp=IA-501.C4:direct titre="La laisse"
Il court vers ce qui plaît.
:::

:::carte ref=K18 kp=IA-501.C4:direct titre="Courte ou longue ?"
Un seul bouton à régler.
:::

:::carte ref=K20 kp=IA-501.C4:direct titre="La méthode directe"
Une paire à la fois, des milliers de fois.
:::

:::carte ref=K21 kp=IA-501.C4:direct lire=prop-direct titre="La marge, en code"
Quatre nombres entrent, un seul sort.
:::

:::recap refs=P3,K16/1 kp=IA-501.C4:direct titre="La méthode directe"
:::

## Quand il triche {#S5}

:::exemple ref=K23/3 kp=IA-501.C4:tricher pourquoi_apres=1 titre="La règle mesure-t-elle ?"
300 paires. La plus longue gagne 195 fois.
--- etape but="La part" ---
$195 / 300 = 65\,\%$.
--- etape but="Le repère" ---
Sans effet de la longueur, on attendrait 50 %. Peut-être les longues sont-elles vraiment meilleures. Pour le savoir, compare des paires de même longueur.
:::

:::classer ref=K22 kp=IA-501.C4:tricher titre="Ce qu'il devient"
Trois récompenses, trois caractères.
:::

:::carte ref=K24 kp=IA-501.C4:tricher titre="Deux courbes se séparent"
L'une monte encore. L'autre, plus.
:::

:::carte ref=K25 kp=IA-501.C4:tricher titre="Long veut dire bon ?"
Tu n'as jamais demandé cela.
:::

:::piege ref=K26 kp=IA-501.C4:tricher confiance=oui titre="« Un pouce levé »"
Des milliers de pouces, chaque jour, gratuits.
--- apres ---
Qui ne clique jamais ? **La plupart des gens.** Les pouces viennent surtout des très contents et des très fâchés. Tire aussi des réponses au hasard.
:::

:::recap refs=P4,K23/1 kp=IA-501.C4:tricher titre="La triche"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-501.C4:comparer titre="« Pourquoi pas des notes ? »"
Elle a une grille sur dix dans la main.
--- apres ---
Donne aussi la limite : **« Une comparaison dit laquelle est mieux, pas si les deux sont mauvaises. »** On garde donc une case « aucune des deux ».
:::

:::predire ref=K28 kp=IA-501.C4:perte titre="« Et s'il avait raison ? »"
Il t'a tendu le feutre.
--- apres ---
Une formule suffit : **la correction est proportionnelle à $1 - p$.** Elle s'éteint toute seule quand p approche de 1.
:::

:::carte ref=K29 kp=IA-501.C4:direct titre="« DPO ? »"
Trois lettres, et un silence.
:::

:::carte ref=K30 kp=IA-501.C4:tricher titre="« Il ne triche pas ? »"
La question que posent ceux qui l'ont vécu.
:::

:::recap refs=K10/2,K16/2 kp=IA-501.C4:perte titre="Avant de partir"
:::
