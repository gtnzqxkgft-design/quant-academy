## Grandeur, valeur et unité {#S1}

:::presentation
La physique décrit le monde avec des nombres, mais un nombre seul ne dit rien : « 384 400 » ne devient une information qu'avec son unité. Le demi-grand axe de l'orbite de la Lune, souvent appelé distance moyenne Terre-Lune, vaut 384 400 km. Ce chapitre pose le langage commun de la physique, de l'ingénierie spatiale et d'une bonne partie de la finance : les grandeurs, leurs unités et le Système international d'unités (SI), le système de référence de la science. Tu y apprendras à construire une unité comme le newton ou le watt à partir de sept unités de base, et à manier les préfixes du nano au téra. Une erreur d'unité n'est pas un détail d'écriture : en 1999, la NASA a perdu la sonde Mars Climate Orbiter à cause d'un écart entre deux systèmes d'unités.
:::

:::objectifs
- Écrire une grandeur comme le produit d'une valeur numérique et d'une unité, et changer d'unité sans changer la grandeur.
- Nommer les sept unités de base du SI et dire comment la seconde et le mètre sont définis.
- Exprimer le newton, le joule, le watt et le pascal en unités de base.
- Utiliser les préfixes du nano au téra, y compris pour une unité au carré ou au cube.
:::

Une **grandeur physique** est une propriété d'un objet ou d'un phénomène que l'on peut mesurer : une longueur, une durée, une masse, une température. Mesurer une grandeur, c'est la comparer à une grandeur de même nature choisie comme référence : l'**unité**.

:::definition id=def-grandeur titre="Grandeur, valeur numérique et unité"
La valeur d'une grandeur $G$ s'écrit comme le produit d'un nombre et d'une unité :
$$G = \{G\} \times [G],$$
où $[G]$ est l'unité choisie et $\{G\}$ la valeur numérique de $G$ dans cette unité. Pour une même grandeur, changer d'unité change la valeur numérique, jamais la grandeur.
:::

Par exemple, pour la distance Terre-Lune $d = 384\,400$ km, l'unité est le kilomètre et la valeur numérique est $384\,400$. Comme $1$ km $= 1\,000$ m, la même distance s'écrit $d = 384\,400 \times 1\,000$ m $= 384\,400\,000$ m. La valeur numérique est $1\,000$ fois plus grande parce que l'unité est $1\,000$ fois plus petite.

On écrit une grandeur en laissant une espace entre le nombre et le symbole de l'unité : $384\,400$ km, $9{,}8$ m/s². Les symboles des unités ne sont pas des abréviations : ils ne prennent ni point ni marque du pluriel (« 5 km », jamais « 5 kms »), et leur casse compte : m est le symbole du mètre, M celui du préfixe méga.

:::exemple titre="Une durée dans plusieurs unités"
Combien de secondes dure un jour ? Combien de secondes dure une année julienne de $365{,}25$ jours, l'année que les astronomes utilisent pour définir l'année-lumière ?

--- solution ---

Un jour dure $24$ h, une heure $60$ min et une minute $60$ s. Donc $1$ jour $= 24 \times 60 \times 60$ s $= 86\,400$ s.

Une année julienne dure $365{,}25 \times 86\,400$ s $= 31\,557\,600$ s.

Contrôle : la seconde est une unité beaucoup plus petite que le jour ; la valeur numérique en secondes doit donc être beaucoup plus grande que la valeur en jours. C'est le cas.
:::

:::attention
Un nombre sans unité ne permet aucune comparaison. Un logiciel qui écrit « 10 » pour dire « 10 livres-force seconde », et un autre qui lit ce « 10 » comme « 10 newtons-secondes », ne parlent pas de la même grandeur, même si le nombre est identique. Écris toujours l'unité à côté de la valeur, dans tes calculs comme dans ton code.

Pour comparer deux grandeurs, convertis-les d'abord dans la même unité : $90$ min ($5\,400$ s) durent plus longtemps que $5\,000$ s, même si $90 < 5\,000$.
:::

:::point id=P1 type=nombre reponse="10800" unite="s"
Combien de secondes dure une séance de travail de $3$ h ?
:::

## Les sept unités de base du SI {#S2}

Le Système international d'unités choisit sept grandeurs de base et une unité pour chacune ; toutes les autres unités s'en déduisent. Depuis le 20 mai 2019, chaque unité de base est fixée par la valeur exacte d'une des sept constantes de définition du SI, et non plus par un objet de référence comme l'ancien prototype du kilogramme. Six sont des constantes de la physique, comme la vitesse de la lumière ou la constante de Planck ; la septième, qui fixe la candela, est une constante technique.

