## Partir de ce qu'on a {#S1}

:::mission ref=K01 kp=MATH-108.C2:absurde retour=S5 titre="Dix mille euros pour une fraction"
Tu es juré dans une revue qui paie des preuves. Deux carnets sur la table. Le rouge a mesuré une feuille A4, $297$ mm sur $210$ : il propose $\dfrac{99}{70}$, dont le carré vaut environ $2{,}0002$. Le bleu propose $\dfrac{1393}{985}$ : au carré, environ $1{,}999\,999$. « Je signe un chèque ? », demande la rédactrice en chef.
--- apres ---
Des milliards d'essais ne prouvent pas qu'une chose n'existe pas. Suppose qu'elle existe, puis cherche la contradiction : quelques lignes suffisent là où la machine ne finirait jamais.
:::

:::predire ref=K02 kp=MATH-108.C2:directe titre="Le tour du carnet vert"
Première copie de la pile. Pas de théorème : un tour, à faire de tête, avec le nombre que tu veux. Le carnet vert a écrit le résultat d'avance, au dos de la feuille.
--- apres ---
Une lettre parle pour **tous** les nombres à la fois. Mille essais n'auraient parlé que de mille nombres. C'est la première façon de prouver.
:::

:::carte ref=K03 kp=MATH-108.C2:directe figure=jetons titre="Deux tas impairs"
Le carnet jaune affirme : « la somme de deux nombres impairs est paire ». Il l'a vérifié sur mille couples. Le jury n'en veut pas : il veut la **raison**. Elle est dans ces jetons.
:::

:::carte ref=K04 kp=MATH-108.C2:directe lire=def-directe titre="Le mot : preuve directe"
On part de l'**hypothèse**, on la traduit avec une **définition**, on **calcule**, on arrive à la **conclusion**. Un nombre pair s'écrit $2k$, un impair $2k + 1$, avec $k$ entier. Voici les jetons du carnet jaune, mis en phrases. Que fait chaque ligne ?
:::

:::exemple ref=K05 kp=MATH-108.C2:directe pourquoi_apres=3 titre="Le carré d'un impair"
À prouver : si $n$ est impair, alors $n^2$ est impair. Écris d'abord ta première ligne sur un brouillon, puis avance.
--- etape but="Traduire l'hypothèse" ---
Soit $n$ un entier impair. Il existe un entier $k$ tel que $n = 2k + 1$.
--- etape but="Écrire le but, pour savoir où aller" ---
On veut arriver à $n^2 = 2 \times (\text{un entier}) + 1$.
--- etape but="Calculer vers ce but" ---
$n^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$.
--- etape but="Conclure avec les mots de l'énoncé" ---
Or $2k^2 + 2k$ est un entier. Donc $n^2$ est impair.
:::

:::piege ref=K06 kp=MATH-108.C2:directe confiance=oui titre="Le carnet jaune va trop vite"
Il rédige enfin ses jetons, et réclame sa prime. Prends le tampon.
--- apres ---
Une même lettre, un même nombre. Deux objets différents demandent deux lettres, même quand ils se ressemblent.
:::

:::estompe ref=K07 kp=MATH-108.C2:directe montrer=1 titre="Le produit de deux impairs"
À prouver : le produit de deux nombres impairs est impair. Vise la forme « deux fois un entier, plus un ».
--- etape but="Traduire, avec deux lettres" ---
$a = 2k + 1$ et $b = 2m + 1$, avec $k$ et $m$ entiers.
--- etape but="Calculer vers le but" ---
$ab = 4km + 2k + 2m + 1 = 2(2km + k + m) + 1$.
--- etape but="Conclure" ---
Or $2km + k + m$ est un entier. Donc $ab$ est impair.
:::

:::carte ref=K32 kp=MATH-108.C2:directe titre="Du brouillon à la copie"
Et quand on ne voit pas d'où partir ? À prouver : pour tout $x > 0$, $x + \dfrac{1}{x} \geq 2$. Au **brouillon**, on part du but : on multiplie par $x$, on range tout à gauche, on tombe sur $(x - 1)^2 \geq 0$, qui est vrai. La **copie** fait le même chemin, dans l'autre sens. Écris-la.
:::

:::recap refs=P1,K08 titre="Deux copies à finir, sans regarder"
:::

