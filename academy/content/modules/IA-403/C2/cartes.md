## Mille candidats {#S1}

:::mission ref=K01 kp=IA-403.C2:taille retour=S3 titre="La commande de photos"
Tu cherches un modèle qui repère les colis abîmés. Chaque photo étiquetée coûte 2 €.
--- apres ---
**Le nombre de modèles entre dans un logarithme.** Mille candidats coûtent environ 4 240 € de photos, contre 1 476 € pour un seul. Avec 738 photos, cette formule ne garantit plus la même promesse pour mille modèles : l'un d'eux peut avoir une note flatteuse par chance.
:::

:::predire ref=K02 kp=IA-403.C2:union titre="Le sans-faute"
Mille copies sur la table. Tu cherches la meilleure.
--- apres ---
**Plus on compare, plus la chance a d'occasions.** Une note se lit avec le nombre de candidats. Un modèle choisi parmi mille est dans la même situation que cette copie.
:::

## D'un modèle à plusieurs {#S2}

:::predire ref=K04 kp=IA-403.C2:union titre="Deux pannes"
Tu prépares une livraison. Deux machines peuvent tomber en panne.
--- apres ---
**La somme est un plafond.** Elle est atteinte quand les pannes s'excluent. Elle reste valable quand elles sont liées, même si tu ne sais pas comment. On l'appelle la borne de l'union.
:::

:::exemple ref=K03/3 kp=IA-403.C2:union pourquoi_apres=1 titre="Soixante-dix modèles"
Chacun a au plus 0,1 % de risque d'être mal noté.
--- etape but="Le pire cas" ---
Les notes trompent chacune sur des jeux d'exemples différents : rien ne se recouvre.
--- etape but="La somme" ---
$70 \times 0{,}1 = 7$. Au plus 7 % de risque qu'une note au moins trompe. Les 93 % restants couvrent les 70 modèles à la fois.
:::

:::estompe ref=K05 kp=IA-403.C2:union montrer=0 titre="Pourquoi la somme suffit"
**L'idée** : compter des jeux d'exemples, un par un.
--- etape but="La somme" ---
Sans se demander s'il y a des jeux communs.
--- etape but="Le vrai compte" ---
Chaque jeu compte une fois.
--- etape but="Le cas exact" ---
D'où vient la différence ?
:::

:::carte ref=K06 kp=IA-403.C2:union lire=prop-union titre="La borne, en code"
Le risque d'un modèle est déjà calculé.
:::

:::classer ref=K07 kp=IA-403.C2:union titre="Vraie, ou utile ?"
Trois familles de modèles, trois situations.
:::

:::piege ref=K08 kp=IA-403.C2:union confiance=oui titre="« Toutes à 95 % »"
Un tableau de vingt notes, une seule phrase en bas.
--- apres ---
Comment garder 95 % pour l'ensemble ? **On partage le risque** : $5\,\% / 20 = 0{,}25\,\%$ par modèle. Chaque note doit donc être plus sûre, ce qui demande des exemples en plus.
:::

:::recap refs=P1,K03/1 kp=IA-403.C2:union titre="La somme des risques"
:::

## Le nombre d'exemples {#S3}

:::predire ref=K09 kp=IA-403.C2:taille titre="Deux fois plus précis"
Ton client trouve la marge trop large.
--- apres ---
**Dans cette formule, la marge est au carré.** De 5 points à 1 point : 25 fois plus d'exemples. Une exception : la famille contient un modèle sans erreur, et tu en gardes un à zéro erreur mesurée. Viser une vraie erreur deux fois plus petite demande alors deux fois plus d'exemples, pas quatre.
:::

:::estompe ref=K11 kp=IA-403.C2:taille montrer=0 titre="Isoler n"
**L'idée** : γ (gamma) est la marge, δ (delta) le risque total. On défait l'inégalité, couche par couche.
--- etape but="Isoler l'exponentielle" ---
Divise par tout ce qui la multiplie.
--- etape but="Descendre l'exposant" ---
Le logarithme garde le sens. C'est en multipliant ensuite par $-1$ que l'on change les signes, donc le sens.
--- etape but="Conclure" ---
Un nombre entier d'exemples.
:::

:::exemple ref=K10/3 kp=IA-403.C2:taille pourquoi_apres=1 titre="La formule"
Le logarithme vaut 9, la marge 0,03.
--- etape but="Le bas" ---
$2 \times 0{,}03^2 = 0{,}0018$.
--- etape but="La division" ---
$9 / 0{,}0018 = 5000$ exemples. C'est une taille suffisante : avec elle, toutes les notes sont fiables ensemble, sauf avec un risque δ.
:::

:::carte ref=K12 kp=IA-403.C2:taille lire=prop-taille titre="La taille, en code"
Trois nombres entrent, un nombre d'exemples sort.
:::

:::manipuler modele=fonction famille=affine ref=K13 kp=IA-403.C2:taille titre="Doubler la famille" m=140 p=740 x=1 x_min=0 x_max=10 x_pas=1 y_min=0 y_max=2200 nom_x="doublements" nom_y="exemples" niveau=1440 sans=formule,racines masquer=antecedent
Ajoute des doublements. Où s'arrête ton stock d'exemples ?
--- apres ---
**Chaque doublement coûte le même prix.** Passer de 1 à 2 modèles, ou de 500 à 1 000, demande le même supplément.
:::

