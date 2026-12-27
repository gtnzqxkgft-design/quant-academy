## Multiplier les choix {#S1}

:::presentation
Avant de calculer une probabilité, il faut presque toujours compter : combien de cas possibles, combien de cas favorables ? Les listes deviennent vite trop longues pour être écrites. Dix livres se rangent déjà de plus de trois millions de façons, et le Loto compte plus de dix-neuf millions de grilles. Ce chapitre donne quatre outils pour compter sans énumérer : multiplier les étapes, tenir compte de l'ordre, l'oublier quand il ne sert à rien, et suivre les chemins d'un arbre. C'est aussi la base des modèles qui donnent un prix aux options, et la source d'une bonne partie des questions d'entretien.
:::

:::objectifs
- Compter des choix successifs, avec ou sans répétition, et compter le contraire quand c'est plus court.
- Calculer avec les factorielles et compter des listes ordonnées.
- Compter des groupes sans ordre avec $\binom{n}{k}$, et choisir le bon modèle.
- Utiliser le triangle de Pascal, et savoir d'où vient sa formule.
- Compter les chemins d'une grille ou d'un arbre de prix.
:::

La règle du Loto (5 numéros parmi 49, puis un numéro Chance parmi 10) est réelle ; toutes les autres situations sont fictives ou purement mathématiques.

Pour passer un ordre, tu choisis le sens (achat ou vente), un type d'ordre parmi trois et une durée de validité parmi quatre. Pour chaque sens, il y a trois types ; pour chacun de ces six débuts, quatre durées. Total : $2 \times 3 \times 4 = 24$ ordres.

:::propriete id=prop-multiplicatif titre="Principe multiplicatif"
Un résultat se construit en étapes. S'il y a $a$ choix à la première étape et, quel que soit ce premier choix, $b$ choix à la deuxième, il y a $a \times b$ résultats en deux étapes. On multiplie de même pour les étapes suivantes. En particulier, $k$ choix successifs parmi $n$ possibilités, **avec répétition** et dans l'ordre, donnent $n^k$ résultats.
:::

:::demonstration de=prop-multiplicatif
**Idée.** Ranger les résultats dans un tableau. On écrit les $a$ premiers choix en lignes. Chaque ligne contient $b$ cases, une par second choix. Le tableau a donc $a$ lignes de $b$ cases, soit $a \times b$ cases, et chaque résultat occupe une case et une seule. Pour $k$ étapes à $n$ choix, on multiplie $k$ facteurs égaux à $n$ : $n^k$.
:::

:::exemple titre="Un code de trois couleurs"
On compose un code de $3$ couleurs, choisies parmi $5$, dans l'ordre. Combien de codes si une couleur peut revenir ? Et si elles doivent être différentes ?

--- solution ---

1. Avec répétition : $5 \times 5 \times 5 = 125$.
2. Sans répétition : la deuxième couleur a un choix de moins, la troisième deux de moins : $5 \times 4 \times 3 = 60$.
:::

:::attention
Une séance de Bourse peut être une hausse, une baisse ou stable. Sur $5$ séances, il y a $3^5 = 243$ historiques, pas $5^3 = 125$. Écris un facteur par étape : l'exposant est le nombre d'étapes, la base est le nombre de choix.
:::

Quand la question dit « au moins un », il est souvent plus court de **compter le contraire**. Combien de codes à $4$ chiffres contiennent au moins un chiffre répété ? Il y en a $10^4 = 10\,000$ en tout, dont $10 \times 9 \times 8 \times 7 = 5\,040$ sans répétition. Il en reste $10\,000 - 5\,040 = 4\,960$.

:::point id=P1 type=nombre reponse="4536"
Combien existe-t-il de nombres à quatre chiffres, tous différents ? Un nombre à quatre chiffres ne commence pas par $0$.
:::

## Quand l'ordre compte {#S2}

:::definition id=def-factorielle titre="Factorielle"
Pour un entier $n \geq 1$, on note $n!$, « factorielle $n$ », le produit $n \times (n-1) \times \dots \times 2 \times 1$. C'est le nombre de façons de ranger $n$ objets différents, dans l'ordre. On pose $0! = 1$ : il y a une seule façon de ranger zéro objet, ne rien faire.
:::

Les factorielles grandissent très vite : $5! = 120$, $10! = 3\,628\,800$, et $20!$ dépasse deux milliards de milliards.

