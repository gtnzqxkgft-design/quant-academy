## Un trou dans le dessin {#S1}

:::presentation
La pyramide des âges du Japon porte une entaille à l'année 1966 : il manque un enfant sur quatre, à cause d'une croyance. Ce dessin garde la mémoire d'un pays pendant cent ans. Ce chapitre apprend à le lire, à comprendre pourquoi un pays vieillit, et à demander à partir de quel âge on a décidé de compter « vieux ».
:::

:::objectifs
- Lire un creux et une bosse sur une pyramide des âges.
- Expliquer les deux causes du vieillissement d'un pays.
- Distinguer « en âge de travailler » et « cotisant ».
- Recalculer une part avec une autre borne.
:::

## Lire une pyramide {#S2}

:::definition id=def-pyramide titre="La pyramide des âges"
Un dessin du **nombre d'habitants à chaque âge**, les plus jeunes en bas, les hommes d'un côté et les femmes de l'autre. Chaque année, tout le dessin **monte d'une marche**.
:::

:::exemple titre="L'entaille de 1966"
Au Japon, les naissances tombent à environ 1,36 million en 1966, et remontent l'année suivante. On passe de 2,14 à 1,58 enfant par femme. Pourquoi ?

--- solution ---

1966 est une année du Cheval de feu, dans un cycle de soixante ans. Une vieille croyance disait que les filles nées cette année-là porteraient malheur. La baisse est de 0,56 ÷ 2,14, soit 26 %. La remontée de 1967 montre que les parents ont attendu. 2026 est aussi une année du Cheval de feu : je n'ai pas encore de compte sûr pour elle.
:::

:::attention
Un creux des deux côtés vient souvent des naissances. Un creux du seul côté des hommes fait penser à une guerre.
:::

:::point id=P1 type=nombre reponse="2033"
Une pyramide fictive, dessinée en 2020, a une bosse à 52 ans. En quelle année cette bosse aura-t-elle 65 ans ?
:::

## Pourquoi un pays vieillit {#S3}

:::definition id=def-vieillissement titre="Le vieillissement d'un pays"
La **part** des plus âgés augmente. Il y a deux causes : on **vit plus longtemps**, et il **naît moins d'enfants**.
:::

:::propriete id=prop-part titre="La part monte sans personne de plus"
Si le nombre de personnes âgées reste le même et que le nombre des autres baisse, la part des personnes âgées augmente.
:::

:::demonstration de=prop-part
Appelons $a$ le nombre de personnes âgées et $b$ le nombre des autres. La part vaut $a \div (a + b)$. Le nombre du haut, $a$, ne bouge pas. Si $b$ diminue, le total $a + b$ diminue. On divise la même quantité par un nombre plus petit : le résultat est plus grand.
:::

:::exemple titre="Le Japon de 2070"
Aujourd'hui, 29,4 % des 123 millions d'habitants ont 65 ans ou plus. Une projection donne 87 millions d'habitants en 2070, dont près de 40 % de 65 ans ou plus. Y aura-t-il plus de personnes âgées ?

--- solution ---

Aujourd'hui : 36 millions. En 2070 : 35 millions. Leur nombre bouge à peine. Ce sont les autres qui passent d'environ 87 millions à 52. C'est une projection : elle dépend des naissances à venir. En septembre 2026, le pays compte aussi 107 677 centenaires, presque tous des femmes, 88 %.
:::

:::attention
Une part et un nombre peuvent bouger en sens contraire. Demande les deux.
:::

:::point id=P2 type=nombre unite="%" reponse="20"
Un pays fictif a 50 millions d'habitants, dont 9 millions de 65 ans ou plus. Il perd 5 millions de jeunes. Quelle est la nouvelle part des 65 ans ou plus ?
:::

## Combien pour un {#S4}

:::definition id=def-rapport titre="Le rapport de dépendance"
Combien de personnes **d'un groupe** il y a **pour une** personne **d'un autre groupe**. Il faut toujours dire **qui l'on compte** : des âges, ou des cotisants.
:::

:::exemple titre="Deux rapports pour la France"
Au 1er janvier 2026, 21,5 % des habitants ont moins de 20 ans et 22,2 % ont 65 ans ou plus. En 2023, il y a 30,4 millions de cotisants et 17,2 millions de retraités. Quels sont les deux rapports ?

--- solution ---

