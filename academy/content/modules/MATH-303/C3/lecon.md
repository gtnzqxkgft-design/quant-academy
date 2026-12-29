## Mille inconnues {#S1}

:::presentation
Tu sais déjà résoudre un petit système à la main. Ce chapitre le fait faire à une machine : éliminer, choisir le bon pivot, garder le travail pour plus tard. Il montre aussi pourquoi certains systèmes donnent des réponses absurdes, même avec un programme juste.
:::

:::objectifs
- Résoudre un système triangulaire, à la main et en Python.
- Programmer une étape de l'élimination de Gauss.
- Choisir un pivot, et expliquer pourquoi.
- Réutiliser une factorisation $LU$.
- Prévoir l'erreur à partir du conditionnement.
- Approcher une solution par itérations.
:::

## Remonter {#S2}

:::propriete id=met-remontee titre="Remontée"
On résout la dernière équation, qui n'a qu'une inconnue. Puis on monte d'une ligne : on retire les termes connus, et l'on divise par le coefficient de la diagonale. Coût : environ $\frac{n^2}{2}$ multiplications.
:::

:::point id=P1 type=nombre reponse="3"
$2x + y = 8$ et $3y = 6$. Que vaut $x$ ?
:::

## Éliminer {#S3}

:::propriete id=met-gauss titre="Élimination de Gauss"
Pour chaque colonne, on choisit un **pivot**. Pour chaque ligne du dessous, on calcule le multiplicateur : le nombre à effacer, divisé par le pivot. Puis on retire la ligne du pivot, fois ce multiplicateur. Coût : environ $\frac{n^3}{3}$ opérations.
:::

:::demonstration de=met-gauss
À la colonne $k$, il reste $n - k$ lignes à traiter, avec environ $n - k$ nombres à modifier dans chacune. Le total est la somme des carrés $1^2 + 2^2 + \dots + (n-1)^2$, dont le terme dominant est $\frac{n^3}{3}$.
:::

:::point id=P2 type=nombre reponse="1.5"
La ligne du pivot commence par 4, la ligne du dessous par 6. Quel est le multiplicateur ?
:::

## Choisir le pivot {#S4}

:::definition id=def-pivot-partiel titre="Pivot partiel"
Avant d'éliminer une colonne, on échange les lignes pour prendre comme pivot le nombre le plus grand en valeur absolue. Tous les multiplicateurs restent alors entre −1 et 1.
:::

Un pivot minuscule donne un multiplicateur énorme. Les chiffres de l'autre ligne disparaissent dans l'arrondi.

:::point id=P3 type=nombre reponse="-5"
Une colonne contient 0,01, puis −5, puis 3. Quel nombre faut-il prendre comme pivot ?
:::

## Garder le travail {#S5}

:::propriete id=prop-lu titre="Factorisation LU"
L'élimination écrit $A = LU$. $U$ est le système triangulaire obtenu. $L$ contient les multiplicateurs, avec des 1 sur sa diagonale. Résoudre $Ax = b$ revient à résoudre $Ly = b$, puis $Ux = y$.
:::

:::demonstration de=prop-lu
Si $A = LU$, alors $Ax = L(Ux)$. On pose $y = Ux$. L'équation $Ax = b$ devient $Ly = b$ : on descend. Une fois $y$ connu, il reste $Ux = y$ : on remonte. En pratique, on note aussi les échanges de lignes.
:::

:::point id=P4 type=nombre reponse="4"
$Ly = b$ s'écrit ici : $y_1 = 3$ et $2 y_1 + y_2 = 10$. Que vaut $y_2$ ?
:::

## Le système fragile {#S6}

:::definition id=def-amplification titre="Conditionnement d'un système"
C'est le plus grand facteur par lequel l'erreur relative des données peut être multipliée dans la solution. Avec 16 chiffres en machine et un conditionnement de $10^k$, il reste environ $16 - k$ chiffres justes.
:::

:::attention
Un petit écart dans les équations ne prouve pas que la solution est juste.
:::

:::point id=P5 type=nombre reponse="10" unite="%"
Le conditionnement vaut 1 000. Les données sont fausses de 0,01 %. Quelle est l'erreur du résultat, au pire ?
:::

## Avancer pas à pas {#S7}

:::definition id=def-point-fixe titre="Point fixe"
Un nombre $x$ tel que $g(x) = x$. Si la pente de $g$ reste entre −1 et 1 autour de lui, répéter $x \mapsto g(x)$ en rapproche.
:::

:::propriete id=met-jacobi titre="Méthode de Jacobi"
Chaque équation donne l'inconnue de sa diagonale, à partir des anciennes valeurs des autres. On répète. La méthode converge si chaque coefficient diagonal dépasse, en valeur absolue, la somme des autres coefficients de sa ligne.
:::

:::demonstration de=met-jacobi
À chaque pas, l'erreur sur une inconnue est une somme des erreurs des autres, multipliées par leurs coefficients et divisées par le coefficient diagonal. Si la diagonale domine, cette fraction reste inférieure à un nombre $q < 1$. La plus grande erreur est donc multipliée par $q$ au plus, à chaque pas : elle tend vers 0.
:::

:::point id=P6 type=nombre reponse="4.5"
On répète $x \mapsto \frac{x}{2} + 3$ à partir de 0. Où est-on après deux pas ?
:::

## Comme un quant {#S8}

:::exemple titre="Choisir une méthode"
Trois systèmes arrivent sur ton bureau. Comment résous-tu chacun ?

--- solution ---

1. **Trente risques, trente instruments**, un seul calcul : élimination avec pivot.
2. **Le même portefeuille**, mille scénarios : on factorise une fois, puis on résout mille fois.
3. **Un réseau de deux millions de nœuds**, quelques voisins chacun : méthode itérative.
4. Dans les trois cas, on regarde le conditionnement. S'il est énorme, on revient aux données : deux instruments se ressemblent-ils trop ?
:::

**Ton tour.** Écris un système de deux équations presque parallèles. Résous-le, change une donnée de 1 %, et résous-le encore.

## Récapitulatif {#S9}

:::resume
- Triangulaire : on remonte.
- Gauss : pivot, multiplicateur, soustraction.
- Pivot partiel : le plus grand en valeur absolue.
- $A = LU$ : une factorisation, beaucoup de seconds membres.
- Conditionnement $10^k$ : $k$ chiffres perdus.
- Immense et presque vide : on itère.
:::

:::references
- [driscoll-braun-fnc] couvre : les systèmes linéaires, le pivot, la factorisation LU et le conditionnement ; en anglais.
- [mit-18-330] couvre : l'algèbre linéaire numérique de base ; en anglais.
:::