:::propriete id=prop-arrangements titre="Listes ordonnées sans répétition"
Le nombre de listes ordonnées de $k$ objets différents, pris parmi $n$, est un produit de $k$ facteurs :
$$n \times (n-1) \times \dots \times (n-k+1) = \dfrac{n!}{(n-k)!}.$$
On les appelle des **arrangements**.
:::

:::demonstration de=prop-arrangements
**Idée.** Remplir les places une à une. La première place a $n$ choix, la deuxième $n-1$, et ainsi de suite ; quand on arrive à la place numéro $k$, il reste $n-k+1$ objets. On multiplie. Pour l'écrire avec des factorielles, on remarque que $n!$ contient en plus les facteurs $(n-k) \times \dots \times 1 = (n-k)!$, que la division retire.
:::

:::exemple titre="Trois rôles dans une association"
Une association de $9$ personnes élit un président, un trésorier et un secrétaire, trois personnes différentes. Combien de bureaux ? Dans combien Alice est-elle présidente ?

--- solution ---

1. $9 \times 8 \times 7 = 504$ bureaux.
2. Avec Alice présidente, il reste $8 \times 7 = 56$ façons de donner les deux autres rôles. C'est bien $\dfrac{504}{9}$ : chaque personne préside aussi souvent que les autres.
:::

Quand deux objets doivent rester côte à côte, on les **colle** en un seul bloc. Six personnes s'alignent, et Anne et Karim veulent se toucher : on range $5$ objets ($5! = 120$ façons), puis on range l'intérieur du bloc ($2$ façons), soit $240$ alignements.

:::finance sans_donnees="exemple fictif : cinq variations journalières inventées"
Exemple fictif. Une action connaît sur cinq séances des variations de $+2$ %, $-1$ %, $+3$ %, $-4$ % et $+1$ %. Ces variations auraient pu arriver dans $5! = 120$ ordres. Le prix final est le même dans tous les cas, car multiplier dans un autre ordre donne le même produit. Mais certains contrats regardent le chemin : une option à barrière est annulée si le cours touche un niveau fixé, même s'il finit bien. Pour ces contrats, les $120$ ordres ne se valent pas.
:::

:::point id=P2 type=nombre reponse="2520"
Cinq personnes s'assoient sur une rangée de $7$ chaises numérotées. Combien d'installations différentes ?
:::

## Quand l'ordre ne compte pas {#S3}

On choisit $3$ personnes parmi $5$ pour une réunion. Il y a $5 \times 4 \times 3 = 60$ listes ordonnées. Mais une réunion n'a pas d'ordre : le groupe Anne, Bruno, Clara apparaît dans $3! = 6$ de ces listes. Il y a donc $\dfrac{60}{6} = 10$ groupes.

:::definition id=def-combinaison titre="Combinaisons"
Le nombre de façons de choisir $k$ objets parmi $n$, **sans ordre et sans répétition**, se note $\binom{n}{k}$ et se lit « $k$ parmi $n$ ».
:::

:::propriete id=prop-combinaison titre="Calcul de k parmi n"
Pour $0 \leq k \leq n$ :
$$\binom{n}{k} = \dfrac{n!}{k!\,(n-k)!} = \dfrac{\overbrace{n \times (n-1) \times \dots}^{k \text{ facteurs}}}{k!}.$$
:::

:::demonstration de=prop-combinaison
**Idée.** Compter les listes ordonnées de deux façons. Il y en a $\dfrac{n!}{(n-k)!}$. On peut aussi les fabriquer en choisissant d'abord un groupe, de $\binom{n}{k}$ façons, puis en le rangeant, de $k!$ façons : $\binom{n}{k} \times k!$ listes. Les deux nombres sont égaux, donc $\binom{n}{k} = \dfrac{n!}{k!\,(n-k)!}$.
:::

:::propriete id=prop-symetrie titre="Symétrie"
$\binom{n}{k} = \binom{n}{n-k}$ : choisir les $k$ objets que l'on garde, c'est choisir les $n-k$ que l'on laisse.
:::

Ainsi, $\binom{20}{18} = \binom{20}{2} = \dfrac{20 \times 19}{2} = 190$, sans écrire dix-huit facteurs.

:::exemple titre="Quatre titres parmi onze"
Combien de façons de choisir $4$ titres parmi $11$ ?

--- solution ---

1. Listes ordonnées : $11 \times 10 \times 9 \times 8 = 7\,920$.
2. Ordres d'un même groupe : $4! = 24$.
3. Groupes : $\binom{11}{4} = \dfrac{7\,920}{24} = 330$.
:::

