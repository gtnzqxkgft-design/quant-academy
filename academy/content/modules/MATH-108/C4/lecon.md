## Dedans ou dehors {#S1}

:::presentation
Un train de nuit, une cuisine, une passagère allergique. Deux personnes trient les mêmes plats avec des phrases qui se ressemblent, et n'obtiennent pas la même liste. Quand deux descriptions donnent-elles le même ensemble ? Ce chapitre répond avec un seul geste : prendre un élément, et le suivre. S'il entre d'un côté sans entrer de l'autre, l'affaire est réglée. S'il entre partout, quel qu'il soit, tu tiens une preuve.
:::

:::objectifs
- Distinguer un élément et une partie, et lire $\in$ et $\subset$ sans les confondre.
- Réunir, croiser, retirer, prendre le complémentaire, et compter les quatre régions.
- Prouver une inclusion en suivant un élément quelconque, ou la casser avec un seul.
- Prouver que deux ensembles sont égaux par double inclusion.
- Compter les couples d'un produit et les parties d'un ensemble.
:::

Le train, sa cuisine, ses plats et ses passagers sont des exemples fictifs.

:::definition id=def-ensemble titre="Ensemble, élément"
Un **ensemble** est une collection d'objets, ses **éléments**. On écrit $x \in E$ pour « $x$ est un élément de $E$ », et $x \notin E$ dans le cas contraire. On le décrit par une liste, $\{2\,; 5\,; 7\}$, ou par une condition : $\{n \in \mathbb{N} : n^2 \leq 30\}$ se lit « les entiers naturels $n$ tels que $n^2 \leq 30$ ». L'ordre et les répétitions ne comptent pas : $\{5\,; 2\,; 2\} = \{2\,; 5\}$.
:::

Un ensemble peut lui-même être un élément, comme un sac fermé dans une caisse. $\{4\,; \{4\,; 9\}\,; 7\}$ a trois éléments : le nombre $4$, l'ensemble $\{4\,; 9\}$, le nombre $7$. Le nombre $9$ n'en est pas un : il est resté dans son sac.

:::definition id=def-partie titre="Partie, inclusion"
$A \subset B$ se lit « $A$ est **inclus** dans $B$ », ou « $A$ est une **partie** de $B$ » : tout élément de $A$ est un élément de $B$. L'égalité est permise : $B \subset B$. L'**ensemble vide**, noté $\varnothing$, n'a aucun élément ; il est inclus dans tout ensemble, car il n'a aucun élément pour trahir la promesse.
:::

:::attention
**Élément ou partie.** Avec $B = \{1\,; 2\,; 3\}$, on a $2 \in B$ et $\{2\} \subset B$, mais $\{2\} \notin B$. Devant $\in$, demande : est-ce posé dedans ? Devant $\subset$ : si je vide le sac, tout est-il déjà dedans ?
:::

Un livre peut écrire $\subseteq$ quand l'égalité est permise. Ici, $\subset$ la permet toujours. Pour l'exclure, on le dit : « $A \subset B$ et $A \neq B$ ».

:::point id=P1 type=ensemble forme=numeros reponse="{1 ; 3 ; 5}"
$E = \{0\,; 4\,; 9\}$. Quelles écritures sont vraies ?

1. $4 \in E$
2. $\{4\} \in E$
3. $\{0\,; 9\} \subset E$
4. $9 \subset E$
5. $\varnothing \subset E$

Écris les numéros.
:::

## Quatre étagères {#S2}

Deux ensembles $A$ et $B$ découpent un grand ensemble $E$ en quatre régions : dans $A$ seulement, dans $B$ seulement, dans les deux, dans aucun. Chaque élément de $E$ est dans une région, et une seule.

:::definition id=def-operations titre="Réunion, intersection, différence, complémentaire"
Soient $A$ et $B$ deux parties de $E$.

- $A \cap B$, l'**intersection** : les éléments qui sont dans $A$ **et** dans $B$.
- $A \cup B$, la **réunion** : les éléments qui sont dans $A$ **ou** dans $B$, ou dans les deux.
- $A \setminus B$, « $A$ privé de $B$ » : les éléments de $A$ qui ne sont pas dans $B$.
- $E \setminus A$, le **complémentaire** de $A$ dans $E$ : les éléments de $E$ qui ne sont pas dans $A$. Les livres de probabilités l'écrivent aussi $\overline{A}$.
:::

