## Les fours se rallument {#S1}

:::presentation
Qui doit posséder l'outil dont les autres ont besoin pour vivre ? Ce chapitre expose la famille socialiste à partir d'une usine de carrelage argentine. Il lui donne son meilleur argument, un camping entre amis, puis deux critiques solides : l'une vient de l'extérieur, l'autre de l'intérieur. Il montre une fois où l'idée a aidé et une fois où elle a fait du tort. Il ne conclut pas à ta place.
:::

:::objectifs
- Exposer l'idée à partir d'une usine.
- Donner son meilleur argument.
- Donner deux critiques solides.
- Distinguer plusieurs socialismes.
:::

## Qui possède l'outil ? {#S2}

:::definition id=def-socialisme titre="Le socialisme"
Une famille d'idées qui part de cette remarque : celui qui **possède l'outil** et celui qui **n'a que son travail** ne discutent pas à égalité. Elle veut que l'outil, ou ce qu'il rapporte, soit **partagé**. **Comment** : ses membres ne sont pas d'accord entre eux.
:::

:::exemple titre="L'usine Zanon"
À Neuquén, en Argentine, des ouvriers occupent leur usine de céramique en 2001. Le 2 mars 2002, 240 d'entre eux relancent la production sans patron. En août 2009, l'assemblée de la province vote l'expropriation au profit de leur coopérative, par 26 voix contre 9. Que montre ce cas ?

--- solution ---

Qu'une usine peut tourner ainsi, et durer : elle comptera environ 470 salariés, presque deux fois plus. Il ne montre pas que toutes le pourraient. Et il laisse une question ouverte : l'ancien propriétaire perd des machines qu'il avait payées. Un socialiste répond que les ouvriers les avaient fait vivre. Un libéral demande quelle règle protégera la prochaine usine.
:::

:::attention
Un cas réussi prouve que c'est possible. Il ne prouve pas que c'est mieux, ni que c'est facile.
:::

:::point id=P1 type=nombre unite="%" reponse="60"
Un atelier fictif vend un objet 50 euros. Il y a 10 euros de matières. L'ouvrier a touché 24 euros. De ce qui reste après les matières, quelle part va à l'ouvrier, en pour cent ?
:::

## Mettre en commun {#S3}

:::definition id=def-commun titre="Mettre en commun"
Chacun **apporte** ce qu'il peut et **prend** ce qu'il lui faut, **sans compter pour garder l'avantage**. C'est la règle d'un camping entre amis.
:::

:::exemple titre="Le meilleur argument"
Le philosophe G. A. Cohen, en 2009, décrit un camping. Les provisions sont en commun. Personne ne loue sa casserole. Presque tout le monde trouve cela juste. Que demande-t-il ensuite ?

--- solution ---

Pourquoi cette façon de vivre serait-elle mauvaise pour une société ? Nous la connaissons, nous l'aimons, et nous l'oublions le lundi. Il ajoute lui-même la limite : un camping réussi ne prouve pas qu'un pays entier puisse vivre ainsi. Savoir si c'est désirable et savoir si c'est faisable sont deux questions.
:::

:::attention
Entre amis, on se connaît et on se reverra. Dans un pays, on partage avec des inconnus. L'argument doit tenir compte de cette différence.
:::

:::point id=P2 type=nombre unite="euros" reponse="40"
Quatre amis mettent leurs sacs en commun et partagent également. L'une a apporté pour 70 euros, les autres pour 50 euros en tout. Combien d'euros donne-t-elle aux autres, au bout du compte ?
:::

## Ce que personne ne sait tout seul {#S4}

:::definition id=def-savoir titre="Première critique : l'information dispersée"
Pour **Friedrich Hayek**, en 1945, l'information utile est **éparpillée** entre des millions de gens, et une partie **n'est écrite nulle part**. Les **prix** la transmettent. Un **centre** qui décide de tout ne la voit pas.
:::

:::exemple titre="Le prix de l'étain"
L'étain devient rare. Ceux qui s'en servent n'en savent pas la cause. Que se passe-t-il ?

--- solution ---

Le prix monte. Chacun en met un peu moins, ou trouve autre chose, sans avoir reçu d'ordre. C'est l'exemple de Hayek. On peut lui répondre qu'un prix n'entend que ceux qui ont de l'argent : le plus pauvre s'arrête le premier, même s'il a le plus grand besoin. Il y a aussi ce que le prix ne dit pas, comme la fumée.
:::

:::attention
Hayek critique un centre qui décide de **tout**. Un pays peut avoir des prix et des écoles publiques en même temps.
:::

