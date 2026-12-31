## La machine vend des heures {#S1}

:::presentation
Un atelier plein, plusieurs produits qui se vendent tous : que fabriquer ? Ce chapitre répond d'abord avec une division, quand un seul atelier limite tout. Puis il dessine ce qui est possible avec deux ateliers, cherche le meilleur coin, et donne un prix à l'heure de plus. Les ateliers et les prix sont des exemples fictifs.
:::

:::objectifs
- Classer des produits par heure de goulot.
- Dessiner les mélanges possibles.
- Trouver le meilleur mélange de deux produits.
- Dire ce que vaut une heure de plus, et jusqu'où.
:::

## Ce que rapporte une heure {#S2}

:::definition id=def-marge-heure titre="Marge par heure de goulot"
La **marge par heure de goulot** d'un produit est sa marge divisée par le temps qu'il passe dans l'atelier plein. Quand un seul atelier est plein, on sert les produits dans cet ordre, chacun dans la limite de ce qui se vend. Quand aucun atelier n'est plein, toute marge positive est bonne à prendre.
:::

:::exemple titre="Tables et lampes"
160 heures de machine. Une table rapporte 90 € en 3 heures, une lampe 40 € en 1 heure. Que fabriquer ?

--- solution ---

Table : $90 \div 3 = 30$ € par heure. Lampe : 40 € par heure. Avec 160 lampes, la marge est de 6 400 €. Avec 53 tables, elle est de 4 770 €.
:::

:::attention
Ici, la marge est le prix moins ce que l'on dépense en plus pour fabriquer cette pièce : matière, énergie. Le loyer et les salaires fixes ne changent pas avec le mélange, et ne servent pas à choisir.
:::

:::point id=P1 type=nombre reponse="30" unite="€"
Un produit rapporte 90 € et prend 3 heures au goulot. Combien rapporte une heure de goulot ?
:::

## Dessiner le possible {#S3}

:::definition id=def-possible titre="Mélange possible, contrainte"
Un **mélange** est un nombre de chaque produit. Il est **possible** s'il ne dépasse les heures d'aucun atelier. Chaque limite s'appelle une **contrainte**, et s'écrit avec $\le$. Une contrainte est **saturée** quand l'atelier est exactement plein.
:::

L'atelier de ce chapitre a deux contraintes. Un A prend 4 heures de machine et 2 de finition. Un B prend 2 heures de machine et 3 de finition.

$$4a + 2b \le 160 \qquad 2a + 3b \le 120 \qquad a \ge 0 \qquad b \ge 0$$

:::exemple titre="Quinze A, et combien de B ?"
On fait 15 A. Combien de B au plus ?

--- solution ---

Machine : $(160 - 60) \div 2 = 50$. Finition : $(120 - 30) \div 3 = 30$. Il faut l'accord des deux : 30 B au plus.
:::

:::point id=P2 type=nombre reponse="35" unite="pièces"
Machine : 160 heures. Un A en prend 4, un B en prend 2. On fait 10 B. Combien de A au plus, sans regarder la finition ?
:::

## Le meilleur coin {#S4}

:::propriete id=prop-coin titre="Le meilleur est dans un coin"
Quand la marge et les contraintes sont proportionnelles aux quantités, et que le dessin est fermé, l'un des **coins** donne la meilleure marge. Il peut y en avoir deux, et alors tout le bord qui les relie est aussi bon.
:::

Pourquoi ? Les mélanges de même marge forment des droites parallèles. On pousse la droite vers plus de marge. La dernière fois qu'elle touche le dessin, c'est par un coin, ou par un bord entier.

:::methode titre="Trouver le meilleur mélange de deux produits"
1. Nomme les deux quantités.
2. Écris une contrainte par atelier.
3. Dessine, et repère les coins.
4. Au coin où deux ateliers sont pleins, résous les deux égalités.
5. Calcule la marge à chaque coin, et garde la meilleure.
:::

:::exemple titre="Trente et vingt"
A rapporte 60 €, B 45 €. Quel est le meilleur mélange ?

--- solution ---

1. Au coin où tout est plein : $4a + 2b = 160$ et $2a + 3b = 120$.
2. Trois fois la première moins deux fois la seconde : $8a = 240$, donc $a = 30$, puis $b = 20$.
3. Marges : 2 400 € pour 40 A, 1 800 € pour 40 B, 2 700 € pour 30 A et 20 B.

Le mélange gagne.
:::

:::python
```python
def marge(a, b, m, f):
    if 4 * a + 2 * b > m:
        return 0
    if 2 * a + 3 * b > f:
        return 0
    return 60 * a + 45 * b

def meilleur(m, f):
    return max((marge(a, b, m, f), a, b)
               for a in range(100) for b in range(100))

print(meilleur(160, 120))
print(meilleur(168, 120))
```
```sortie
(2700, 30, 20)
(2790, 33, 18)
```
:::

:::point id=P3 type=nombre reponse="2700" unite="€"
Le meilleur mélange est de 30 A à 60 € et 20 B à 45 €. Quelle est la marge totale ?
:::

## Une heure de plus {#S5}

:::definition id=def-valeur titre="Valeur d'une heure de plus"
La **valeur d'une heure de plus** dans un atelier est ce que gagne la meilleure marge quand on ajoute une heure à cet atelier, sans rien changer d'autre. Elle est nulle si l'atelier a des heures libres. Elle ne reste vraie que tant que les mêmes ateliers sont pleins.
:::

:::exemple titre="Huit heures de machine en plus"
La machine passe de 160 à 168 heures. Que vaut une heure ?

--- solution ---

Le coin devient 33 A et 18 B, pour 2 790 €. On gagne 90 € en 8 heures, soit $90 \div 8 = 11{,}25$ € par heure. C'est le prix maximal à payer pour une heure de plus.

Cela tient jusqu'à 240 heures. Là, on ne fait plus que des A, et la finition est seule à limiter. La machine a ensuite des heures inutiles.
:::

:::attention
Ce prix ne dit rien de la fatigue, de la sécurité, ni de l'accord des équipes. C'est une limite haute, pas une décision.
:::

:::point id=P4 type=nombre reponse="11.25" unite="€"
Avec 4 heures de machine en plus, la meilleure marge passe de 2 700 € à 2 745 €. Que vaut une heure de plus ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Que fabriquer ce mois-ci ? »"
On te dit : « Tout se vend, l'atelier est plein. Choisissez. »

--- solution ---

« Je cherche d'abord quel atelier est plein. S'il n'y en a qu'un, je classe les produits par marge et par heure dans cet atelier. S'il y en a deux, je cherche le mélange qui les remplit tous les deux, et je compare avec les produits seuls. Ensuite, je vérifie avec vous ce que le calcul ignore : les promesses, les réglages, les stocks. Et je vous dis ce que vaudrait une heure de plus. »
:::

## Récapitulatif {#S7}

:::resume
- Un goulot : classer par marge et par heure.
- Rien n'est plein : toute marge est bonne.
- Deux ateliers : le plus sévère décide.
- Le meilleur mélange est dans un coin.
- La valeur d'une heure : ce que gagne la marge.
- Elle change dès qu'un autre atelier se remplit.
:::

:::references
- [mit-15-053] couvre : la programmation linéaire et la valeur des contraintes.
- [microsoft-solveur] couvre : résoudre ce problème dans un tableur.
:::
