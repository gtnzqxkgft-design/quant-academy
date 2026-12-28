## Dedans ou dehors {#S1}

:::mission ref=K01 kp=MATH-108.C4:operations retour=S6 figure=fiche-cuisine titre="La liste de la passagère"
La cuisine d'un train de nuit, deux heures avant le départ. Une passagère ne supporte **ni le gluten, ni le lait** : un mauvais plateau, et il faudra arrêter le train pour elle. La cheffe te tend une liste. « Tout est trié. Vérifie, si tu veux. »
--- apres ---
Dans une phrase courante, « et » et « ou » se confondent vite. Écris les ensembles : ce qu'il faut retirer ici, c'est la réunion, pas la partie commune.
:::

:::predire ref=K02 kp=MATH-108.C4:appartenance titre="Vide la caisse"
Tu commences par la réserve. Une caisse ouverte sur l'étagère ; dedans, des citrons et des sacs fermés. Compte avant de toucher.
--- apres ---
Un sac compte pour **un**, quoi qu'il contienne. Les oranges sont dans un sac ; elles ne sont pas dans la caisse. Un **ensemble** est une caisse de ce genre : on compte ce qu'on en sort, sans ouvrir les sacs.
:::

:::carte ref=K03 kp=MATH-108.C4:appartenance lire=def-ensemble titre="Deux façons de décrire une caisse"
Un ensemble se décrit par sa **liste**, $\{2\,; 5\,; 7\}$, ou par une **condition** : $\{n \in \mathbb{N} : n^2 \leq 30\}$ se lit « les entiers naturels $n$ tels que $n^2 \leq 30$ ». Ce qu'il contient, ce sont ses **éléments**. Ni l'ordre ni les répétitions ne comptent : $\{5\,; 2\,; 2\} = \{2\,; 5\}$.
:::

:::predire ref=K04 kp=MATH-108.C4:appartenance confiance=oui titre="Le 2, ou le sac qui contient le 2"
Tu as déjà vu ces deux signes : $3 \in \mathbb{N}$ et $\mathbb{N} \subset \mathbb{Z}$. Ils se ressemblent, et presque tout le monde les confond. Avant toute explication, repère l'intrus.
--- apres ---
$\{2\}$ est un **sac** qui contient $2$. Dans la caisse, il y a le $2$, pas ce sac. Mais vide le sac : tout ce qui en sort était déjà dans la caisse. $\in$ demande : est-ce posé dedans ? $\subset$ demande : si je le vide, tout est-il déjà dedans ?
:::

:::carte ref=K06 kp=MATH-108.C4:appartenance lire=def-partie figure=caisse titre="Le mot : partie"
$A \subset B$ se lit « $A$ est une **partie** de $B$ », ou « $A$ est **inclus** dans $B$ » : tout élément de $A$ est un élément de $B$. On a le droit d'avoir $A = B$. À toi, avec la caisse de la figure : quelqu'un y a glissé un sac.
:::

:::piege ref=K07 kp=MATH-108.C4:appartenance confiance=oui titre="L'étiquette du carton vide"
L'**ensemble vide**, noté $\varnothing$, n'a aucun élément : c'est un carton où il n'y a rien. Quelqu'un a quand même collé une étiquette dessus.
--- apres ---
Un carton vide tient toutes ses promesses : « tout est sans gluten », « tout est bleu », « tout est déjà dans la réserve ». Cette dernière s'écrit $\varnothing \subset E$. Elle est vraie pour n'importe quel ensemble $E$ : personne ne peut la trahir.
:::

:::recap refs=P1,K05 titre="Avant de ranger, sans regarder"
:::

## Quatre étagères {#S2}

:::classer ref=K08 kp=MATH-108.C4:operations titre="Un plat à la fois"
Deux questions par plat : du gluten ? du lait ? Cela fait quatre étagères. Lis les ingrédients, pas seulement le nom du plat.
--- apres ---
Aucun plat sur deux étagères, aucun plat par terre. Prends n'importe quelle carte et deux étiquettes : tu retomberas sur ces quatre places, et chaque plat n'en a qu'une.
:::

