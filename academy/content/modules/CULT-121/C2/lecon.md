## L'étiquette du soir {#S1}

:::presentation
En 1923, à Berlin, le kilo de pain est passé de 163 marks à 233 milliards en dix mois et demi. Le pain n'avait pas changé. Ce chapitre explique comment on mesure une hausse des prix, ce qu'elle enlève à une somme gardée, comment elle peut s'emballer, et à qui elle profite. Les budgets et les personnages sont fictifs. Les cas historiques ont leur source à la fin.
:::

:::objectifs
- Calculer une hausse de prix à partir d'un panier.
- Enchaîner deux hausses sans les additionner.
- Reconnaître un doublement régulier et en prévoir la suite.
- Dire qui perd et qui gagne quand les prix montent.
:::

## Le panier {#S2}

:::definition id=def-inflation titre="Inflation"
La hausse de **l'ensemble** des prix, en moyenne, sur une période. On la mesure en payant deux fois le même panier : mêmes produits, mêmes quantités, deux dates.
:::

:::exemple titre="Deux paniers, une même année"
En France, en 2023, les prix ont monté en moyenne de 4,9 %. L'alimentation, elle, a pris 11,8 %. Qui a le plus senti la hausse ?

--- solution ---

Ceux qui dépensent une grande part de leur argent pour manger, et ce sont souvent ceux qui en ont le moins. Le nombre officiel n'est pas faux. Il décrit un panier moyen, que personne ne pousse vraiment dans un magasin. Pour connaître ton inflation, il faut ton panier.
:::

:::attention
Comparer deux tickets de caisse ne suffit pas, si tu n'as pas acheté la même chose.
:::

:::point id=P1 type=nombre unite="%" reponse="5"
Le même panier coûtait 80 € l'an dernier. Il coûte 84 €. De combien les prix ont-ils monté ?
:::

## Ce que ton billet achète {#S3}

:::definition id=def-pouvoir titre="Pouvoir d'achat"
La quantité de choses que tes revenus permettent d'acheter. Il baisse quand les prix montent plus vite que les revenus.
:::

:::propriete id=prop-hausses titre="Deux hausses de suite"
Une hausse de $a$ % suivie d'une hausse de $b$ % fait une hausse totale de $a + b + \frac{ab}{100}$ %.
:::

:::demonstration de=prop-hausses
Pars de 100. Après la première hausse, le prix vaut $100 + a$. La seconde ajoute $b$ % de ce nombre : $\frac{b}{100}(100 + a) = b + \frac{ab}{100}$. Le prix final vaut donc $100 + a + b + \frac{ab}{100}$. Le dernier terme est la hausse prise sur la hausse. Il est petit quand les taux sont petits, et il finit par dominer quand ils sont grands.
:::

:::exemple titre="Moins vite n'est pas moins cher"
En France, la hausse moyenne des prix passe de 5,2 % en 2022 à 4,9 % en 2023. Les prix ont-ils baissé ?

--- solution ---

Non. Ils ont encore monté, un peu moins vite. Un panier à 100 € en 2021 en coûte 105,20 en 2022 et environ 110,35 en 2023. Ce ralentissement a un nom : la désinflation. Une vraie baisse de l'ensemble des prix s'appelle une déflation, et c'est autre chose.
:::

:::attention
Quand les prix montent de 25 %, ton billet n'achète pas 25 % de moins, mais 20 % de moins : $100 \div 125 = 80\,\%$.
:::

:::point id=P2 type=nombre unite="%" reponse="32"
Les prix montent de 20 %, puis de 10 %. De combien ont-ils monté en tout ?
:::

## Quand tout s'emballe {#S4}

:::definition id=def-hyper titre="Hyperinflation"
Une hausse des prix si rapide que plus personne ne veut garder la monnaie. Chacun la dépense aussitôt, ce qui fait encore monter les prix.
:::

:::exemple titre="Budapest, juillet 1946"
En Hongrie, en juillet 1946, les prix doublent environ toutes les quinze heures. C'est la plus forte hausse connue. Que devient un salaire versé le lundi ?

