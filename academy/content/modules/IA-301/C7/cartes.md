## Deux villages {#S1}

:::mission ref=K01 kp=IA-301.C7:marge retour=S2 titre="Deux villages"
Dix routes possibles. Une seule vieillira bien.
--- apres ---
**La meilleure frontière est celle qui laisse le plus de place des deux côtés.** Un point nouveau, un peu décalé, tombera quand même du bon côté. C'est l'idée de la machine à vecteurs de support.
:::

:::predire ref=K02 kp=IA-301.C7:noyau titre="Trop peu, ou trop"
Les malades sont aux deux bouts, les guéris au milieu.
--- apres ---
**Parfois, il suffit de regarder les données autrement.** Avec la bonne colonne, une frontière droite suffit de nouveau.
:::

## La rue la plus large {#S2}

:::exemple ref=K03/3 kp=IA-301.C7:marge figure=rue pourquoi_apres=1 titre="La largeur"
w = (1,2 ; 1,6).
--- etape but="La longueur de w" ---
$\sqrt{1{,}44 + 2{,}56} = 2$.
--- etape but="La largeur" ---
$2 / 2 = 1$. Des poids petits donnent une rue large. Élargir la rue, c'est donc encore une façon de freiner les poids.
:::

:::carte ref=K04 kp=IA-301.C7:marge titre="La maison du fond"
Elle est loin, elle ne gêne personne.
:::

:::carte ref=K05 kp=IA-301.C7:marge titre="À quelle distance ?"
Un point, une droite, un angle droit.
:::

:::estompe ref=K06 kp=IA-301.C7:marge montrer=0 titre="Quatre points sur une ligne"
**L'idée** : seuls comptent les deux points qui se font face.
--- etape but="Le seuil" ---
Au milieu du vide.
--- etape but="La largeur" ---
D'un bord à l'autre.
--- etape but="Qui la tient ?" ---
Lesquels touchent la rue ?
:::

:::piege ref=K07 kp=IA-301.C7:marge confiance=oui titre="« Mille exemples faciles »"
Ils sont gratuits, déjà étiquetés, et très nets.
--- apres ---
Quels exemples faut-il faire étiqueter, alors ? **Ceux où le modèle hésite.** Un humain passe une heure sur eux, et le modèle apprend enfin quelque chose.
:::

:::recap refs=P1,K03/1 kp=IA-301.C7:marge titre="La marge"
:::

## Tolérer des erreurs {#S3}

:::exemple ref=K08/3 kp=IA-301.C7:charniere pourquoi_apres=1 titre="Ce qui manque"
Bon côté, score 0,8.
--- etape but="L'exigence" ---
On demande au moins 1.
--- etape but="La perte" ---
$1 - 0{,}8 = 0{,}2$. Être du bon côté ne suffit pas : il faut une marge de sécurité. Au-dessus de 1, la perte reste à zéro.
:::

:::classer ref=K09 kp=IA-301.C7:charniere titre="Trois scores"
Au-dessus de 1, entre 0 et 1, ou négatif ?
:::

:::manipuler modele=fonction famille=affine ref=K10 kp=IA-301.C7:charniere titre="Là où elle s'éteint" m=-1 p=1 x=-1 x_min=-2 x_max=3 x_pas=0.25 y_min=-2 y_max=3 nom_x="score" nom_y="ce qui manque" nom_zero="plus rien" sans=formule masquer=racines
Fais monter le score. À quel moment ne manque-t-il plus rien ?
--- apres ---
Ensuite, la perte reste à zéro : **on ne donne pas de bonus à un exemple déjà bien rangé.**
:::

:::carte ref=K11 kp=IA-301.C7:charniere lire=def-charniere titre="Additionner les pertes"
Trois exemples, puis deux. Attention au signe.
:::

:::carte ref=K12 kp=IA-301.C7:charniere titre="Le prix d'une erreur"
Un point rouge est tombé chez les bleus.
:::

:::piege ref=K13 kp=IA-301.C7:charniere confiance=oui titre="« Aucune erreur »"
Tout est à sa place, jusqu'au dernier point.
--- apres ---
Comment choisir C ? **De dix en dix, en validation croisée** : 0,1, puis 1, puis 10. Comme pour un frein, mais à l'envers.
:::

:::recap refs=P2,K08/1 kp=IA-301.C7:charniere titre="Les erreurs"
:::

