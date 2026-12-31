## Deux trottoirs {#S1}

:::presentation
Une image plate peut donner l'impression d'une rue profonde. Ce chapitre montre comment, avec une règle : trouver le point où les lignes se rejoignent, lire la hauteur de l'œil sur l'horizon, calculer la taille d'un objet lointain, et chercher la place de celui qui regarde. Les images et les nombres sont inventés, sauf ceux qui parlent de Brunelleschi et de Masaccio.
:::

:::objectifs
- Trouver un point de fuite en prolongeant des lignes.
- Lire la hauteur de l'œil, puis celle d'un objet, grâce à l'horizon.
- Calculer une taille apparente.
- Dire pour quelle place une image est construite, et quand on ne peut pas le savoir.
:::

## Trouver le point de fuite {#S2}

:::definition id=def-fuite titre="Point de fuite"
Le point de l'image vers lequel vont des lignes qui sont parallèles dans la réalité et qui s'éloignent de l'œil. Chaque direction a le sien. Il peut tomber hors du cadre.
:::

:::propriete id=prop-ecart titre="L'écart suit la distance au point"
Entre deux lignes qui vont au même point de fuite, l'écart mesuré parallèlement au bord de la feuille est proportionnel à la distance qui reste jusqu'à ce point. À mi-chemin, il est réduit de moitié.
:::

:::exemple titre="Une allée de 10 cm"
En bas de la feuille, une allée mesure 10 cm de large. Son point de fuite est 30 cm plus haut. Quelle largeur à 12 cm du bas ?

--- solution ---

Il reste $30 - 12 = 18$ cm jusqu'au point. La largeur vaut $10 \times 18 \div 30 = 6$ cm.
:::

:::attention
Des lignes parallèles à la feuille n'ont pas de point de fuite. Les rangées de briques d'un mur vu bien en face restent parallèles sur le dessin.
:::

:::point id=P1 type=nombre reponse="2" unite="cm"
Les bords d'un chemin sont écartés de 8 cm en bas de la feuille. Le point de fuite est à 40 cm du bas. Quel écart à 30 cm du bas ?
:::

## L'horizon et la hauteur de l'œil {#S3}

:::definition id=def-horizon titre="Ligne d'horizon"
La ligne de l'image placée à la hauteur de l'œil. Les lignes à plat qui s'éloignent ont leur point de fuite sur elle.
:::

:::propriete id=prop-horizon titre="L'horizon sert de règle"
Sur un sol plat, avec une vitre ou une feuille bien verticale, la part d'un objet située sous l'horizon a pour hauteur réelle celle de l'œil, à toute distance.
:::

:::methode titre="Construire une allée à la règle"
1. Tracer l'horizon, à la hauteur choisie pour l'œil.
2. Marquer un point de fuite sur cette ligne.
3. Tirer depuis ce point les bords de l'allée et une ligne pour le haut des poteaux.
4. Dresser les poteaux entre deux de ces lignes.
:::

:::exemple titre="La hauteur d'une cabane"
Tes yeux sont à 1,50 m du sol. Sur le dessin, une cabane mesure 8 cm, et l'horizon la coupe à 4 cm de son pied. Quelle est sa hauteur ?

--- solution ---

Les 4 cm du bas valent 1,50 m. La cabane entière vaut deux fois plus : 3 m.
:::

:::point id=P2 type=nombre reponse="4.5" unite="m"
Tes yeux sont à 1,50 m du sol, sur un terrain plat. L'horizon coupe un panneau au tiers de sa hauteur, en partant du bas. Quelle est la hauteur du panneau ?
:::

## Calculer une taille apparente {#S4}

:::definition id=def-apparente titre="Taille apparente"
Ici, la taille du dessin d'un objet sur une vitre verticale placée devant l'œil. Elle dépend de la taille réelle, de la distance de l'objet et de celle de la vitre. Ces distances se mesurent depuis l'œil, perpendiculairement à la vitre : droit devant, en profondeur, et non en ligne droite jusqu'à l'objet.
:::

:::propriete id=prop-taille titre="La règle de la vitre"
Pour un objet debout, parallèle à la vitre :