Avec $A = \{1\,; 2\,; 3\,; 4\}$ et $B = \{3\,; 4\,; 5\}$ : $A \setminus B = \{1\,; 2\}$ et $B \setminus A = \{5\}$. L'ordre compte, comme dans une soustraction. Mais « privé de » n'est pas « moins » : $A$ a $4$ éléments, $B$ en a $3$, et $A \setminus B$ en a $2$. On ne retire que ce qui était là.

:::methode titre="Compter deux ensembles qui se croisent"
1. Place d'abord les éléments communs, au milieu.
2. Retire-les de chaque total pour trouver les deux bords.
3. Additionne les trois morceaux : c'est la réunion.
4. Le reste est dehors. Contrôle que les quatre régions refont le total.
:::

:::exemple titre="Soixante-dix passagers au wagon-bar"
$30$ ont pris un café, $20$ un dessert, $12$ les deux. Combien n'ont rien pris de tout cela ?

--- solution ---

1. Au milieu : $12$.
2. Café seul : $30 - 12 = 18$. Dessert seul : $20 - 12 = 8$.
3. La réunion : $18 + 12 + 8 = 38$.
4. Dehors : $70 - 38 = 32$. Contrôle : $18 + 12 + 8 + 32 = 70$.
:::

:::propriete id=prop-de-morgan titre="Lois de De Morgan"
Soient $A$ et $B$ deux parties de $E$. Alors
$$E \setminus (A \cup B) = (E \setminus A) \cap (E \setminus B) \qquad \text{et} \qquad E \setminus (A \cap B) = (E \setminus A) \cup (E \setminus B).$$
:::

La première dit « ni l'un, ni l'autre ». La seconde dit « pas les deux à la fois ». Un plat avec du gluten et sans lait passe la seconde, pas la première. La première loi est démontrée plus loin ; pour la seconde, vérifie les quatre régions une par une : les deux membres refusent la même, celle du milieu.

:::finance sans_donnees="exemple fictif : deux fonds inventés, sans nom ni cours de bourse"
Un fonds est un panier d'entreprises. Un premier en contient $40$, un second $50$, et leur réunion $62$. Ils ont donc $40 + 50 - 62 = 28$ entreprises communes. Acheter les deux ne donne pas $90$ entreprises différentes : l'intersection mesure ce que l'on possède en double.
:::

:::point id=P2 type=nombre reponse="8"
Dans une voiture, $45$ passagers. $25$ ont un livre, $18$ ont un casque, et $10$ n'ont ni l'un ni l'autre. Combien ont les deux ?
:::

## Suivre un élément {#S3}

:::propriete id=prop-inclusion titre="Prouver ou casser une inclusion"
- Pour **prouver** $A \subset B$ : « Soit $x \in A$ », on traduit, on raisonne, et on arrive à « donc $x \in B$ ». On ne suppose rien de plus sur $x$ : il parle pour tous les éléments de $A$.
- Pour **casser** $A \subset B$ : un seul élément de $A$ qui n'est pas dans $B$ suffit.
:::

:::exemple titre="Les multiples de six sont pairs"
Prouver que l'ensemble des multiples de $6$ est inclus dans l'ensemble des nombres pairs.

--- solution ---

1. Soit $n$ un multiple de $6$. Il existe un entier $k$ tel que $n = 6k$.
2. Alors $n = 2 \times 3k$, et $3k$ est un entier.
3. Donc $n$ est pair. L'inclusion est prouvée. L'inverse est faux : $2$ est pair, et ce n'est pas un multiple de $6$.
:::

:::attention
**Un exemple n'est pas un élément quelconque.** « $12$ est un multiple de $6$, et $12$ est pair » ne prouve rien sur $18$. La lettre $n$, elle, n'a pas d'autre propriété que celle de la première ligne.
:::

Quand la condition porte sur un carré, surveille les deux bouts. Pour que $[-3\,; 2]$ soit inclus dans $\{x \in \mathbb{R} : x^2 \leq k\}$, il faut que $k$ dépasse ou égale $x^2$ pour **tous** les $x$ de l'intervalle. Le bout $2$ ne demande que $4$ ; le bout $-3$ demande $9$. C'est lui qui commande.

:::propriete id=prop-retourne titre="Le complémentaire retourne l'inclusion"
Soient $A$ et $B$ deux parties de $E$. Si $A \subset B$, alors $E \setminus B \subset E \setminus A$.
:::