:::carte ref=K09 kp=MATH-108.C4:operations lire=def-operations figure=quatre-regions titre="Un nom pour chaque région"
$A \cap B$ : dans $A$ **et** dans $B$. $A \cup B$ : dans l'un **au moins**. $A \setminus B$, « $A$ privé de $B$ » : dans $A$, pas dans $B$. $E \setminus A$ : tout ce qui, dans $E$, n'est pas dans $A$. C'est le **complémentaire** de $A$.
:::

:::predire ref=K10 kp=MATH-108.C4:operations titre="Compter sans ouvrir la cuisine"
Autre soir, autre carte. Tu n'as plus les plats sous les yeux, seulement quatre nombres. Lance-toi de tête.
--- apres ---
$40 - 15 - 12$ retire **deux fois** les $5$ plats qui contiennent les deux. Place d'abord ces $5$-là : toutes les autres régions suivent.
:::

:::exemple ref=K11 kp=MATH-108.C4:operations pourquoi_apres=2 titre="Le milieu d'abord"
Au wagon-bar, $70$ passagers. $30$ ont pris un café, $20$ un dessert, $12$ les deux. Combien n'ont pris ni l'un ni l'autre ?
--- etape but="Remplir le milieu" ---
Les deux : $12$ passagers.
--- etape but="Vider les deux bords" ---
Café seul : $30 - 12 = 18$. Dessert seul : $20 - 12 = 8$.
--- etape but="Compter ceux qui restent dehors" ---
$70 - (18 + 12 + 8) = 32$.
--- etape but="Contrôler" ---
$18 + 12 + 8 + 32 = 70$ : chaque passager est compté une fois, et une seule.
:::

:::piege ref=K12 kp=MATH-108.C4:operations confiance=oui titre="Rayer onze lignes ?"
Un passager allergique aux noix a choisi le menu végétarien. Un cuisinier pressé refait la carte de tête. Lui fais-tu confiance ?
--- apres ---
$V$ : les plats végétariens. $N$ : les plats aux noix. $V \setminus N$ ne perd que ce qui était dans $V$ : on retire le nombre d'éléments de $V \cap N$, pas celui de $N$. « Privé de » n'est pas « moins ».
:::

:::predire ref=K13 kp=MATH-108.C4:operations titre="Deux étiquettes presque pareilles"
Retour à la passagère. La cheffe colle son étiquette, la diététicienne colle la sienne. Suis les plats un par un, sans te fier à la musique des mots.
--- apres ---
Deux phrases qui sonnent pareil, deux listes différentes. Pour séparer deux listes, **un** plat suffit. Ta première réponse tient-elle toujours ? Tu la reverras à la fin.
:::

:::carte ref=K14 kp=MATH-108.C4:operations lire=prop-de-morgan figure=deux-complements titre="Deux lois, un échange"
Ni dans $A$, ni dans $B$ :
$$E \setminus (A \cup B) = (E \setminus A) \cap (E \setminus B).$$
Pas dans les deux à la fois :
$$E \setminus (A \cap B) = (E \setminus A) \cup (E \setminus B).$$
Ce sont les **lois de De Morgan**. Le complémentaire échange $\cup$ et $\cap$, comme « non » échange « ou » et « et ».
:::

:::pont ref=K15 kp=MATH-108.C4:operations domaine=finance titre="Quatre-vingt-dix entreprises, vraiment ?"
Un **fonds** est un panier d'entreprises que beaucoup d'épargnants achètent ensemble. Pour ne pas tout miser sur les mêmes, une épargnante en achète deux, puis additionne : « me voilà avec quatre-vingt-dix entreprises ».
--- apres ---
$28$ entreprises comptées deux fois : elle a moins de variété qu'elle ne le croit. Avant d'empiler deux paniers, un gérant regarde leur **intersection**.
:::

:::recap refs=P2,K03/2 titre="Deux comptages, sans regarder"
:::

## Suivre un élément {#S3}

:::manipuler modele=fonction famille=trinome a=1 b=0 c=0 niveau=1 niveau_min=1 niveau_max=16 niveau_pas=1 x_min=-3 x_max=2 y_min=0 y_max=16 sans=racines,delta,sommet ref=K16 kp=MATH-108.C4:inclusion titre="Jusqu'où monter la ligne ?"
La courbe montre $x^2$ pour tous les $x$ de $F = [-3\,; 2]$. La ligne horizontale est à la hauteur $k$ : c'est le réglage « niveau ». Monte-la jusqu'à ce que la courbe ne la dépasse plus **nulle part**.
--- apres ---
À $k = 4$, le côté droit est bon, mais $-3$ trahit encore. Pour **casser** une inclusion, un seul élément suffit. Pour la **prouver**, il faut les tenir tous.
:::

