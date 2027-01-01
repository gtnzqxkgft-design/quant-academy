## Un sac, un matin d'août {#S1}

:::presentation
Un sac sert dix minutes, et il reste bien plus longtemps. Ce chapitre expose l'écologie comme idée politique, à partir d'une loi du Kenya. Il sépare ce que la science mesure de ce que chacun choisit. Il donne le meilleur argument, puis deux critiques. À la fin, tu relis la même loi avec les cinq familles de ce cours. Il ne conclut pas à ta place.
:::

:::objectifs
- Distinguer la science et le choix politique.
- Calculer un effet qui s'ajoute d'année en année.
- Séparer « par objet » et « au total ».
- Lire une même loi avec cinq regards.
:::

## Ceux qui viendront {#S2}

:::definition id=def-ecologie titre="L'écologie comme idée politique"
Une famille d'idées qui veut protéger **les conditions de la vie** sur Terre, et qui compte aussi **ceux qui ne sont pas encore nés**. L'écologie est aussi une **science** : l'étude des êtres vivants et de leur milieu. Ce chapitre parle de l'idée politique.
:::

:::exemple titre="La règle de Hans Jonas"
En 1979, Hans Jonas écrit un livre sur la responsabilité. Quel est son argument ?

--- solution ---

Nos actes ont maintenant des effets très loin de nous, dans l'espace et dans le temps. Il propose donc d'agir de façon que ces effets restent compatibles avec une vie vraiment humaine sur Terre. C'est le meilleur argument de cette famille : celui qui subira nos choix ne peut ni voter, ni se plaindre. Une objection reste ouverte : nous ne savons pas ce qu'il voudra.
:::

:::attention
« Une petite quantité par an » ne dit rien tant que l'on ne sait pas si elle s'en va. Ce qui reste s'additionne.
:::

:::point id=P1 type=nombre unite="tonnes" reponse="180"
Une région fictive jette 60 tonnes de plastique par an. 20 % restent dans la nature. Combien de tonnes s'y trouvent au bout de 15 ans ?
:::

## La mesure et le choix {#S3}

:::definition id=def-mesure titre="Une mesure, un choix"
Une **mesure** dit **ce qui est**. Quelqu'un d'autre peut la **vérifier**, et elle a une **marge**. Un **choix** dit **ce qu'il faut faire**. Il dépend de ce que l'on trouve **juste**.
:::

:::exemple titre="Ce que dit le GIEC, et ce qu'il laisse"
Entre 1850-1900 et 2011-2020, la Terre s'est réchauffée d'environ 1,1 °C à cause des activités humaines. Que peut-on en tirer ?

--- solution ---

Un fait solide : 1,09 °C, avec une marge de 0,95 à 1,20. Le rapport répond à des questions utiles à ceux qui décident, et il se veut neutre. Il ne dit pas qui doit payer, ni à quelle vitesse. Nier la mesure, c'est refuser de regarder. Dire « la science ordonne cette loi », c'est cacher un choix derrière un chiffre.
:::

:::python
```python
avant = [14, 15, 16]
apres = [16, 17, 21]
m1 = sum(avant) / 3
m2 = sum(apres) / 3
print(m1, m2, m2 - m1)
```
```sortie
15.0 18.0 3.0
```
:::

:::attention
Un jour de neige n'efface pas trente ans de mesures. Un jour de canicule ne les prouve pas non plus.
:::

:::point id=P2 type=nombre unite="degrés" reponse="3"
Un lac fictif était à 14 degrés en moyenne, l'été. Les trois derniers étés : 15, 17 et 19. De combien de degrés la moyenne a-t-elle monté ?
:::

## Faire mieux, ou faire moins {#S4}

:::definition id=def-decouplage titre="Le découplage"
La richesse **monte** pendant que la pollution **totale** **descend**. Si la pollution baisse seulement **par objet**, le total peut encore monter.
:::

:::exemple titre="Première critique : la technique"
En avril 2015, un manifeste dit « écomoderniste » critique l'idée de freiner. Que propose-t-il, et que lui répond-on ?

--- solution ---

Il propose de concentrer l'agriculture, l'énergie et les villes, pour utiliser moins de terre, et de séparer la croissance de ses effets sur la nature. Des économistes de la décroissance répondent, la même année, que cette séparation n'a pas eu lieu. Les deux camps veulent protéger la nature. Ils ne sont pas d'accord sur ce que la technique a fait jusqu'ici, et cela se mesure.
:::

