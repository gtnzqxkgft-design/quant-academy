## Tout expliquer {#S1}

:::mission ref=K01 kp=IA-403.C3:separer retour=S2 titre="Deux vendeurs de méthodes"
Deux consultants, deux présentations. Tu dois signer avec un seul.
--- apres ---
**Une réussite compte si l'échec était possible.** Pour juger une famille de modèles, on compte les résultats qu'elle aurait su reproduire. Si elle les reproduit tous, son zéro erreur ne prouve rien. Sinon, le compte donne une garantie.
:::

:::predire ref=K02 kp=IA-403.C3:dimension titre="Un seul bouton"
Sur le boîtier, un cadran, et rien d'autre.
--- apres ---
**Compter les boutons ne suffit pas.** Un bouton peut être très raide, ou très souple. On compte plutôt les étiquetages que la famille sait produire.
:::

## Toutes les étiquettes {#S2}

:::predire ref=K04 kp=IA-403.C3:separer titre="Un seuil, deux points"
Une règle graduée, un curseur, deux marques.
--- apres ---
**Une famille ne peut pas tout.** Une **famille** est l'ensemble des modèles obtenus en changeant les réglages. Si elle réalise tous les étiquetages d'un groupe de points, on dit qu'elle **sépare** ces points de toutes les façons.
:::

:::exemple ref=K03/3 kp=IA-403.C3:separer pourquoi_apres=1 titre="Ce qui échappe"
Cinq points. La famille réalise 10 étiquetages.
--- etape but="Le total" ---
Deux choix par point : $2^5 = 32$.
--- etape but="Ce qui manque" ---
$32 - 10 = 22$. Ces 22 étiquetages pourraient la démentir : si les données tombent dessus, elle échoue.
:::

:::classer ref=K05 kp=IA-403.C3:separer titre="Une droite y arrive-t-elle ?"
Prends une feuille et trace.
:::

:::estompe ref=K07 kp=IA-403.C3:separer montrer=0 titre="Trois points, huit étiquetages"
**L'idée** : choisir les scores voulus, puis retrouver la droite.
--- etape but="Le premier réglage" ---
Remplace $x$ et $y$ par les coordonnées de A.
--- etape but="Le deuxième" ---
Écris le score en B.
--- etape but="La portée" ---
Le calcul a-t-il utilisé les signes choisis ?
:::

:::carte ref=K06 kp=IA-403.C3:separer titre="Les intervalles, en code"
Le programme essaie tous les débuts et toutes les fins.
:::

:::piege ref=K08 kp=IA-403.C3:separer confiance=oui titre="« Zéro erreur, donc »"
La diapositive affiche un grand zéro.
--- apres ---
Que montre alors une séparation complète ? **Que les données ne pouvaient pas démentir la famille.** C'est une propriété de la famille et des points. Les étiquettes observées n'y jouent aucun rôle.
:::

:::recap refs=P1,K03/1 kp=IA-403.C3:separer titre="Les étiquetages"
:::

## La dimension d'une famille {#S3}

:::predire ref=K10 kp=IA-403.C3:dimension titre="L'étiquetage manquant"
Sept étiquetages sur huit. Lequel manque ?
--- apres ---
La **dimension de Vapnik-Tchervonenkis** est le plus grand nombre de points que la famille sépare de toutes les façons, pour **au moins un** placement. Pour les intervalles, c'est 2.
:::

:::estompe ref=K11 kp=IA-403.C3:dimension montrer=0 titre="Le carré résiste"
**L'idée** : additionner les scores en diagonale.
--- etape but="Une diagonale" ---
Calcule les deux scores, puis leur somme.
--- etape but="L'autre diagonale" ---
Le même calcul, avec C et D.
--- etape but="Le conflit" ---
Quel signe chaque diagonale impose-t-elle ?
:::

:::carte ref=K14 kp=IA-403.C3:dimension lire=prop-droites titre="Une preuve en deux moitiés"
Le carré ne suffit pas : il faut battre tous les groupes de quatre points.
:::

:::manipuler ref=K12 kp=IA-403.C3:dimension modele=fonction famille=exponentielle u0=1 taux=1 x=2 x_min=0 x_max=9 x_pas=1 y_min=0 y_max=520 niveau=128 nom_x="points" nom_y="étiquetages" sans=formule masquer=antecedent titre="128 modèles, pas un de plus"
Ajoute des points. Quand le nombre d'étiquetages atteint-il le nombre de modèles ?
--- apres ---
**La dimension est au plus le logarithme en base 2 du nombre de modèles.** Doubler ce nombre n'ajoute qu'un point à ce plafond. La dimension elle-même peut monter de plus d'un, tant qu'elle reste sous le plafond.
:::

:::exemple ref=K09/3 kp=IA-403.C3:dimension pourquoi_apres=1 titre="Un bouton très souple"
On veut 0, 1, 0, 1 aux points 1, 1/2, 1/4, 1/8.
--- etape but="Le réglage" ---
Les réponses 1 apportent 2 et 8 : $w = 10$.
--- etape but="La vérification" ---
Parties entières : 10, 5, 2, 1. Impaires : la deuxième et la quatrième. Chaque étiquetage a son $w$, et cela marche avec autant de points que l'on veut.
:::

:::carte ref=K13 kp=IA-403.C3:dimension titre="Combien en manque-t-il ?"
Une liste d'étiquetages, avec des doubles.
:::