:::demonstration de=prop-retourne
Soit $x \in E \setminus B$ : $x$ est dans $E$, et pas dans $B$. Si $x$ était dans $A$, il serait dans $B$, puisque $A \subset B$ : contradiction. Donc $x \notin A$, et $x \in E \setminus A$. On a prouvé $E \setminus B \subset E \setminus A$.
:::

En cuisine : tout plat au fromage contient du lait, donc tout plat sans lait est sans fromage. C'est la contraposée, écrite avec des ensembles.

:::point id=P3 type=ensemble forme=numeros reponse="{1 ; 3 ; 4}"
$A$ est l'ensemble des multiples de $12$. Dans lesquels de ces ensembles $A$ est-il inclus ?

1. les multiples de $3$
2. les multiples de $24$
3. les nombres pairs
4. les multiples de $6$
5. les multiples de $8$

Écris les numéros.
:::

## Deux flèches pour une égalité {#S4}

:::definition id=def-double-inclusion titre="Double inclusion"
$A = B$ signifie que $A$ et $B$ ont exactement les mêmes éléments. Pour le prouver par **double inclusion**, on prouve $A \subset B$, puis $B \subset A$.
:::

:::python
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
:::

`n % 4` est le reste de la division de $n$ par $4$ ; `range(1, 41)` va de $1$ à $40$. Les multiples communs de $4$ et de $6$ commencent à $12$, pas à $24$. « Multiple de $4$ et de $6$ » et « multiple de $24$ » ne décrivent donc pas le même ensemble : $12$ les sépare. Une liste arrêtée à $40$ suffit pour casser une égalité, jamais pour en prouver une.

:::propriete id=prop-deux-trois titre="Multiples de deux et de trois"
Les entiers qui sont multiples de $2$ **et** de $3$ sont exactement les multiples de $6$.
:::

:::demonstration de=prop-deux-trois
**Première flèche.** Soit $n$ un multiple de $6$ : $n = 6k$, avec $k$ entier. Alors $n = 2 \times 3k = 3 \times 2k$ : $n$ est un multiple de $2$ et de $3$.

**Seconde flèche.** Soit $n$ un multiple de $2$ et de $3$ : il existe des entiers $a$ et $b$ tels que $n = 2a$ et $n = 3b$. Alors $3n = 6a$ et $2n = 6b$, donc $n = 3n - 2n = 6(a - b)$. Or $a - b$ est un entier : $n$ est un multiple de $6$.

Les deux inclusions sont vraies : les deux ensembles sont égaux.
:::

:::attention
**Une seule flèche ne fait pas une égalité.** Tout carré d'entier s'écrit $3m$ ou $3m + 1$. Mais $3$ s'écrit $3m$ et n'est pas un carré : l'inclusion est vraie, l'égalité est fausse.
:::

:::demonstration de=prop-de-morgan
On prouve la première loi : $E \setminus (A \cup B) = (E \setminus A) \cap (E \setminus B)$.

**Première flèche.** Soit $x \in E \setminus (A \cup B)$. $x$ est dans $E$, mais pas dans la réunion : il n'est donc ni dans $A$, ni dans $B$. Alors $x \in E \setminus A$ et $x \in E \setminus B$, donc $x \in (E \setminus A) \cap (E \setminus B)$.

**Seconde flèche.** Soit $x \in (E \setminus A) \cap (E \setminus B)$. $x$ est dans $E$, $x \notin A$ et $x \notin B$. S'il était dans $A \cup B$, il serait dans $A$ ou dans $B$ : c'est exclu. Donc $x \in E \setminus (A \cup B)$.

La seconde loi se vérifie sur les quatre régions ; sa rédaction est un bon entraînement.
:::

L'inclusion compare les ensembles, mais pas tous : ni $\{1\,; 2\}$ ni $\{2\,; 3\}$ n'est inclus dans l'autre.

:::point id=P4 type=expression reponse="2b - a" variables=a,b
$n$ est un multiple de $3$ et de $5$ : $n = 3a$ et $n = 5b$, avec $a$ et $b$ entiers. Complète : $n = 6n - 5n = 15 \times (\dots)$. Tape seulement ce qui remplace les points.
:::

## Fabriquer des ensembles neufs {#S5}

:::definition id=def-produit titre="Couple, produit cartésien"
Un **couple** $(x\,; y)$ est formé de deux objets rangés : un premier, un second. $(1\,; 4) \neq (4\,; 1)$, alors que $\{1\,; 4\} = \{4\,; 1\}$. Le **produit cartésien** $E \times F$ est l'ensemble de tous les couples $(x\,; y)$ avec $x \in E$ et $y \in F$. Si $E$ a $p$ éléments et $F$ en a $q$, il contient $p \times q$ couples.
:::