:::propriete id=prop-total titre="Le total, pour cent avant"
Si l'on fabrique $b$ % d'objets en plus et que chacun pollue $p$ % de moins, une pollution de 100 devient $(100 + b) \times (100 - p) \div 100$.
:::

:::demonstration de=prop-total
Partons de 100 objets qui polluent chacun 1. Le total vaut 100. Ensuite, il y a $100 + b$ objets. Chacun pollue $(100 - p) \div 100$. Le total est le produit des deux. Avec $b = 25$ et $p = 20$, on trouve $125 \times 80 \div 100 = 100$ : tout le progrès a été mangé par la quantité.
:::

:::attention
Une chose devenue moins chère se fait souvent plus. Regarde aussi le nombre de fois.
:::

:::point id=P3 type=nombre reponse="70"
Un pays fictif fabrique 40 % d'objets en plus. Chaque objet pollue 50 % de moins. La pollution valait 100. Combien vaut-elle maintenant ?
:::

## Qui paie ? {#S5}

:::definition id=def-justice titre="Seconde critique : qui paie ?"
Pour **Ramachandra Guha**, en 1989, protéger une nature que l'on imagine **vide de gens** peut **prendre des ressources aux pauvres** pour les donner aux riches. Il ne rejette pas la protection : il demande **qui la paie**.
:::

:::exemple titre="Le sac du Kenya"
Depuis le 28 août 2017, le sac en plastique est interdit au Kenya. La loi a-t-elle aidé, ou fait du tort ?

--- solution ---

Les deux, selon qui parle. Le gouvernement estime la règle suivie à 80 % après deux ans, puis à 95 % en 2021. Mais la peine va jusqu'à 4 millions de shillings, environ 40 000 dollars, ou quatre ans de prison. Des sacs passent la frontière en cachette. Les fabricants annonçaient 60 000 emplois et 176 usines menacés. Chaque camp donne son chiffre, et nous n'avons pas trouvé de mesure indépendante.
:::

:::methode titre="Une loi, cinq regards"
1. Libéral : fait-elle cesser un tort assez grand pour punir ?
2. Socialiste : qui perd son travail, et qui paie ?
3. Conservateur : à quoi servait ce que l'on ôte ?
4. National : tient-elle si la frontière laisse tout passer ?
5. Écologiste : que restera-t-il pour un enfant né en 2100 ?
:::

:::attention
Ces cinq questions ne se remplacent pas. Celle que tu sautes est souvent celle où tu n'as rien à répondre.
:::

:::point id=P4 type=nombre unite="%" reponse="4"
Une règle fictive coûte 12 euros par semaine à une famille, qui gagne 300 euros par semaine. Quelle part de ce qu'elle gagne, en pour cent ?
:::

## Comme face à un proche {#S6}

:::exemple titre="L'assiette de plus"
Chez ma grand-mère, le dimanche, il y avait une assiette de plus. « C'est pour celui qui n'est pas encore là », disait-elle. Enfants, nous pensions à un voyageur perdu. Nous guettions la porte, et nous lui gardions le croûton. Il n'est jamais venu. Un dimanche de mars, ma femme a refusé le vin, sans rien dire. Personne n'a rien remarqué. Et ma grand-mère ?

--- solution ---

Elle s'est levée. Elle a pris l'assiette vide, et elle l'a rapportée à la cuisine. Nous avons cru qu'elle renonçait. On l'a entendue chercher, tout en haut du placard, sur la pointe des pieds. Elle est revenue avec une autre assiette, très petite, avec un lapin au fond. Elle l'a essuyée avec son tablier, et elle l'a posée devant ma femme. « Il a mis le temps », a-t-elle dit. Il y avait un éclat sur le bord. C'était la mienne.
:::

## Récapitulatif {#S7}

:::resume
L'écologie compte ceux qui ne sont pas nés. La science mesure : 1,1 °C de plus. Elle ne choisit pas qui paie. Les écomodernistes misent sur la technique ; d'autres répondent que le total ne baisse pas. Guha demande qui paie. Devant une loi, pose les cinq questions, et cherche celle que tu as sautée.
:::

:::references
- [jonas-responsabilite] couvre : la règle de Hans Jonas.
- [giec-2023] couvre : la mesure du réchauffement et la neutralité du rapport.
- [ecomoderniste-2015] couvre : le manifeste de 2015 et la réponse qui lui est faite.
- [guha-1989] couvre : la critique de Guha.
- [kenya-sacs-2017] couvre : la loi du Kenya et ses effets.
:::
