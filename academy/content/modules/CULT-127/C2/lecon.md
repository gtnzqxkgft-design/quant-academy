## Quatre hommes à la porte {#S1}

:::presentation
Être libre, est-ce faire ce que l'on veut ? Ou savoir que personne ne peut entrer chez toi sans raison ? Ce chapitre expose la famille libérale à partir d'une porte forcée en 1762. Il lui donne son meilleur argument, puis deux critiques solides. Il parle de politique ; la liberté d'acheter et de vendre est dans le cours *Idées politiques et économiques*. Il ne conclut pas à ta place.
:::

:::objectifs
- Distinguer la liberté de faire et la protection contre le pouvoir.
- Exposer l'argument du tort fait à autrui.
- Donner deux critiques solides.
- Montrer une fois où l'idée a aidé, et une fois où elle a exclu.
:::

## Une zone à toi {#S2}

:::definition id=def-liberalisme titre="Le libéralisme politique"
Une famille d'idées qui commence par **limiter le pouvoir**. Chacun a une **zone** où ni l'État ni la foule n'entre **sans une bonne raison, prévue d'avance par une règle**.
:::

:::exemple titre="L'affaire Entick"
Le 6 novembre 1762, quatre messagers du roi reçoivent l'ordre de fouiller chez John Entick. Ils forcent des portes et des coffres, et emportent ses papiers. Il les attaque en justice. Que décide le juge, le 2 novembre 1765 ?

--- solution ---

Il cherche la loi qui permettait cette fouille. Il ne la trouve pas. Il en conclut que ce pouvoir n'existe pas. Le roi n'a pas été jugé méchant : on lui a demandé son texte. Les historiens discutent des mots exacts du juge, et l'on garde donc l'idée, sans guillemets.
:::

:::attention
Limiter le pouvoir ne veut pas dire le supprimer. Il faut aussi quelqu'un pour juger les quatre messagers.
:::

:::point id=P1 type=nombre unite="%" reponse="10"
Une ville fictive : 80 fouilles, dont 72 avec une raison écrite d'avance. Quelle part était sans raison écrite, en pour cent ?
:::

## Le tort fait aux autres {#S3}

:::definition id=def-tort titre="Le tort fait à autrui"
Pour **John Stuart Mill**, en 1859, on ne peut **forcer** quelqu'un que pour **empêcher un tort fait à d'autres**. Son propre bien n'est pas une raison suffisante : on peut le **conseiller**, pas le contraindre.
:::

:::exemple titre="Le poison et le pont"
Mill laisse-t-il chacun faire ce qu'il veut ?

--- solution ---

Non. Il accepte que la loi oblige à écrire « poison » sur un flacon : l'étiquette informe, et laisse choisir. Il accepte que l'on retienne un homme devant un pont dangereux s'il ignore le danger : il voulait traverser, pas tomber. Dans les deux cas, on aide la personne à décider. On ne décide pas pour elle.
:::

:::exemple titre="Une fois où l'idée a aidé, une fois où elle a exclu"
À Calcutta, en 1823, l'administration britannique impose une permission aux journaux. Rammohun Roy et quatre autres demandent à la Cour suprême la liberté de la presse. Que se passe-t-il ?

--- solution ---

La cour refuse, et un appel part ensuite au roi. Leur argument est pourtant libéral. Et Mill lui-même, dans son livre de 1859, écarte de sa règle les peuples qu'il dit « arriérés ». La même idée a donné une arme aux colonisés, et une excuse à ceux qui les gouvernaient.
:::

:::attention
« Tort » est le mot difficile. Une offense est-elle un tort ? Une peur ? La règle de Mill ne répond pas toute seule.
:::

:::point id=P2 type=nombre unite="%" reponse="20"
Une imprudence fictive te coûte 240 euros, et elle coûte 60 euros à d'autres. Quelle part du dommage tombe sur les autres, en pour cent ?
:::

## Le maître gentil {#S4}

:::definition id=def-domination titre="La domination"
Être **à la merci** de quelqu'un qui **peut** te gêner quand il veut, **même s'il ne le fait pas**. Pour les penseurs dits **républicains**, comme Philip Pettit, être libre, c'est **ne pas être dominé**.
:::

:::exemple titre="Première critique"
Un esclave a un maître gentil, qui ne le gêne pas. Si la liberté est l'absence de gêne, il est libre. Quelque chose ne va pas. Quoi ?

--- solution ---

Tout dépend de l'humeur du maître. L'esclave le sait, et il se surveille lui-même. Il faut donc plus qu'un pouvoir qui reste tranquille : des règles et des contrôles qui tiennent même quand l'humeur change. Un libéral peut répondre que c'est bien ce que demandait l'affaire Entick. La discussion porte alors sur le patron, le propriétaire, le mari, et plus seulement sur le roi.
:::

