## Le mot aux deux chaises {#S1}

:::presentation
Ce chapitre suit des mots en voyage. Zéro et chiffre ont le même ancêtre arabe. L'abricot fait le tour de la Méditerranée. Le budget part en Angleterre dans un petit sac, et il revient sérieux. En chemin, on apprend à compter les emprunts, et à se méfier d'un pourcentage dont on n'a pas vu la liste.
:::

:::objectifs
- Expliquer comment un mot peut donner deux descendants.
- Suivre un mot d'étape en étape, et calculer une vitesse moyenne.
- Dire de quelle liste vient une part d'emprunts.
- Raconter un aller et retour entre deux langues.
:::

## Deux routes pour un même mot {#S2}

:::definition id=def-doublet titre="Un doublet"
Ce sont **deux mots** d'une même langue, venus du **même ancêtre** par **deux routes**. Ils n'ont souvent ni la même forme, ni le même sens.
:::

:::exemple titre="Zéro et chiffre"
L'arabe « sifr » veut dire « vide ». Au XIIIe siècle, le français a « cifre », par le latin des savants. Au XVe siècle, il reçoit « zéro », par l'italien. Que voulait dire « cifre », au début ?

--- solution ---

Zéro. Le mot suivait son sens de départ. Quand le cousin italien est arrivé, il a pris la place. « Chiffre » a glissé, et il nomme maintenant les dix signes. Les dictionnaires s'accordent sur l'ancêtre. Deux linguistes ont montré que la route de « zéro » est plus compliquée qu'on ne l'écrit d'habitude : ce que l'on raconte est une reconstruction.
:::

:::attention
Deux mots qui se ressemblent ne sont pas toujours cousins. Il faut remonter chaque route, avec des dates et des textes.
:::

:::point id=P1 type=nombre unite="mots" reponse="104"
80 mots voyageurs, fictifs. 70 % prennent une seule route, et donnent un mot. Les autres prennent deux routes, et donnent deux mots. Combien de mots à l'arrivée ?
:::

## L'abricot fait le tour {#S3}

:::definition id=def-etapes titre="Un voyage par étapes"
À chaque étape, une langue **prononce le mot avec ses propres sons**, et l'écrit à sa façon. Il arrive changé. Ses formes anciennes sont les **tampons de son passeport**.
:::

:::exemple titre="De praecoquum à abricot"
Latin « praecoquum », mûr tôt. Grec « praikokion », au Ier siècle. Arabe « al-barquq ». Catalan « albercoc ». Français « abricot ». Qu'a-t-il pris en route ?

--- solution ---

Un article. « Al » veut dire « le », en arabe, et il est resté collé. On l'entend encore dans le « a » du début. Le sens de « mûr tôt », lui, s'est perdu : plus personne n'y pense devant une tartine. Son cousin « précoce » est venu du latin, sans détour, et il a gardé le sens.
:::

:::exemple titre="Une erreur de fruit"
En nahuatl, une langue du Mexique, « tomatl » nommait un petit fruit vert. D'après plusieurs dictionnaires, la tomate se disait « xitomatl ». Que s'est-il passé ?

--- solution ---

Les voyageurs ont gardé le mot court, et ils l'ont donné au gros fruit rouge. C'est l'histoire du kangourou, en plus juteux. Un emprunt transporte parfois l'erreur de celui qui a mal écouté.
:::

:::attention
Le voyage du mot n'est pas celui de la chose. L'abricot porte un nom parti de Rome, et l'arbre n'en vient pas.
:::

:::point id=P2 type=nombre unite="km par an" reponse="3"
Un mot fictif fait 800 km en 100 ans, puis 700 km en 400 ans. Quelle est sa vitesse moyenne sur tout le voyage, en km par an ?
:::

## Combien d'emprunts ? {#S4}

:::definition id=def-emprunt titre="Un emprunt"
C'est un mot qu'une langue **prend à une autre**, et qu'elle **garde**. Les mots que le français a hérités du latin parlé ne sont pas comptés comme des emprunts.
:::

:::propriete id=prop-melange titre="Le gros est entre le petit et le reste"
On coupe un dictionnaire en deux : les mots courants, et les mots rares. La part d'emprunts du tout est toujours comprise entre les parts des deux morceaux.
:::

:::demonstration de=prop-melange
Soient $m$ mots courants avec une part $p$, et $n$ mots rares avec une part $q$, où $p \leq q$. Le tout compte $m + n$ mots, et $m \times p + n \times q$ emprunts. Comme $p \leq q$, ce total vaut au moins $(m + n) \times p$, et au plus $(m + n) \times q$. En divisant par $m + n$, la part du tout est entre $p$ et $q$. Donc, si le gros dictionnaire a plus d'emprunts que le petit, c'est que les mots rares en ont plus encore.
:::