Par l'âge : il reste 56,3 % au milieu, et 56,3 ÷ 22,2 donne 2,5. Par la cotisation : 30,4 ÷ 17,2 donne 1,77. Le second est plus bas : tout le monde ne cotise pas entre 20 et 64 ans, et l'on peut être retraité avant 65 ans. Selon ce que l'on compte, d'autres calculs donnent encore un peu moins.
:::

:::python
```python
def rapport(a, b):
    return (100 - a - b) / b

print(round(rapport(21.5, 22.2), 2))
print(round(30.4 / 17.2, 2))
print(rapport(45, 5))
```
```sortie
2.54
1.77
10.0
```
:::

:::attention
En 2025, la France a compté 651 000 décès et 645 000 naissances. C'est la première fois que les décès l'emportent depuis la fin de la Seconde Guerre mondiale. Le nombre est provisoire, et il ne dit pas quoi décider.
:::

:::point id=P3 type=nombre unite="personnes" reponse="3"
Dans un pays fictif, 24 % des habitants ont moins de 20 ans et 19 % ont 65 ans ou plus. Combien de personnes de 20 à 64 ans pour une de 65 ans ou plus ?
:::

## Où commence la vieillesse {#S5}

:::definition id=def-borne titre="Une borne"
Un **trait choisi** pour pouvoir compter. « 65 ans ou plus » en est une. Elle est utile pour comparer, et elle ne décrit personne en particulier.
:::

:::exemple titre="Compter les années qui restent"
En 2010, Warren Sanderson et Sergei Scherbov proposent une autre borne. On serait « âgé » quand il reste, en moyenne, 15 ans à vivre ou moins. Qu'est-ce que cela change ?

--- solution ---

La borne recule quand on vit plus longtemps. Une partie des personnes de 65 ans ne sont plus comptées comme âgées, et le vieillissement paraît plus lent. Ceux qui défendent la borne de 65 ans répondent qu'elle est simple, et proche de l'âge où l'on touche sa retraite. Les deux calculs sont justes : ils répondent à deux questions.
:::

:::methode titre="Vérifier « ce pays vieillit »"
1. Trouve la borne utilisée.
2. Compare les parts, puis les nombres.
3. Regarde les naissances.
4. Recalcule avec une autre borne.
:::

:::attention
Changer de règle ne soigne personne et ne remplit aucune caisse. Cela montre seulement autre chose.
:::

:::point id=P4 type=nombre unite="points" reponse="8"
Sur les 500 habitants d'un village fictif, 110 ont 65 ans ou plus, et 70 ont 15 ans ou moins à vivre. De combien de points la part des personnes âgées baisse-t-elle, si l'on passe de la première règle à la seconde ?
:::

## Comme face à un proche {#S6}

:::exemple titre="L'agenda de dix ans"
Pour ses quatre-vingt-quatre ans, j'ai offert à ma grand-mère un agenda de dix ans. Une page par jour de l'année, et dix petites cases sur la page, une par année. Elle l'a ouvert. Elle a vu les dix cases. Elle l'a refermé. Avais-je fait une bêtise ?

--- solution ---

J'ai bafouillé que je pouvais le changer. Elle n'a pas répondu. Le soir, elle a pris son stylo, et elle a rempli la première case : « Ai eu un drôle de cadeau. » Elle écrit trois lignes par jour, depuis. L'an dernier, le même jour, je suis venu la voir. Elle a tourné l'agenda vers moi, et elle m'a montré la cinquième case, encore blanche. « Tiens », a-t-elle dit. « Écris, toi. Mets que tu es là. » J'ai écrit. Il reste cinq cases dessous. Elle a posé sa main à plat dessus, comme on garde une place dans le train.
:::

## Récapitulatif {#S7}

:::resume
Une pyramide des âges monte d'une marche par an, et garde ses creux. Un pays vieillit quand la part des plus âgés augmente : on vit plus longtemps, et il naît moins d'enfants. Un rapport n'a de sens que si l'on dit qui l'on compte. « 65 ans » est une borne choisie : change-la, et regarde.
:::

:::references
- [hinoeuma-1966] couvre : l'année 1966 au Japon.
- [japon-centenaires] couvre : les centenaires, la part des 65 ans ou plus et la projection de 2070.
- [insee-bilan-2025] couvre : les âges, les naissances et les décès en France.
- [insee-cotisants] couvre : les cotisants et les retraités.
- [sanderson-2010] couvre : la borne des 15 ans à vivre.
:::