## Prendre le problème par l'autre bout {#S2}

:::predire ref=K09 kp=MATH-108.C2:contraposee confiance=oui titre="Une racine qui bloque"
Le carnet vert promet : « si $n^2$ est pair, alors $n$ est pair ». Il part de l'hypothèse, comme il faut : $n^2 = 2k$, donc $n = \sqrt{2k}$. Puis plus rien. À toi de le relancer.
--- apres ---
La ligne qui débloque part de la **fin** de la phrase, et la nie. C'est la contraposée de l'énoncé : elle dit la même chose, et elle se calcule.
:::

:::carte ref=K10 kp=MATH-108.C2:contraposee lire=def-contraposee titre="Le mot : preuve par contraposée"
Pour prouver « si $P$, alors $Q$ », on prouve « si non $Q$, alors non $P$ » : c'est la même promesse. Le bon réflexe quand « non $Q$ » se traduit mieux que $P$. Remets d'aplomb la copie du carnet vert.
:::

:::piege ref=K11 kp=MATH-108.C2:contraposee confiance=oui titre="Des lignes justes, une phrase fausse"
Le carnet orange a tout vérifié : aucun de ses calculs n'est faux. Et pourtant.
--- apres ---
Il est parti de la fin **sans la nier** : il a prouvé la **réciproque**. Des lignes toutes justes peuvent prouver une autre phrase que celle qu'on demandait.
:::

:::manipuler modele=fonction famille=trinome a=2 b=0 c=0 x=3 x_min=3 x_max=11 x_pas=1 lettre=q trace=complet sans=racines,delta,sommet nom_y="2q²" ref=K13 kp=MATH-108.C2:absurde titre="À un cheveu de la prime"
Retour au concours. $\dfrac{p}{q}$ gagne si $p^2 = 2q^2$ : il faut que $2q^2$ soit le carré d'un entier. Avance $q$ et cherche celui qui rate la prime d'un cheveu.
--- apres ---
$q = 29$ rate aussi d'un cheveu : $1\,682 = 41^2 + 1$. À $1$ près, souvent. À $0$ près, rien. Malchance, ou impossibilité ?
:::

:::python kp=MATH-108.C2:absurde titre="Mille dénominateurs, un verdict"
```python
# le plus petit écart vu
record = 999
# on essaie q = 1, 2, 3... 1000
for q in range(1, 1001):
    # p : entier voisin de q√2
    p = round(q * 2 ** 0.5)
    # l'écart entre p² et 2q²
    ecart = abs(p*p - 2*q*q)
    record = min(record, ecart)
print(record)
```
```sortie
1
```
--- apres ---
Le record est $1$, pas $0$ : aucune fraction gagnante pour mille dénominateurs. Le programme dit ce qu'il a **vu**, pas ce qui est impossible. De même, un logiciel qui passe mille tests n'est pas un logiciel prouvé.
:::

:::pont ref=K14 kp=MATH-108.C2:absurde domaine=finance titre="Deux étiquettes pour la même chose"
Pour trancher, il faut une arme neuve. Va la chercher sur un marché : deux titres promettent la même somme, à deux prix différents. **Suppose** que cela dure, et regarde où cela te mène.
--- apres ---
De l'argent gratuit, sans mise ni risque, autant de fois que l'on veut : un marché ne laisse pas traîner cela. La supposition s'écroule, donc les deux prix se rejoignent. C'était un raisonnement **par l'absurde**.
:::

:::carte ref=K15 kp=MATH-108.C2:absurde lire=def-absurde titre="Le mot : preuve par l'absurde"
On suppose le **contraire** de ce qu'on veut prouver, et on tire le fil jusqu'à une **contradiction**. À toi contre $\sqrt{2}$. Suppose qu'il existe une fraction **irréductible**, c'est-à-dire réduite au maximum, égale à $\sqrt{2}$. L'idée : montrer qu'elle se réduit encore.
:::

:::carte ref=K16 kp=MATH-108.C2:absurde titre="L'outil déjà payé"
Une ligne peut s'appuyer sur un **résultat déjà prouvé** : c'est la cinquième étiquette, après hypothèse, définition, calcul et conclusion. Le petit résultat du carnet vert vient de resservir. Où ?
:::

