## Démêler {#S1}

:::presentation
Trois tarifs cachés dans des factures, des courants dans un circuit, le prix d'un euro promis dans deux ans : chaque fois, plusieurs inconnues sont mêlées dans plusieurs équations. Ce chapitre donne une méthode unique pour les démêler, le pivot de Gauss. Elle marche avec deux inconnues sur un coin de table comme avec un million dans un ordinateur. Et elle dit aussi, sans se tromper, quand la réponse n'existe pas ou n'est pas unique.
:::

:::objectifs
- Voir un système comme des droites qui se croisent, ou comme un mélange de flèches, et l'écrire $AX = B$.
- Résoudre un système de trois équations par le pivot de Gauss, avec échange de lignes si nécessaire.
- Démontrer que les opérations sur les lignes ne changent pas les solutions.
- Dire s'il y a zéro, une ou une infinité de solutions, et les écrire toutes.
- Tester si une famille de vecteurs est libre ou génératrice en comptant les pivots.
:::

Les factures, titres et mélanges de ce chapitre sont des exemples fictifs.

:::definition id=def-systeme titre="Système linéaire"
Un **système linéaire** est une liste d'équations du premier degré portant sur les mêmes inconnues. Une **solution** est une liste de nombres qui vérifie toutes les équations en même temps.
:::

Le couple $(3\,; 2)$ est solution de $\begin{cases} x + 2y = 7 \\ 3x - y = 7 \end{cases}$. Le couple $(1\,; 3)$ ne l'est pas : il vérifie la première équation, pas la seconde.

**Premier regard, par lignes.** Chaque équation à deux inconnues est une droite du plan. Une solution est un point commun. Deux droites se croisent en un point, sont parallèles, ou sont confondues : il y a donc une solution, aucune, ou une infinité.

**Second regard, par colonnes.** Le même système s'écrit $x \begin{pmatrix} 1 \\ 3 \end{pmatrix} + y \begin{pmatrix} 2 \\ -1 \end{pmatrix} = \begin{pmatrix} 7 \\ 7 \end{pmatrix}$ : on cherche les doses de deux flèches pour atteindre une cible.

:::propriete id=prop-ecriture titre="Écriture matricielle"
Un système s'écrit $AX = B$ : une ligne de $A$ par équation, une colonne par inconnue, les inconnues dans la colonne $X$ et les seconds membres dans la colonne $B$.
:::

Pour $\begin{cases} 2x - y = 4 \\ 3x + 5y = 1 \end{cases}$ : $\begin{pmatrix} 2 & -1 \\ 3 & 5 \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 4 \\ 1 \end{pmatrix}$. Les inconnues doivent être rangées dans le même ordre à chaque ligne.

## Le pivot de Gauss {#S2}

Certains systèmes se résolvent presque tout seuls : $\begin{cases} x + 2y - z = 5 \\ y + 3z = 11 \\ 2z = 6 \end{cases}$ donne $z = 3$, puis $y = 2$, puis $x = 4$. On entre par la dernière ligne et on remonte.

:::definition id=def-echelonne titre="Système échelonné, pivot"
Un système est **échelonné** quand chaque ligne non nulle commence strictement plus à droite que la précédente, et que les lignes nulles sont en bas. Le premier coefficient non nul d'une ligne est son **pivot**.
:::

:::propriete id=prop-operations titre="Opérations permises"
Ces trois opérations ne changent pas l'ensemble des solutions :

1. échanger deux lignes ;
2. multiplier une ligne par un nombre **non nul** ;
3. ajouter à une ligne un multiple d'une **autre** ligne, par exemple $L_2 \leftarrow L_2 - 3L_1$ (la flèche se lit « devient »).
:::

:::demonstration de=prop-operations
**Idée.** On montre que toute solution de l'ancien système est solution du nouveau, puis l'inverse. On le fait pour $L_2 \leftarrow L_2 - 3L_1$.