:::definition id=def-unites-base titre="Les sept unités de base du SI"
| Grandeur de base | Unité | Symbole | Constante qui la fixe |
|---|---|---|---|
| durée | seconde | s | fréquence du césium $\Delta\nu_{\text{Cs}}$ |
| longueur | mètre | m | vitesse de la lumière $c$ |
| masse | kilogramme | kg | constante de Planck $h$ |
| intensité du courant électrique | ampère | A | charge élémentaire $e$ |
| température thermodynamique | kelvin | K | constante de Boltzmann $k$ |
| quantité de matière | mole | mol | constante d'Avogadro $N_A$ |
| intensité lumineuse | candela | cd | efficacité lumineuse $K_{\text{cd}}$ |
:::

Les deux premières définitions se lisent simplement. La fréquence d'une transition de l'atome de césium 133 vaut exactement $9\,192\,631\,770$ Hz, et un hertz vaut $1\ \text{s}^{-1}$, une oscillation par seconde : la seconde est la durée de $9\,192\,631\,770$ oscillations de ce rayonnement. La vitesse de la lumière dans le vide vaut exactement $c = 299\,792\,458$ m/s : un mètre est la distance que parcourt la lumière dans le vide en $\dfrac{1}{299\,792\,458}$ de seconde. Ces deux nombres ne sont plus mesurés : ils sont fixés, et ce sont les instruments qui se règlent sur eux.

:::exemple titre="Le mètre en temps de lumière"
En combien de temps la lumière parcourt-elle $1$ m dans le vide ? Quelle distance parcourt-elle en un milliardième de seconde, noté $1$ ns ?

--- solution ---

La distance parcourue est la vitesse multipliée par la durée, donc la durée est la distance divisée par la vitesse : $t = \dfrac{1\ \text{m}}{299\,792\,458\ \text{m/s}} \approx 0{,}000\,000\,003\,336$ s, soit environ $3{,}34$ milliardièmes de seconde.

En $1$ ns $= 0{,}000\,000\,001$ s, la lumière parcourt $299\,792\,458 \times 0{,}000\,000\,001 \approx 0{,}30$ m, environ $30$ cm.

Conséquence pour un récepteur de navigation par satellites, qui déduit des distances de durées de trajet de signaux radio : une erreur d'une microseconde sur une durée, $0{,}000\,001$ s, correspond à $299\,792\,458 \times 0{,}000\,001 \approx 300$ m de trajet de la lumière.
:::

:::attention
Le kilogramme est la seule unité de base dont le nom contient déjà un préfixe : l'unité de base de la masse est le kilogramme, pas le gramme. Dans une formule écrite en unités SI, une masse s'exprime donc en kg : $250$ g s'écrivent $0{,}25$ kg.
:::

:::point id=P2 type=texte reponse="mol"
Quel est le symbole de l'unité de base de la quantité de matière ?
:::

## Unités dérivées {#S3}

Les autres unités se construisent à partir des unités de base par multiplications et divisions, en suivant la formule qui définit la grandeur. Une vitesse est une distance divisée par une durée : son unité SI est le mètre par seconde, m/s, que l'on écrit aussi $\text{m} \cdot \text{s}^{-1}$. L'exposant $-1$ veut dire « divisé par », comme $10^{-1} = \dfrac{1}{10}$.

:::definition id=def-unites-derivees titre="Quatre unités dérivées à nom spécial"
- Le **newton** (N), unité de force : une force de $1$ N donne à une masse de $1$ kg une accélération de $1$ m/s² ($F = m a$). Donc $1\ \text{N} = 1\ \text{kg} \cdot \text{m} \cdot \text{s}^{-2}$.
- Le **joule** (J), unité d'énergie : le travail d'une force de $1$ N sur un déplacement de $1$ m. Donc $1\ \text{J} = 1\ \text{N} \cdot \text{m} = 1\ \text{kg} \cdot \text{m}^2 \cdot \text{s}^{-2}$.
- Le **watt** (W), unité de puissance : une énergie de $1$ J fournie en $1$ s. Donc $1\ \text{W} = 1\ \text{J/s} = 1\ \text{kg} \cdot \text{m}^2 \cdot \text{s}^{-3}$.
- Le **pascal** (Pa), unité de pression : une force de $1$ N répartie sur $1$ m². Donc $1\ \text{Pa} = 1\ \text{N/m}^2 = 1\ \text{kg} \cdot \text{m}^{-1} \cdot \text{s}^{-2}$.
:::

