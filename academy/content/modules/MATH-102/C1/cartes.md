## Une entrée, une seule sortie {#S1}

:::mission ref=K01 kp=MATH-102.C1:morceaux retour=S5 titre="Tu as payé 4 € le droit d'acheter une action à 100 €"
Ce module commence par lire un gain comme une fonction. Réponds et indique ta confiance : la correction vient à la fin, avec la courbe complète.
--- apres ---
$8$ € pour un cours de $112$ €. Et une seule règle répond pour **tous** les cours : $\max(S - 100 ; 0) - 4$. Jamais moins de $-4$, nul à $104$ €, sans plafond. C'est la première courbe que dessine quelqu'un qui étudie une option.
:::

:::predire ref=K02 kp=MATH-102.C1:image confiance=oui titre="L'intrus"
Une règle, une entrée, une sortie. Cherche celle qui triche.
--- apres ---
La clôture est une fonction de la date ; la date n'est pas une fonction de la clôture. Le sens de la flèche compte.
:::

:::carte ref=K03 kp=MATH-102.C1:image lire=def-fonction titre="Remplacer x, partout"
Une fonction $f$ donne une seule sortie $f(x)$ pour chaque entrée $x$. Cette sortie est l'**image** de $x$. Pour la calculer, remplace $x$ partout où il apparaît, avec des parenthèses.
:::

:::piege ref=K04 kp=MATH-102.C1:image confiance=oui titre="Multiplier l'entrée"
--- apres ---
Multiplier l'entrée ne multiplie pas la sortie. C'est vrai aussi d'une somme : $(3 + 4)^2 = 49$, mais $3^2 + 4^2 = 25$.
:::

:::manipuler modele=fonction famille=option ref=K05 kp=MATH-102.C1:morceaux titre="Où commence le gain ?" k=50 prime=3 x=44 x_min=40 x_max=70 x_pas=1 y_min=-10 y_max=20 lettre=s nom_x=cours nom_y="gain net" unite_x=€ unite_y=€ masquer=seuil
Fais monter le cours final et surveille le gain. Il reste d'abord bloqué, puis il bouge : cherche où il cesse d'être une perte.
--- apres ---
Sous $50$ €, le droit ne sert pas : la perte est bloquée à $3$ €. Au-dessus, chaque euro de hausse est un euro gagné, mais les trois premiers remboursent le prix du droit.
:::

:::carte ref=K06 kp=MATH-102.C1:morceaux lire=prop-option titre="La formule derrière la courbe"
Ce droit est une **option d'achat** (*call*). Le prix fixé est le **prix d'exercice** (*strike*) $K$ ; ce qu'il a coûté, la **prime** $c$. À l'échéance, si l'action vaut $S$ :
$$g(S) = \max(S - K ; 0) - c$$
$\max(a ; b)$ est le plus grand des deux nombres.
:::

:::exemple kp=MATH-102.C1:morceaux ref=K07 pourquoi_apres=2 titre="Trois cours, trois résultats, résolu"
Exemple fictif. Prix d'exercice $60$ €, prime $4$ €. Que gagne l'acheteur si l'action finit à $55$, $62$ ou $70$ € ?
--- etape but="À 55 € : le droit ne sert pas" ---
$\max(-5 ; 0) - 4 = -4$ €.
--- etape but="À 62 € : il sert un peu" ---
$\max(2 ; 0) - 4 = -2$ €.
--- etape but="À 70 € : il sert vraiment" ---
$\max(10 ; 0) - 4 = 6$ €.
:::

:::estompe ref=K08 kp=MATH-102.C1:morceaux montrer=1 parties=b,c titre="Le droit de vendre, avec de l'aide"
Une **option de vente** (*put*) est le miroir : elle rapporte $\max(K - S ; 0)$. La première étape est faite.
--- etape but="Ce que rapporte le droit" ---
$90 - 75 = 15$ €.
--- etape but="Retirer la prime" ---
$15 - 6 = 9$ €.
--- etape but="Trouver le seuil" ---
$90 - S - 6 = 0$, donc $S = 84$ €.
:::

:::python kp=MATH-102.C1:morceaux titre="Deux morceaux, deux return"
```python
def gain(cours):
    if cours > 50:
        return cours - 53
    return -3


for s in [45, 50, 53, 60]:
    print(s, gain(s))
```
```sortie
45 -3
50 -3
53 0
60 7
```
--- apres ---
Le même droit que sur la figure : prix d'exercice $50$ €, prime $3$ €. Un `if` par morceau. À $50$ € pile, `50 > 50` est faux : Python passe à la dernière ligne.
:::