:::carte ref=K14 kp=IA-403.C2:taille titre="Un million, de tête"
Pas de calculatrice. Regarde ce qui s'ajoute.
:::

:::recap refs=P2,K10/1 kp=IA-403.C2:taille titre="La taille suffisante"
:::

## Ce que vaut le modèle choisi {#S4}

:::predire ref=K15 kp=IA-403.C2:choisir titre="Un point d'avance"
Deux finalistes. Un seul sera mis en service.
--- apres ---
**Une note choisit, elle ne prouve pas.** Tant que l'avance est plus petite que deux marges, l'ordre réel peut être l'inverse de l'ordre mesuré.
:::

:::estompe ref=K17 kp=IA-403.C2:choisir montrer=0 titre="Du meilleur au choisi"
**L'idée** : relier deux vraies erreurs en passant par les notes.
--- etape but="La note du meilleur" ---
Elle a pu être sévère.
--- etape but="Le choix" ---
On garde la plus petite note.
--- etape but="La vérité du choisi" ---
Sa note a pu être gentille.
:::

:::exemple ref=K16/3 kp=IA-403.C2:choisir pourquoi_apres=1 titre="Deux marges"
Le meilleur a 5 % d'erreur. Marge : 4 points.
--- etape but="Le meilleur, noté trop sévèrement" ---
$5 + 4 = 9$ : sa note, au pire.
--- etape but="Le choisi, noté trop gentiment" ---
Sa note est de 9 au plus, donc sa vraie erreur est de $9 + 4 = 13$ % au plus. On n'a pas eu besoin de connaître le meilleur.
:::

:::carte ref=K18 kp=IA-403.C2:choisir titre="Le regret, en code"
Ici, exceptionnellement, tu connais les vraies erreurs.
:::

:::carte ref=K19 kp=IA-403.C2:choisir titre="Trois mots de 1984"
L'expression vient d'un article de Leslie Valiant, prix Turing 2010.
:::

:::piege ref=K20 kp=IA-403.C2:choisir confiance=oui titre="« Le meilleur modèle »"
La phrase est en gras, dans une présentation.
--- apres ---
Et si toute la famille est mauvaise ? **La promesse reste vraie, et le modèle reste mauvais.** Elle compare au meilleur de la famille, pas au meilleur imaginable.
:::

:::recap refs=P3,K16/1 kp=IA-403.C2:choisir titre="Le modèle choisi"
:::

## Quand la formule se tait {#S5}

:::predire ref=K21 kp=IA-403.C2:limites titre="Un seul bouton"
« Refuser le colis si le score dépasse le seuil. »
--- apres ---
**Avec k infini, la formule ne donne plus de nombre.** Une issue : dans un ordinateur, le seuil est écrit sur un nombre fini de bits. La famille redevient finie, mais elle est très grande.
:::

:::exemple ref=K22/3 kp=IA-403.C2:limites pourquoi_apres=1 titre="Compter les bits"
Dix réglages de 32 bits. Un doublement coûte environ 35 exemples.
--- etape but="Le nombre de bits" ---
$10 \times 32 = 320$ bits, donc 320 doublements.
--- etape but="Les exemples" ---
$320 \times 35 = 11\,200$, en plus du premier modèle (environ 185 pour un risque de 5 %). Pour $2^{320}$ modèles, un peu plus de 11 000 exemples suffisent.
:::

:::carte ref=K23 kp=IA-403.C2:limites titre="Un million de réglages"
Même calcul, à une autre échelle.
:::

:::carte ref=K24 kp=IA-403.C2:limites titre="Le bon ordre"
Une étape mal placée, et la promesse tombe.
:::

:::carte ref=K25 kp=IA-403.C2:limites titre="Le veinard, en code"
Aucun de ces modèles ne sait quoi que ce soit.
:::

:::piege ref=K26 kp=IA-403.C2:limites confiance=oui titre="« k = 21 »"
Le 21e modèle a la meilleure note des vingt et un.
--- apres ---
En 2015, Cynthia Dwork et cinq collègues le rappellent : les garanties usuelles supposent une analyse fixée avant de voir les données. **Le plus simple : garder des exemples neufs pour juger le 21e.**
:::

:::recap refs=P4,K22/1 kp=IA-403.C2:limites titre="Les limites"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-403.C2:union titre="« Ils se ressemblent tous »"
Elle a vu que tes modèles ne diffèrent que d'un réglage.
--- apres ---
Raisonne par le comptage, puis dis-le : **« Un jeu commun est compté deux fois, donc la somme est trop grande, pas trop petite. »**
:::

:::predire ref=K28 kp=IA-403.C2:taille titre="« Pourquoi un logarithme ? »"
Il attend une raison, pas la formule.
--- apres ---
Un repère chiffré aide : **« Avec 5 points de marge et 5 % de risque, un modèle demande 738 exemples, mille en demandent 2 120. »**
:::

:::carte ref=K29 kp=IA-403.C2:choisir titre="« Pourquoi deux ? »"
Un tableau blanc, deux modèles dessinés.
:::

:::carte ref=K30 kp=IA-403.C2:limites titre="« On abandonne ? »"
Le directeur a lu ton calcul, et il s'inquiète.
:::

:::recap refs=K10/2,K16/2 kp=IA-403.C2:taille titre="Avant de partir"
:::