:::piege ref=K17 kp=MATH-108.C2:absurde confiance=oui titre="Et pour √4 ?"
Le carnet violet flaire la bonne affaire : même preuve, autre nombre. Seul ennui, $\sqrt{4}$ vaut $2$, donc $\dfrac{2}{1}$ : c'est une fraction. Où sa copie déraille-t-elle ?
--- apres ---
C'est la faute du carnet orange, revenue sous un autre habit. Pour $2$, la ligne est vraie, et tu l'as prouvée. Pour $4$, elle est fausse. Toute la preuve tenait à elle.
:::

:::recap refs=K12,P2 titre="Par l'autre bout, sans regarder"
:::

## Couper en cas, serrer les solutions {#S3}

:::manipuler modele=fonction famille=trinome a=1 b=-1 c=0 x=-2 x_min=-2 x_max=3 x_pas=0.25 trace=complet sans=racines,delta,sommet nom_y="écart" ref=K18 kp=MATH-108.C2:cas titre="Au carré, on grandit toujours ?"
Le carnet gris affirme : « pour tout réel $x$, $x^2 \geq x$ ». Il a essayé $-2$, $0$, $1$, $2$, $5$ et $100$. La courbe montre l'écart $x^2 - x$. Promène $x$ jusqu'à l'endroit où il se trompe le plus.
--- apres ---
Avant $0$, il a raison. Après $1$, aussi. Entre les deux, non : il n'avait essayé que des entiers. Un seul morceau oublié, et « pour tout » s'effondre.
:::

:::carte ref=K19 kp=MATH-108.C2:cas lire=def-cas titre="Le mot : preuve par cas"
Quand l'hypothèse n'en dit pas assez, on coupe en **cas**, et on prouve la phrase dans chacun. Deux cas peuvent se recouper : on travaille un peu trop, c'est tout. Oublier un seul nombre, en revanche, ruine la preuve.
:::

:::exemple ref=K20 kp=MATH-108.C2:cas pourquoi_apres=2 titre="Toujours pair, mais pourquoi ?"
$7^2 + 7 = 56$. $10^2 + 10 = 110$. À prouver : pour tout entier $n$, $n^2 + n$ est pair. Rien ne dit si $n$ est pair ou impair : on ne peut donc pas partir de $n = 2k$.
--- etape but="Couper sans rien oublier" ---
$n^2 + n = n(n + 1)$, et un entier est pair ou impair.
--- etape but="Premier cas : n pair" ---
$n = 2k$, donc $n(n + 1) = 2 \times k(2k + 1)$ : pair.
--- etape but="Second cas : n impair" ---
$n = 2k + 1$, donc $n + 1 = 2(k + 1)$ et $n(n + 1) = 2 \times (2k + 1)(k + 1)$ : pair.
--- etape but="Recoller" ---
Les deux cas couvrent tous les entiers. Donc $n^2 + n$ est pair, quel que soit $n$.
:::

:::estompe ref=K21 kp=MATH-108.C2:cas montrer=1 figure=boulets titre="La pile de boulets"
Une formule, admise ici, compte les boulets d'une pile à $n$ étages : $\dfrac{n(n + 1)(2n + 1)}{6}$. Tombe-t-elle toujours juste ? Par $2$, oui : tu viens de le prouver. Reste à diviser par $3$.
--- etape but="Couper en trois, premier cas" ---
$n = 3k$, $3k + 1$ ou $3k + 2$. Si $n = 3k$, le premier facteur est un multiple de $3$.
--- etape but="Cas n = 3k + 1" ---
$2n + 1 = 6k + 3 = 3(2k + 1)$.
--- etape but="Cas n = 3k + 2" ---
$n + 1 = 3k + 3 = 3(k + 1)$. Dans les trois cas, un facteur est un multiple de $3$.
:::

:::pont ref=K22 kp=MATH-108.C2:cas domaine=info titre="L'ascenseur et ses capteurs"
Une ingénieure veut **prouver** que la porte ne s'ouvre jamais en marche. Pas de lettres, pas de calcul : elle essaie toutes les situations possibles. A-t-elle le droit d'appeler cela une preuve ?
--- apres ---
Oui, car la liste est finie et rien n'y manque. Mille essais sur une infinité de nombres ne prouvaient rien ; quelques dizaines suffisent ici. Ce qui compte n'est pas le nombre d'essais, c'est de **ne rien oublier**.
:::