:::python
```python
r = 1
for i in range(5):
    r = r * (12 - i) // (i + 1)
print(r)
```
```sortie
792
```
:::

Ce programme calcule $\binom{12}{5}$ sans grand nombre intermédiaire. La division entière `//` tombe toujours juste : après le tour numéro $i$, la variable `r` vaut $\binom{12}{i+1}$, un nombre entier.

:::attention
« Un comité de $3$ personnes parmi $4$ femmes et $4$ hommes, avec au moins une femme » : choisir une femme ($4$), puis compléter ($21$), donne $84$, plus que les $\binom{8}{3} = 56$ comités possibles ! Un comité avec deux femmes est compté deux fois. Passe par le contraire : $56 - \binom{4}{3} = 56 - 4 = 52$.
:::

Pour choisir le bon modèle, deux questions suffisent. L'ordre compte-t-il ? La répétition est-elle permise ?

| Situation | Ordre | Répétition | Nombre |
|---|---|---|---|
| un code de carte à $4$ chiffres | oui | oui | $10^4 = 10\,000$ |
| un podium parmi $10$ équipes | oui | non | $10 \times 9 \times 8 = 720$ |
| $4$ actions à surveiller parmi $10$ | non | non | $\binom{10}{4} = 210$ |

:::finance faits="loto_nb_combinaisons_numeros,loto_nb_grilles"
Une grille simple du Loto se compose de $5$ numéros parmi $49$, sans ordre, puis d'un numéro Chance parmi $10$. Il y a $\binom{49}{5} = 1\,906\,884$ choix de numéros, donc $1\,906\,884 \times 10 = 19\,068\,840$ grilles. Une grille a une chance sur $19\,068\,840$ de tout avoir. Même calcul du côté des stratégies : avec $20$ indicateurs, il y a $\binom{20}{3} = 1\,140$ façons d'en combiner trois. Si l'on essaie tout et que l'on garde la meilleure, elle peut n'être que la plus chanceuse.
:::

:::point id=P3 type=nombre reponse="1890"
Un gérant compose un portefeuille avec $4$ actions choisies parmi $9$ et $2$ obligations choisies parmi $6$. Combien de compositions possibles ?
:::

## Le triangle et les chemins {#S4}

:::propriete id=prop-pascal titre="Formule de Pascal"
Pour $1 \leq k \leq n-1$ :
$$\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}.$$
:::

:::demonstration de=prop-pascal
**Idée.** Isoler un titre, T, et séparer les groupes de $k$ titres en deux familles. Ceux qui contiennent T se complètent avec $k-1$ titres pris parmi les $n-1$ autres : $\binom{n-1}{k-1}$ groupes. Ceux qui ne le contiennent pas prennent leurs $k$ titres parmi les $n-1$ autres : $\binom{n-1}{k}$ groupes. Chaque groupe est dans une famille et une seule, donc on additionne.
:::

:::definition id=def-triangle titre="Triangle de Pascal"
On range les nombres $\binom{n}{k}$ en lignes : la ligne $n$ va de $k = 0$ à $k = n$. Les deux bouts valent $1$, et chaque autre nombre est la somme des deux nombres placés au-dessus de lui.
:::

Les premières lignes, de haut en bas : $1$, puis $1 \quad 1$, puis $1 \quad 2 \quad 1$, puis $1 \quad 3 \quad 3 \quad 1$. Le $3$ est la somme du $1$ et du $2$ placés au-dessus.

:::attention
On compte les places à partir de zéro. Sur la ligne $1 \quad 4 \quad 6 \quad 4 \quad 1$, le premier nombre est $\binom{4}{0}$, et $\binom{4}{3}$ est le quatrième : $4$, pas $6$.
:::

Un cours monte ou baisse d'un cran à chaque étape. En $n$ étapes, il y a $2^n$ chemins. Combien comptent exactement $k$ hausses ?

:::propriete id=prop-chemins titre="Compter des chemins"
Le nombre de chemins de $n$ étapes qui comptent exactement $k$ hausses est $\binom{n}{k}$. De même, sur une grille, le nombre de chemins qui font $a$ pas à droite et $b$ pas vers le haut est $\binom{a+b}{b}$.
:::

