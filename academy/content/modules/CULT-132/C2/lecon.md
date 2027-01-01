## Cinq lettres sous une porte {#S1}

:::presentation
Cinq amours, et pas une seule histoire simple. Un homme attend cinquante et un ans. Un empereur aime trop une dame d'un rang trop bas. Une princesse dit tout à son mari. Un jaloux raconte sa femme, et il est seul à la raconter. Une veuve écrit une très longue lettre. On ne raconte jamais la fin.
:::

:::objectifs
- Raconter une scène de chacun des cinq livres, sans dire la fin.
- Dire ce que chaque livre demande à celui qui aime.
- Compter des voix, et des soupçons, sur le bon groupe.
- Repérer un narrateur qui a un intérêt dans l'histoire.
:::

## Attendre, est-ce aimer ? {#S2}

:::definition id=def-image titre="Aimer une image"
Quand on ne voit plus quelqu'un, on garde de lui une **image**. Elle ne change pas. La personne, elle, **change**. Plus l'attente dure, plus l'écart grandit.
:::

:::exemple titre="L'Amour aux temps du choléra, de Gabriel García Márquez"
Colombie, 1985. Un vieux médecin tombe d'une échelle en voulant rattraper son perroquet. Le jour des funérailles, un homme dit à la veuve qu'il l'attend depuis 51 ans, 9 mois et 4 jours. Elle le met dehors. Attendre, est-ce aimer, ou s'entêter ?

--- solution ---

Le roman repart alors cinquante ans en arrière, et il laisse le lecteur juger. L'auteur s'est inspiré de la façon dont son père avait courtisé sa mère. Il a gardé la patience, et il l'a étirée jusqu'à la rendre inquiétante. On peut lire ce livre comme une grande histoire d'amour. On peut aussi le lire comme l'histoire d'un homme qui n'a jamais demandé son avis à personne.
:::

:::attention
Attendre quelqu'un qui a dit non n'est pas toujours beau. Dans un roman, l'insistance a du charme. Dans la vie, un non est une réponse.
:::

:::point id=P1 type=nombre unite="jours" reponse="6635"
Un homme fictif attend 18 ans, 2 mois et 5 jours. Avec 365 jours par an et 30 par mois, combien de jours cela fait-il ?
:::

## Qui a le droit d'aimer, et de le dire {#S3}

:::definition id=def-regle titre="La règle du jeu"
Chaque époque a des **règles** sur l'amour : qui peut aimer **qui**, et ce que l'on a le droit d'en **dire**. Un roman d'amour montre souvent quelqu'un qui **heurte** une de ces règles.
:::

:::exemple titre="Le Dit du Genji, de Murasaki Shikibu"
Japon, vers 1008, cinquante-quatre chapitres. Un empereur aime une dame de rang modeste plus que toutes les autres. Elle n'a personne pour la protéger. Que coûte-t-il d'être préférée ?

--- solution ---

Les autres épouses la jalousent, et elle en tombe malade. Son fils sera le héros du livre. L'autrice était elle-même une dame de la cour. Son journal, à la date du 1er novembre 1008, parle déjà de son histoire. Certaines scènes du livre choquent un lecteur d'aujourd'hui : le héros a des droits que les femmes n'ont pas. Le livre le montre, et il montre aussi ce qu'elles en pensent.
:::

:::exemple titre="La Princesse de Clèves, de Mme de Lafayette"
France, mars 1678, sans nom d'auteur. Une femme mariée en aime un autre. Elle ne fait rien. Elle le dit à son mari. Tout dire, est-ce honnête, ou cruel ?

--- solution ---

En avril, un journal pose la question à ses lecteurs. Onze lettres paraissent en juillet. La plupart condamnent l'aveu. On discutait surtout de savoir si une telle scène était **vraisemblable**. C'est une petite révolution : le livre ne raconte presque pas d'aventures. Il regarde ce qui se passe dans une tête.
:::

:::attention
« Le premier roman moderne » : on l'a dit du Genji, de Don Quichotte, et de La Princesse de Clèves. Tout dépend de ce que l'on appelle un roman.
:::

:::point id=P2 type=nombre unite="%" reponse="40"
Un journal fictif reçoit 48 lettres « avouer », 72 « se taire » et 30 « cela dépend ». Parmi les lettres qui tranchent, quelle part dit « avouer », en % ?
:::

## Un seul témoin, et il est jaloux {#S4}

:::definition id=def-douteux titre="Le narrateur douteux"
C'est un personnage qui **raconte**, et à qui l'on ne peut pas faire **entièrement confiance** : il est seul, il a un **intérêt**, ou il se trompe de bonne foi.
:::

:::exemple titre="Dom Casmurro, de Machado de Assis"
Brésil, 1899. À l'enterrement de son meilleur ami, un mari voit sa femme, Capitu, regarder le mort. Il en est sûr : elle l'aimait. A-t-il vu, ou a-t-il voulu voir ?

--- solution ---

Pendant environ soixante ans, presque tous les critiques ont cru le mari. En 1960, Helen Caldwell a fait remarquer que nous n'avions que sa parole, et qu'il était jaloux. Depuis, les lecteurs se partagent. Certains pensent toujours que Capitu l'a trompé. D'autres, que non. D'autres encore disent que l'auteur a voulu le doute, et que c'est nous qu'il regarde.
:::