Toutes ces écritures reposent sur une règle de calcul que l'on applique sans y penser : une unité se manipule comme un facteur d'un produit.

:::propriete id=prop-unite-produit titre="Unité d'un produit et d'un quotient"
Si $G_1 = \{G_1\} \times [G_1]$ et $G_2 = \{G_2\} \times [G_2]$, alors
$$G_1 \times G_2 = \left(\{G_1\} \times \{G_2\}\right) \times \left([G_1] \times [G_2]\right) \quad \text{et} \quad \dfrac{G_1}{G_2} = \dfrac{\{G_1\}}{\{G_2\}} \times \dfrac{[G_1]}{[G_2]}.$$
On calcule séparément sur les nombres et sur les unités.
:::

:::demonstration de=prop-unite-produit
**Idée.** On applique aux unités les règles de calcul des produits et des fractions de MATH-101.

1. Par définition de la valeur d'une grandeur, $G_1 \times G_2 = \{G_1\} \times [G_1] \times \{G_2\} \times [G_2]$.
2. La multiplication est commutative et associative : on regroupe les deux nombres d'un côté et les deux unités de l'autre, ce qui donne la première égalité.
3. Pour le quotient, la règle du produit de deux fractions (MATH-101, chapitre 1), lue de droite à gauche, donne $\dfrac{\{G_1\} \times [G_1]}{\{G_2\} \times [G_2]} = \dfrac{\{G_1\}}{\{G_2\}} \times \dfrac{[G_1]}{[G_2]}$.
:::

Conséquence : l'unité SI d'une grandeur s'obtient en remplaçant chaque grandeur de sa formule par son unité SI. Les nombres purs, comme le $\dfrac{1}{2}$ de l'énergie cinétique, n'ont pas d'unité.

:::methode titre="Trouver l'unité SI d'une grandeur dérivée"
1. Écris la formule qui définit la grandeur.
2. Remplace chaque grandeur par son unité SI ; laisse tomber les nombres purs.
3. Regroupe les puissances de chaque unité de base avec les règles des exposants (MATH-101, chapitre 2).
4. Compare le résultat aux unités à nom spécial : N, J, W, Pa.
:::

:::exemple titre="L'unité de l'énergie cinétique"
L'énergie cinétique d'un objet de masse $m$ qui se déplace à la vitesse $v$ vaut $E = \dfrac{1}{2} m v^2$. Quelle est son unité SI ?

--- solution ---

On remplace chaque grandeur par son unité : $\text{kg} \times (\text{m} \cdot \text{s}^{-1})^2 = \text{kg} \cdot \text{m}^2 \cdot \text{s}^{-2}$. Le carré porte sur l'unité comme sur le nombre. Le facteur $\dfrac{1}{2}$ est un nombre pur : il ne change pas l'unité.

On reconnaît le joule : une énergie cinétique se mesure dans la même unité que le travail d'une force.
:::

:::exemple titre="L'unité d'une impulsion"
Pour corriger la trajectoire d'une sonde, on allume brièvement de petits propulseurs. L'effet d'une poussée $F$ maintenue pendant une durée $\Delta t$ se mesure par l'impulsion $I = F \times \Delta t$. Quelle est l'unité SI de $I$ ? Comment s'écrit-elle en unités de base ?

--- solution ---

$[I] = \text{N} \times \text{s}$ : c'est le newton-seconde, N·s. En unités de base, $\text{N} \cdot \text{s} = \text{kg} \cdot \text{m} \cdot \text{s}^{-2} \cdot \text{s} = \text{kg} \cdot \text{m} \cdot \text{s}^{-1}$ : l'unité d'une masse multipliée par une vitesse.

Dans le système anglo-saxon, une force se mesure en livres-force (lbf), et $1$ lbf $= 4{,}448\,221\,615\,260\,5$ N exactement. Une impulsion de $1$ lbf·s vaut donc environ $4{,}45$ N·s. Lire des lbf·s comme des N·s divise l'impulsion par environ $4{,}45$ : c'est l'erreur qu'a établie la commission d'enquête sur Mars Climate Orbiter.
:::