:::exemple titre="Des réservations qui ne font pas un produit"
Trois réservations : $(1\,; 4)$, $(2\,; 7)$, $(3\,; 4)$, où le premier nombre est la voiture et le second la place. Est-ce un produit ?

--- solution ---

1. Si c'était $E \times F$, les voitures $1$, $2$, $3$ seraient dans $E$, et les places $4$, $7$ dans $F$.
2. Le produit contiendrait alors $3 \times 2 = 6$ couples, dont $(1\,; 7)$.
3. Il n'y en a que $3$ : ce n'est pas un produit. Garder deux listes séparées ferait perdre qui va avec qui.
:::

:::definition id=def-parties titre="Ensemble des parties"
$\mathcal{P}(E)$ est l'ensemble de toutes les parties de $E$. Ses éléments sont des ensembles : $A \in \mathcal{P}(E)$ veut dire $A \subset E$. Il contient toujours $\varnothing$ et $E$. Par exemple, $\mathcal{P}(\{1\,; 2\}) = \{\varnothing\,; \{1\}\,; \{2\}\,; \{1\,; 2\}\}$.
:::

:::propriete id=prop-parties titre="Nombre de parties"
Un ensemble à $n$ éléments a $2^n$ parties.
:::

:::demonstration de=prop-parties
Par récurrence. **Départ** : $\varnothing$ a une seule partie, lui-même, et $2^0 = 1$. **Marche** : supposons qu'un ensemble à $n$ éléments ait $2^n$ parties, et ajoutons un élément $c$. Les parties sans $c$ sont les $2^n$ anciennes. Celles avec $c$ s'obtiennent en ajoutant $c$ à chacune des anciennes : encore $2^n$. En tout, $2^n + 2^n = 2^{n+1}$. L'énoncé est vrai pour tout entier naturel $n$.
:::

L'informatique s'en sert : sous Linux, un fichier peut être lu, écrit, exécuté. Un jeu de droits est une partie de ces trois-là : il y en a $2^3 = 8$, codés de $0$ à $7$ avec $4$, $2$ et $1$.

:::point id=P5 type=nombre reponse="7"
Un ensemble a $128$ parties. Combien a-t-il d'éléments ?
:::

## Comme un quant {#S6}

Les questions sur les ensembles se règlent rarement en dessinant tout. On suit un élément, ou on compte ceux qui manquent.

:::methode titre="Quatre réflexes"
1. « Au moins combien ont tout ? » : compte ceux à qui il manque quelque chose.
2. « Est-ce la même liste ? » : cherche un élément qui les sépare, région par région.
3. « Combien de façons de choisir des ensembles ? » : suis **un** élément et compte ses places.
4. « Autant de l'un que de l'autre ? » : trouve un geste qui marie les deux camps.
:::

:::exemple titre="Cent dossiers de prêt"
Sur $100$ dossiers, $80$ ont une date, $90$ une signature, $95$ un justificatif. Combien ont au moins, à coup sûr, les trois à la fois ?

--- solution ---

1. Il manque la date à $20$ dossiers, la signature à $10$, le justificatif à $5$.
2. Au pire, ce sont des dossiers tous différents : $20 + 10 + 5 = 35$.
3. Il en reste au moins $100 - 35 = 65$.
4. En deux phrases : « Je compte ceux à qui il manque une pièce : au plus $35$. Donc au moins $65$ sont complets. »
:::

:::resume
- $x \in E$ : $x$ est posé dedans. $A \subset E$ : tout ce que contient $A$ est déjà dans $E$. $\varnothing$ est inclus dans tout ensemble.
- Deux ensembles découpent $E$ en quatre régions. On remplit le milieu d'abord.
- « Ni l'un ni l'autre » est le complémentaire de la réunion ; « pas les deux » est celui de l'intersection.
- Inclusion : « soit $x \in A$ », puis « donc $x \in B$ ». Un seul élément suffit à la casser.
- Égalité : deux inclusions, dans les deux sens.
- $E \times F$ : tous les couples, premier dans $E$, second dans $F$. $\mathcal{P}(E)$ : toutes les parties, $2^n$ pour $n$ éléments.
:::

:::references
- [exo7-algebre] couvre : ensembles, inclusion, réunion, intersection, complémentaire, produit cartésien ; en français.
- [lehman-mcs] couvre : ensembles, ensemble des parties et comptages, très progressif ; en anglais.
:::
