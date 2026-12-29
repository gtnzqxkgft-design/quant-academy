## Un hôtel complet {#S1}

:::presentation
Ensembles, relations et fonctions servent ici à **compter** : des choix, des familles, des collisions, et même des infinis. Le chapitre se termine par une preuve célèbre : il y a plus de nombres entre 0 et 1 que d'entiers. Pour t'entraîner d'abord à montrer une inclusion ou une injection, passe par le module *Raisonner et rédiger*.
:::

:::objectifs
- Compter les sous-ensembles et les couples.
- Vérifier qu'une relation range un ensemble en familles.
- Utiliser injections et tiroirs pour prouver une collision.
- Montrer qu'un ensemble infini se numérote, ou ne se numérote pas.
:::

## Dedans, dehors {#S2}

:::definition id=def-parties titre="Appartenir, être inclus"
- $x \in A$ : $x$ est un **élément** de $A$.
- $B$ est **inclus** dans $A$ si chaque élément de $B$ est dans $A$.
- L'ensemble vide est inclus dans tous les ensembles.
:::

:::propriete id=prop-parties titre="Compter"
Un ensemble à $n$ éléments a $2^n$ sous-ensembles. Si $A$ a $a$ éléments et $B$ en a $b$, il y a $a \times b$ couples $(x, y)$.
:::

:::demonstration de=prop-parties
Pour fabriquer un sous-ensemble, on décide pour chaque élément : dedans, ou dehors. Ce sont $n$ choix de 2 possibilités, donc $2 \times \dots \times 2 = 2^n$. Pour les couples, on range $x$ en ligne et $y$ en colonne : la grille a $a \times b$ cases.
:::

:::point id=P1 type=nombre reponse="16"
Combien de sous-ensembles a un ensemble à 4 éléments ?
:::

## Ranger en familles {#S3}

:::definition id=def-equivalence titre="Relation d'équivalence"
Une relation est une **équivalence** si elle est :
- réflexive : chaque $x$ est relié à $x$ ;
- symétrique : si $x$ est relié à $y$, alors $y$ est relié à $x$ ;
- transitive : si $x$ est relié à $y$ et $y$ à $z$, alors $x$ est relié à $z$.
:::

:::definition id=def-classes titre="Classes"
La **classe** de $x$ contient tous les éléments reliés à $x$. Les classes ne se croisent pas, et ensemble elles couvrent tout : c'est un **partage** de l'ensemble.
:::

:::exemple titre="La division par 5"
On relie $a$ et $b$ si $a - b$ est un multiple de 5. Combien de classes ?

--- solution ---

$a - a = 0$ ; si $a - b = 5k$, alors $b - a = 5(-k)$ ; si $a - b = 5k$ et $b - c = 5h$, alors $a - c = 5(k + h)$. C'est une équivalence. Une classe par reste : 0, 1, 2, 3 et 4, donc 5 classes.
:::

:::point id=P2 type=nombre reponse="7"
On relie deux entiers s'ils ont le même reste dans la division par 7. Combien de classes ?
:::

## Des flèches {#S4}

:::definition id=def-fleches titre="Injective, surjective, bijective"
- **Injective** : deux départs différents ont deux arrivées différentes.
- **Surjective** : chaque arrivée est atteinte.
- **Bijective** : les deux à la fois.
:::

:::propriete id=prop-tiroirs titre="Principe des tiroirs"
Si $n$ objets sont rangés dans $m$ tiroirs et si $n > m \times (q - 1)$, alors un tiroir contient au moins $q$ objets.
:::

:::demonstration de=prop-tiroirs
Par contraposée : si chaque tiroir contient au plus $q - 1$ objets, il y a au plus $m \times (q - 1)$ objets en tout.
:::

:::exemple titre="Six nombres parmi dix"
Montre que, parmi 6 entiers différents de 1 à 10, deux ont pour somme 11.

--- solution ---

On fabrique cinq tiroirs : 1 et 10, 2 et 9, 3 et 8, 4 et 7, 5 et 6. Six nombres dans cinq tiroirs : un tiroir contient deux nombres, et leur somme vaut 11.
:::

:::point id=P3 type=nombre reponse="13"
Combien de personnes faut-il réunir, au minimum, pour être sûr que deux sont nées le même mois ?
:::

## Compter l'infini {#S5}

:::definition id=def-denombrable titre="Dénombrable"
Un ensemble infini est **dénombrable** si on peut ranger tous ses éléments dans une liste numérotée, sans en oublier. Exemples : les entiers pairs, les entiers relatifs, les couples d'entiers, les fractions.
:::

:::propriete id=prop-cantor titre="Cantor"
Les nombres entre 0 et 1 ne sont pas dénombrables.
:::

:::demonstration de=prop-cantor
Supposons qu'une liste $x_1, x_2, x_3, \dots$ les contienne tous. On fabrique $y$ entre 0 et 1 : sa $n$-ième décimale vaut 5 si celle de $x_n$ n'est pas 5, et 6 sinon. Alors $y$ diffère de $x_n$ par sa $n$-ième décimale, pour tout $n$ : $y$ n'est pas dans la liste. Comme $y$ ne contient que des 5 et des 6, il n'a qu'une seule écriture décimale. Contradiction.
:::

:::point id=P4 type=nombre reponse="100"
On numérote les entiers pairs : 0 a le numéro 0, 2 a le numéro 1, 4 a le numéro 2… Quel nombre porte le numéro 50 ?
:::

## Comme en examen {#S6}

:::exemple titre="Des nombres qu'aucun programme n'affiche"
Montre qu'il existe un nombre entre 0 et 1 dont aucun programme n'affiche toutes les décimales.

--- solution ---

Un programme est un texte fini. On range tous les textes du plus court au plus long, et par ordre alphabétique à longueur égale : les programmes sont dénombrables. Les nombres entre 0 et 1 ne le sont pas. Il y a donc des nombres sans programme.
:::

## Récapitulatif {#S7}

:::resume
- $n$ éléments : $2^n$ sous-ensembles.
- Équivalence : soi-même, deux sens, de proche en proche.
- Trop d'objets, pas assez de tiroirs : une collision est certaine.
- Même taille : on peut relier un par un.
- Les nombres entre 0 et 1 ne se numérotent pas.
:::

:::references
- [mit-6-042j] couvre : ensembles, relations, fonctions, principe des tiroirs et ensembles infinis ; en anglais.
- [lehman-mcs] couvre : les chapitres sur les relations et les ensembles infinis, avec des exercices ; en anglais.
:::