:::attention
Le kilowattheure (kWh) est une unité d'énergie, pas de puissance : c'est l'énergie fournie par une puissance de $1$ kW pendant $1$ h, soit $1\,000\ \text{W} \times 3\,600\ \text{s} = 3\,600\,000$ J. L'écriture « kW/h », que l'on rencontre parfois, est fausse : ce serait une puissance divisée par une durée. Une puissance dit à quel rythme l'énergie est fournie ; une énergie dit combien.
:::

:::point id=P3 type=nombre reponse="-3"
Le watt s'écrit $\text{kg} \cdot \text{m}^2 \cdot \text{s}^{n}$ en unités de base. Que vaut l'entier $n$ ?
:::

## Préfixes du SI {#S4}

Pour ne pas écrire des nombres de dix chiffres, on place devant le symbole de l'unité un préfixe qui la multiplie par une puissance de dix : $1$ km $= 10^3$ m, $1$ ns $= 10^{-9}$ s.

:::definition id=def-prefixes titre="Préfixes du SI, du nano au téra"
| Préfixe | Symbole | Facteur |
|---|---|---|
| nano | n | $10^{-9}$ |
| micro | µ | $10^{-6}$ |
| milli | m | $10^{-3}$ |
| centi | c | $10^{-2}$ |
| déci | d | $10^{-1}$ |
| kilo | k | $10^{3}$ |
| méga | M | $10^{6}$ |
| giga | G | $10^{9}$ |
| téra | T | $10^{12}$ |

Le SI compte $24$ préfixes depuis 2022, de quecto ($10^{-30}$) à quetta ($10^{30}$) ; ceux du tableau sont les plus courants. Un préfixe s'écrit collé au symbole de l'unité, et on n'en met jamais deux : $10^{-9}$ g s'écrivent $1$ ng, pas $1$ mµg.
:::

Les puissances de dix des préfixes se combinent avec les règles des exposants de MATH-101 : $1$ GW $= 10^9$ W $= 10^{9 - 6}$ MW $= 10^3$ MW. Une difficulté demande de l'attention : les unités élevées au carré ou au cube.

:::propriete id=prop-prefixe-puissance titre="Un préfixe s'élève à la puissance avec l'unité"
Soit une unité $\text{u}$ et la même unité munie d'un préfixe, notée $\text{X}$, avec $1\ \text{X} = 10^p\ \text{u}$. Pour tout entier $n \geq 1$ :
$$1\ \text{X}^n = 10^{p n}\ \text{u}^n.$$
Le symbole $\text{km}^2$ se lit $(\text{km})^2$ : la puissance porte sur le préfixe et sur l'unité ensemble. Ainsi $1\ \text{km}^2 = 10^{6}\ \text{m}^2$ et $1\ \text{cm}^3 = 10^{-6}\ \text{m}^3$.
:::

:::demonstration de=prop-prefixe-puissance
**Idée.** On élève au carré, ou au cube, le kilomètre entier, préfixe compris.

1. Par définition du préfixe, $1\ \text{X} = 10^p\ \text{u}$.
2. Donc $1\ \text{X}^n = (10^p\ \text{u})^n$.
3. La puissance d'un produit est le produit des puissances (MATH-101, chapitre 2) : $(10^p\ \text{u})^n = (10^p)^n\ \text{u}^n$.
4. La puissance d'une puissance multiplie les exposants : $(10^p)^n = 10^{p n}$. Donc $1\ \text{X}^n = 10^{p n}\ \text{u}^n$.
5. Avec le kilomètre, $p = 3$ et $n = 2$ : $1\ \text{km}^2 = 10^6\ \text{m}^2$, et non $10^3\ \text{m}^2$. Un carré de $1$ km de côté contient $1\,000 \times 1\,000$ carrés de $1$ m de côté.
:::

:::exemple titre="Des litres en mètres cubes"
Le litre est défini comme un décimètre cube : $1$ L $= 1$ dm³. Combien de mètres cubes vaut $1$ L ? Combien de litres contient $1$ m³ ?

--- solution ---

Le décimètre vaut $10^{-1}$ m. Par la propriété, avec $p = -1$ et $n = 3$ : $1\ \text{dm}^3 = 10^{-3}\ \text{m}^3$. Donc $1$ L $= 10^{-3}$ m³ $= 0{,}001$ m³.

Il faut $10^3$ litres pour remplir $1$ m³ : $1$ m³ $= 1\,000$ L.
:::

:::attention
$1$ km² vaut $1\,000\,000$ m², pas $1\,000$ m² : la puissance porte aussi sur le préfixe. Et la casse compte : $1$ mm (millimètre) vaut $10^{-3}$ m, alors que $1$ Mm (mégamètre) vaut $10^{6}$ m, un milliard de fois plus.
:::

