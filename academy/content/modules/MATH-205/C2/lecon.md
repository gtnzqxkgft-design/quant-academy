## Un échiquier abîmé {#S1}

:::presentation
La récurrence prouve une infinité de cas avec deux vérifications. Ce chapitre va plus loin que la version simple : la récurrence forte, qui s'appuie sur tous les cas d'avant, et l'invariant, une propriété que rien ne change. Tu verras aussi des preuves fausses, très convaincantes, pour apprendre à trouver leur défaut.
:::

:::objectifs
- Rédiger une récurrence : départ, supposition, pas, conclusion.
- Reconnaître quand il faut supposer tous les cas d'avant.
- Trouver un invariant pour montrer qu'une chose est impossible.
- Repérer un mauvais départ ou un pas qui échoue une fois.
:::

## Le pas suivant {#S2}

:::propriete id=prop-recurrence titre="Récurrence simple"
Si $P(n_0)$ est vraie, et si, pour tout $n \geq n_0$, $P(n)$ entraîne $P(n + 1)$, alors $P(n)$ est vraie pour tout $n \geq n_0$.
:::

:::exemple titre="La somme des impairs"
Montre que $1 + 3 + \dots + (2n - 1) = n^2$ pour tout $n \geq 1$.

--- solution ---

Départ : $1 = 1^2$. Soit $n \geq 1$ tel que la formule soit vraie. On ajoute $2n + 1$ des deux côtés : $1 + 3 + \dots + (2n + 1) = n^2 + 2n + 1 = (n + 1)^2$. La formule est donc vraie pour $n + 1$, et par récurrence pour tout $n \geq 1$.
:::

:::point id=P1 type=nombre reponse="231"
On sait que $1 + 2 + \dots + 20 = 210$. Combien vaut $1 + 2 + \dots + 21$ ?
:::

## Tous les cas d'avant {#S3}

:::propriete id=prop-forte titre="Récurrence forte"
Si $P(n_0)$ est vraie, et si, pour tout $n > n_0$, les phrases $P(n_0), \dots, P(n - 1)$ entraînent ensemble $P(n)$, alors $P(n)$ est vraie pour tout $n \geq n_0$.
:::

:::demonstration de=prop-forte
On applique la récurrence simple à la phrase $Q(n)$ : « $P(n_0), \dots, P(n)$ sont toutes vraies ». $Q(n_0)$ est vraie. Si $Q(n)$ est vraie, alors $P(n + 1)$ l'est aussi par hypothèse, donc $Q(n + 1)$ est vraie.
:::

:::exemple titre="La tablette de chocolat"
Montre qu'il faut $n - 1$ cassures pour séparer $n$ carrés, dans n'importe quel ordre.

--- solution ---

Pour $n = 1$ : 0 cassure. Soit $n \geq 2$, et supposons le résultat vrai pour toutes les tailles plus petites. La première cassure donne deux morceaux de $a$ et $b$ carrés, avec $a + b = n$. Il faut ensuite $a - 1$ et $b - 1$ cassures. Total : $1 + (a - 1) + (b - 1) = n - 1$.
:::

:::point id=P2 type=nombre reponse="11"
Combien de cassures faut-il pour séparer les 12 carrés d'une tablette ?
:::

## Ce qui ne change pas {#S4}

:::definition id=def-invariant titre="Invariant"
Une propriété est un **invariant** si elle est vraie au départ et si chaque coup permis la laisse vraie. Par récurrence sur le nombre de coups, elle est vraie pour toujours. Une situation qui ne la respecte pas est donc impossible à atteindre.
:::

:::exemple titre="L'échiquier sans deux coins opposés"
Montre qu'on ne peut pas le couvrir avec 31 dominos.

--- solution ---

Deux coins opposés ont la même couleur. Il reste donc 32 cases d'une couleur et 30 de l'autre. Or des dominos posés couvrent toujours autant de cases claires que de foncées. Couvrir les 62 cases est impossible.
:::

:::attention
Un invariant prouve qu'une chose est impossible. Il ne prouve jamais qu'elle est possible : pour cela, il faut montrer les coups.
:::

:::point id=P3 type=nombre reponse="15"
Au tableau : 1, 2, 3, 4 et 5. Tu effaces deux nombres et tu écris leur somme, jusqu'à ce qu'il n'en reste qu'un. Lequel ?
:::

## Les fausses preuves {#S5}

:::definition id=met-depart titre="Les trois contrôles"
1. Le départ est-il vrai ?
2. Le pas marche-t-il **dès** le départ, sans exception ?
3. Le pas recule-t-il de deux cas ou plus ? Alors il faut autant de départs.
:::

:::exemple titre="Une inégalité qui commence tard"
Montre que $2^n > n^2$ pour tout $n \geq 5$.

--- solution ---

Départ : $32 > 25$. Soit $n \geq 5$ tel que $2^n > n^2$. Alors $2^{n+1} > 2 n^2$. Or $2n^2 - (n + 1)^2 = (n - 1)^2 - 2 > 0$ dès que $n \geq 3$. Donc $2^{n+1} > (n + 1)^2$.
:::

:::point id=P4 type=nombre reponse="4"
La phrase « $2^n > 10$ » passe toujours de $n$ à $n + 1$. Quel est le plus petit départ $n$ possible ?
:::

## Comme en examen {#S6}

:::exemple titre="La somme des carrés"
Montre que $1^2 + 2^2 + \dots + n^2 = \dfrac{n(n+1)(2n+1)}{6}$.

--- solution ---

Départ : pour $n = 1$, $\frac{1 \times 2 \times 3}{6} = 1$. Pas : on ajoute $(n + 1)^2$, et on met $\frac{n + 1}{6}$ en facteur. Il reste $n(2n + 1) + 6(n + 1) = 2n^2 + 7n + 6 = (n + 2)(2n + 3)$. C'est la formule pour $n + 1$.
:::

## Récapitulatif {#S7}

:::resume
- Un départ, une supposition, un pas, une conclusion.
- On suppose la phrase vraie pour **un** entier $n$.
- Récurrence forte : tous les cas d'avant.
- Un invariant prouve qu'une chose est impossible.
- Vérifie le pas sur les tout premiers cas.
:::

:::references
- [mit-6-042j] couvre : la récurrence simple et forte, les invariants ; en anglais.
- [lehman-mcs] couvre : les chapitres sur la récurrence et les machines à états, avec des exercices ; en anglais.
:::
