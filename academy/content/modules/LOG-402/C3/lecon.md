## Soixante-douze heures {#S1}

:::presentation
Après une catastrophe, l'essentiel se joue dans les trois premiers jours, et la plus grande partie du travail est faite de camions, d'entrepôts et de listes. Ce chapitre apprend à traduire un besoin en tonnes, à préparer un stock à l'avance, à recalculer tout quand une route casse, et à comprendre pourquoi un don peut bloquer un secours. Les situations sont fictives. Les faits réels portent leur source.
:::

:::objectifs
- Traduire un besoin en tonnes, puis en camions.
- Comparer un stock placé à l'avance et un envoi en urgence.
- Recalculer un débit quand la route change.
- Mesurer ce que coûte une tonne vraiment utile.
:::

## Traduire un besoin en camions {#S2}

:::definition id=def-besoin titre="Le besoin par personne et par jour"
Un repère qui transforme un nombre de gens en quantité. Pour l'eau, les secours retiennent environ **15 litres** par personne et par jour, pour boire, cuisiner et se laver. C'est un minimum, et non un confort.
:::

:::exemple titre="De la logistique, surtout"
En 2006, Luk Van Wassenhove écrit que la logistique représente environ 80 % du travail des secours. En 2023, des chercheurs ont mesuré vingt opérations de cinq organisations. Ils trouvent 74 %. Que retenir de ces deux nombres ?

--- solution ---

Que l'ordre de grandeur tient : les trois quarts de l'argent passent par l'achat, le transport, le stockage et la distribution. Et que la phrase la plus citée était une estimation, pendant dix-sept ans, avant d'être mesurée. Améliorer les camions n'est donc pas un détail de l'aide. C'est une grande partie de l'aide.
:::

:::attention
Celui qui appelle a un téléphone qui marche. Va aussi voir ceux qui n'appellent pas.
:::

:::point id=P1 type=nombre unite="t" reponse="60"
4 000 personnes ont besoin de 15 litres d'eau par jour. Combien de tonnes cela fait-il chaque jour ?
:::

## Stocker avant {#S3}

:::definition id=def-avance titre="Prépositionner"
Placer un stock près d'une zone à risque **avant** la catastrophe. On paie un voyage lent et bon marché, puis un loyer chaque année, en échange de jours gagnés le moment venu.
:::

:::exemple titre="Douze endroits, trois entrepôts"
Une grande association d'aide a demandé à des chercheurs où placer ses stocks. Sur douze endroits possibles, elle en a retenu trois : Dubaï, le Panama et le Cambodge. Elle attendait un délai de 48 à 72 heures, au lieu de plusieurs semaines. Pourquoi s'arrêter à trois ?

--- solution ---

Parce que chaque entrepôt de plus fait gagner moins que le précédent. Dans cette étude, le gain devenait faible après trois ou quatre. Ce sont les délais attendus par l'étude, publiés avec elle, et non une mesure faite après coup. C'est le même calcul que pour les magasins d'une ville, avec une différence : ici, le client ne peut pas aller ailleurs.
:::

:::attention
Un stock placé au cœur du danger sera détruit avec le reste. Proche, mais à l'abri.
:::

:::point id=P2 type=nombre unite="€" reponse="700"
Une tonne arrive par bateau pour 100 €. Le stockage coûte 200 € par an. La crise vient après 3 ans. Combien cette tonne a-t-elle coûté en tout ?
:::

## Quand la route est coupée {#S4}

:::propriete id=prop-route titre="Le débit d'une route"
Un tour dure $\frac{2d}{v} + h$ heures : l'aller, le retour, et le chargement. Avec $m$ heures par jour, un camion fait au plus $\frac{m}{\frac{2d}{v} + h}$ tours, et l'on garde la partie entière. Le débit est le nombre de camions, fois leur charge, fois ce nombre de tours.
:::

:::demonstration de=prop-route
L'aller dure $\frac{d}{v}$, le retour aussi. On ajoute $h$. Pendant $m$ heures, on fait autant de tours que cette durée tient de fois dans $m$. Un tour inachevé ne livre rien ce jour-là : on coupe donc après la virgule. Chaque tour livre une charge, et chaque camion fait le même nombre de tours. On multiplie. Si l'arrivée ne peut décharger que $q$ tonnes par jour, le débit réel est le plus petit des deux nombres.
:::

:::python
```python
for d, v in [(40, 40), (60, 30), (80, 25), (110, 20), (120, 20)]:
    tour = 2 * d / v + 1
    n = int(12 / tour)
    print(d, v, round(tour, 1), n, 5 * 10 * n)
```
```sortie
40 40 3.0 4 200
60 30 5.0 2 100
80 25 7.4 1 50
110 20 12.0 1 50
120 20 13.0 0 0
```
:::