:::predire ref=K23 kp=MATH-108.C2:analyse-synthese titre="Deux suspects"
Autre pile : ici, on ne demande pas de prouver une phrase, mais de trouver **toutes** les solutions d'une équation. Le carnet rose a déjà fait le calcul. Fais la vérification qu'il a sautée.
--- apres ---
Le calcul donnait deux suspects, un seul est coupable : $\sqrt{4}$ vaut $2$, pas $-2$. Aucune ligne du calcul n'était pourtant fausse.
:::

:::carte ref=K24 kp=MATH-108.C2:analyse-synthese lire=def-analyse-synthese titre="Le mot : analyse, puis synthèse"
**Analyse** : « si $x$ convient, alors $x$ est dans cette liste ». **Synthèse** : on essaie chaque nom de la liste dans l'équation de **départ**. L'analyse enferme les suspects, elle n'accuse personne. Cherche par quelle ligne l'innocent est entré.
:::

:::estompe ref=K25 kp=MATH-108.C2:analyse-synthese montrer=1 titre="Toujours un intrus ?"
$\sqrt{5x - 6} = x$. La mise au carré est faite. Finis l'enquête.
--- etape but="Analyse : élever au carré" ---
$5x - 6 = x^2$, donc $x^2 - 5x + 6 = 0$, c'est-à-dire $(x - 2)(x - 3) = 0$.
--- etape but="Analyse : la liste" ---
Si $x$ convient, alors $x = 2$ ou $x = 3$.
--- etape but="Synthèse : essayer chacun" ---
$\sqrt{10 - 6} = 2$ et $\sqrt{15 - 6} = 3$ : les deux conviennent. Personne n'est éliminé d'avance.
:::

:::pont ref=K26 kp=MATH-108.C2:analyse-synthese domaine=physique figure=balle titre="La balle fantôme"
Une balle part d'un balcon, vers le haut. L'équation « hauteur nulle » donne deux instants. La courbe pleine est la vraie balle ; la pointillée, ce que la formule invente avant le lancer.
--- apres ---
L'instant négatif résout l'équation, pas le problème : la formule ne vaut qu'après le lancer. Faire la synthèse, c'est revenir à la question posée.
:::

:::recap refs=K27,P3,K11/2 titre="Trois verdicts, sans regarder"
:::

## Trouver la faille, lire un livre {#S4}

:::predire ref=K29 kp=MATH-108.C2:faille titre="Un égale deux"
Le carnet noir ne réclame pas de prime. Il prétend démolir les mathématiques en six lignes. Trouve celle où il triche, avant que la revue ne ferme.
--- apres ---
Avec $a = b = 1$, la ligne 4 dit $0 = 0$, la ligne 5 dit $2 = 1$. Entre les deux, il a divisé par $a - b$ : par zéro. Un seul essai a montré l'endroit.
:::

:::classer ref=K30 kp=MATH-108.C2:faille titre="Quatre copies, un tampon"
Trois réflexes pour trouver une faille : essaie un cas simple ligne par ligne ; regarde **d'où part** la copie ; compare sa dernière ligne à l'énoncé. Il est tard, la pile est haute. Tamponne.
:::

:::piege ref=K31 kp=MATH-108.C2:faille confiance=oui titre="Moins deux égale deux"
La copie la plus courte de la soirée. Le candidat est très sûr de lui.
--- apres ---
Partir du but, c'est permis **au brouillon** : tu l'as fait pour $x + \dfrac{1}{x}$. La copie, elle, part de ce qu'on sait. Sinon elle n'a rien prouvé, même quand la phrase est vraie.
:::

:::predire ref=K33 kp=MATH-108.C2:lire titre="La première ligne d'un livre"
Ouvre un livre de maths : c'est serré, et rien n'est expliqué. Cette page tient en cinq lignes. On a effacé un seul morceau, celui que presque tout le monde lit de travers.
--- apres ---
Le contraire de « les deux sont impairs » est « l'un **au moins** est pair ». Le livre ne le dit pas : il l'écrit, et c'est à toi de le voir.
:::

