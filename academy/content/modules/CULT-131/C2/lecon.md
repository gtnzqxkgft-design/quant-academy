## Deux frères devant leurs soldats {#S1}

:::presentation
Ce chapitre raconte comment le latin est devenu du français, sans prévenir. On commence par un serment dont il ne reste qu'une copie. On écoute un maître qui corrige tout le monde, et qui nous renseigne sans le vouloir. Puis on voit qu'une langue glisse, et qu'une loi ne la fait pas changer du jour au lendemain.
:::

:::objectifs
- Dater une copie grâce à ce qu'elle contient.
- Lire une correction comme un témoignage.
- Calculer ce qui reste d'un texte après plusieurs générations.
- Distinguer une loi sur la langue et l'usage réel.
:::

## Deux serments, et une copie {#S2}

:::definition id=def-copie titre="Le fait, et la copie"
Un texte ancien a souvent **deux dates** : celle du **fait** qu'il raconte, et celle de la **copie** que l'on a. Un volume écrit d'une seule main n'est pas plus vieux que **la date la plus tardive** qu'il cite.
:::

:::exemple titre="Les serments de Strasbourg"
Le 14 février 842, Louis le Germanique et Charles le Chauve s'allient contre leur frère aîné. Louis jure en roman, et Charles en langue germanique : chacun parle pour les soldats de l'autre. L'original est perdu. Que sait-on de la copie ?

--- solution ---

La seule copie complète est à la Bibliothèque nationale de France, dans un volume qui va jusqu'en 966. Elle a donc au moins 124 ans de moins que les serments. Une page de la bibliothèque la place vers l'an 1000, et une autre à la fin du IXe siècle. La première explique 966. Vingt-neuf ans avant les serments, en 813, un concile tenu à Tours demandait déjà des sermons dans la langue du peuple.
:::

:::attention
« Le plus vieux texte en français » est une façon de parler. Les savants discutent encore de la région d'où vient cette langue. L'un d'eux y voit même une langue fabriquée pour l'occasion.
:::

:::point id=P1 type=nombre unite="ans" reponse="115"
Un volume fictif raconte un fait de 905. De la même main, il cite aussi les années 960 et 1020. De combien d'années, au moins, la copie est-elle plus jeune que le fait ?
:::

## Les corrections qui trahissent {#S3}

:::definition id=def-correction titre="La correction comme témoin"
Quand un maître répète « dites ceci, et non cela », il prouve que **beaucoup disaient cela**. Ce qu'il condamne nous montre **la langue parlée** de son temps.
:::

:::exemple titre="L'homme aux 227 corrections"
Vers le IVe ou le Ve siècle, un inconnu dresse une liste. « speculum, non speclum. » « calida, non calda. » « auris, non oricla. » Qui a gagné ?

--- solution ---

Les fautes. « Chaude » vient de calda, et « oreille » vient d'oricla. Dans les deux cas, la voyelle du milieu, la plus faible, avait disparu dans la bouche des gens. Le maître avait raison pour son temps, et il a perdu. La date de la liste est discutée : la copie que l'on a est du VIIe ou du VIIIe siècle.
:::

:::attention
Un mot absent de la liste ne prouve rien. Le maître ne l'a peut-être pas entendu, ou il pensait à autre chose.
:::

:::point id=P2 type=nombre unite="%" reponse="20"
Une phrase fictive passe de 60 sons à 48 sons. De combien a-t-elle raccourci, en % ?
:::

## Une langue glisse {#S4}

:::definition id=def-glisse titre="Le glissement"
Chaque génération **comprend la précédente**, et **change un peu** ce qu'elle a reçu. Après beaucoup de générations, les deux bouts de la chaîne peuvent **ne plus se comprendre**.
:::

:::propriete id=prop-chaine titre="De petits pas font une longue route"
Si chaque génération garde une même part $q$ des mots encore en place, avec $0 < q < 1$, il en reste la part $q^n$ après $n$ générations. Cette part devient aussi petite que l'on veut.
:::

:::demonstration de=prop-chaine
Après une génération, il reste $q$. La suivante garde la part $q$ de ce reste : $q \times q = q^2$. Chaque génération multiplie encore par $q$, d'où $q^n$. Comme $q$ est plus petit que 1, écris $q = 1 \div (1 + a)$, avec $a > 0$. Alors $(1 + a)^n$ vaut au moins $1 + n \times a$, qui grandit sans limite. Donc $q^n$, son inverse, s'approche de zéro. Pourtant, entre deux voisins, la part gardée est restée la même.
:::