:::attention
« Républicain » désigne ici une idée de la liberté. Ce n'est le nom d'aucun parti.
:::

:::point id=P3 type=nombre unite="employés" reponse="60"
Une entreprise fictive de 300 employés. 80 % n'ont pas été gênés. Parmi eux, 75 % sont protégés par un contrat. Combien sont tranquilles sans être protégés ?
:::

## Personne ne part de rien {#S5}

:::definition id=def-communautariens titre="La critique communautarienne"
MacIntyre, Sandel, Taylor et Walzer reprochent à certains libéraux de partir d'un **individu sans attaches**. Une **langue**, une **famille**, une **tradition** nous forment **avant** que nous choisissions.
:::

:::exemple titre="Seconde critique"
Cette critique dit-elle qu'il faut obéir à la tradition ?

--- solution ---

Non. Elle dit qu'une théorie de la liberté qui oublie d'où l'on vient décrit quelqu'un que personne n'a rencontré. Des libéraux ont répondu. On peut leur faire dire ceci : recevoir une langue n'empêche pas de s'en servir pour dire non, et celui qui étouffe dans son village a besoin d'une porte. Chaque camp voit un danger réel : être seul, ou être tenu.
:::

:::propriete id=prop-double titre="Additionner des doubles"
$2 + 4 + 8 + \ldots + 2^n = 2^{n+1} - 2$.
:::

:::demonstration de=prop-double
Appelons $s$ la somme $2 + 4 + \ldots + 2^n$. Doublons tout : $2s = 4 + 8 + \ldots + 2^{n+1}$. Retirons la première ligne de la seconde. Tous les termes du milieu s'en vont. Il reste $2s - s = 2^{n+1} - 2$, donc $s = 2^{n+1} - 2$.
:::

:::python
```python
total = 0
for n in range(1, 8):
    total = total + 2 ** n
    print(n, total)
```
```sortie
1 2
2 6
3 14
4 30
5 62
6 126
7 254
```
:::

:::methode titre="Examiner une règle, avec les trois questions"
1. Quel tort fait aux autres empêche-t-elle ? Y a-t-il un moyen plus doux ?
2. Qui l'applique, et qui le contrôle ?
3. Quelles habitudes, quels liens va-t-elle casser ?
:::

:::attention
Critiquer une idée n'est pas la jeter. Les deux critiques tiennent à la liberté. Elles la trouvent trop courte.
:::

:::point id=P4 type=nombre unite="personnes" reponse="254"
Chacun a appris à parler de deux personnes. Combien de personnes en tout, quand on remonte de sept générations ? (Cas simplifié.)
:::

## Comme face à un proche {#S6}

:::exemple titre="Défense d'entrer"
Depuis ses treize ans, Hugo a un panneau sur sa porte : « Défense d'entrer ». Sa mère frappe, et elle attend. À dix-sept ans, un soir de mars, il est rentré sans dire un mot, et il n'est plus sorti. Le lendemain non plus. Elle entendait qu'il pleurait. La porte n'a pas de clé. Qu'a fait sa mère ?

--- solution ---

Elle s'est assise par terre, dans le couloir, le dos contre la porte. Elle avait un jeu de cartes. Elle en a glissé sept dessous. Rien, pendant longtemps. Puis une carte est revenue : le trois de trèfle. Elle a joué le neuf. Ils ont fait quatre parties comme cela, sans parler. Il trichait, et elle aussi. Vers minuit, à la place d'une carte, il a passé un petit papier : « Elle est partie. » Elle a cherché un stylo. Elle n'en avait pas. Alors elle a passé ses doigts sous la porte, aussi loin qu'elle pouvait, et il les a pris.
:::

## Récapitulatif {#S7}

:::resume
Le libéral limite d'abord le pouvoir : une zone à toi, et une raison écrite avant d'entrer. Mill : on ne force que pour éviter un tort aux autres. Première critique : sans règle, un maître gentil reste un maître. Seconde critique : celui qui choisit a reçu une langue et des liens.
:::

:::references
- [entick-1765] couvre : la fouille de 1762 et le jugement de 1765.
- [mill-liberte] couvre : le tort à autrui, le poison, le pont, et les peuples que Mill écarte.
- [roy-presse-1823] couvre : l'affaire de la presse à Calcutta.
- [republicanisme-sep] couvre : la liberté comme absence de domination.
- [communautariens-sep] couvre : la critique de l'individu sans attaches.
:::