1. Si une liste de nombres vérifie $L_1$ et $L_2$, elle vérifie $L_2 - 3L_1$ : on retire des quantités égales aux deux membres. L'ancien système entraîne le nouveau.
2. Dans le nouveau système, $L_1$ n'a pas changé. En ajoutant $3L_1$ à la nouvelle deuxième ligne, on retrouve $L_2$. Le nouveau système entraîne l'ancien.
3. Les deux systèmes ont donc exactement les mêmes solutions. Un échange se défait par un échange, une multiplication par $k \neq 0$ par une division par $k$ : le raisonnement est le même.
:::

:::attention
Multiplier une ligne par $0$ la fait disparaître : aucune opération ne la ramène. Et quand tu modifies une ligne, modifie **aussi son second membre** : c'est l'oubli le plus fréquent.
:::

:::methode titre="Le pivot de Gauss"
1. Mets en haut une ligne où la première inconnue apparaît, si possible avec le coefficient $1$.
2. Sers-t'en pour éliminer cette inconnue de toutes les lignes du dessous.
3. Oublie la première ligne et recommence avec les suivantes, jusqu'à l'escalier.
4. Regarde s'il reste une ligne sans inconnue. Sinon, remonte.
5. Contrôle la solution dans toutes les équations de départ.
:::

:::exemple titre="Trois équations, trois inconnues"
Résous $\begin{cases} x + y + z = 6 \\ x + 2y + 3z = 14 \\ 2x + y - z = 1 \end{cases}$.

--- solution ---

1. $L_2 \leftarrow L_2 - L_1$ : $y + 2z = 8$. $L_3 \leftarrow L_3 - 2L_1$ : $-y - 3z = -11$.
2. $L_3 \leftarrow L_3 + L_2$ : $-z = -3$.
3. On remonte : $z = 3$, $y = 8 - 6 = 2$, $x = 6 - 2 - 3 = 1$.
4. Contrôle : $1 + 4 + 9 = 14$ et $2 + 2 - 3 = 1$. La solution est $(1\,; 2\,; 3)$.
:::

:::exemple titre="Quand le pivot est nul"
Résous $\begin{cases} y + z = 5 \\ x + 2y + z = 8 \\ 2x - y + z = 3 \end{cases}$.

--- solution ---

1. La première ligne n'a pas de $x$ : on l'échange avec la deuxième. $\begin{cases} x + 2y + z = 8 \\ y + z = 5 \\ 2x - y + z = 3 \end{cases}$.
2. $L_3 \leftarrow L_3 - 2L_1$ : $-5y - z = -13$. Puis $L_3 \leftarrow L_3 + 5L_2$ : $4z = 12$.
3. On remonte : $z = 3$, $y = 2$, $x = 8 - 4 - 3 = 1$.
:::

:::python
```python
L1 = [1, 2, -1, 2]
L2 = [2, 5, 1, 11]
ligne = []
for i in range(4):
    ligne.append(L2[i] - 2 * L1[i])
print(ligne)
```
```sortie
[0, 1, 3, 7]
```
:::

La dernière case de chaque liste est le second membre : la boucle ne peut pas l'oublier.

:::point id=P1 type=vecteur reponse="(2 ; -1 ; 3)"
Résous $\begin{cases} x + y + z = 4 \\ x + 2y - z = -3 \\ 2x + 3y + z = 4 \end{cases}$. Donne le triplet $(x\,; y\,; z)$.
:::

## Zéro, une, une infinité {#S3}

:::propriete id=prop-nombre titre="Nombre de solutions"
Une fois le système échelonné :

- s'il reste une ligne $0 = c$ avec $c \neq 0$, il n'y a **aucune** solution ;
- sinon, s'il y a un pivot pour chaque inconnue, il y a **une seule** solution ;
- sinon, il y a **une infinité** de solutions.
:::

Une ligne $0 = 0$ n'est pas un problème : elle dit qu'une équation répétait les autres.

