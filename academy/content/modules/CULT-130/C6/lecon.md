## Ils étaient quatre-vingt-dix-huit {#S1}

:::presentation
Ce chapitre parle des défenses du corps. Une première arrive vite, et frappe large. Une seconde prend son temps, apprend un visage, et le garde parfois toute une vie. Un vaccin se sert de cette mémoire. Et certains microbes changent de visage, ce qui relance l'histoire. Le dernier mot sera pour une porte, et un dessin.
:::

:::objectifs
- Distinguer la défense rapide de la défense précise.
- Calculer ce que fait gagner une mémoire de quelques jours.
- Comparer deux risques, et dire ce que la comparaison ne prouve pas.
- Expliquer pourquoi un antibiotique n'agit pas sur un virus.
:::

## Un corps qui se souvient {#S2}

:::definition id=def-memoire titre="La mémoire immunitaire"
Après une rencontre avec un microbe, **quelques cellules restent**. Elles savent reconnaître ce microbe-là. S'il revient, la défense démarre **plus tôt**. Selon le microbe, cette mémoire dure des années, ou bien moins.
:::

:::exemple titre="Les îles Féroé, 1846"
La rougeole revient après 65 ans d'absence. Environ 6 000 habitants sur 7 782 tombent malades. Un médecin remarque 98 personnes âgées qui ne l'attrapent pas. Que lui disent-elles ?

--- solution ---

Qu'elles l'avaient eue en 1781. Les vieux qui ne l'avaient pas eue tombaient malades comme les autres. L'âge n'y était donc pour rien. En 2008, une autre équipe a étudié le sang de 32 personnes nées en 1915 ou avant : il réagissait encore au virus de la grippe de 1918. Les nombres des Féroé changent un peu d'un texte à l'autre. L'histoire, elle, ne change pas.
:::

:::attention
Ce cours explique une défense qui marche normalement. Il ne dit pas quel vaccin faire, ni quand. Une question sur ta santé se pose à un médecin.
:::

:::point id=P1 type=nombre unite="%" reponse="65"
Un village fictif compte 480 habitants. 312 tombent malades. Quelle part des habitants cela fait-il, en % ?
:::

## D'abord vite, ensuite juste {#S3}

:::definition id=def-defenses titre="Deux défenses"
La **première** est là dès la naissance : la peau, et des cellules qui réagissent en quelques minutes ou quelques heures. Elle est **rapide et générale**. La **seconde** apprend à reconnaître un microbe précis. La première fois, il lui faut **plusieurs jours**.
:::

:::propriete id=prop-dernier titre="Le dernier doublement pèse plus que tous les autres"
Une quantité $a$ double chaque jour. Ce qui s'ajoute le dernier jour vaut plus que tout ce qui s'était ajouté auparavant.
:::

:::demonstration de=prop-dernier
Après $n - 1$ jours, il y en a $a \times 2^{n-1}$. Le jour suivant, ce nombre double : il s'en ajoute donc $a \times 2^{n-1}$. Et pendant les $n - 1$ premiers jours, combien s'en était-il ajouté ? Le nombre atteint, moins le départ : $a \times 2^{n-1} - a$. C'est moins, et l'écart est exactement $a$. Arriver un jour plus tôt divise donc par deux le nombre d'adversaires.
:::

:::python
```python
n = 100
for jour in range(8):
    if jour in (2, 7):
        print(jour, n)
    n = n * 2
```
```sortie
2 400
7 12800
```
:::

:::exemple titre="Lire la sortie"
Le programme suit un microbe fictif, parti de 100, qui double chaque jour. Il affiche deux jours seulement. Lesquels, et pourquoi ?

--- solution ---

Le jour 7, où la défense précise arrive la première fois. Le jour 2, où elle arrive la seconde fois. Trente-deux fois moins de monde à affronter. La mémoire ne rend pas plus fort : elle donne cinq jours. Ces durées sont inventées, mais l'idée est la bonne.
:::

:::attention
Un doigt rouge et chaud après une coupure, c'est souvent la première défense au travail. Si cela s'étend, si cela dure, ou si tu as de la fièvre, montre-le à un médecin.
:::

:::point id=P2 type=nombre unite="microbes" reponse="1280"
Un microbe fictif : ils sont 40, et leur nombre double chaque jour. Combien sont-ils après 5 jours ?
:::

## Montrer le visage, sans la maladie {#S4}

:::definition id=def-vaccin titre="Un vaccin"
Il **montre** au corps un microbe **affaibli ou inactivé**, ou un **morceau** de microbe. Le corps apprend le visage **sans avoir la maladie**, et il en garde la mémoire.
:::