:::carte ref=K34 kp=MATH-108.C2:lire titre="Lire, c'est étiqueter"
On ne lit pas une preuve comme un roman. À chaque ligne, demande : **qu'utilise-t-elle ?** Hypothèse, définition, calcul, résultat déjà prouvé ou conclusion. Une ligne sans étiquette, c'est une ligne pas comprise.
:::

:::piege ref=K35 kp=MATH-108.C2:lire confiance=oui titre="« Quitte à les échanger »"
Quatre mots qui économisent une demi-page. Les auteurs en raffolent, les étudiants les recopient partout.
--- apres ---
Avant d'écrire ces quatre mots, échange les deux lettres dans l'énoncé. S'il change, il faut traiter les deux cas.
:::

:::carte ref=K36 kp=MATH-108.C2:lire titre="« Clairement »"
Le mot le plus cher d'un livre de maths. Il veut dire : « j'ai sauté une ligne, refais-la ». Prends un brouillon.
:::

:::travail duree=12 titre="Ta première copie"
Sur papier, au stylo. À prouver : pour tout entier $n$, si $n^3$ est pair, alors $n$ est pair. Un brouillon d'abord, puis une copie que le jury ne puisse pas renvoyer. Range-la dans ton carnet de preuves.
--- grille ---
- Chaque lettre est présentée (« Soit… », « il existe… ») avant de servir.
- La ligne qui utilise l'hypothèse est repérée d'un trait dans la marge.
- Chaque ligne vient d'une ligne d'avant, d'une définition ou d'un résultat que je nomme.
- Le mot « donc » est écrit en toutes lettres, sans flèche à sa place.
- S'il y a des cas, ils couvrent tout.
- La dernière ligne redit l'énoncé.
--- apres ---
Ton carnet peut déjà en contenir trois : celle-ci, $\sqrt{2}$ et $n^2 + n$, réécrites de mémoire. Ajoute une fausse preuve réfutée : $\sqrt{4}$. Garde ta feuille sous les yeux, la carte suivante te laisse comparer.
:::

:::estompe ref=K37 kp=MATH-108.C2:contraposee montrer=2 titre="Une copie possible"
Compare avec ta feuille, ligne par ligne. Une autre copie peut être juste.
--- etape but="Partir de la fin, niée" ---
Par contraposée, soit $n$ un entier impair. Il existe un entier $k$ tel que $n = 2k + 1$.
--- etape but="Calculer" ---
$n^3 = (2k + 1)(4k^2 + 4k + 1) = 8k^3 + 12k^2 + 6k + 1$.
--- etape but="Reconnaître un impair" ---
$n^3 = 2(4k^3 + 6k^2 + 3k) + 1$ est impair. Plus court : $n^3 = n \times n^2$, produit de deux impairs, résultat déjà prouvé.
:::

:::recap refs=K43,K28,P4 titre="Fin de la pile, sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K38 kp=MATH-108.C2:directe titre="Neuf pièces pour trente centimes"
Ne commence pas par essayer des combinaisons. Cherche ce que toutes ces pièces ont en commun.
:::

:::carte ref=K39 kp=MATH-108.C2:absurde titre="Mélanger une fraction et une racine"
Un nombre **irrationnel** est un nombre qui n'est pas une fraction d'entiers, comme $\sqrt{2}$. Que se passe-t-il quand on en additionne ?
:::

:::carte ref=K40 kp=MATH-108.C2:faille confiance=oui titre="Le carnet violet insiste"
Il a retenu la leçon de $\sqrt{4}$ et choisi un nombre qui n'est pas un carré. Sépare bien deux questions : la phrase est-elle vraie ? la copie la prouve-t-elle ?
:::

:::carte ref=K41 kp=MATH-108.C2:absurde titre="Deux racines d'un coup"
$\sqrt{2} + \sqrt{3}$ : une fraction, ou pas ? Tu ne connais pas la réponse, et la copie d'avant ne s'applique pas. Ramène l'inconnu à du connu.
:::

:::classer ref=K42 kp=MATH-108.C2:contraposee titre="Trois énoncés, quatre débuts"
Le plus dur n'est pas de calculer, c'est de choisir la première ligne. Pour chaque énoncé, prends celle qui mène au but.
:::