$$\text{taille sur la vitre} = \text{taille réelle} \times \frac{\text{distance de la vitre}}{\text{distance de l'objet}}$$

Les deux distances se mesurent depuis l'œil, perpendiculairement à la vitre, dans la même unité. Deux fois plus loin en profondeur, deux fois plus petit. Dans tout le chapitre, exercices et quiz compris, « à 10 m de l'œil » veut dire 10 m en profondeur.
:::

:::exemple titre="Une maison de 9 m"
La vitre est à 40 cm de l'œil. Une maison de 9 m de haut est à 60 m. Quelle hauteur sur la vitre ?

--- solution ---

$9 \times 40 \div 60 = 6$ cm. On peut laisser 9 et 60 en mètres : leur rapport ne change pas, et le résultat est en centimètres, comme la vitre.
:::

:::exemple titre="Un poteau sur le côté"
Deux poteaux identiques. L'un est 10 m droit devant toi. L'autre est 10 m en avant et 10 m à droite, donc à environ 14 m de ton œil en ligne droite. Lequel est le plus haut sur la vitre ?

--- solution ---

Ils ont la même hauteur : tous deux sont à 10 m en profondeur. Les 14 m ne servent pas dans la règle.
:::

:::attention
On divise par la distance, on ne retire pas une quantité fixe. Des lampadaires à 10, 20 et 30 m en profondeur peuvent mesurer 12, 6 et 4 cm : la baisse ralentit.
:::

:::point id=P3 type=nombre reponse="3" unite="cm"
Un piquet mesure 18 cm sur la feuille quand il est à 2 m de l'œil, en profondeur. Quelle hauteur lui donner à 12 m ?
:::

## La place de celui qui regarde {#S5}

:::exemple titre="Le trou de Brunelleschi"
Brunelleschi a peint le Baptistère sur un panneau. On le regardait par un petit trou, dans un miroir. Manetti, son biographe, a décrit ce trou. Pourquoi obliger l'œil à rester à un seul endroit ?

--- solution ---

La construction suppose un œil fixe, à une place donnée. Le trou impose cette place. En bougeant la tête, on s'éloignerait du point pour lequel les lignes sont tracées.
:::

:::propriete id=prop-distance titre="La distance cachée dans un carrelage"
Sur un sol de carreaux carrés vus de face, les diagonales penchées du même côté se rejoignent sur l'horizon. L'écart entre ce point et le point de fuite des bords est égal à la distance de l'œil à l'image. Sur une copie, on remet cette distance à l'échelle.
:::

:::exemple titre="Où se placer devant la Trinité ?"
Pour la *Trinité* de Masaccio, une chronique de l'American Mathematical Society place le point de vue idéal à environ 770 cm. Un article discute la valeur de 452 cm. Lequel croire ?

--- solution ---

Les deux nombres diffèrent de 318 cm. L'article donne une raison de ne pas trancher : la construction est fautive, donc la distance ne peut pas être fixée. Une autre étude relève aussi des défauts dans la fresque : ses lignes ne se rejoignent qu'à peu près. On peut dire « selon un calcul discuté », pas « la bonne distance ».
:::

:::point id=P4 type=nombre reponse="260" unite="cm"
Sur une copie réduite 4 fois, le point des diagonales est à 65 cm du point de fuite. À quelle distance de l'original se placer ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment savez-vous que cette image est construite ? »"
On dit ce que l'on a tracé, ce que l'on a trouvé, puis la limite.

--- solution ---

« J'ai prolongé les deux bords du sol et ceux du plafond : ils se croisent au même endroit, à la hauteur des yeux des personnages. L'œil est donc debout, comme eux. Une ligne passe un peu à côté : je dirais que la construction est soignée, mais approchée. » L'image est fictive.
:::

## Récapitulatif {#S7}

:::resume
- Des parallèles qui s'éloignent vont au même point de fuite.
- L'horizon est à la hauteur de l'œil : il sert de règle.
- Deux fois plus loin en profondeur, deux fois plus petit.
- Une perspective est construite pour une seule place.
- Si les lignes se rejoignent mal, la distance reste discutée.
:::

:::references
- [arrow-eye-brunelleschi] couvre : le panneau de Brunelleschi, le trou et le miroir. En anglais.
- [ams-alberti] couvre : la construction d'Alberti et la distance d'environ 770 cm. En anglais.
- [trinity-hal] couvre : la valeur de 452 cm et la critique de cette recherche. En anglais.
- [trinity-springer] couvre : les défauts de construction de la fresque. En anglais.
:::
