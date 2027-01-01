## Le machin {#S1}

:::presentation
Une note n'est pas faite pour le jour où tu l'écris. Elle est faite pour le jour où tu auras oublié. Ce chapitre montre comment trier au lieu de recopier, ce que l'on sait vraiment sur la main et le clavier, et comment retrouver une note en quelques secondes. On y croise un carnet de 1685 et 90 000 fiches de papier.
:::

:::objectifs
- Réduire une page à trois lignes et une question.
- Raconter honnêtement le débat entre la main et le clavier.
- Donner à une note un titre qui permet de la retrouver.
- Relier une idée à une autre.
:::

## Trier, pas recopier {#S2}

:::definition id=def-note titre="Une note utile"
Un texte court que **tu comprendras sans le cours, dans un mois**. Elle dit de quoi elle parle, elle explique, et elle pose une question.
:::

:::methode titre="Trois lignes et une question"
1. Écoute ou lis une idée jusqu'au bout.
2. Écris-la en une ligne, avec tes mots.
3. Ajoute le pourquoi, puis un exemple.
4. Termine par une question.
5. Note la page du livre, pour y retourner.
:::

:::exemple titre="Une page sur les marées"
Une page de 300 mots explique les marées. Un élève fictif en fait une note de 30 mots : « La mer monte surtout parce que la Lune attire l'eau. Elle monte deux fois par jour, presque partout. Exemple : un bateau posé dans la vase à midi. Et que fait le Soleil ? » A-t-il trop coupé ?

--- solution ---

$30 \div 300 = 10$ %. Aucun nombre ne dit si c'est assez. Le seul test est de la relire plus tard, sans la page. S'il comprend et s'il peut répondre à sa question, la note est bonne. Sinon, il la répare tout de suite, pendant que le livre est encore là.
:::

:::attention
Trier a un prix : on peut jeter ce qu'il fallait garder. C'est pour cela que l'on relit la note le soir même, et que l'on écrit la page du livre.
:::

:::point id=P1 type=nombre unite="%" reponse="8"
Une page compte 450 mots. Ta note en garde 36. Quelle part des mots, en pour cent ?
:::

## À la main, ou au clavier ? {#S3}

:::definition id=def-refaire titre="Refaire une étude"
**Recommencer une expérience avec d'autres personnes**, pour voir si le résultat revient. Un résultat trouvé une seule fois reste une bonne piste.
:::

:::exemple titre="Trois actes"
En 2014, trois expériences avec 327 étudiants : au clavier, on écrit plus de mots et on répond moins bien aux questions de fond. En 2021, une autre équipe recommence avec 142 étudiants : pas d'avantage de la main tout de suite après. En 2024, 24 études sont réunies. Que peut-on dire aujourd'hui ?

--- solution ---

En moyenne, la main garde un avantage d'environ un quart de l'écart habituel entre les élèves. C'est réel dans ces données, et c'est petit. Le clavier, lui, fait écrire beaucoup plus de mots. Ceux qui défendent la main ont donc un argument, et ceux qui disent que ce n'est pas une loi en ont un aussi. La plupart de ces études testent le jour même ou dans la semaine. Nous n'en avons pas trouvé qui fasse relire les notes un mois après.
:::

:::attention
Une moyenne ne décide pas pour quelqu'un. Un élève qui souffre en écrivant à la main a de bonnes raisons de prendre un clavier.
:::

:::point id=P2 type=nombre unite="mots" reponse="540"
Ana tape 45 mots par minute. Léo en écrit 18 à la main. Ils prennent des notes pendant 20 minutes. Combien de mots Ana écrit-elle de plus ?
:::

## La retrouver {#S4}

:::definition id=def-index titre="Un index"
Une **liste de mots** qui dit **où se trouve chaque note**. Celui de John Locke tenait sur deux pages : la première lettre du mot, puis la première voyelle qui la suit.
:::

:::propriete id=prop-place titre="Une recherche moyenne"
Dans $n$ fiches en vrac, si celle que tu cherches peut être à n'importe quelle place, tu en regardes en moyenne $(n + 1) \div 2$.
:::

:::demonstration de=prop-place
Si la fiche est à la place $k$, tu en regardes $k$. On fait la moyenne des nombres de $1$ à $n$. Range-les par paires : le premier avec le dernier, le deuxième avec l'avant-dernier. Chaque paire a pour somme $n + 1$, donc pour moyenne $(n + 1) \div 2$. S'il reste un nombre seul au milieu, il vaut aussi $(n + 1) \div 2$. La moyenne de tous est donc $(n + 1) \div 2$.
:::

