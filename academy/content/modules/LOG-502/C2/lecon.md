## Un nombre orphelin {#S1}

:::presentation
Ton modèle tourne. Ce n'est pas la fin, c'est le milieu. Il faut encore montrer qu'il fait mieux que l'habitude, prouver que l'amélioration vient bien de lui, dire à partir de quand la réponse s'inverse, et recommander quelque chose à quelqu'un. Ce chapitre prend ces quatre gestes dans l'ordre. Les entreprises et leurs nombres sont fictifs.
:::

:::objectifs
- Comparer un modèle à la méthode simple, sur des données neuves.
- Mener un essai avec un groupe témoin.
- Calculer la valeur qui inverse la décision.
- Écrire une recommandation avec sa limite principale.
:::

## Battre l'habitude {#S2}

:::definition id=def-reference titre="Référence"
La méthode simple à laquelle on compare : ce que l'équipe fait aujourd'hui, ou, à défaut, la règle la plus naïve (« comme la semaine dernière »). Un modèle qui ne la bat pas, sur des données qu'il n'a jamais vues, ne sert à rien.
:::

:::exemple titre="Trois mois dans une enveloppe"
Tu as trois ans de ventes. Comment tester ta prévision sans tricher, même sans le vouloir ?

--- solution ---

Coupe dans l'ordre du temps. Les trente-trois premiers mois servent à régler le modèle. Les trois derniers vont dans une enveloppe, et tu ne l'ouvres qu'une fois. Ne mélange pas les mois au hasard : le modèle connaîtrait mars pour deviner février. Un article de méthode sur ce sujet rappelle deux choses que l'on oublie souvent : il faut comparer à la prévision la plus simple, et une petite avance sur elle peut n'être que de la chance.
:::

:::attention
Si tu rouvres l'enveloppe après chaque réglage, tu finis par apprendre les réponses par cœur. Une seule fois, à la fin.
:::

:::python
```python
v = [40, 44, 38, 46, 42, 48]
hier = 0
moy = 0
for k in range(3, 6):
    hier += abs(v[k] - v[k-1])
    m = sum(v[k-3:k]) / 3
    moy += abs(v[k] - m)
print("comme hier :", hier)
print("moyenne :", round(moy, 1))
```
```sortie
comme hier : 18
moyenne : 12.0
```
:::

:::point id=P1 type=nombre unite="%" reponse="25"
L'équipe se trompe de 24 palettes par jour. Ton modèle se trompe de 18. De quelle part réduit-il l'erreur ?
:::

## Un essai avec un témoin {#S3}

:::definition id=def-temoin titre="Groupe témoin"
Des sites qui ressemblent à ceux de l'essai, suivis pendant la même durée, et où l'on **ne change rien**. Le mieux est de tirer au sort lesquels changent.
:::

:::propriete id=prop-temoin titre="L'écart des évolutions"
Si, sans la méthode, les deux groupes avaient évolué de la même façon, alors l'effet de la méthode est égal à l'évolution de l'essai, moins l'évolution des témoins.
:::

:::demonstration de=prop-temoin
Appelons $e$ l'évolution commune, celle qui serait arrivée sans rien faire, et $m$ l'effet de la méthode. Les témoins évoluent de $e$. Les sites de l'essai évoluent de $e + m$. La différence vaut $(e + m) - e = m$. Toute la force du raisonnement tient dans le mot « si ». Quand les deux groupes ne se ressemblent pas, l'évolution $e$ n'est plus commune, et la soustraction mélange tout.
:::

:::exemple titre="Huit, et cinq"
Des chercheurs voulaient savoir si des étiquettes à radio réduisent les erreurs de stock. Ils ont suivi treize magasins pendant vingt-trois semaines. Comment ont-ils fait ?

--- solution ---

Huit magasins ont reçu le système, cinq n'ont rien reçu. Ils ont compté partout, avant et après. Selon leur étude, les erreurs ont baissé d'environ 26 % grâce aux étiquettes. Treize magasins, c'est peu. C'est une seule enseigne. Et c'est pourtant bien plus solide que « nos clients sont ravis ». Une chaîne de mode espagnole a fait de même avant d'adopter une nouvelle façon de répartir ses vêtements : l'ancienne méthode d'un côté, la nouvelle de l'autre.
:::

:::attention
Un témoin que l'on change en cours de route n'est plus un témoin. Note tout ce qui arrive chez lui.
:::

:::point id=P2 type=nombre unite="points" reponse="2"
Dans les sites de l'essai, les retards passent de 10 % à 7 %. Chez les témoins, de 10 % à 9 %. Combien de points viennent de la méthode ?
:::

