## Douze marches {#S1}

:::presentation
Le piano coupe l'octave en douze. Ce n'est pas une loi de la nature. Ce chapitre montre pourquoi ce choix est commode, ce qu'il coûte, comment d'autres musiques coupent autrement, et ce qui fait qu'une chanson reste elle-même.
:::

:::objectifs
- Compter un écart en demi-tons et en cents.
- Expliquer pourquoi les quintes pures ne referment pas le cercle.
- Placer une note d'une autre échelle entre deux touches de piano.
- Suivre une mélodie par ses écarts.
:::

## Des marches qui multiplient {#S2}

:::definition id=def-marches titre="Le demi-ton, le cent"
Sur un piano, l'octave est coupée en **12 demi-tons** de même **rapport**. Chacun multiplie la fréquence par $2^{1/12}$, environ 1,0595. On compte aussi en **cents** : un demi-ton vaut 100 cents, une octave 1 200. Les fréquences se multiplient, les cents s'ajoutent.
:::

:::exemple titre="Le do du milieu"
Le la est à 440 Hz. Le do du milieu est neuf marches plus bas. Quelle est sa fréquence ?

--- solution ---

$440 \div 1{,}0595^9$, soit environ 261,6 Hz. On divise neuf fois par le même nombre.
:::

:::attention
Un écart de 26 Hz n'est pas un demi-ton partout. Il l'est autour de 440 Hz, et c'est tout.
:::

:::point id=P1 type=nombre reponse="700" unite="cents"
Combien de cents font sept demi-tons ?
:::

## Le cercle qui ne ferme pas {#S3}

:::definition id=def-quinte titre="La quinte pure"
Deux notes dont les fréquences sont dans le rapport **3/2** forment une **quinte pure**. Elles partagent beaucoup d'harmoniques. Elle vaut environ **702 cents**. Celle du piano en vaut **700**.
:::

:::propriete id=prop-cercle titre="Aucune pile de quintes ne fait un nombre entier d'octaves"
On ne peut pas avoir à la fois toutes les quintes pures et toutes les octaves pures.
:::

:::demonstration de=prop-cercle
Supposons que $n$ quintes fassent $m$ octaves. Alors $(3/2)^n = 2^m$, donc $3^n = 2^{m+n}$. À gauche, un produit de nombres impairs est impair. À droite, une puissance de deux est paire. C'est impossible dès que $n$ vaut au moins 1.
:::

:::attention
Douze quintes pures dépassent sept octaves de 23,46 cents. Le piano répartit ce reste : environ deux cents par quinte.
:::

:::point id=P2 type=nombre reponse="24" unite="cents"
Avec une quinte de 702 cents, de combien douze quintes dépassent-elles sept octaves ?
:::

## D'autres escaliers {#S4}

:::definition id=def-echelle titre="Une échelle"
Une **échelle** est une façon de choisir des notes dans l'octave. À Java et à Bali, le **slendro** en a cinq, à peu près également espacées. Le **pelog** en a sept, et beaucoup d'orchestres n'en gardent que cinq. Chaque gamelan a son propre accordage.
:::

:::exemple titre="Le slendro et le piano"
Cinq marches égales tombent à 0, 240, 480, 720 et 960 cents. Combien sont sur une touche de piano ?

--- solution ---

Une seule, la première. Les autres sont entre deux touches. C'est un modèle : les marches réelles sont inégales, et certains chercheurs pensent que les compter en cents passe à côté de l'essentiel.
:::

:::attention
« Désaccordé » veut dire éloigné de son propre accordage, pas différent d'un piano.
:::

:::point id=P3 type=nombre reponse="150" unite="cents"
On coupe l'octave en huit marches égales. Combien de cents mesure une marche ?
:::

## Ce qui reste d'une chanson {#S5}

:::definition id=def-contour titre="Écarts et contour"
Une mélodie est une suite d'**écarts**. La **transposer**, c'est changer la note de départ sans toucher aux écarts. Le **contour** ne garde que le sens des pas : monte, descend, reste. Face à un air nouveau, la mémoire retient surtout le contour.
:::

:::exemple titre="La recherche de Dowling"
En 1978, W. Jay Dowling propose un modèle : la mémoire d'une mélodie a deux morceaux, le contour et l'échelle. Que prévoit-il ?

--- solution ---

Que l'on confonde deux airs neufs de même contour. C'est ce que d'autres expériences retrouvent. Pour un air que l'on connaît bien, en revanche, un seul écart changé s'entend tout de suite.
:::

:::attention
Partir d'une autre note n'est pas chanter faux. Chanter faux, c'est rater un écart.
:::

:::point id=P4 type=nombre reponse="8" unite="demi-tons"
Une mélodie monte de 4, descend de 3, puis monte de 7. À combien de demi-tons au-dessus de son départ finit-elle ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La voix qui a baissé"
Ta tante chantait dans une chorale. Sa voix a baissé, et elle ne chante plus. « Je n'arrive plus aux notes. » Que lui proposes-tu ?

--- solution ---

« Et si on la prenait quatre marches plus bas ? » Elle essaie, à voix basse. La chanson est entière. Aucune marche ne manque. Elle avait cru perdre la chanson, elle avait seulement changé d'étage. Tu l'enregistres, parce qu'elle a oublié que tu étais là.
:::

## Récapitulatif {#S7}

:::resume
- Un demi-ton multiplie, un cent s'ajoute.
- Une octave : 12 demi-tons, 1 200 cents.
- Douze quintes pures dépassent sept octaves.
- Le piano répartit ce reste.
- D'autres musiques coupent l'octave autrement.
- Une mélodie est une suite d'écarts.
:::

:::references
- [sfu-temperament] couvre : le demi-ton, les cents et l'octave du piano.
- [frettes-arxiv] couvre : les frettes de la guitare.
- [quinte-pure-nd] couvre : la quinte et la tierce pures.
- [baez-accordages] couvre : les accordages et leurs rapports.
- [comma-pythagore] couvre : douze quintes contre sept octaves.
- [bach-accord] couvre : le débat sur l'accordage de Bach.
- [alves-laras] couvre : les échelles du gamelan et leurs mesures.
- [slendro-wiki] couvre : le slendro, de Java à Bali.
- [pelog-wiki] couvre : le pelog.
- [dowling-1978] couvre : le contour dans la mémoire des mélodies.
:::