:::python
```python
reste = 1
n = 0
while reste > 0.5:
    reste = reste * 0.95
    n = n + 1
print(n, round(reste, 3))
```
```sortie
14 0.488
```
:::

:::exemple titre="Lire la sortie"
Dans ce modèle, chaque génération garde 95 % des mots. Le programme cherche quand il en reste moins de la moitié. Que dit-il ?

--- solution ---

Quatorze générations, soit environ 350 ans à 25 ans chacune. Personne n'a changé plus d'un mot sur vingt. Et pourtant, la moitié est partie. Le nombre est inventé, et une vraie langue ne change pas à vitesse constante. Mais c'est bien pour cela qu'un linguiste peut écrire que le français existe après 842, et qu'un autre peut répondre qu'aucun jour ne l'a vu naître.
:::

:::attention
Une langue peut aussi naître vite. Le créole haïtien se forme vers le milieu du XVIIe siècle. Environ neuf mots sur dix y viennent du français. Sa grammaire est la sienne, et l'on discute de son origine.
:::

:::point id=P3 type=nombre unite="mots" reponse="192"
Un texte fictif de 300 mots. À chaque génération, 20 % des mots encore en place sont remplacés. Combien de mots de départ restent après deux générations ?
:::

## Une loi n'est pas un usage {#S5}

:::definition id=def-usage titre="La loi et l'usage"
La **loi** dit quelle langue employer **dans les actes**. L'**usage**, c'est ce que les gens **parlent vraiment**. Entre les deux, il faut souvent des générations, et des raisons de changer.
:::

:::exemple titre="De 1539 à 1794"
En 1539, l'ordonnance de Villers-Cotterêts demande des actes en « langage maternel français ». Deux articles sur 192 parlent de la langue. Que dit Grégoire, 255 ans plus tard ?

--- solution ---

Qu'au moins six millions de Français ignorent encore la langue nationale, et qu'un nombre égal ne peut pas suivre une conversation. Son nombre est une estimation, faite par un homme qui voulait une seule langue pour tous. On la cite avec son auteur. On discute aussi du sens de l'ordonnance : voulait-elle seulement le français du roi, ou aussi les langues locales, face au latin ?
:::

:::methode titre="Lire un nombre sur une langue"
1. **Qui** a compté, et comment ?
2. Que **voulait**-il montrer ?
3. Que veut dire « **parler** » dans ce nombre ?
4. Que parlent **les autres** ?
:::

:::attention
Les langues des régions et leur place à l'école sont un sujet sensible. Ce cours donne des textes et des dates. Il ne distribue pas de torts.
:::

:::point id=P4 type=nombre unite="millions" reponse="6"
Un pays fictif de 20 millions d'habitants. 35 % ignorent la langue officielle, et autant la comprennent sans pouvoir tenir une conversation. Combien de millions la parlent sans peine ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Tante Badeleine"
Ma tante s'appelait Madeleine. Un hiver, mon cousin, qui avait deux ans, a attrapé un gros rhume. Il l'a appelée « Badeleine ». Cela a duré cinquante ans. Le facteur le disait. C'était écrit sur ses confitures. Le jour de son enterrement, le monsieur qui parlait a dit : « Madeleine ». Fallait-il le corriger ?

--- solution ---

Il l'a répété quatre fois. À chaque fois, nous nous regardions, comme si nous nous étions trompés de salle. Alors mon cousin s'est levé. Il a cinquante-deux ans. Il est juge, et il a une voix très grave. Il est monté jusqu'au micro. Il a posé ses lunettes sur le papier, et il a attendu que tout le monde se taise. Puis il s'est pincé le nez. « Au revoir, Badeleine », a-t-il dit.
:::

## Récapitulatif {#S7}

:::resume
Le français vient d'un latin parlé qui a glissé. Les corrections d'un maître nous le montrent, et les serments de 842 l'écrivent, dans une copie plus tardive. Aucune génération n'a changé de langue, et pourtant la langue a changé. Une loi, comme celle de 1539, ne fait pas l'usage.
:::

:::references
- [serments-bnf-archives] couvre : la copie, et l'année 966.
- [serments-texte] couvre : qui jure, et dans quelle langue.
- [schaff-tours-813] couvre : le concile de Tours.
- [naissance-francais-cerquiglini] couvre : le débat sur la naissance du français.
- [appendix-probi] couvre : les 227 corrections.
- [villers-cotterets-axl] couvre : l'ordonnance de 1539.
- [gregoire-1794] couvre : l'estimation de 1794.
- [creole-haitien-lexique] couvre : la naissance du créole haïtien.
:::