## La valeur qui fait tout basculer {#S4}

:::definition id=def-bascule titre="Valeur de bascule"
La valeur d'une donnée (un volume, un prix, un délai) à partir de laquelle **le meilleur choix change**. Le Trésor de Nouvelle-Zélande la présente comme une question : de combien ce nombre devrait-il bouger pour que l'on choisisse autre chose ?
:::

:::exemple titre="Loin, ou tout près"
Deux projets donnent le même gain. Le premier bascule si les volumes baissent de 4 %. Le second, s'ils baissent de 40 %. Lequel préfères-tu ?

--- solution ---

Le second, sans hésiter. Le premier tient debout tant que personne ne tousse. La moyenne ne montre pas cette différence. La valeur de bascule, si. Le guide que le gouvernement britannique donne à ceux qui évaluent ses projets consacre une partie entière à cette question. Et pour juger si « 4 % » est loin ou près, regarde de combien ce nombre a bougé dans le passé.
:::

:::attention
Ne fais pas tout varier de dix pour cent. Un salaire et un prix du carburant ne vivent pas la même vie.
:::

:::point id=P3 type=nombre unite="colis" reponse="80000"
Une machine coûte 40 000 € par an et fait gagner 0,50 € par colis. À partir de combien de colis est-elle payée ?
:::

## Recommander, et dire la limite {#S5}

:::definition id=def-limite titre="Limite principale"
L'hypothèse qui, si elle était fausse, **renverserait la recommandation**. Il y en a rarement plus de deux. Elle s'écrit à côté de la recommandation, avec ce qu'il faudrait surveiller.
:::

:::methode titre="La page de recommandation"
1. Ce qu'il faut faire, en une phrase.
2. Ce que cela rapporte, entre combien et combien.
3. Pourquoi on peut le croire : la référence, l'essai.
4. Ce qui ferait changer d'avis.
5. Le premier geste, avec un nom et une date.
:::

:::exemple titre="Deux versions d'une même page"
Version une : « Notre analyse suggère que l'option B pourrait présenter certains avantages. » Comment la réécris-tu ?

--- solution ---

« Installez la trieuse à Lyon. Elle rapportera entre 6 000 et 54 000 € par an. Nous l'avons comparée à votre méthode actuelle, sur trois mois qu'elle n'avait pas vus. Si le volume passe sous 150 000 colis, arrêtez-la. Lundi, appelez le loueur. » C'est plus court. C'est plus risqué pour toi, car on pourra te dire que tu t'es trompé. C'est justement pour cela que l'on te paiera un jour pour l'écrire, si tout se passe bien. Rien ne le garantit.
:::

:::attention
« Pourrait », « suggère », « certains » : trois mots pour ne rien dire. L'incertitude s'exprime avec des nombres, et non avec du brouillard.
:::

:::point id=P4 type=nombre unite="€" reponse="15000"
Un projet rapporte 60 000 € par an, à 25 % près. Il coûte 30 000 €. Combien reste-t-il au plus bas ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le témoin"
Mon père a arrêté de fumer le jour de mes douze ans. Il avait essayé les chewing-gums, les bonbons, les promesses. Cette fois-là, qu'est-ce qui a marché ?

--- solution ---

On ne le sait pas. Il avait tout changé d'un coup : le café, le fauteuil, le chemin du travail. Ma mère penche pour le fauteuil. Mon oncle, pour les bonbons. Moi, j'avais laissé un mot dans sa poche de manteau, à la place du paquet. Je ne l'ai jamais dit à personne. Un hiver, j'ai emprunté ce manteau. Le mot était encore là, plié, usé comme un vieux billet. Il l'avait gardé onze ans. Alors non, ce n'est pas une preuve. Il n'y avait pas de groupe témoin. Je l'ai remis dans la poche.
:::

## Récapitulatif {#S7}

:::resume
Un modèle se compare à l'habitude, sur des données mises de côté. Un effet se mesure contre un groupe où rien n'a changé. La valeur de bascule dit quand la réponse s'inverse. La recommandation tient en une page : quoi faire, entre combien et combien, pourquoi le croire, ce qui ferait changer d'avis, et qui appelle lundi.
:::

:::references
- [pieges-evaluation-prevision] couvre : la référence simple et le test sur des données récentes.
- [rfid-magasins-auburn] couvre : treize magasins, dont cinq témoins.
- [zara-essai-terrain] couvre : un essai sur le terrain, dans la mode.
- [bascule-tresor-nz] couvre : la valeur de bascule.
- [green-book-2026] couvre : la sensibilité dans l'évaluation d'un projet.
:::
