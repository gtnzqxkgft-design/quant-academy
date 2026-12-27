## Du noyau à l'Univers observable {#S1}

:::presentation
Le 18 novembre 2026, la sonde Voyager 1, lancée il y a près de cinquante ans, est devenue le premier engin humain à un jour-lumière de la Terre : un signal radio met vingt-quatre heures pour lui parvenir. Est-ce loin ? À l'échelle d'une vie, immensément. À l'échelle des étoiles, presque rien. Ce chapitre parcourt toute l'échelle des longueurs, du noyau de l'atome à l'Univers observable, soit plus de quarante puissances de dix. Tu y apprends à situer un objet par la puissance de dix de sa taille, à comparer deux tailles par leur rapport, à lire une échelle logarithmique, la même que celle des graphiques boursiers sur longue durée, à exprimer une distance en kilomètres, en unités astronomiques et en années-lumière, et à calculer le temps que met la lumière pour la parcourir. Chaque distance vient d'une mesure publiée, avec son incertitude quand elle existe ; quand la valeur fait débat, le chapitre donne un ordre de grandeur et le dit.
:::

:::objectifs
- Situer un objet, du noyau atomique à l'Univers observable, par la puissance de dix de sa taille ou de sa distance en mètres, et comparer deux tailles par leur rapport.
- Placer des valeurs sur une échelle logarithmique et lire un graphique à échelle logarithmique.
- Exprimer une même distance en kilomètres, en unités astronomiques et en années-lumière, avec son incertitude.
- Calculer le temps que met la lumière pour parcourir une distance, et dire ce qu'il signifie quand on observe le ciel.
:::

Les valeurs de ce chapitre viennent de sources publiées : les constantes de la physique recommandées en 2022 (CODATA) pour l'atome et le proton ; l'Union astronomique internationale pour les rayons nominaux de la Terre, de Jupiter et du Soleil, pour l'unité astronomique et pour l'année-lumière ; l'Agence spatiale européenne pour la Station spatiale ; la NASA pour la Lune, Voyager 1 et la Voie lactée ; le satellite Gaia pour Proxima du Centaure ; le télescope spatial Hubble pour la galaxie d'Andromède ; une carte de l'Univers publiée par Gott et ses collègues pour l'Univers observable. Les exemples inventés sont signalés comme fictifs.

:::definition id=def-puissance-taille titre="Puissance de dix d'une taille"
Pour situer un objet sur l'échelle des longueurs, on écrit sa taille, ou sa distance, **en mètres** et en notation scientifique, $a \times 10^{n}$ avec $1 \leq a < 10$. L'exposant $n$ place l'objet entre $10^{n}$ et $10^{n + 1}$ mètres. Deux objets dont les exposants diffèrent de $k$ sont séparés d'environ $k$ puissances de dix.
:::

Le tableau suivant range quinze longueurs, de la plus petite à la plus grande. Une taille est un rayon ou un diamètre, une distance se mesure depuis la Terre : il faut toujours dire de quelle longueur on parle.

| Longueur et valeur publiée | En mètres |
|---|---|
| rayon du proton, noyau de l'atome d'hydrogène : $8{,}4075 \times 10^{-16}$ m, à $0{,}0064 \times 10^{-16}$ m près | $8{,}4 \times 10^{-16}$ |
| rayon de Bohr, taille de l'atome d'hydrogène : $5{,}291\,772 \times 10^{-11}$ m | $5{,}3 \times 10^{-11}$ |
| une personne : de l'ordre du mètre | $10^{0}$ |
| altitude de la Station spatiale internationale : $370$ à $460$ km | environ $4 \times 10^{5}$ |
| rayon équatorial de la Terre : $6\,378{,}1$ km | $6{,}4 \times 10^{6}$ |
| rayon équatorial de Jupiter : $71\,492$ km | $7{,}1 \times 10^{7}$ |
| distance moyenne de la Terre à la Lune : $384\,400$ km | $3{,}8 \times 10^{8}$ |
| rayon du Soleil : $695\,700$ km | $7{,}0 \times 10^{8}$ |
| unité astronomique, proche de la distance Terre-Soleil : $149\,597\,870\,700$ m exactement | $1{,}5 \times 10^{11}$ |
| distance de Voyager 1 le 18 novembre 2026 : $25\,902\,068\,356$ km | $2{,}6 \times 10^{13}$ |
| année-lumière : $9\,460\,730\,472\,580\,800$ m exactement | $9{,}5 \times 10^{15}$ |
| distance de Proxima du Centaure : $4{,}2465$ al, à $0{,}001$ al près | $4{,}0 \times 10^{16}$ |
| diamètre de la Voie lactée : de l'ordre de $100\,000$ al, débattu | de l'ordre de $10^{21}$ |
| distance de la galaxie d'Andromède : $761$ kpc, à $11$ kpc près | $2{,}3 \times 10^{22}$ |
| rayon de l'Univers observable : environ $45{,}7$ milliards d'al, selon le modèle | environ $4{,}3 \times 10^{26}$ |