:::piege ref=K15 kp=IA-403.C3:dimension confiance=oui titre="« Trois points alignés »"
Le contre-exemple est au tableau, et il est exact.
--- apres ---
Et pour montrer que la dimension **ne dépasse pas** 3 ? Là, un exemple ne suffit plus : **tous** les groupes de quatre points doivent échouer.
:::

:::recap refs=P2,K09/1 kp=IA-403.C3:dimension titre="La dimension"
:::

## Compter les étiquetages {#S4}

:::predire ref=K16 kp=IA-403.C3:compter titre="Dix points"
Elle réussit tout sur trois points. Ensuite, elle cale.
--- apres ---
C'est le **lemme de Sauer**. Vapnik et Tchervonenkis l'énoncent en 1968 et publient la preuve en 1971. Sauer et Shelah y arrivent chacun de leur côté en 1972.
:::

:::estompe ref=K18 kp=IA-403.C3:compter montrer=0 titre="Effacer un point"
**L'idée** : compter n points à partir de n − 1.
--- etape but="Les raccourcis" ---
Cache le dernier signe, puis retire les doubles.
--- etape but="Les doubles" ---
Lesquels apparaissaient deux fois ?
--- etape but="La dimension perdue" ---
Le dernier point est libre dans ce groupe.
:::

:::exemple ref=K17/3 kp=IA-403.C3:compter pourquoi_apres=1 titre="Le plafond, à la main"
Dimension 2, neuf points.
--- etape but="Zéro ou un point" ---
$1 + 9 = 10$ choix.
--- etape but="Deux points" ---
$9 \times 8 / 2 = 36$, donc $46$ en tout, sur 512 étiquetages. Les intervalles atteignent exactement ce plafond.
:::

:::carte ref=K20 kp=IA-403.C3:compter lire=prop-sauer titre="Le plafond, en code"
La même somme, pour une dimension quelconque.
:::

:::carte ref=K19 kp=IA-403.C3:compter titre="Cent points, de tête"
Sans calculatrice, à un facteur deux près.
:::

:::piege ref=K21 kp=IA-403.C3:compter confiance=oui titre="« Le lemme donne 15 »"
Le calcul du plafond est juste.
--- apres ---
Un plafond un peu haut gêne-t-il ? **Peu : on en prendra le logarithme.** Entre 14 et 15, l'écart devient minuscule. Entre $n^3$ et $2^n$, il reste immense.
:::

:::recap refs=P3,K17/1 kp=IA-403.C3:compter titre="Le comptage"
:::

## Une borne tirée du comptage {#S5}

:::predire ref=K22 kp=IA-403.C3:borne titre="Zéro partout"
Deux rapports, la même première ligne.
--- apres ---
**La garantie dépend de ce que la famille pouvait inventer.** Une infinité de droites, mais peu d'étiquetages sur n points : c'est ce nombre fini que l'on compte.
:::

:::exemple ref=K23/3 kp=IA-403.C3:borne pourquoi_apres=1 titre="Du compte à la marge"
$L = 50$, et 10 000 exemples.
--- etape but="Sous la racine" ---
$2 \times 50 / 10\,000 = 0{,}01$.
--- etape but="La marge" ---
$\sqrt{0{,}01} = 0{,}1$. L'erreur vraie dépasse l'erreur mesurée d'au plus dix points environ, avant d'ajouter le prix de la confiance.
:::

:::carte ref=K24 kp=IA-403.C3:borne lire=prop-borne titre="La marge complète"
Deux racines : la famille, puis la confiance.
:::

:::classer ref=K25 kp=IA-403.C3:borne titre="Ce qui fait bouger la marge"
Trois changements, un à la fois.
:::

:::piege ref=K26 kp=IA-403.C3:borne confiance=oui titre="« Au plus 118 % »"
Le résultat clignote en rouge.
--- apres ---
Où la règle cesse-t-elle d'aider ? **Dès que le total atteint 1.** Cela arrive déjà avec moins de cinq exemples environ par unité de dimension. Si la dimension atteint le nombre d'exemples, le comptage n'exclut même plus aucun étiquetage. Le modèle peut être bon ou mauvais.
:::

:::recap refs=P4,K23/1 kp=IA-403.C3:borne titre="La marge"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-403.C3:separer titre="« Séparer, c'est-à-dire ? »"
Elle attend une phrase, pas une formule.
--- apres ---
Ajoute un exemple : **« Une droite sépare trois points non alignés, mais pas les quatre coins d'un carré. »** Deux phrases, et la définition est claire.
:::

:::carte ref=K28 kp=IA-403.C3:dimension titre="« Cent paramètres »"
Il a déjà écrit cent au tableau.
:::

:::carte ref=K29 kp=IA-403.C3:compter titre="« Et ce lemme ? »"
La question vient d'un statisticien.
:::

:::predire ref=K30 kp=IA-403.C3:borne titre="« On le jette ? »"
La directrice tient ton rapport.
--- apres ---
Dis aussi à quoi sert la borne : **« Elle m'apprend ce qui compte : la richesse de la famille et le nombre d'exemples. »** Pour le chiffre, un test neuf est plus précis.
:::

:::recap refs=K17/2,K23/2 kp=IA-403.C3:compter titre="Avant de partir"
:::
