## Sept ponts {#S1}

:::presentation
Des amis, des villes, des examens, des pages web : dès que des choses sont **reliées**, on peut les dessiner avec des points et des traits. C'est un graphe. Ce chapitre t'apprend à raisonner dessus : compter, parcourir, relier au moindre coût, colorier.
:::

:::objectifs
- Utiliser la somme des degrés, et ce qu'elle interdit.
- Savoir quand un parcours complet existe.
- Reconnaître un arbre et compter ses arêtes.
- Trouver un plus court chemin et colorier un petit graphe.
:::

:::definition id=def-graphe titre="Graphe, sommet, arête, degré"
Un **graphe** est un ensemble de **sommets**, dont certains sont reliés par des **arêtes**. Le **degré** d'un sommet est le nombre de bouts d'arête qui le touchent. Le graphe est **connexe** s'il est d'un seul tenant.
:::

## Les bouts de chaque lien {#S2}

:::propriete id=prop-degres titre="Somme des degrés"
La somme des degrés vaut deux fois le nombre d'arêtes. Le nombre de sommets de degré impair est donc toujours pair.
:::

:::demonstration de=prop-degres
Chaque arête a deux bouts, et chaque bout est compté dans le degré d'un seul sommet. Le total est donc $2m$, un nombre pair. Retirons les degrés pairs : il reste une somme de nombres impairs, qui est encore paire. Il y en a donc un nombre pair.
:::

:::point id=P1 type=nombre reponse="4"
Quatre points ont pour degrés $3$, $2$, $2$ et $1$. Combien de liens ?
:::

## Sans lever le crayon {#S3}

:::propriete id=prop-euler titre="Théorème d'Euler"
Dans un graphe connexe, on peut parcourir chaque arête une seule fois si, et seulement si, il y a zéro ou deux sommets de degré impair. Avec zéro, on revient au départ. Avec deux, on part de l'un et on arrive à l'autre.
:::

:::demonstration de=prop-euler
**La condition est nécessaire.** À chaque passage, on entre par une arête et on sort par une autre. Seuls le départ et l'arrivée peuvent donc avoir un degré impair. **Elle suffit.** Si tout est pair, avance sans jamais réutiliser une arête : tu ne peux rester bloqué qu'au départ. S'il reste des arêtes, l'une d'elles touche ton parcours ; de là, fais une nouvelle boucle, et insère-la. On finit par tout prendre. S'il y a deux sommets impairs, relie-les par une arête provisoire, applique ce qui précède, puis retire-la.
:::

:::point id=P2 type=nombre reponse="2"
Un dessin a cinq points, de degrés $3$, $4$, $3$, $2$ et $2$. Combien sont de degré impair ?
:::

## Le moins de routes possible {#S4}

:::propriete id=prop-arbre titre="Arbres"
Un **arbre** est un graphe connexe et sans cycle. S'il a $n$ sommets, il a $n - 1$ arêtes.
:::

:::demonstration de=prop-arbre
Par récurrence. Un sommet seul n'a aucune arête. Supposons la règle vraie pour $n$ sommets, et prenons un arbre de $n + 1$ sommets. Avance le long des arêtes sans revenir en arrière : comme il n'y a pas de cycle, tu finis par t'arrêter sur un sommet de degré $1$, une **feuille**. Retire-la avec son arête : il reste un arbre à $n$ sommets, donc à $n - 1$ arêtes. En remettant la feuille, on en trouve $n$.
:::

:::methode titre="Le réseau le moins cher"
1. Range les arêtes par prix croissant.
2. Prends-les une par une.
3. Refuse celles qui ferment une boucle.
4. Arrête-toi quand tu en as $n - 1$.
:::

:::point id=P3 type=nombre reponse="5"
Combien de routes faut-il, au minimum, pour relier $6$ villages ?
:::

## Le trajet le plus court {#S5}