:::point id=P3 type=nombre unite="employés" reponse="50"
800 ateliers fictifs envoient chacun 15 messages par jour. Un employé en lit 240 par jour. Combien d'employés pour tout lire ?
:::

## Décider au nom de tous {#S5}

:::definition id=def-formes titre="Plusieurs socialismes"
Certains veulent que **l'État** possède les usines. D'autres veulent des **coopératives**, où chaque ouvrier a une voix. D'autres gardent les entreprises et partagent par **l'impôt** et les services publics. « L'État possède tout » ne décrit donc pas toute la famille.
:::

:::exemple titre="Seconde critique, venue de l'intérieur"
Mikhaïl Bakounine est un révolutionnaire. En 1873, il écrit contre l'idée d'un État qui posséderait tout au nom des ouvriers. Que craint-il ?

--- solution ---

Qu'une minorité gouverne la masse, en disant que c'est pour elle. Un siècle plus tard, en Tanzanie, l'État regroupe les paysans en villages. Selon le président de l'époque, environ 7 millions de personnes sont déplacées de septembre 1973 à juin 1975, puis 4 millions jusqu'à la fin de 1976. Une partie l'est par la contrainte, et les champs communs produisent souvent moins que les parcelles privées. Partager était le but. La façon de décider a tout changé.
:::

:::propriete id=prop-voix titre="Le poids d'une voix"
Avec $n$ membres et une voix chacun, chaque voix pèse $100 \div n$ pour cent. Quand $n$ double, chaque voix pèse deux fois moins.
:::

:::demonstration de=prop-voix
Toutes les voix ensemble pèsent 100 %. Elles sont égales, et il y en a $n$. Chacune pèse donc $100 \div n$. Avec $2n$ membres, chacune pèse $100 \div (2n)$, c'est-à-dire la moitié de $100 \div n$. Plus le groupe grandit, plus on a besoin de délégués, et plus la question de Bakounine devient sérieuse.
:::

:::python
```python
for n in [5, 20, 240, 470]:
    print(n, round(100 / n, 2))
```
```sortie
5 20.0
20 5.0
240 0.42
470 0.21
```
:::

:::methode titre="Examiner un partage"
1. À qui est l'outil aujourd'hui, et qui l'a payé ?
2. Qui gagne et qui perd au partage ?
3. Comment saura-t-on quoi produire ?
4. Qui décide, et comment le remplace-t-on ?
:::

:::attention
Une critique venue de l'intérieur pèse lourd. Bakounine veut le même partage. Il se méfie du chemin.
:::

:::point id=P4 type=nombre unite="points" reponse="36"
Une usine fictive a 25 propriétaires. L'un a 40 % des voix. On passe à une personne, une voix. De combien de points son poids baisse-t-il ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Les ciseaux"
Ma mère a coiffé pendant trente ans, toujours avec la même paire de ciseaux. Le salon n'était pas à elle, et les ciseaux non plus. Un soir, madame Roche, la patronne, a pris sa retraite, et elle a fermé. Maman a balayé une dernière fois. Elle a nettoyé les ciseaux, et elle les a posés sur le comptoir. « Vous oubliez vos ciseaux », a dit madame Roche. « Ils sont au salon », a répondu maman. Qu'a fait madame Roche ?

--- solution ---

Elle les a pris, et elle a voulu couper un bout de papier. Elle n'y arrivait pas. Ses doigts n'entraient pas comme il faut. Elle a regardé les anneaux, de près, puis le pouce de ma mère. Le métal avait pris la forme. « Ils ne coupent plus que pour vous », a-t-elle dit. Elle les a mis dans la poche de maman, et elle a éteint. Depuis, maman nous coupe les cheveux dans la cuisine. Le mardi, madame Roche vient aussi. Elle s'assoit, elle ferme les yeux, et elle paie avec un gâteau.
:::

## Récapitulatif {#S7}

:::resume
Le socialisme demande qui possède l'outil. Son meilleur argument : entre amis, nous partageons, et nous trouvons cela juste. Hayek : l'information est en miettes, un centre ne la voit pas. Bakounine : une minorité gouvernera au nom de tous. Il y a plusieurs socialismes : État, coopératives, impôts.
:::

:::references
- [zanon-fasinpat] couvre : l'usine de Neuquén, ses dates et ses votes.
- [cohen-camping] couvre : l'argument du camping et sa limite.
- [hayek-1945] couvre : l'information dispersée et le prix de l'étain.
- [bakounine-1873] couvre : la critique de l'État au nom des ouvriers.
- [ujamaa] couvre : les villages de Tanzanie.
- [sep-marx] couvre : l'origine de la critique du travail et de la propriété.
:::
