## Bonne nouvelle, mauvaise journée {#S1}

:::presentation
Un cours de bourse n'est pas une note sur la société. C'est un pari collectif sur son avenir. Ce chapitre t'apprend à lire ce pari : la croissance que le prix suppose, ce que les analystes attendent, et ce qui se passe quand la réalité arrive.
:::

:::objectifs
- Séparer, dans un prix, ce qui existe et ce qu'on espère.
- Calculer la croissance qu'un prix exige.
- Lire un consensus et mesurer une surprise.
- Formuler un désaccord précis avec le marché.
:::

Les sociétés et les nombres sont inventés. Rien ici n'est un conseil d'achat ou de vente.

## Faire parler le prix {#S2}

:::definition id=def-sans-croissance titre="Prix sans croissance"
Le bénéfice par action, divisé par le rendement que demandent les actionnaires. C'est la valeur d'une société qui distribue tout et ne grandit jamais. Le reste du cours paie la **croissance à venir**.
:::

:::propriete id=prop-implicite titre="Croissance implicite"
Si le dividende de l'an prochain est $D$, le cours $P$ et le rendement demandé $r$, alors la croissance sans fin supposée est $g = r - \frac{D}{P}$.
:::

:::demonstration de=prop-implicite
Gordon-Shapiro dit $P = \frac{D}{r - g}$. On multiplie par $r - g$, puis on divise par $P$ : $r - g = \frac{D}{P}$. Donc $g = r - \frac{D}{P}$.
:::

:::attention
« Sans fin » est une hypothèse très forte. Au-dessus de la croissance de l'économie, ce calcul ne décrit plus rien de possible : passe à la trajectoire.
:::

:::point id=P1 type=nombre reponse="50" unite="€"
Une société gagne $4$ € par action, distribue tout et ne grandit pas. On demande $8$ % par an. Combien vaut l'action ?
:::

## Ce qu'il faudra livrer {#S3}

:::methode titre="Du prix payé à la croissance exigée"
1. Capitalise ton prix d'achat au rendement voulu : c'est le prix d'arrivée.
2. Divise par le multiple d'une société devenue calme : c'est le bénéfice d'arrivée.
3. Compare au bénéfice d'aujourd'hui, et ramène à une croissance par an.
4. Demande-toi si la société, ou une autre avant elle, l'a déjà fait.
:::

:::point id=P2 type=nombre reponse="6" unite="€"
L'action devra valoir $90$ €, et se paiera alors $15$ fois son bénéfice. Quel bénéfice par action faut-il ?
:::

## Le consensus {#S4}

:::definition id=def-consensus titre="Consensus"
La moyenne, ou la médiane, des prévisions des analystes qui suivent une société. On le lit avec trois compagnons : combien ils sont, à quel point ils divergent, et dans quel sens ils révisent.
:::

:::point id=P3 type=nombre reponse="3" unite="€"
Trois analystes prévoient $2$ €, $3$ € et $4$ € par action. Quel est le consensus ?
:::

## La surprise {#S5}

:::definition id=def-surprise titre="Surprise"
Le résultat publié moins le résultat attendu, divisé par le résultat attendu. C'est elle, plus que la hausse sur un an, qui fait bouger le cours le jour d'une publication.
:::

Une information connue de tous est déjà dans le cours. Une information secrète, obtenue de l'intérieur, est interdite : on ne l'utilise pas, et on ne la répète pas.

:::point id=P4 type=nombre reponse="10" unite="%"
On attendait $2$ € par action. La société publie $2{,}20$ €. Quelle est la surprise ?
:::

## Bénéfice ou multiple ? {#S6}

:::propriete id=prop-moteurs titre="Les deux moteurs d'un cours"
Cours $=$ bénéfice par action $\times$ multiple. Donc $1 +$ la variation du cours est le **produit** de $1 +$ la variation du bénéfice et de $1 +$ la variation du multiple.
:::

:::demonstration de=prop-moteurs
Avec un bénéfice $B$ et un multiple $M$, le cours passe de $BM$ à $B'M'$. Le rapport est $\frac{B'M'}{BM} = \frac{B'}{B} \times \frac{M'}{M}$, et chaque fraction vaut $1 +$ une variation.
:::

:::point id=P5 type=nombre reponse="36" unite="€"
Le bénéfice par action est de $3$ €, et le multiple de $12$. Quel est le cours ?
:::

## Ton désaccord {#S7}

:::definition id=def-desaccord titre="Désaccord avec le marché"
Une phrase qui nomme **une** hypothèse du consensus, la tienne, ta source, et la date où l'on saura. Si rien ne peut te donner tort, ce n'est pas un désaccord : c'est une opinion.
:::

:::methode titre="Avant d'être en désaccord"
1. Écris ce que le marché suppose, avec un nombre.
2. Écris ce que tu supposes, avec une source.
3. Calcule ce que l'écart vaut, par action.
4. Cherche ce que les autres savent et que tu ignores.
:::

:::point id=P6 type=nombre reponse="14" unite="€"
Tu prévois $5$ € par action, le consensus $4$ €. Le multiple est de $14$ et ne bouge pas. Combien vaut ton écart, par action ?
:::

## Comme en entretien {#S8}

:::exemple titre="Kessara, le jour des résultats"
Hier : cours $66$ €, consensus $3{,}30$ €. Aujourd'hui, elle publie $3{,}63$ €, mais annonce une année prochaine plate. Le multiple tombe à $16$. L'an dernier, elle avait gagné $3$ €. Que racontes-tu ?

--- solution ---

1. Sur un an : $\frac{3{,}63 - 3}{3} = 21$ %. Surprise : $\frac{3{,}63 - 3{,}30}{3{,}30} = 10$ %.
2. Multiple d'hier : $\frac{66}{3{,}30} = 20$.
3. Nouveau cours : $3{,}63 \times 16 = 58{,}08$ €, soit $-12$ %.
4. Le bénéfice a apporté $+10$ %, le multiple $-20$ % : $1{,}10 \times 0{,}80 = 0{,}88$.
5. En une phrase : elle a mieux fait que prévu, mais le marché ne paie plus la même croissance.
:::

**Ton tour.** Choisis une société cotée que tu connais. Trouve son cours, son bénéfice par action et son dividende, avec la date. Calcule la croissance que le cours suppose. Y crois-tu ? Quelle nouvelle te ferait changer d'avis ?

## Récapitulatif {#S9}

:::resume
- Prix : ce qui existe, plus ce qu'on espère.
- $g = r - \frac{D}{P}$, si $g$ reste raisonnable.
- Sinon : quelle croissance, pendant combien d'années ?
- Surprise : publié moins attendu.
- Cours : bénéfice fois multiple.
- Un désaccord : un nombre, une source, une date.
:::

:::references
- [bkm-investments] couvre : la valeur des opportunités de croissance, le multiple de bénéfice et les surprises de résultat ; en anglais.
- [vernimmen] couvre : les anticipations contenues dans un cours et le modèle de Gordon-Shapiro.
- [cfa-programme] couvre : les prévisions des analystes et le consensus ; en anglais.
:::