:::finance faits="eurusd_fin_2025"
En finance, une monnaie joue le rôle d'une unité : $250$ EUR et $250$ USD ne sont pas la même somme. Un cours de change est un facteur de conversion entre deux unités : le 2025-12-31, un euro valait 1,1747 dollar, autrement dit $1\ \text{EUR} = 1{,}1747\ \text{USD}$ ce jour-là. Pour convertir $1\,000$ EUR en dollars, on multiplie : $1\,000 \times 1{,}1747 = 1\,174{,}70$ USD. Pour convertir $1\,000$ USD en euros, on divise : $\dfrac{1\,000}{1{,}1747} \approx 851{,}28$ EUR.

Les préfixes servent aussi en finance : un rapport annuel donne souvent ses comptes en milliers d'euros (kEUR) ou en millions d'euros (MEUR). Un montant de $12\,500$ kEUR vaut $12{,}5$ MEUR, soit $12\,500\,000$ EUR. Avant de comparer deux montants, vérifie qu'ils sont dans la même monnaie et à la même échelle. Ce cours de change décrit une date passée ; il ne dit rien des cours futurs.
:::

Python ne connaît pas les unités : un nombre y est un nombre. C'est à toi de les garder visibles, par exemple dans les noms des variables, et de convertir explicitement.

:::python
```python
# Les préfixes du SI, écrits comme des exposants de 10
prefixes = {"n": -9, "µ": -6, "m": -3, "k": 3, "M": 6, "G": 9, "T": 12}

distance_km = 384_400                      # demi-grand axe de l'orbite de la Lune
distance_m = distance_km * 10 ** prefixes["k"]
print(distance_m, "m")

surface_km2 = 3
surface_m2 = surface_km2 * (10 ** prefixes["k"]) ** 2   # le préfixe est élevé au carré
print(surface_m2, "m2")
```
```sortie
384400000 m
3000000 m2
```
:::

:::point id=P4 type=nombre reponse="2500000" unite="m²"
Combien de mètres carrés mesure une surface de $2{,}5$ km² ?
:::

## Ce qu'il faut retenir {#S5}

:::resume
- Une grandeur s'écrit valeur numérique × unité : $G = \{G\} \times [G]$. Changer d'unité change le nombre, pas la grandeur. Pour comparer, on convertit d'abord dans la même unité.
- Le SI a sept unités de base : s, m, kg, A, K, mol, cd. Depuis 2019, chacune est fixée par une constante de valeur exacte : la fréquence du césium, $9\,192\,631\,770$ Hz, fixe la seconde ; la vitesse de la lumière, $c = 299\,792\,458$ m/s, fixe le mètre.
- On calcule sur les unités comme sur des facteurs : $\text{N} = \text{kg} \cdot \text{m} \cdot \text{s}^{-2}$, $\text{J} = \text{N} \cdot \text{m}$, $\text{W} = \text{J/s}$, $\text{Pa} = \text{N/m}^2$. Une impulsion se mesure en N·s.
- Un préfixe multiplie l'unité par une puissance de dix, du nano ($10^{-9}$) au téra ($10^{12}$), et il s'élève à la puissance avec elle : $1\ \text{km}^2 = 10^6\ \text{m}^2$, $1$ L $= 10^{-3}$ m³.
- Un kWh est une énergie, $3{,}6$ millions de joules. Une monnaie est une unité, un cours de change un facteur de conversion.
:::

:::references
- [bipm-constantes-si] couvre : les sept constantes qui définissent le SI depuis 2019 et leurs valeurs exactes, dont la fréquence du césium et la vitesse de la lumière ; en anglais.
- [bipm-prefixes-si] couvre : la table officielle des préfixes du SI, avec les quatre préfixes ajoutés en 2022 ; en anglais.
- [nasa-mco-rapport] couvre : la cause de la perte de Mars Climate Orbiter, des données de propulsion écrites en livres-force seconde là où les logiciels attendaient des newtons-secondes ; en anglais.
- [nist-guide-si] couvre : la valeur exacte de la livre et de la livre-force dans le SI ; en anglais.
- [nasa-fiche-lune] couvre : le demi-grand axe de l'orbite de la Lune, utilisé comme exemple de grandeur ; en anglais.
- [mit-16-001] couvre : un cours d'ingénierie aérospatiale qui commence par la mesure des grandeurs physiques et les systèmes d'unités ; en anglais, à lire après ce chapitre.
:::