:::propriete id=prop-rapport-tailles titre="Comparer deux tailles par leur rapport"
Si $A = a \times 10^{n}$ m et $B = b \times 10^{m}$ m, alors
$$\dfrac{A}{B} = \dfrac{a}{b} \times 10^{\,n - m}.$$
Quand $a$ et $b$ sont proches, le rapport vaut environ $10^{\,n - m}$ : la différence des exposants compte les puissances de dix qui séparent les deux objets.
:::

:::demonstration de=prop-rapport-tailles
**Idée.** On sépare les mantisses et les puissances de dix, comme au chapitre sur la notation scientifique.

1. $\dfrac{A}{B} = \dfrac{a \times 10^{n}}{b \times 10^{m}} = \dfrac{a}{b} \times \dfrac{10^{n}}{10^{m}}$ : les mètres se simplifient, le rapport n'a pas d'unité.
2. Le quotient de deux puissances de dix de même base se calcule en soustrayant les exposants : $\dfrac{10^{n}}{10^{m}} = 10^{\,n - m}$.
3. Comme $1 \leq a < 10$ et $1 \leq b < 10$, le quotient $\dfrac{a}{b}$ est compris entre $\dfrac{1}{10}$ et $10$ : il corrige le rapport d'au plus une puissance de dix. Quand $a$ et $b$ sont proches, $\dfrac{a}{b}$ est proche de $1$ et $\dfrac{A}{B} \approx 10^{\,n - m}$.
:::

:::exemple titre="De l'atome au noyau"
Combien de fois l'atome d'hydrogène est-il plus grand que son noyau, le proton ?

--- solution ---

On compare les rayons : $\dfrac{5{,}29 \times 10^{-11}}{8{,}41 \times 10^{-16}} = \dfrac{5{,}29}{8{,}41} \times 10^{-11 - (-16)} \approx 0{,}629 \times 10^{5} \approx 6{,}3 \times 10^{4}$. L'atome est environ $63\,000$ fois plus grand que son noyau. Image, exemple fictif : si le proton était une bille de $1$ cm de rayon, l'atome aurait un rayon d'environ $630$ m. Presque tout l'atome est vide.
:::

:::exemple titre="Plus de quarante puissances de dix"
Combien de puissances de dix séparent le rayon du proton du rayon de l'Univers observable ?

--- solution ---

$\dfrac{4{,}3 \times 10^{26}}{8{,}4 \times 10^{-16}} = \dfrac{4{,}3}{8{,}4} \times 10^{26 - (-16)} \approx 0{,}51 \times 10^{42} \approx 5{,}1 \times 10^{41}$. Le rapport s'écrit avec $41$ zéros après le $5$ : plus de quarante puissances de dix séparent la plus petite et la plus grande longueur du tableau. Attention au signe : $26 - (-16) = 42$, et non $26 - 16 = 10$.
:::

:::attention
Écris toujours la taille en mètres avant de lire son exposant : $384\,400$ km donne l'exposant $5$, mais $3{,}844 \times 10^{8}$ m donne $8$. Compare aussi des longueurs de même nature : un rayon et un diamètre diffèrent d'un facteur $2$, ce qui peut changer la puissance de dix.
:::

:::point id=P1 type=nombre reponse="10"
Exemple fictif. Une comète passe à $62\,500\,000$ km de la Terre. Écris cette distance en mètres en notation scientifique : quel est l'exposant ?
:::

:::point id=P2 type=nombre reponse="23" tolerance="0.5"
L'unité astronomique vaut $149\,597\,870\,700$ m et le rayon équatorial de la Terre $6\,378\,100$ m. Combien de fois l'unité astronomique est-elle plus grande ? Donne le résultat en milliers, à l'unité près.
:::