:::carte ref=K18 kp=MATH-108.C4:inclusion lire=prop-inclusion titre="La méthode : suivre un inconnu"
Pour prouver $A \subset B$, on prend **un** élément de $A$ sans rien savoir d'autre sur lui, « soit $x \in A$ », et on le suit jusqu'à « donc $x \in B$ ». Comme il est quelconque, il parle pour tous. Première filature : les multiples de $6$ sont-ils tous pairs ?
:::

:::estompe ref=K19 kp=MATH-108.C4:inclusion montrer=1 titre="Le lait et le fromage"
Tous les plats au fromage contiennent du lait. La diététicienne en tire une autre règle sans passer en cuisine : « les plats sans lait sont sans fromage ». En lettres : si $A \subset B$, alors $E \setminus B \subset E \setminus A$.
--- etape but="Prendre un élément du premier ensemble" ---
Soit $x \in E \setminus B$ : $x$ est dans $E$, et pas dans $B$.
--- etape but="Montrer qu'il n'est pas dans A" ---
Si $x$ était dans $A$, il serait dans $B$, puisque $A \subset B$. Impossible. Donc $x \notin A$.
--- etape but="Conclure" ---
$x \in E$ et $x \notin A$ : $x \in E \setminus A$. Donc $E \setminus B \subset E \setminus A$. Le complémentaire **retourne** l'inclusion.
:::

:::pont ref=K21 kp=MATH-108.C4:operations domaine=physique figure=encoche titre="L'encoche"
Pour dessiner une pièce à imprimer en 3D, beaucoup de logiciels partent de trois gestes : réunir, croiser, retirer. Ici, les éléments sont les **points** d'une plaque. Un outil carré mord sur son bord.
--- apres ---
On retire $P \cap T$, pas $T$ tout entier. C'est l'erreur de la carte végétarienne, en acier : « privé de » n'enlève que ce qui était là.
:::

## Deux flèches pour une égalité {#S4}

:::predire ref=K22 kp=MATH-108.C4:double-inclusion confiance=oui titre="Par quatre, par six"
Avant de commander des chariots de $24$, la cheffe essaie deux rangements plus petits. Les deux tombent juste. « Alors c'est un multiple de $24$. » L'arrêtes-tu ?
--- apres ---
En multipliant $4$ par $6$, la cheffe compte deux fois leur facteur commun, $2$. « Multiple de $4$ et de $6$ » et « multiple de $24$ » ne décrivent pas les mêmes nombres. Quelle est alors la bonne description ?
:::

:::python kp=MATH-108.C4:double-inclusion titre="Laisse la machine faire la liste"
```python
# range(1, 41) : de 1 à 40
# n % 4 : reste de n par 4
E = {n for n in range(1, 41)
     if n % 4 == 0
     and n % 6 == 0}
# sorted : du plus petit au
# plus grand
print(sorted(E))
```
```sortie
[12, 24, 36]
```
--- apres ---
Python décrit un ensemble comme toi : des accolades, une condition. La liste fait penser aux multiples de $12$. Mais elle s'arrête à $40$ : c'est un indice, pas une preuve.
:::