:::pont ref=K09 kp=MATH-102.C1:morceaux domaine=ia titre="La même courbe, dans un neurone"
Beaucoup de réseaux de neurones utilisent la fonction $x \mapsto \max(x ; 0)$ : muette d'un côté, droite de l'autre. C'est le gain d'une option d'achat de prix d'exercice $0$ et de prime $0$.
--- apres ---
Un outil, deux métiers : le prix d'exercice d'une option et le seuil d'un neurone sont le même point, celui où la courbe se plie.
:::

:::recap refs=K06,P1 titre="Sans regarder"
:::

## Ce que la fonction accepte {#S2}

:::predire ref=K10 kp=MATH-102.C1:definition confiance=oui titre="Une seule entrée refusée"
Un programme qui l'ignore s'arrête au milieu de la nuit.
--- apres ---
Diviser $0$ donne $0$ ; diviser **par** $0$ est impossible. Seul le dénominateur interdit.
:::

:::carte ref=K11 kp=MATH-102.C1:definition lire=def-ensemble titre="Les nombres acceptés"
L'**ensemble de définition** $D_f$ réunit les nombres que $f$ accepte. Deux opérations en refusent : diviser par $0$, et prendre la racine carrée d'un nombre strictement négatif. S'ajoutent les contraintes du réel : un cours ou une durée ne sont pas négatifs.
:::

:::exemple kp=MATH-102.C1:definition ref=K12 pourquoi_apres=2 titre="Deux conditions à la fois, résolu"
Trouve l'ensemble de définition de $g(x) = \dfrac{\sqrt{10 - 2x}}{x - 1}$.
--- etape but="Condition de la racine" ---
$10 - 2x \geq 0$, donc $x \leq 5$. On a divisé par $-2$ : le sens change.
--- etape but="Condition du dénominateur" ---
$x - 1 \neq 0$, donc $x \neq 1$.
--- etape but="Garder ce qui passe les deux" ---
$D_g = \left]-\infty ; 1\right[ \cup \left]1 ; 5\right]$.
:::