## L'échelle logarithmique {#S2}

Sur une règle ordinaire graduée en mètres, de $0$ à $4{,}3 \times 10^{26}$ m, tout le tableau sauf l'Univers observable tiendrait dans un trait invisible près du zéro. Pour voir ensemble des longueurs aussi différentes, on change de règle.

:::definition id=def-echelle-log titre="Échelle logarithmique"
Sur une **échelle logarithmique**, on place chaque valeur $x > 0$ à la hauteur $p$ telle que $x = 10^{p}$. Ce nombre $p$ s'appelle le **logarithme décimal** de $x$, noté $\log_{10} x$ ; tu l'étudieras en mathématiques. Les graduations $1$, $10$, $100$, $1\,000$ sont également espacées : chaque pas, appelé une **décade**, multiplie la valeur par $10$. Une valeur $a \times 10^{n}$ se place à la hauteur $n + \log_{10} a$, entre $n$ et $n + 1$.
:::

Quelques repères suffisent pour placer une mantisse : $\log_{10} 2 \approx 0{,}30$, $\log_{10} 3 \approx 0{,}48$, $\log_{10} 4 \approx 0{,}60$, $\log_{10} 5 \approx 0{,}70$, $\log_{10} 8 \approx 0{,}90$. Une calculatrice ou Python donne les autres.

:::propriete id=prop-log-rapport titre="Même écart, même rapport"
Sur une échelle logarithmique, l'écart entre deux points ne dépend que du rapport des valeurs : si $A$ est à la hauteur $p$ et $B$ à la hauteur $q$, alors $\dfrac{B}{A} = 10^{\,q - p}$. Deux couples de valeurs qui ont le même rapport sont séparés par le même écart, où qu'ils soient sur l'échelle.
:::

:::demonstration de=prop-log-rapport
**Idée.** La hauteur est un exposant ; diviser deux puissances de dix, c'est soustraire leurs exposants.

1. Par définition de l'échelle, $A = 10^{p}$ et $B = 10^{q}$.
2. Les règles de calcul sur les puissances, admises en mathématiques pour tous les exposants réels, donnent $\dfrac{B}{A} = \dfrac{10^{q}}{10^{p}} = 10^{\,q - p}$.
3. Le rapport ne dépend donc que de l'écart $q - p$. Réciproquement, si deux couples ont le même rapport $r = 10^{d}$, leurs écarts valent tous deux $d$.
4. Exemple : $10 \to 100$ et $1\,000 \to 10\,000$ ont le même rapport $10$, donc le même écart, une décade.
:::

:::exemple titre="Placer la Station spatiale"
L'Agence spatiale européenne donne une altitude de $370$ à $460$ km. Avec $400$ km, à quelle hauteur placer la Station sur l'échelle logarithmique des longueurs en mètres ?

--- solution ---

En mètres : $400$ km $= 4 \times 10^{5}$ m. La hauteur vaut $5 + \log_{10} 4 \approx 5 + 0{,}60 = 5{,}60$ : un peu plus de la moitié de la décade qui va de $10^{5}$ à $10^{6}$ m. Avec les bornes $370$ et $460$ km, on trouve $5{,}57$ et $5{,}66$ : la fourchette de l'ESA tient dans un dixième de décade.
:::

:::methode titre="Placer une valeur sur une échelle logarithmique"
1. Écris la valeur dans l'unité de l'axe, en notation scientifique $a \times 10^{n}$.
2. L'exposant $n$ donne la décade : la valeur est entre les graduations $10^{n}$ et $10^{n + 1}$.
3. Ajoute $\log_{10} a$, compris entre $0$ et $1$ : la hauteur vaut $n + \log_{10} a$.
4. Contrôle : pour un exposant négatif, la hauteur est **au-dessus** de $n$ ; $3 \times 10^{-10}$ se place à $-10 + 0{,}48 = -9{,}52$, et non à $-10{,}48$.
:::

:::python
```python
import math

longueurs_m = {                      # sources : voir le tableau de la section 1
    "rayon du proton": 8.4075e-16,
    "rayon de Bohr": 5.29177210544e-11,
    "rayon de la Terre": 6_378_100,
    "unité astronomique": 149_597_870_700,
    "Andromède": 761e3 * 3.0857e16,  # 761 kpc, 1 pc ≈ 3,0857 × 10^16 m
}
for nom, longueur in longueurs_m.items():
    print(nom, round(math.log10(longueur), 2))
```
```sortie
rayon du proton -15.08
rayon de Bohr -10.28
rayon de la Terre 6.8
unité astronomique 11.17
Andromède 22.37
```
:::