:::carte ref=K23 kp=MATH-108.C4:double-inclusion lire=def-double-inclusion titre="Le mot : double inclusion"
$A = B$ veut dire : les mêmes éléments, exactement. On le prouve en **deux** fois : $A \subset B$ (rien de trop dans $A$), puis $B \subset A$ (rien d'oublié). Pour chaque paire, essaie les deux flèches.
:::

:::estompe ref=K24 kp=MATH-108.C4:double-inclusion montrer=1 titre="Par deux, par trois"
« Multiple de $2$ et de $3$ » et « multiple de $6$ » : la même liste, cette fois ? Un sens est facile : $6k = 2 \times 3k = 3 \times 2k$. L'autre résiste.
--- etape but="Traduire l'hypothèse" ---
Soit $n$ un multiple de $2$ et de $3$. Il existe des entiers $a$ et $b$ tels que $n = 2a$ et $n = 3b$.
--- etape but="Fabriquer un 6" ---
$3n = 6a$ et $2n = 6b$. Donc $n = 3n - 2n = 6a - 6b = 6(a - b)$.
--- etape but="Conclure" ---
Or $a - b$ est un entier : $n$ est un multiple de $6$. Les deux flèches tiennent, donc les deux ensembles sont égaux.
:::

:::piege ref=K25 kp=MATH-108.C4:double-inclusion confiance=oui titre="Une flèche sur deux"
Une copie bien propre. Tous ses calculs sont justes. Sa dernière ligne, elle, va trop vite.
--- apres ---
La copie a prouvé $C \subset D$ : rien de trop dans $C$. Elle n'a jamais regardé l'autre flèche. Or $3$, $6$ et $7$ sont dans $D$, et aucun n'est un carré.
:::

:::carte ref=K26 kp=MATH-108.C4:double-inclusion titre="« Ni l'un ni l'autre », comme dans un livre"
La liste de la diététicienne s'écrit de deux façons : $E \setminus (A \cup B)$ et $(E \setminus A) \cap (E \setminus B)$. Sont-elles **toujours** égales, dans toutes les cuisines du monde ? Première flèche : suis un élément de gauche à droite.
:::

:::travail duree=12 titre="L'autre flèche"
Sur papier, au stylo. À prouver : $(E \setminus A) \cap (E \setminus B) \subset E \setminus (A \cup B)$. Tu pars d'un élément qui n'est ni dans $A$, ni dans $B$. Cherche comment refuser qu'il soit dans $A \cup B$. Range la copie dans ton carnet de preuves.
--- grille ---
- La première ligne présente la lettre : « Soit $x$ un élément de… ».
- Une ligne explique pourquoi $x$ n'est pas dans $A \cup B$, et elle utilise les deux informations.
- Chaque ligne vient d'une ligne d'avant, ou de la définition de $\cup$, $\cap$ ou $\setminus$.
- Aucun exemple chiffré ne tient lieu de preuve.
- La dernière ligne redit l'inclusion à prouver.
--- apres ---
Garde ta feuille sous les yeux : la carte suivante te laisse la comparer.
:::

:::estompe ref=K27 kp=MATH-108.C4:double-inclusion montrer=2 titre="Une copie possible"
Compare avec ta feuille, ligne par ligne. Une autre copie peut être juste. Il manque ici la ligne délicate.
--- etape but="Prendre un élément" ---
Soit $x \in (E \setminus A) \cap (E \setminus B)$.
--- etape but="Traduire" ---
$x$ est dans $E$, $x \notin A$ et $x \notin B$.
--- etape but="Refuser la réunion" ---
Si $x$ était dans $A \cup B$, il serait dans $A$ ou dans $B$. Ni l'un ni l'autre n'est possible : $x \notin A \cup B$.
--- etape but="Conclure" ---
Donc $x \in E \setminus (A \cup B)$. Avec la première flèche, les deux ensembles sont égaux.
:::

:::recap refs=P3,P4,K20 titre="Trois filatures, sans regarder"
:::

## Fabriquer des ensembles neufs {#S5}

:::predire ref=K28 kp=MATH-108.C4:couples titre="Les plateaux fantômes"
Un stagiaire recopie les réservations. Pour aller vite, il tient **deux** listes séparées : les voitures d'un côté, les places de l'autre. La cuisine s'en sert telle quelle.
--- apres ---
Six plateaux pour trois passagers. Les deux listes ont perdu l'essentiel : **qui va avec qui**. Deux tables d'une base de données, mal reliées, fabriquent les mêmes lignes fantômes.
:::

:::carte ref=K29 kp=MATH-108.C4:couples lire=def-produit figure=quadrillage titre="Le mot : produit cartésien"
$(1\,; 4)$ est un **couple** : l'ordre compte, $(1\,; 4) \neq (4\,; 1)$. $E \times F$ réunit **tous** les couples $(x\,; y)$ avec $x \in E$ et $y \in F$ : toute la grille. Les réservations, en noir, n'en sont qu'une partie, et cette partie n'est pas un produit.
:::

:::predire ref=K30 kp=MATH-108.C4:parties titre="La salade du wagon-bar"
Au comptoir, le client compose sa salade, ou la prend nature. Donne un nombre tout de suite. Vérifie ensuite avec une liste, sur ton brouillon.
--- apres ---
Chaque salade est une **partie** de l'ensemble des ingrédients : on en prend certains, on laisse les autres. La salade nature en est une aussi, et la plus facile à oublier : c'est l'ensemble vide.
:::

:::carte ref=K31 kp=MATH-108.C4:parties lire=def-parties titre="Le mot : ensemble des parties"
$\mathcal{P}(E)$ est l'ensemble de **toutes** les parties de $E$. Ses éléments sont donc des ensembles : une caisse pleine de sacs. $A \in \mathcal{P}(E)$ veut dire $A \subset E$. $\varnothing$ et $E$ y sont toujours.
:::

:::manipuler modele=fonction famille=exponentielle u0=1 taux=1 x=0 x_min=0 x_max=10 x_pas=1 lettre=n niveau=500 masquer=antecedent sans=formule nom_x=ingrédients nom_y=salades ref=K32 kp=MATH-108.C4:parties titre="Plus de cinq cents salades"
L'affiche du wagon-bar promettra « plus de $500$ salades différentes ». La ligne horizontale est à $500$. Ajoute les ingrédients un par un et surveille le nombre de salades.
--- apres ---
$256$, puis $512$ : un ingrédient de plus **double** la liste. Avec dix, on dépasse mille. Reste à dire pourquoi.
:::

:::estompe ref=K33 kp=MATH-108.C4:parties montrer=0 titre="Pourquoi cela double : la preuve"
**L'idée** : ajouter un ingrédient, l'anchois, à une carte de salades déjà écrite. C'est une récurrence : un départ, puis une marche.
--- etape but="Le départ : aucun ingrédient" ---
$\varnothing$ a une seule partie, lui-même : $1 = 2^0$.
--- etape but="La marche : un ingrédient de plus" ---
Les salades sans anchois sont les $m$ anciennes. Celles avec anchois sont les mêmes, plus l'anchois : encore $m$. En tout, $2m$.
--- etape but="Conclure" ---
Si $n$ ingrédients donnent $2^n$ salades, $n + 1$ en donnent $2 \times 2^n = 2^{n+1}$. Un ensemble à $n$ éléments a $2^n$ parties.
:::

:::pont ref=K34 kp=MATH-108.C4:parties domaine=info titre="Trois droits, un chiffre"
Sous Linux, on peut avoir trois droits sur un fichier : le lire, l'écrire, l'exécuter. Un jeu de droits est une **partie** de ces trois-là. La machine le range dans **un seul chiffre**, et le retrouve sans hésiter. Comment fait-elle ?
--- apres ---
Huit parties, huit chiffres de $0$ à $7$, sans confusion possible. Dans la commande `chmod 640`, chaque chiffre est un ensemble : les droits du propriétaire, ceux de son groupe, ceux des autres.
:::

:::recap refs=P5,K17,K10/2 titre="Avant le départ, sans regarder"
:::

## Comme un quant {#S6}

:::carte ref=K35 kp=MATH-108.C4:operations titre="À toi : trois produits, cent clients"
La directrice d'une agence veut un plancher, tout de suite. Personne ne connaît les recoupements. Il y a pourtant une réponse certaine.
:::

:::carte ref=K36 kp=MATH-108.C4:operations titre="À toi : déplacer les parenthèses"
$10 - (3 - 2)$ et $(10 - 3) - 2$ ne donnent pas la même chose. Et quand on retire des ensembles ?
:::

:::carte ref=K37 kp=MATH-108.C4:double-inclusion confiance=oui titre="À toi : simplifier par A"
De $2 + b = 2 + c$, on déduit $b = c$. Une copie fait la même chose avec une réunion. Quatre lignes, une de trop.
:::

:::carte ref=K38 kp=MATH-108.C4:couples titre="À toi : l'un dans l'autre"
On choisit deux ensembles, l'un dans l'autre. Écrire toutes les façons prendrait la nuit. La réponse tient pourtant en une ligne, à condition de ne pas regarder les ensembles.
:::

:::carte ref=K39 kp=MATH-108.C4:parties titre="À toi : pair ou impair ?"
Un ensemble à $10$ éléments a $1\,024$ parties. Certaines ont un nombre **pair** d'éléments, les autres un nombre impair. Commence petit, puis cherche un geste qui échange les deux camps.
:::