--- solution ---

Le mardi à l'aube, il vaut déjà presque moitié moins. Le vendredi, après six doublements, il en reste un soixante-quatrième. Les sources ne donnent pas toutes la même durée : certaines disent onze heures, d'autres seize. L'ordre de grandeur, lui, ne change pas.
:::

:::python
```python
prix = 100
for k in range(1, 7):
    prix = prix * 2
    print(15 * k, "h :", prix)
```
```sortie
15 h : 200
30 h : 400
45 h : 800
60 h : 1600
75 h : 3200
90 h : 6400
```
:::

:::attention
Imprimer des billets ne mène pas chaque fois à la catastrophe. Il faut un État qui n'a plus d'autre façon de payer, des marchandises qui manquent, et une confiance perdue. Le schéma du cours est une simplification.
:::

:::point id=P3 type=nombre reponse="8"
Un prix double toutes les 10 heures. Par combien est-il multiplié en 30 heures ?
:::

## Qui perd, qui gagne {#S5}

:::definition id=def-indexe titre="Somme indexée"
Une somme (un loyer, un salaire, une pension) est **indexée** quand le contrat prévoit qu'elle suit un indice de prix. Sinon, c'est une somme fixe, et l'inflation la fait fondre.
:::

:::methode titre="Savoir de quel côté on est"
1. Ai-je une somme fixe à recevoir ? Je perds.
2. Ai-je une somme fixe à rendre, et des revenus qui suivent ? Je gagne.
3. Mon contrat suit-il un indice ? L'effet passe chez l'autre.
4. Mes revenus sont-ils bloqués ? Je perds, même avec des dettes.
:::

:::exemple titre="L'Allemagne de 1923"
Qui a perdu, qui a gagné ?

--- solution ---

Un musée d'histoire allemand fait les comptes ainsi. Ont perdu : les épargnants, les retraités, et ceux qui avaient acheté des emprunts d'État pour soutenir la guerre. A gagné, avant tous les autres : l'État, qui a remboursé ces emprunts avec des marks sans valeur. La richesse n'a pas seulement été détruite. Une partie a changé de poche, sans vote et sans procès.
:::

:::attention
« L'inflation efface les dettes » oublie une condition : que tes revenus montent. Si ton salaire est bloqué, ta dette reste aussi lourde et tes courses coûtent plus cher.
:::

:::point id=P4 type=nombre unite="mois" reponse="3"
Une dette de 9 000 €. Un salaire de 2 000 € par mois, qui monte de 50 %. Combien de mois du nouveau salaire fait la dette ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le prix d'une bonne note"
Quand j'avais six ans, ma grand-mère me donnait deux francs pour chaque bonne note. À vingt-deux ans, j'ai eu mon diplôme. Elle m'a fait venir dans la cuisine. Combien m'a-t-elle donné ?

--- solution ---

Deux francs. La même pièce, sortie du même porte-monnaie. Cela ne se fabriquait plus depuis longtemps. J'ai ri, puis j'ai vu qu'elle ne riait pas. « Il m'en restait une », a-t-elle dit. « Je l'avais gardée pour ce jour-là. Je ne savais pas que tu mettrais si longtemps. » Aucun tableau de conversion ne sait quoi faire de cette pièce. Elle est sur mon porte-clés. Quand on me demande ce qu'elle vaut, je dis seize ans.
:::

## Récapitulatif {#S7}

:::resume
L'inflation se mesure en payant deux fois le même panier. Deux hausses se multiplient. Un taux qui baisse laisse les prix monter. Quand la monnaie fond, chacun la fuit et les prix s'emballent. Une somme fixe trahit celui qui l'attend et soulage celui qui la doit, si ses revenus suivent.
:::

:::references
- [insee-prix-consommation-2023] couvre : la hausse des prix en France.
- [baviere-inflation-1923] couvre : le prix du pain à Berlin, les perdants et les gagnants.
- [guinness-hongrie-1946] couvre : le record hongrois.
- [viepublique-desinflation] couvre : désinflation et déflation.
:::