:::methode titre="De proche en proche"
1. Note $0$ pour le départ.
2. Parmi les sommets non réglés, choisis le plus proche : son temps est définitif.
3. Regarde ses voisins : passer par lui améliore-t-il leur temps ?
4. Recommence jusqu'à l'arrivée.
:::

:::attention
Cette méthode suppose que toutes les durées sont positives ou nulles. Avec un coût négatif, un sommet déjà réglé pourrait encore s'améliorer.
:::

:::point id=P4 type=nombre reponse="7"
De chez toi au lycée : $9$ minutes en direct, ou $4$ minutes jusqu'à la gare, puis $3$ minutes. Quel est le temps le plus court, en minutes ?
:::

## Un réseau dans un tableau {#S6}

:::definition id=def-matrice titre="Matrice d'adjacence"
On numérote les sommets de $1$ à $n$. La case de la ligne $i$ et de la colonne $j$ contient $1$ si les sommets $i$ et $j$ sont reliés, et $0$ sinon. Si tous les liens sont à double sens, le tableau est symétrique.
:::

:::propriete id=prop-puissance titre="Compter des trajets"
Dans $A^k$, la case de la ligne $i$ et de la colonne $j$ compte les trajets de $k$ étapes entre $i$ et $j$.
:::

:::demonstration de=prop-puissance
Par récurrence. C'est vrai pour $k = 1$. Un trajet de $k + 1$ étapes de $i$ à $j$ est un trajet de $k$ étapes de $i$ à un sommet $s$, suivi d'une arête de $s$ à $j$. On ajoute donc, pour chaque $s$, le nombre de trajets de $i$ à $s$, multiplié par la case de $s$ et $j$. C'est la définition du produit de $A^k$ par $A$.
:::

:::point id=P5 type=nombre reponse="3"
Dans le tableau d'un réseau, la ligne d'une ville est $1, 0, 1, 1$. Combien de voisines a-t-elle ?
:::

## Des couleurs pour un planning {#S7}

:::definition id=def-couleurs titre="Coloration"
**Colorier** un graphe, c'est donner une couleur à chaque sommet, de sorte que deux sommets reliés n'aient jamais la même. On cherche le plus petit nombre de couleurs. Un cycle de longueur paire en demande $2$, un cycle de longueur impaire en demande $3$.
:::

:::point id=P6 type=nombre reponse="3"
Trois examens se gênent tous deux à deux. Combien de créneaux faut-il, au minimum ?
:::

## Comme en examen {#S8}

:::exemple titre="Un réseau de secours"
Un graphe connexe a $12$ sommets, tous de degré $4$. Combien d'arêtes peut-on perdre, au maximum, en gardant un graphe connexe ? Peut-on le parcourir entièrement, en passant une fois sur chaque arête ?

--- solution ---

1. Somme des degrés : $12 \times 4 = 48$, donc $24$ arêtes.
2. Un arbre à $12$ sommets a $11$ arêtes.
3. On peut en perdre $24 - 11 = 13$, si l'on choisit bien.
4. Tous les degrés sont pairs et le graphe est connexe : le parcours existe, et il revient au départ.
:::

**Ton tour.** Dessine le plan de ton quartier : les carrefours sont des points, les rues sont des traits. Peux-tu passer une seule fois dans chaque rue ? Si non, quelle rue faudrait-il ajouter ?

## Récapitulatif {#S9}

:::resume
- Somme des degrés : deux fois les arêtes.
- Parcours complet : zéro ou deux sommets impairs.
- Arbre : relié, sans boucle, une arête de moins que de sommets.
- Plus court chemin : de proche en proche.
- Tableau : ses puissances comptent les trajets.
- Coloration : deux sommets reliés, deux couleurs.
:::

:::references
- [mit-6-042j] couvre : graphes, arbres et coloration ; en anglais.
- [lehman-mcs] couvre : les chapitres sur les graphes, avec les preuves ; en anglais.
:::