:::python
```python
n = 99
places = range(1, n + 1)
print(sum(places) / n)
print((n + 1) / 2)
```
```sortie
50.0
50.0
```
:::

:::exemple titre="Gigot, gilet, girafe"
Un carnet fictif contient 99 notes. L'index envoie « girafe » sous G, puis I, où se trouvent 9 notes. Combien en regarde-t-on en moyenne, avec et sans l'index ?

--- solution ---

Sans index : $(99 + 1) \div 2 = 50$. Avec l'index : $(9 + 1) \div 2 = 5$. Dix fois moins. L'index a coûté deux pages, et quelques secondes à chaque nouvelle note. Dans un téléphone, la recherche fait ce travail, à une condition : que la note contienne le mot que tu taperas.
:::

:::attention
« Divers », « À classer » et « Nouvelle note » ne sont pas des titres. Ce sont des portes sans numéro.
:::

:::point id=P3 type=nombre unite="s" reponse="120"
Une boîte de 79 fiches en vrac. Regarder une fiche prend 3 secondes. En moyenne, combien de secondes pour en retrouver une ?
:::

## Une idée, un lien {#S5}

:::definition id=def-fiche titre="Une fiche"
**Une seule idée**, comprise toute seule, avec **le nom d'au moins une autre fiche**. Le lien dit pourquoi les deux vont ensemble.
:::

:::exemple titre="Le fichier de Niklas Luhmann"
Ce sociologue allemand a rempli environ 90 000 fiches de papier entre 1952 et 1997, en deux séries : 23 000, puis 67 000. Faut-il l'imiter ?

--- solution ---

$23\,000 \div 11$ fait environ 2 090 fiches par an, et $67\,000 \div 34$ environ 1 970. Le rythme n'a presque pas bougé : cinq ou six par jour. On peut admirer la régularité sans copier la méthode. Elle convenait à un homme qui écrivait des livres de théorie. Pour un examen, trente fiches que l'on ressort valent mieux que trois mille que l'on range.
:::

:::attention
Faire de belles fiches peut remplacer le travail sans que l'on s'en aperçoive. Une fiche que l'on ne ressort pas n'a encore servi à rien.
:::

:::point id=P4 type=nombre unite="fiches" reponse="180"
Tu écris 3 fiches par jour, 5 jours par semaine, pendant 12 semaines. Combien de fiches, en tout ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Une ligne par jour, ligne 14"
Mon père conduisait un autobus. Chaque soir, il écrivait une ligne dans un cahier d'écolier, et une seule. Ma mère disait que personne ne lirait cela. Il y avait trente et un cahiers le jour de sa retraite. On avait mis des chips sur les sièges du fond, et quelques passagers étaient venus. Il en a ouvert un, au hasard, et il a lu. « Mardi 4 mars. La petite au violon était en retard. J'ai attendu. » Que vaut une ligne comme celle-là ?

--- solution ---

Au fond du bus, une dame s'est levée. Elle avait une quarantaine d'années, et elle tenait son gobelet à deux mains. « C'était le concours », a-t-elle dit. Elle courait, elle avait vu les portes se fermer, et puis se rouvrir. Il n'avait rien dit, il avait regardé devant lui. Elle joue dans un orchestre. Elle a demandé si elle pouvait voir la page. C'était bien son écriture à lui, toute droite, avec une tache de café. Il a feuilleté plus loin, pour se donner une contenance. « Mercredi 5 mars. La petite au violon a dit bonjour. » Il a essuyé ses lunettes. « Je me demandais », a-t-il dit.
:::

## Récapitulatif {#S7}

:::resume
Une note est une lettre à toi, dans un mois. Trie : trois lignes, puis une question. Entre la main et le clavier, l'avantage moyen de la main est petit, et le clavier pousse à tout recopier. Donne à chaque note le mot que tu chercheras, et le nom d'une autre note.
:::

:::references
- [mueller-oppenheimer-2014] couvre : l'étude de 2014.
- [urry-2021] couvre : l'étude refaite en 2021.
- [flanigan-2024] couvre : les 24 études réunies.
- [locke-index] couvre : l'index de deux pages.
- [luhmann-fiches] couvre : les 90 000 fiches et leurs deux séries.
:::