:::python
```python
gros = 8600 / 60000
petit = 4192 / 35000
rares = (8600 - 4192) / 25000
print(round(petit * 100, 1))
print(round(gros * 100, 1))
print(round(rares * 100, 1))
```
```sortie
12.0
14.3
17.6
```
:::

:::exemple titre="Lire la sortie"
Les nombres viennent d'un livre de la linguiste Henriette Walter, cité par une autre page. Le programme calcule trois parts. Que disent-elles ?

--- solution ---

Douze pour cent parmi les mots courants. Un peu plus de quatorze dans tout le dictionnaire. Et presque dix-huit parmi les mots rares. Le troisième nombre est notre calcul. Il suggère que les mots que l'on emploie peu sont plus souvent des voyageurs : des fruits, des danses, des bateaux. Un autre dictionnaire donnerait d'autres parts.
:::

:::attention
« Il y a 14 % d'emprunts en français » est une phrase incomplète. Il y a 14 % d'emprunts dans une liste, et il faut dire laquelle.
:::

:::point id=P3 type=nombre unite="%" reponse="20"
Un gros dictionnaire fictif a 8 000 mots, dont 1 200 empruntés. Un petit, tiré du gros, en a 5 000, dont 600 empruntés. Quelle part d'emprunts parmi les mots retirés, en % ?
:::

## Partir, et revenir {#S5}

:::definition id=def-raisons titre="Deux bonnes raisons d'emprunter"
Souvent, on prend le mot parce que **la chose est nouvelle**, ou parce que **le voisin est admiré** dans un domaine. C'est un raisonnement de ce cours, et non une loi démontrée.
:::

:::exemple titre="La bougette devenue budget"
Une bougette est un petit sac de cuir. Le mot vient du gaulois. Il passe en Angleterre au XVe siècle, et il devient le sac du trésorier, puis les comptes de l'État. La France le reprend en 1764. Est-ce un mot anglais ?

--- solution ---

Oui, et il est d'abord français, et avant cela gaulois. La forme est anglaise. Le sens aussi. L'ancêtre ne l'est pas. Pourquoi la France l'a-t-elle repris ? Sans doute parce que l'on regardait de près les finances anglaises. Demander à un mot sa nationalité, c'est un peu comme demander la sienne à une rivière.
:::

:::attention
Beaucoup de retours célèbres sont racontés sans preuve. On dit que « tennis » viendrait du cri « tenez ! ». Le cri n'a pas été retrouvé dans un texte français. On peut le raconter, en le disant.
:::

:::point id=P4 type=nombre unite="%" reponse="21"
Une langue fictive a 600 mots, dont 60 empruntés. Chaque année, elle en emprunte 15, et elle en crée 25. Quelle part d'emprunts après 10 ans, en % ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Badoum"
Quand nous étions petits, mon frère et moi, nous avions un mot pour le noir. L'un disait « badoum », et l'autre répondait « badoum ». Cela voulait dire : je suis là. Mon frère est mort à vingt ans. Il avait été moniteur de colonie, un seul été. Le mot est-il mort avec lui ?

--- solution ---

J'étais sur une plage, très loin, avec un livre. Il y avait du vent, et beaucoup de monde. Un petit garçon pleurait, parce qu'il ne voyait plus son père. Une voix d'homme a crié, derrière les parasols : « Badoum ! » L'enfant s'est arrêté net. « Badoum ! » a-t-il répondu, et il est parti en courant. Je suis restée assise. Mon livre s'était refermé tout seul. J'ai attendu un peu, à cause de ma voix. Puis je l'ai dit, moi aussi, pas très fort. Le petit garçon s'est retourné, et il m'a répondu.
:::

## Récapitulatif {#S7}

:::resume
Un mot peut arriver par deux routes, comme zéro et chiffre. Il change à chaque étape, comme l'abricot. Une part d'emprunts dépend de la liste que l'on compte : environ 14 % dans un dictionnaire usuel. Et un mot peut revenir changé, comme le budget, parti petit sac de cuir.
:::

:::references
- [academie-zero] couvre : l'arrivée de « zéro » par l'italien.
- [academie-chiffre] couvre : « cifre », au sens de zéro.
- [zero-petrocchi] couvre : une route plus compliquée qu'on ne le dit.
- [abricot-academie] couvre : les étapes de l'abricot.
- [tomate-etymonline] couvre : le fruit mal nommé.
- [emprunts-walter] couvre : les parts d'emprunts.
- [budget-academie] couvre : le voyage de la bougette.
:::