`math.log10` calcule la hauteur de chaque longueur sur l'échelle logarithmique. Les hauteurs vont de $-15{,}08$ à $22{,}37$ : sur une affiche, ces cinq longueurs tiennent sur $37$ décades régulières, alors qu'une règle ordinaire ne pourrait pas en montrer deux à la fois.

:::finance faits="sp500_pic_2007_10_09,sp500_creux_2009_03_09,sp500_baisse_2007_2009_pct,sp500_hausse_pour_effacer_pct"
Le 9 octobre 2007, l'indice S&P 500 des grandes entreprises américaines clôture à $1\,565{,}15$ points ; le 9 mars 2009, au plus bas de la crise financière, à $676{,}53$ points. La baisse vaut 56,78 %, et il faut ensuite une hausse de 131,35 % pour revenir au plus haut. Ces deux pourcentages décrivent pourtant le même rapport, $\dfrac{1\,565{,}15}{676{,}53} \approx 2{,}31$, parcouru dans un sens puis dans l'autre. Sur un graphique à échelle logarithmique, la hauteur d'un mouvement mesure son rapport : la chute et la remontée ont la même hauteur, et un doublement a toujours la même taille, que l'indice passe de $100$ à $200$ points ou de $1\,000$ à $2\,000$. Sur une échelle ordinaire, le second doublement paraît dix fois plus haut que le premier. C'est pourquoi les graphiques boursiers sur plusieurs décennies utilisent souvent l'échelle logarithmique. Ces chiffres décrivent le passé ; ils ne disent rien des cours futurs.
:::

:::attention
Sur un graphique logarithmique, le zéro n'existe pas : $10^{p}$ n'est jamais nul. Une valeur nulle ou négative ne peut pas y être placée. Et lire un écart comme une différence est une erreur : deux points distants d'une décade ont des valeurs dont le **rapport** vaut $10$, pas une différence de $10$.
:::

:::point id=P3 type=nombre reponse="3.7" tolerance="0.005"
Sachant que $\log_{10} 5 \approx 0{,}70$, à quelle hauteur faut-il placer $5 \times 10^{3}$ m sur une échelle logarithmique des longueurs en mètres ?
:::

## Les distances des étoiles et des galaxies {#S3}

Au-delà du système solaire, les distances se mesurent de façon indirecte, et chaque mesure a une incertitude.

:::definition id=def-incertitude titre="Incertitude d'une mesure"
Écrire $d = 761 \pm 11$ kpc signifie que la mesure vaut $761$ kpc et que la vraie valeur est probablement comprise entre $761 - 11 = 750$ et $761 + 11 = 772$ kpc. Le nombre $11$ kpc est l'**incertitude absolue** ; le quotient $\dfrac{11}{761} \approx 0{,}014$, soit environ $1{,}4$ %, est l'**incertitude relative**. Une conversion multiplie la valeur et son incertitude absolue par le même facteur, et laisse l'incertitude relative inchangée.
:::

**Proxima du Centaure.** C'est l'étoile la plus proche du Soleil. La NASA donne $4{,}2$ années-lumière. Le satellite Gaia de l'Agence spatiale européenne a mesuré sa parallaxe, un petit déplacement apparent de l'étoile au cours de l'année, avec une grande précision : on en déduit $1{,}302$ parsec, soit $4{,}2465$ al, à moins de $0{,}001$ al près. Les deux valeurs sont compatibles : la NASA arrondit au dixième.

:::exemple titre="Proxima en kilomètres et en unités astronomiques"
Exprime la distance de Proxima du Centaure, $4{,}2465$ al, en kilomètres et en unités astronomiques.

--- solution ---

Au chapitre précédent : $1$ al $\approx 9{,}4607 \times 10^{12}$ km et $1$ al $\approx 63\,241$ ua. Donc
$$4{,}2465 \, \text{al} \times \dfrac{9{,}4607 \times 10^{12} \, \text{km}}{1 \, \text{al}} \approx 4{,}0175 \times 10^{13} \, \text{km}, \qquad 4{,}2465 \, \text{al} \times \dfrac{63\,241 \, \text{ua}}{1 \, \text{al}} \approx 268\,553 \, \text{ua}.$$
Proxima est à environ quarante mille milliards de kilomètres de nous, plus de $268\,000$ fois la distance Terre-Soleil. En mètres : $4{,}0 \times 10^{16}$ m.
:::