:::exemple titre="Boston, 1721"
Onesimus, un Africain réduit en esclavage, avait décrit une méthode connue en Afrique de l'Ouest : donner exprès un peu de variole, pour éviter la forme grave. Pendant l'épidémie de 1721, environ 280 personnes l'essaient, et 6 meurent. Ailleurs dans la ville, il y a 844 morts pour 5 759 malades. Que peut-on en dire ?

--- solution ---

Environ 2 morts sur 100 d'un côté, et 15 sur 100 de l'autre. L'écart est grand. La comparaison reste fragile : on n'avait pas tiré au sort ceux qui essayaient. Et la méthode était dangereuse, pour eux et pour leurs voisins. Un vaccin moderne n'est plus cela : il montre le visage, sans donner la maladie.
:::

:::methode titre="Comparer deux risques"
1. Calcule **un pourcentage** de chaque côté.
2. Fais la **différence**, en points.
3. Demande **qui** est dans chaque groupe, et qui l'a choisi.
4. Demande si l'on a **compté**, ou **estimé**.
:::

:::attention
Environ 154 millions de vies sauvées en 50 ans : ce nombre de 2024 vient d'un modèle. Il compare le monde réel à un monde sans vaccins, que personne n'a vu. C'est une estimation sérieuse, et non un comptage.
:::

:::point id=P3 type=nombre unite="vies" reponse="120"
Une ville fictive compte 1 200 personnes. Une méthode fait passer un risque de mort de 15 % à 5 %. Combien de vies de différence ?
:::

## Quand le voleur change de chapeau {#S5}

:::definition id=def-signes titre="Reconnaître à quelques signes"
La défense précise reconnaît **de petits morceaux de la surface** d'un microbe. S'ils changent trop, **elle ne le reconnaît plus**. Les virus de la grippe changent ainsi peu à peu.
:::

:::exemple titre="Pourquoi encore la grippe ?"
On peut avoir la grippe plusieurs fois dans sa vie. Et la composition de son vaccin est revue chaque année. Le corps est-il distrait ?

--- solution ---

Non. Le virus se recopie en faisant des fautes. Les petits changements s'additionnent, et un jour les anciens anticorps ne le reconnaissent plus. La rougeole, elle, garde un visage assez stable : les vieillards des Féroé l'ont reconnue 65 ans plus tard. La durée d'une protection dépend donc du microbe. Il n'y a pas de règle unique.
:::

:::attention
Un antibiotique agit sur des bactéries, et non sur des virus. Il vise des pièces que les virus n'ont pas. En 2016, 43 % des Européens interrogés le savaient.
:::

:::point id=P4 type=nombre unite="ans" reponse="7"
Un virus fictif a 36 signes. Il en change 3 par an. Le corps le reconnaît tant qu'il en reste au moins 15. Au bout de combien d'années arrive-t-il à la limite ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Celui-là n'entre pas"
J'avais cinq ans, et il y avait un monstre dans l'escalier. Mon père n'a pas dit que les monstres n'existaient pas. Il a pris un crayon, et il m'a demandé de le décrire. Trois yeux, un seul pied. Il a punaisé le portrait sur la porte d'entrée, et il a écrit dessous : « Celui-là n'entre pas. » J'ai dormi. Aujourd'hui, mon père ne reconnaît plus les visages. Il a peur, quand on entre dans sa chambre. Que faire ?

--- solution ---

J'ai acheté des punaises. J'ai dessiné mon portrait, très mal, avec ma frange et mes grandes oreilles, et je l'ai mis sur sa porte, à la hauteur de ses yeux. J'ai écrit dessous : « Celle-là, elle entre. » Depuis, je frappe, et j'attends. Il ouvre un peu. Il regarde le dessin, il me regarde, il vérifie les oreilles. Cela peut prendre du temps. Hier, il a demandé un crayon. Il s'est approché du papier, et il m'a ajouté un troisième œil. Puis il a ouvert la porte en grand. « Finalement, a-t-il dit, il avait l'air gentil. »
:::

## Récapitulatif {#S7}

:::resume
Une défense rapide arrive d'abord, puis une défense précise, qui garde la mémoire. Cette mémoire fait gagner des jours, pendant que le nombre double. Un vaccin montre le visage sans la maladie. Certains virus changent de visage. Et un antibiotique n'agit pas sur un virus.
:::

:::references
- [panum-feroe-1846] couvre : la rougeole aux îles Féroé.
- [survivants-1918] couvre : le sang des survivants de 1918.
- [nigms-immunite] couvre : les deux défenses et leurs délais.
- [boston-variole-1721] couvre : les nombres de Boston.
- [harvard-boston-1721] couvre : Onesimus, et le médecin qui accepte d'essayer.
- [pasteur-vaccins] couvre : ce que montre un vaccin.
- [oms-154-millions] couvre : l'estimation de 2024.
- [cdc-grippe-change] couvre : la grippe qui change de visage.
- [ecdc-antibiotiques] couvre : ce que savent les Européens interrogés.
:::