:::definition id=def-libre titre="Inconnue libre"
Une inconnue **libre** est une inconnue sans pivot. On lui donne une valeur quelconque $t$, et les autres inconnues s'expriment à l'aide de $t$.
:::

:::exemple titre="Toutes les solutions"
Résous $\begin{cases} x + y + z = 2 \\ x - y + 2z = 1 \\ 3x + y + 4z = 5 \end{cases}$.

--- solution ---

1. $L_2 - L_1$ : $-2y + z = -1$. $L_3 - 3L_1$ : $-2y + z = -1$. La dernière ligne devient $0 = 0$.
2. Deux pivots, trois inconnues : une inconnue est libre. On choisit $y = t$, ce qui évite les fractions.
3. $z = 2t - 1$, puis $x = 2 - t - (2t - 1) = 3 - 3t$.
4. Les solutions sont tous les triplets $(3 - 3t\,; t\,; 2t - 1)$. Avec $t = 1$ : $(0\,; 1\,; 1)$, qui vérifie bien les trois équations.
:::

En choisissant $z = t$, on aurait écrit $\left(\dfrac{3 - 3t}{2}\,; \dfrac{1 + t}{2}\,; t\right)$. Les formules sont différentes, la droite de solutions est la même.

:::attention
« Une infinité de solutions » ne veut pas dire « n'importe quel triplet ». Le triplet $(0\,; 0\,; 0)$ ne vérifie pas la première équation de l'exemple.
:::

:::finance sans_donnees="exemple fictif : deux titres et leurs prix inventés"
Exemple fictif. Un titre paie $100$ € dans un an et coûte $96$ €. Un autre paie $4$ € dans un an et $104$ € dans deux ans, et coûte $99{,}52$ €. Si $a$ et $b$ sont les valeurs d'aujourd'hui d'un euro promis dans un an et dans deux ans : $\begin{cases} 100a = 96 \\ 4a + 104b = 99{,}52 \end{cases}$. Le système est en escalier, dans l'autre sens : $a = 0{,}96$, puis $b = 0{,}92$. Avec ces deux nombres, on calcule le prix de tout titre qui paie à ces deux dates.
:::

:::point id=P2 type=nombre reponse="2"
Pour quelle valeur de $k$ le système $\begin{cases} 3x - 6y = 4 \\ -x + ky = 5 \end{cases}$ n'a-t-il aucune solution ?
:::

:::point id=P3 type=expression variables=t reponse="7 + 4t"
On écrit les solutions de $x - 4y = 7$ en posant $y = t$. Combien vaut $x$, en fonction de `t` ?
:::

## Le pivot tranche {#S4}

Une famille de vecteurs est **libre** quand la seule combinaison nulle est celle dont tous les coefficients sont nuls, **génératrice** quand ses combinaisons atteignent tout. Dans les deux cas, on range les vecteurs en colonnes : les coefficients cherchés sont alors les inconnues d'un système.

:::propriete id=prop-famille titre="Tester une famille avec le pivot"
On range les vecteurs en colonnes et on échelonne le tableau.

- Un pivot dans **chaque colonne** : la famille est libre.
- Un pivot dans **chaque ligne** : la famille est génératrice.
- Les deux à la fois : c'est une base.
:::

:::exemple titre="Trois vecteurs de l'espace"
La famille $(1\,; 2\,; 1)$, $(2\,; 5\,; 3)$, $(1\,; 4\,; 3)$ est-elle libre ?

--- solution ---