:::demonstration de=prop-chemins
**Idée.** Décrire un chemin par la liste de ses pas. Un chemin de $n$ étapes à $k$ hausses est entièrement connu dès qu'on sait **à quelles étapes** il monte. Il faut donc choisir $k$ étapes parmi $n$, sans ordre : $\binom{n}{k}$ façons. Sur la grille, on choisit de même les $b$ pas vers le haut parmi $a + b$ pas.
:::

Un arbre de prix compte ses chemins de la même façon. Après une étape, chaque nœud est atteint par $1$ chemin ; après deux étapes, par $1$, $2$ et $1$ chemins ; après trois, par $1$, $3$, $3$ et $1$. C'est le triangle de Pascal, couché sur le côté.

:::exemple titre="Finir trois crans plus haut"
Après $9$ étapes, un cours se trouve $3$ crans au-dessus de son départ. Combien de chemins y mènent ?

--- solution ---

1. Avec $h$ hausses, il y a $9 - h$ baisses. L'écart final est $h - (9 - h) = 3$, donc $h = 6$.
2. Chemins : $\binom{9}{6} = \binom{9}{3} = \dfrac{9 \times 8 \times 7}{6} = 84$, sur $2^9 = 512$.
:::

Après $10$ étapes, il y a $1\,024$ chemins, mais seulement $11$ prix finals : seul le nombre de hausses compte, de $0$ à $10$. On dit que l'arbre se recombine. C'est ce qui rend calculables les modèles d'options : avec mille étapes, $1\,001$ prix finals suffisent.

:::point id=P4 type=nombre reponse="210"
La ligne $9$ du triangle de Pascal contient $\binom{9}{3} = 84$ et $\binom{9}{4} = 126$. Combien vaut $\binom{10}{4}$ ?
:::

:::point id=P5 type=nombre reponse="16"
Un cours monte ou baisse d'un cran à chaque étape. En $5$ étapes, combien de chemins finissent **au-dessus** du point de départ ?
:::

## Comme en entretien {#S5}

Aucune de ces questions ne demande de grand calcul. Chacune cache une idée qui remplace le comptage.

**Partager au lieu de compter.** Cinq présentations, A avant B et B avant C : combien d'ordres ? Les $120$ ordres se partagent également entre les $6$ façons de ranger A, B et C. Une seule convient : $\dfrac{120}{6} = 20$.

**Couper en morceaux.** Sur une grille, combien de chemins de $(0 ; 0)$ à $(6 ; 4)$ passent par $(3 ; 2)$ ? On compte les débuts et les fins, puis on multiplie : $\binom{5}{2} \times \binom{5}{2} = 100$.

**Chercher ce qui limite.** Par combien de zéros se termine $100!$ ? Chaque zéro demande un facteur $2$ et un facteur $5$, et les $5$ sont les plus rares. Il y a $20$ multiples de $5$, et $25$, $50$, $75$, $100$ en apportent un second : $24$ zéros.

:::exemple titre="Dix lots identiques pour trois équipes"
De combien de façons peut-on répartir $10$ lots identiques entre $3$ équipes, certaines pouvant ne rien recevoir ?

--- solution ---

1. On aligne $10$ points et on les sépare avec $2$ barres : les points avant la première barre vont à la première équipe, et ainsi de suite.
2. Chaque dessin donne un partage, et chaque partage un seul dessin.
3. Il y a $12$ symboles ; on choisit la place des $2$ barres : $\binom{12}{2} = 66$ partages.
:::

:::resume
- Étapes successives : on multiplie. Avec répétition et ordre : $n^k$.
- Ordre sans répétition : $n \times (n-1) \times \dots$, avec $k$ facteurs, soit $\dfrac{n!}{(n-k)!}$.
- Ni ordre ni répétition : $\binom{n}{k} = \dfrac{n!}{k!\,(n-k)!}$, et $\binom{n}{k} = \binom{n}{n-k}$.
- « Au moins un » : compte le contraire. « J'en choisis un, puis je complète » compte souvent double.
- Pascal : $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$.
- Chemins de $n$ étapes à $k$ hausses : $\binom{n}{k}$, sur $2^n$ chemins en tout.
:::

:::references
- [mit-18-05] couvre : principe multiplicatif, permutations et combinaisons.
- [mit-6-041] couvre : dénombrement appliqué aux probabilités.
- [bertsekas-tsitsiklis] couvre : principe multiplicatif, combinaisons et partages, avec exercices.
- [fdj-loto-chances] couvre : composition d'une grille de Loto et nombre de grilles.
- [jane-street-guide] couvre : questions de dénombrement posées à voix haute.
:::