:::propriete id=prop-alerte titre="Quand un signe ne prouve rien"
Si le signe apparaît **aussi souvent** chez ceux qui n'ont rien fait que chez les autres, le voir ne change **rien** à ce que l'on savait avant.
:::

:::demonstration de=prop-alerte
Sur $n$ couples, $b$ ont quelque chose à cacher. Le signe apparaît chez une même part $p$ des deux groupes. On le voit donc $p \times b$ fois chez les premiers, et $p \times (n - b)$ fois chez les autres. En tout, $p \times n$ fois. Parmi les signes, la part des vrais est $(p \times b) \div (p \times n)$. Le $p$ s'en va. Il reste $b \div n$, la part que l'on connaissait déjà avant d'avoir regardé.
:::

:::python
```python
n, b = 200, 20
for p in [5, 20, 100]:
    faux = (n - b) * p / 100
    part = 100 * b / (b + faux)
    print(p, round(part, 1))
```
```sortie
5 69.0
20 35.7
100 10.0
```
:::

:::exemple titre="Lire la sortie"
Deux cents maris fictifs, dont vingt sont trompés. À gauche, la part des innocents que le mari soupçonne. À droite, la part des soupçons qui sont justes. Que se passe-t-il quand il soupçonne tout le monde ?

--- solution ---

À la dernière ligne, il a raison une fois sur dix. C'est ce que l'on savait avant qu'il ouvre la bouche. Un homme qui voit des preuves partout n'apporte plus aucune information. Il peut quand même avoir raison. C'est ce qui rend le roman si agaçant.
:::

:::attention
Ces nombres sont inventés. On ne mesure pas un couple avec un pourcentage. Ils servent à voir une faute de raisonnement, et non à juger quelqu'un.
:::

:::point id=P3 type=nombre unite="%" reponse="50"
150 maris jaloux fictifs. 30 sont vraiment trompés, et voient tous des signes. 25 % des autres en voient aussi. Parmi ceux qui voient des signes, quelle part a raison, en % ?
:::

## À qui appartient un deuil {#S5}

:::definition id=def-deuil titre="Le deuil"
C'est à la fois un **chagrin**, et des **usages** : des jours comptés, des vêtements, des visites. Les usages changent d'un pays à l'autre, et d'une famille à l'autre.
:::

:::exemple titre="Une si longue lettre, de Mariama Bâ"
Sénégal, 1979. Le mari de Ramatoulaye avait pris une seconde femme, bien plus jeune. Il est mort. Elle écrit à son amie Aïssatou. Au quarantième jour, son beau-frère lui annonce qu'il va l'épouser. À qui appartient un deuil ?

--- solution ---

Elle dit non, devant l'imam. Le roman ne se moque ni de la foi ni des coutumes, et sa narratrice y tient. Elle demande seulement que l'on n'en fasse pas un piège. En 1980, le livre a reçu le premier prix Noma, créé pour l'édition en Afrique. Il est court, et il se lit en deux soirs. On y entend une femme calme, et c'est ce qui frappe le plus.
:::

:::attention
Un roman montre une femme, une famille, une ville. Il ne décrit pas tout un pays, ni toute une religion.
:::

:::point id=P4 type=nombre unite="%" reponse="60"
Tu as rencontré quelqu'un à 22 ans. Tu en as 55. Quelle part de ta vie as-tu vécue depuis, en % ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le perroquet de la rue Basse"
Mes grands-parents avaient un perroquet. Quand mon grand-père est mort, l'oiseau a continué. Tous les soirs, à dix heures, il disait avec sa voix : « Tu viens te coucher ? » Ma mère voulait le donner. Ma grand-mère a refusé, sans expliquer. Que faire ?

--- solution ---

Nous n'avons rien fait. L'hiver suivant, ma grand-mère est restée quelques jours à l'hôpital, et j'ai pris l'oiseau chez moi. Il n'a pas dit un mot de la journée. À dix heures, j'étais en train de lire. « Tu viens te coucher ? » a dit mon grand-père. J'ai eu un frisson. L'oiseau a penché la tête. Il a attendu un peu, comme on attend quelqu'un qui finit de ranger. Puis il a répondu lui-même, avec sa voix à elle : « J'arrive. »
:::

## Récapitulatif {#S7}

:::resume
Chez García Márquez, attendre ressemble à aimer. Le Genji s'ouvre sur une femme trop aimée. La princesse de Clèves dit tout, et les lecteurs se fâchent. Dom Casmurro n'a qu'un témoin, et il est jaloux. Dans Une si longue lettre, une veuve refuse que l'on décide pour elle.
:::

:::references
- [cholera-garcia-marquez] couvre : *L'Amour aux temps du choléra*.
- [genji-kiritsubo] couvre : le premier chapitre du *Genji*.
- [genji-harvard] couvre : l'autrice du *Genji*, et la date de son journal.
- [princesse-cleves-cielam] couvre : *La Princesse de Clèves*, la question du journal et les lettres.
- [dom-casmurro-scielo] couvre : *Dom Casmurro*, et la dispute des critiques.
- [longue-lettre-ba] couvre : *Une si longue lettre*, et le prix Noma.
- [quichotte-nypl] couvre : la date de *Don Quichotte*.
:::