1. En colonnes : $\begin{pmatrix} 1 & 2 & 1 \\ 2 & 5 & 4 \\ 1 & 3 & 3 \end{pmatrix}$.
2. $L_2 - 2L_1$ : $(0\,; 1\,; 2)$. $L_3 - L_1$ : $(0\,; 1\,; 2)$. Puis $L_3 - L_2$ : $(0\,; 0\,; 0)$.
3. Deux pivots pour trois colonnes : la famille est liée. Une ligne sans pivot : elle n'est pas génératrice non plus.
4. La troisième colonne de l'escalier, $\begin{pmatrix} 1 \\ 2 \\ 0 \end{pmatrix}$, vaut $-3$ fois la première plus $2$ fois la deuxième. Donc $(1\,; 4\,; 3) = -3(1\,; 2\,; 1) + 2(2\,; 5\,; 3)$.
:::

Dans l'espace, une base a donc toujours trois vecteurs : il faut trois pivots, un par ligne et un par colonne.

:::point id=P4 type=nombre reponse="2"
On range $(1\,; 1\,; 0)$, $(0\,; 1\,; 1)$ et $(1\,; 0\,; -1)$ en colonnes, puis on échelonne. Combien de pivots trouve-t-on ?
:::

## Comme un quant {#S5}

Avant de lancer le pivot, regarde le système. Une symétrie, une somme ou une ligne répétée fait parfois tout le travail.

:::exemple titre="Trois sommes deux à deux"
A et B ont $50$ € à eux deux, B et C $70$ €, A et C $60$ €. Combien chacun ?

--- solution ---

1. **Comment y penser.** Chacun est compté deux fois dans la somme des trois équations.
2. $50 + 70 + 60 = 180$ : le total est $90$ €.
3. A a $90 - 70 = 20$ €, B a $30$ €, C a $40$ €.
:::

:::exemple titre="Quatre amis en cercle"
A et B ont $50$ €, B et C $70$ €, C et D $80$ €. Peut-on trouver A en mesurant aussi D et A ?

--- solution ---

1. **Comment y penser.** $(A + B) + (C + D)$ et $(B + C) + (D + A)$ comptent tous les deux tout le monde.
2. D et A ont donc $130 - 70 = 60$ € : cette quatrième somme était prévisible, elle n'apprend rien.
3. Trois informations pour quatre inconnues : il reste une inconnue libre. A ne peut pas être trouvé.
:::

Le nombre d'opérations du pivot grandit comme $n^3$ : dix fois plus d'inconnues demandent mille fois plus de calculs. C'est pourquoi les grands calculs cherchent d'abord les zéros et les symétries.

Retour aux factures. Trois factures de $100$, $200$ et $300$ km, avec $2$, $4$ et $6$ palettes, à $190$, $340$ et $490$ €, donnent deux pivots seulement. La quatrième facture, $100$ km et $6$ palettes pour $250$ €, sort de la droite : quatre palettes de plus coûtent $60$ €, donc une palette coûte $15$ €. Comme $100$ km et $2$ palettes de plus coûtent $150$ €, un kilomètre coûte $1{,}20$ €. Le forfait est $190 - 120 - 30 = 40$ €.

:::resume
- Un système se lit par lignes (des droites) ou par colonnes (un mélange de flèches) ; il s'écrit $AX = B$.
- Trois opérations permises : échanger, multiplier par un nombre non nul, ajouter un multiple d'une autre ligne. Le second membre suit toujours.
- Pivot de Gauss : escalier vers le bas, puis remontée, puis contrôle.
- Ligne $0 = c$ avec $c \neq 0$ : aucune solution. Un pivot par inconnue : une seule. Sinon : une infinité, écrite avec une inconnue libre $t$.
- Famille en colonnes : un pivot par colonne, libre ; un pivot par ligne, génératrice ; les deux, base.
- Le nombre d'équations ne décide de rien : seuls les pivots comptent.
:::

:::references
- [exo7-algebre] couvre : les systèmes linéaires et le pivot de Gauss ; en français, gratuit.
- [mit-18-06] couvre : l'élimination, vue par lignes puis par colonnes, en vidéo ; en anglais.
- [strang-linear-algebra] couvre : les systèmes $AX = B$ et leurs solutions, avec des applications ; en anglais.
:::