**La galaxie d'Andromède.** Avec le télescope spatial Hubble, Li, Riess et leurs collègues ont mesuré en 2021 la distance d'Andromède grâce à $55$ étoiles variables, des céphéides : $761 \pm 11$ kpc, une incertitude relative de $1{,}4$ %. Avec $1$ kpc $= 1\,000$ pc $\approx 3\,261{,}56$ al, cela fait $761 \times 3\,261{,}56 \approx 2{,}48$ millions d'années-lumière, à $36\,000$ al près, soit $2{,}35 \times 10^{22}$ m.

**La Voie lactée.** Sa taille fait débat, car le disque de notre galaxie n'a pas de bord net. La NASA donne environ $100\,000$ al de diamètre. En 2018, López-Corredoira et ses collègues ont trouvé des étoiles du disque à plus de $26$ kpc du centre, ce qui donnerait au moins $170\,000$ al de diamètre. On retient donc seulement l'**ordre de grandeur** : $10^{5}$ al, soit de l'ordre de $10^{21}$ m.

**L'Univers observable.** C'est la région d'où la lumière a eu le temps de nous parvenir depuis le début de l'expansion. Son rayon n'est pas mesuré directement : il se calcule avec un modèle de l'expansion de l'Univers. Gott et ses collègues ont obtenu en 2005 environ $45{,}7$ milliards d'al, soit environ $4{,}3 \times 10^{26}$ m : c'est la distance actuelle de la matière qui a émis la plus ancienne lumière visible. En remontant jusqu'au tout début de l'expansion, on obtient un peu plus, environ $46{,}5$ milliards d'al. On écrit donc « environ $46$ milliards d'années-lumière ».

:::attention
Une valeur plus précise n'est pas une valeur plus juste. « $105\,700$ al » pour la Voie lactée a l'air précis, mais aucune mesure ne fixe le bord du disque à mille années-lumière près : un nombre avec trop de chiffres cache un débat. À l'inverse, $4{,}2465$ al pour Proxima est justifié par la précision de Gaia.
:::

:::point id=P4 type=nombre reponse="22"
La galaxie d'Andromède est à environ $2{,}48$ millions d'années-lumière, et $1$ al $\approx 9{,}46 \times 10^{15}$ m. Écris cette distance en mètres en notation scientifique : quel est l'exposant ?
:::

## Le temps de trajet de la lumière {#S4}

:::propriete id=prop-temps-lumiere titre="Le temps de trajet de la lumière"
La lumière parcourt la distance $d$ dans le vide en une durée
$$t = \dfrac{d}{c}, \qquad c = 299\,792\,458 \text{ m/s}.$$
Pour une distance donnée en années-lumière, la durée en années est le même nombre : la lumière d'un objet situé à $N$ al met $N$ années pour nous parvenir.
:::

:::demonstration de=prop-temps-lumiere
**Idée.** La lumière va à vitesse constante : distance $=$ vitesse $\times$ durée.

1. Dans le vide, la lumière parcourt $c$ mètres chaque seconde. En $t$ secondes, elle parcourt $d = c \times t$, donc $t = \dfrac{d}{c}$. Les mètres se simplifient, il reste des secondes.
2. Une année-lumière est la distance parcourue par la lumière en une année julienne : $1$ al $= c \times 1$ an.
3. Si $d = N$ al $= N \times c \times 1$ an, alors $t = \dfrac{N \times c \times 1 \text{ an}}{c} = N$ ans.
:::

:::exemple titre="Voyager 1, à un jour-lumière"
Le 18 novembre 2026, Voyager 1 était à $25\,902\,068\,356$ km de la Terre. Combien de temps un signal radio, qui voyage à la vitesse de la lumière, met-il pour lui parvenir ?

--- solution ---

$t = \dfrac{25\,902\,068\,356 \text{ km}}{299\,792{,}458 \text{ km/s}} \approx 86\,400 \text{ s} = 24$ h. C'est la définition du jour-lumière : la distance parcourue par la lumière en un jour. Une commande envoyée à la sonde attend donc $24$ h pour arriver, et sa confirmation encore $24$ h pour revenir : $48$ h entre l'envoi et la réponse. En unités astronomiques, $\dfrac{25\,902\,068\,356}{149\,597\,870{,}7} \approx 173$ ua.
:::