## Courber la frontière {#S4}

:::exemple ref=K14/3 kp=IA-301.C7:noyau figure=parabole pourquoi_apres=1 titre="Comparer deux points"
(3 ; 1) et (1 ; 2).
--- etape but="Le produit scalaire" ---
$3 \times 1 + 1 \times 2 = 5$.
--- etape but="Le carré" ---
$5^2 = 25$. Ce simple carré revient à travailler avec de nouvelles colonnes, faites de produits. C'est ainsi que l'on soulève les points pour les séparer.
:::

:::estompe ref=K15 kp=IA-301.C7:noyau montrer=0 titre="Le même nombre ?"
**L'idée** : comparer le long chemin et le raccourci.
--- etape but="La première colonne" ---
Deux carrés à multiplier.
--- etape but="Le total" ---
Trois morceaux à additionner.
--- etape but="Le gain" ---
Combien d'opérations le raccourci évite-t-il ?
:::

:::carte ref=K16 kp=IA-301.C7:noyau titre="Une ressemblance"
Un pour les jumeaux, zéro pour les inconnus.
:::

:::carte ref=K17 kp=IA-301.C7:noyau titre="Un point nouveau"
Il arrive. Qui interroge-t-on ?
:::

:::carte ref=K18 kp=IA-301.C7:noyau titre="Chacun sur son île"
Le réglage g, poussé à fond.
:::

:::piege ref=K19 kp=IA-301.C7:noyau confiance=oui titre="« De l'information en plus »"
Trois colonnes au départ, des milliers à l'arrivée.
--- apres ---
Comment savoir s'il aide ? **Essaie d'abord sans.** S'il ne gagne rien en validation, garde la frontière droite : elle est plus rapide et plus claire.
:::

:::recap refs=P3,K14/1 kp=IA-301.C7:noyau titre="Le noyau"
:::

## S'en servir {#S5}

:::exemple ref=K20/3 kp=IA-301.C7:usage pourquoi_apres=1 titre="Six étiquettes"
Chat, chien, oiseau… six en tout.
--- etape but="Les duels" ---
Chacune affronte les cinq autres : $6 \times 5 = 30$.
--- etape but="Sans compter deux fois" ---
$30 / 2 = 15$ machines. Elles votent, et l'étiquette qui gagne le plus de duels l'emporte.
:::

:::classer ref=K21 kp=IA-301.C7:usage titre="Droite, courbe, ou autre ?"
Compte les exemples et les colonnes.
:::

:::carte ref=K22 kp=IA-301.C7:usage titre="Le tableau des comparaisons"
Tout le monde contre tout le monde.
:::

:::carte ref=K23 kp=IA-301.C7:usage titre="Qui est dans la rue ?"
Quatre scores, deux hésitations.
:::

:::carte ref=K24 kp=IA-301.C7:usage titre="Euros et années"
Un arbre s'en moquait. Et cette machine ?
:::

:::carte ref=K25 kp=IA-301.C7:usage titre="« Sûr à 92 % »"
Un score, ce n'est pas encore une promesse.
:::

:::piege ref=K26 kp=IA-301.C7:usage confiance=oui titre="« Beaucoup de preuves »"
Neuf cents sur mille. Le nombre est rond et gros.
--- apres ---
Que vérifier d'abord ? **C, puis g.** Un C trop petit remplit la rue. Un g trop grand isole chaque exemple.
:::

:::recap refs=P4,K20/1 kp=IA-301.C7:usage titre="L'usage"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-301.C7:marge titre="« La marge ? »"
Une image simple vaut mieux qu'une formule.
--- apres ---
Et si l'on te demande la formule : **« Elle vaut deux, divisé par la longueur de w. Je minimise donc cette longueur. »**
:::

:::predire ref=K28 kp=IA-301.C7:charniere titre="« Et C ? »"
Un bouton, deux souhaits.
--- apres ---
Termine par la méthode : **« Je le choisis en validation croisée, de dix en dix. »**
:::

:::carte ref=K29 kp=IA-301.C7:noyau titre="« L'astuce ? »"
Le mot fait peur. L'idée est courte.
:::

:::carte ref=K30 kp=IA-301.C7:usage titre="« Quand la choisir ? »"
Un terrain, une raison, une limite.
:::

:::recap refs=K20/2,K08/2 kp=IA-301.C7:marge titre="Avant de partir"
:::