:::exemple titre="Dix kilomètres de trop"
Dans ce tableau, cinq camions de dix tonnes roulent douze heures par jour. Entre 110 et 120 km, que se passe-t-il ?

--- solution ---

Le tour passe de 12 à 13 heures. Il ne tient plus dans la journée : de 50 tonnes, on tombe à zéro. Le lendemain, les camions finissent leur tour, et tout le rythme se casse. Un débit ne baisse pas toujours doucement. Il descend par marches. Il faut savoir à quelle distance on est de la prochaine.
:::

:::attention
Plus de camions ne servent à rien si un seul quai décharge. Ils attendent sur la route, et bouchent le passage des autres.
:::

:::point id=P3 type=nombre unite="tours" reponse="4"
La route fait 30 km, à 30 km/h. Charger et décharger prend 1 heure en tout. On roule 12 heures par jour. Combien de tours fait un camion ?
:::

## Ce que personne n'a demandé {#S5}

:::definition id=def-trop titre="Les dons non demandés"
Des marchandises envoyées sans que l'équipe sur place les ait réclamées. Elles arrivent en masse, mélangées, au moment où les bras, les hangars et les routes manquent.
:::

:::methode titre="Transformer la générosité en aide"
1. Publier, dès le premier jour, une liste courte : quoi, combien, où.
2. Dire aussi ce qu'il ne faut pas envoyer.
3. Proposer un don d'argent, avec le nom de l'équipe et ce qu'elle en fait.
4. Trier loin de la zone, avant le dernier camion.
5. Mettre la liste à jour, et remercier.
:::

:::exemple titre="Soixante pour cent ?"
José Holguín-Veras étudie ce qui arrive après les catastrophes. Il estime qu'environ 60 % des dons en nature ne servent pas. L'article qui le cite ajoute que les données sont rares. Comment utiliser ce nombre ?

--- solution ---

Comme un ordre de grandeur, avec le nom de celui qui l'avance. Il ne dit pas que 60 % sera vrai la prochaine fois. Il dit que la question n'est pas petite. Si tu dois décider, compte toi-même : ouvre cent cartons, et note combien servent. Une demi-journée de mesure vaut mieux que dix ans de citation.
:::

:::attention
Un don d'argent n'est pas bon par nature. Regarde qui le reçoit, ce qu'il publie, et s'il était sur place avant.
:::

:::point id=P4 type=nombre unite="€" reponse="1000"
Faire venir et trier une tonne de dons coûte 500 €. La moitié ne sert pas. Combien coûte une tonne utile ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La valise de ma mère"
Quand j'étais petit, il y avait une valise rouge, dans le placard de l'entrée. Ma mère la vérifiait chaque premier dimanche du mois. On n'avait pas le droit d'y toucher. On croyait qu'elle voulait partir. Que contenait-elle ?

--- solution ---

Je l'ai ouverte à onze ans, en cachette, le cœur battant. Un pyjama à ma taille. Un pyjama à la taille de ma sœur. Nos carnets de santé. Une lampe. Mon ancien lapin, celui que je croyais perdu. Et rien pour elle. Je lui ai demandé, ce soir-là, où étaient ses affaires. Elle a réfléchi. Elle a dit : « Ah, tiens. » Le dimanche suivant, j'y ai mis son gilet, et son livre. Chaque mois, c'est moi qui vérifie.
:::

## Récapitulatif {#S7}

:::resume
Traduis un besoin en tonnes, puis en camions : l'eau pèse très lourd. Un stock placé à l'avance, à l'abri, fait gagner les premiers jours. Quand la route change, recompte les tours, et cherche l'endroit le plus étroit. Un don que personne n'a demandé prend des bras et de la place. Demande, écoute, publie une liste.
:::

:::references
- [van-wassenhove-2006] couvre : la part de la logistique dans les secours, estimée.
- [cout-secours-2023] couvre : la même part, mesurée sur vingt opérations.
- [eau-15-litres] couvre : le repère de quinze litres par jour.
- [duran-care-2011] couvre : le choix de trois entrepôts parmi douze.
- [care-communique-2011] couvre : le délai attendu et le gain qui diminue.
- [horwitz-walmart] couvre : les camions préparés avant l'ouragan de 2005.
- [abc-walmart-2005] couvre : ce que cette comparaison oublie.
- [dons-inutiles] couvre : l'estimation sur les dons qui ne servent pas.
:::