:::exemple titre="Regarder loin, c'est regarder le passé"
La lumière d'Andromède met environ $2{,}48$ millions d'années pour nous parvenir. Que voit-on quand on la photographie ce soir ?

--- solution ---

On voit la galaxie telle qu'elle était quand cette lumière l'a quittée, il y a environ deux millions et demi d'années. De même, on voit Proxima du Centaure telle qu'elle était il y a $4{,}25$ ans, et le Soleil tel qu'il était il y a $499$ s, un peu plus de huit minutes. Plus un objet est loin, plus son image est ancienne.
:::

:::attention
L'année-lumière est une **distance**, pas une durée. « Andromède est à $2{,}48$ millions d'années-lumière » dit où elle est ; « sa lumière a voyagé $2{,}48$ millions d'années » dit depuis quand sa lumière voyage. Les deux nombres sont égaux, mais pas les unités.
:::

:::point id=P5 type=nombre reponse="1551" tolerance="0.5"
Proxima du Centaure est à $4{,}2465$ al, et une année julienne compte $365{,}25$ jours. Combien de jours sa lumière met-elle pour nous parvenir ? Donne le résultat à l'unité près.
:::

## Ce qu'il faut retenir {#S5}

:::resume
- Pour situer un objet, on écrit sa taille en mètres en notation scientifique : l'exposant le place dans une décade. Du rayon du proton, $8{,}4 \times 10^{-16}$ m, au rayon de l'Univers observable, environ $4{,}3 \times 10^{26}$ m, il y a plus de quarante puissances de dix.
- Le rapport de deux tailles vaut $\dfrac{a}{b} \times 10^{\,n - m}$ : la différence des exposants compte les puissances de dix, les mantisses corrigent d'au plus une.
- Sur une échelle logarithmique, $a \times 10^{n}$ se place à la hauteur $n + \log_{10} a$ ; un même écart correspond toujours au même rapport. C'est l'échelle des graphiques boursiers sur longue durée.
- Une distance se convertit avec $1$ al $\approx 9{,}46 \times 10^{12}$ km $\approx 63\,241$ ua, et $1$ kpc $\approx 3\,261{,}56$ al. Une mesure s'écrit avec son incertitude, et une valeur débattue avec son seul ordre de grandeur.
- La lumière met $t = \dfrac{d}{c}$ pour parcourir $d$ ; à $N$ années-lumière, on voit un objet tel qu'il était il y a $N$ années.
:::

:::references
- [codata-2022] couvre : le rayon de Bohr et le rayon du proton recommandés en 2022 ; en anglais.
- [uai-2015-b3] couvre : les rayons nominaux de la Terre, de Jupiter et du Soleil ; en anglais.
- [esa-fiche-iss] couvre : l'altitude de l'orbite de la Station spatiale internationale ; en anglais.
- [nasa-fiche-lune] couvre : le demi-grand axe de l'orbite de la Lune ; en anglais.
- [uai-2012-b2] couvre : la définition de l'unité astronomique ; version française.
- [uai-mesurer-univers] couvre : l'année julienne et la définition de l'année-lumière ; en anglais.
- [bipm-constantes-si] couvre : la valeur exacte de la vitesse de la lumière dans le vide ; en anglais.
- [nasa-voyager-jour-lumiere] couvre : Voyager 1 à un jour-lumière de la Terre, le 18 novembre 2026 ; en anglais.
- [nasa-proxima] couvre : Proxima du Centaure, l'étoile la plus proche du Soleil, à 4,2 années-lumière ; en anglais.
- [reyle-2021-10pc] couvre : la parallaxe de Proxima du Centaure mesurée par Gaia, avec son incertitude ; en anglais.
- [li-2021-m31] couvre : la distance de la galaxie d'Andromède mesurée avec Hubble, avec son incertitude ; en anglais.
- [nasa-voie-lactee] couvre : le diamètre de la Voie lactée, environ 100 000 années-lumière ; en anglais.
- [lopez-corredoira-2018] couvre : des étoiles du disque de la Voie lactée au-delà de 26 kpc du centre ; en anglais.
- [gott-2005-carte-univers] couvre : le rayon de l'Univers observable, environ 45,7 milliards d'années-lumière ; en anglais.
:::