:::estompe ref=K13 kp=MATH-102.C1:definition montrer=1 parties=b,c titre="Même méthode, avec de l'aide"
La racine est traitée. Termine : l'interdit, puis la réunion.
--- etape but="Condition de la racine" ---
$x + 6 \geq 0$, donc $x \geq -6$.
--- etape but="Condition du dénominateur" ---
$x \neq 4$.
--- etape but="Garder ce qui passe les deux" ---
$\left[-6 ; 4\right[ \cup \left]4 ; +\infty\right[$.
:::

:::piege ref=K14 kp=MATH-102.C1:definition confiance=oui titre="Un plus à la place d'un moins"
--- apres ---
Avec $x^2 - 4$ au dénominateur, $-2$ et $2$ seraient refusés. Avec un plus, rien ne l'est : un carré plus un nombre strictement positif ne s'annule jamais.
:::

:::pont ref=K15 kp=MATH-102.C1:definition domaine=finance titre="Ce qu'aucune hausse n'efface"
Perdre $10$ % s'efface avec $11{,}1$ %. Perdre $50$ % demande $100$ %. La suite va très vite, et l'ensemble de définition dit où elle s'arrête.
--- apres ---
La courbe s'envole près de $100$ : c'est pour cela qu'un gérant surveille d'abord la taille de ses pertes. Après une perte totale, il ne reste rien à faire monter.
:::

:::recap refs=K11,P2 titre="Sans regarder"
:::

## Remonter à l'entrée {#S3}

:::manipuler modele=fonction famille=trinome ref=K16 kp=MATH-102.C1:antecedents titre="Deux entrées pour une sortie" a=1 b=-4 c=1 niveau=-2 x=0 x_min=-1 x_max=5 x_pas=0.5 y_min=-4 y_max=7 masquer=antecedent sans=racines,sommet,delta
La droite horizontale est à la hauteur $-2$. Fais avancer $x$ et relève chaque passage de la courbe à cette hauteur.
--- apres ---
La courbe descend, puis remonte : elle passe deux fois à la même hauteur. S'arrêter au premier passage, c'est perdre la moitié de la réponse.
:::

:::carte ref=K17 kp=MATH-102.C1:antecedents lire=def-antecedent figure=lire-courbe titre="La flèche à l'envers"
Un **antécédent** de $k$ est une entrée $x$ telle que $f(x) = k$. Sur la courbe, trace la droite horizontale à la hauteur $k$ : chaque point commun donne un antécédent. Il peut y en avoir zéro, un ou plusieurs.
:::

:::exemple kp=MATH-102.C1:antecedents ref=K18 pourquoi_apres=2 titre="Quel cours faut-il pour gagner 10 € ?"
Exemple fictif. $g(S) = \max(S - 50 ; 0) - 3$ est le gain net d'une option d'achat. Cherche les antécédents de $10$, de $-3$, puis de $-5$.
--- etape but="Gagner 10 €" ---
Le droit sert : $S - 50 - 3 = 10$, donc $S = 63$ €. Un seul antécédent.
--- etape but="Perdre exactement la prime" ---
Tous les cours de $0$ à $50$ € donnent $-3$. Une infinité d'antécédents.
--- etape but="Perdre 5 €" ---
Aucun antécédent.
:::

:::carte ref=K19 kp=MATH-102.C1:antecedents titre="À toi : compter les passages"
Pas de formule ici : un trajet. Un croquis de dix secondes vaut mieux qu'un calcul.
:::

:::estompe ref=K20 kp=MATH-102.C1:antecedents montrer=1 parties=b,c titre="Par le calcul, avec de l'aide"
L'équation est écrite et simplifiée. Il reste à la résoudre sans perdre personne.
--- etape but="Écrire l'équation" ---
$x^2 - 6x + 5 = 5$, donc $E(x) = x^2 - 6x$.
--- etape but="Factoriser" ---
$x(x - 6) = 0$.
--- etape but="Conclure" ---
$x = 0$ ou $x = 6$.
:::

:::carte ref=K21 kp=MATH-102.C1:antecedents titre="À toi, sans aide"
Tu as déjà vu cette fonction dans un sens. Prends-la dans l'autre.
:::

:::pont ref=K22 kp=MATH-102.C1:image domaine=info titre="Une fonction qui se souvient"
En maths, la même entrée donne toujours la même sortie. En Python, rien ne l'oblige.
--- apres ---
Deux fois la même entrée, deux sorties : ce `def` n'est pas une fonction au sens des maths. Un test sur données passées écrit ainsi change de résultat à chaque lancement : personne ne peut le vérifier.
:::

:::recap refs=K19,P3 titre="Sans regarder"
:::

## Lire une courbe, comparer deux courbes {#S4}

:::predire ref=K23 kp=MATH-102.C1:variations confiance=oui titre="Monter sans être en haut"
Quatre années de résultats. Regarde le sens, puis le signe : ce sont deux questions.
--- apres ---
« Croissante » parle du sens, « positive » de la hauteur. Une courbe peut monter longtemps sous zéro.
:::

:::carte ref=K24 kp=MATH-102.C1:variations lire=def-variations titre="Où, et combien"
$f$ est **croissante** si $f(x)$ augmente quand $x$ augmente, **décroissante** s'il diminue. Son **maximum** est la plus grande hauteur atteinte, son **minimum** la plus petite. « Combien » est une hauteur ; « où » est une valeur de $x$.
:::

:::pont ref=K25 kp=MATH-102.C1:variations domaine=finance titre="Entre le sommet et le creux"
Un sommet, un creux, dix-sept mois entre les deux. Ne lis que ce qui est écrit.
--- apres ---
« Combien » est un niveau en points, « où » est une date. Deux points ne donnent jamais les variations entre eux.
:::

:::carte ref=K28 kp=MATH-102.C1:variations lire=prop-carre titre="Le carré descend, puis monte"
La fonction $x \mapsto x^2$ est décroissante sur $\left]-\infty ; 0\right]$ et croissante sur $\left[0 ; +\infty\right[$. La raison tient en une ligne : $b^2 - a^2 = (b - a)(b + a)$, et le signe de $b + a$ change en passant $0$.
:::

:::estompe ref=K29 kp=MATH-102.C1:variations montrer=1 parties=b,c titre="Un minimum sans calcul, avec de l'aide"
Ici, $f(x) = (x - 3)^2 + 2$. L'idée est donnée ; tire les deux conclusions.
--- etape but="La plus petite valeur du carré" ---
Un carré n'est jamais négatif. Il peut valoir $0$.
--- etape but="Combien" ---
Le minimum vaut $2$.
--- etape but="Où" ---
Il est atteint quand $x - 3 = 0$, en $x = 3$.
:::

:::exemple kp=MATH-102.C1:comparer ref=K26 pourquoi_apres=3 titre="L'action, ou le droit de l'acheter ?"
Exemple fictif, pas un conseil. L'action coûte $50$ € ; le droit de l'acheter à $50$ € coûte $3$ €. Pour quels cours $S$ le droit fait-il mieux ?
--- etape but="Écrire les deux gains" ---
Action : $S - 50$. Droit : $\max(S - 50 ; 0) - 3$.
--- etape but="Au-dessus de 50 €" ---
$S - 53$ contre $S - 50$ : l'action gagne $3$ € de plus.
--- etape but="Au-dessous de 50 €" ---
$-3$ contre $S - 50$ : le droit fait mieux quand $S < 47$.
:::

:::carte ref=K27 kp=MATH-102.C1:comparer titre="Au-dessus d'un niveau"
Résoudre $f(x) \geq g(x)$, c'est chercher les $x$ où la courbe de $f$ est au-dessus de celle de $g$, ou à la même hauteur. Un niveau fixe $k$ est une courbe comme une autre : une droite horizontale.
:::

:::pont ref=K30 kp=MATH-102.C1:morceaux domaine=finance figure=gain-option titre="De l'autre côté du contrat"
Pour chaque acheteur d'option, il y a un vendeur. Leurs courbes sont le reflet l'une de l'autre : ce que l'un gagne, l'autre le perd.
--- apres ---
Le vendeur gagne souvent un peu et perd parfois beaucoup : gain limité à la prime, perte sans limite. C'est pour cela qu'il se couvre, au chapitre suivant.
:::

:::piege ref=K31 kp=MATH-102.C1:comparer confiance=oui titre="Une hausse spectaculaire"
--- apres ---
Lis les axes avant la forme. En étirant une image, on fabrique la pente que l'on veut.
:::

:::recap refs=K27,P4,P5 titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K32 kp=MATH-102.C1:image titre="À toi : trois tours de machine"
Prends une feuille et cherche deux minutes avant d'ouvrir un indice. Un résultat sans raisonnement ne vaut rien ici.
--- apres ---
La même machine, trois fois de suite, ramène au départ. Essaie avec $2$ : $-1$, puis $\dfrac{1}{2}$, puis $2$. Devant un grand nombre, prends-en un petit et cherche ce qui se répète.
:::

:::carte ref=K33 kp=MATH-102.C1:image titre="À toi : une égalité, une inconnue cachée"
Tu ne connais pas la formule de $f$, et tu n'en as pas besoin.
--- apres ---
Une égalité vraie pour **tout** $x$ te laisse choisir. $x = 2$ fait apparaître $f\left(\frac{1}{2}\right)$ ; $x = \frac{1}{2}$ redonne les deux mêmes inconnues. Deux équations, deux inconnues : il ne reste qu'à résoudre.
:::

:::piege ref=K34 kp=MATH-102.C1:morceaux confiance=oui titre="Parier sur un grand mouvement"
Deux droits, un seul sert à la fois.
--- apres ---
Un seul droit sert à la fois, mais tu as payé les deux : l'écart entre le cours et $100$ € doit rembourser $11$ €, d'un côté ou de l'autre. Ce montage parie sur la taille du mouvement, pas sur son sens.
:::

:::carte ref=K35 kp=MATH-102.C1:morceaux titre="À toi : acheter un droit, en vendre un autre"
Dessine le résultat total selon le cours final : trois traits suffisent.
--- apres ---
Coupe l'axe là où un droit commence à servir : $100$, puis $110$ €. Entre les deux, chaque euro de hausse améliore ton résultat d'un euro. Au-delà, ton résultat ne bouge plus : chaque euro que ton droit rapporte en plus, tu le dois à l'acheteur de l'autre. Tu as cédé les très grandes hausses contre un prix d'entrée plus bas.
:::

:::piege ref=K36 kp=MATH-102.C1:variations confiance=oui titre="Où mettre l'entrepôt ?"
Une première idée vient tout de suite. Vérifie-la en bougeant un peu.
--- apres ---
Garde cette route en tête : le chapitre sur le second degré y remettra l'entrepôt, avec les **carrés** des distances. La réponse changera.
:::
