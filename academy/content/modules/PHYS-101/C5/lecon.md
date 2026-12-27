## Décomposer une question {#S1}

:::presentation
Combien de fois la Station spatiale fait-elle le tour de la Terre en un jour ? Quelle est la masse de toute l'atmosphère ? Combien de vies faudrait-il pour lire le texte qui a servi à entraîner un grand modèle de langue ? Personne ne connaît ces nombres par cœur, et pourtant tu peux les trouver à un facteur dix près, en quelques minutes, sur un brouillon. Cette méthode porte le nom du physicien italien Enrico Fermi, prix Nobel de physique en 1938 : l'estimation de Fermi. Ce chapitre t'apprend à décomposer une question en facteurs que tu sais estimer, à encadrer chaque facteur par une borne basse et une borne haute, à annoncer une seule valeur avec la moyenne géométrique, puis à vérifier ton résultat par un autre chemin et à dire ce qui le rend incertain. C'est l'outil du physicien qui prépare une expérience et de l'ingénieur qui dimensionne un lanceur ; le module du cursus consacré aux entretiens de trading quantitatif reprendra cette habitude de contrôler un calcul par un ordre de grandeur.
:::

:::objectifs
- Décomposer une question d'estimation en un produit ou un quotient de facteurs dont tu connais l'ordre de grandeur, et vérifier que les unités se combinent.
- Encadrer chaque facteur par une borne basse et une borne haute, puis en déduire la fourchette du résultat et son facteur d'incertitude.
- Annoncer une seule valeur, la moyenne géométrique des bornes, et dire à quel facteur près elle est sûre.
- Vérifier une estimation par une seconde décomposition ou par une mesure publiée, et dire quel facteur la rend incertaine.
:::

Les valeurs de ce chapitre viennent de sources publiées : l'Agence spatiale européenne pour la Station spatiale et le nombre de satellites ; l'Union astronomique internationale pour le rayon de la Terre, l'unité astronomique et l'année julienne ; SpaceX pour le lanceur Falcon 9 ; l'atmosphère type internationale pour la pression au niveau de la mer ; Trenberth et Smith (2005) pour la masse de l'atmosphère ; la NASA pour Mars ; Meta pour le modèle de langue Llama 3. Les hypothèses que tu choisis toi-même sont signalées comme telles, et les exemples inventés comme fictifs.

:::definition id=def-fermi titre="Estimation de Fermi"
Une **estimation de Fermi** donne la valeur d'une grandeur inconnue en l'écrivant comme un produit ou un quotient de **facteurs** plus simples, dont on connaît la valeur ou l'ordre de grandeur. On estime chaque facteur séparément, on calcule, et l'on vise un résultat juste **à un facteur dix près** : ni dix fois trop grand, ni dix fois trop petit.
:::

Pourquoi cela marche-t-il ? Il est plus facile d'estimer plusieurs facteurs familiers qu'une grandeur que l'on n'a jamais vue. Et quand les facteurs sont indépendants, leurs erreurs se compensent souvent en partie : l'un est un peu trop grand, l'autre un peu trop petit.

:::methode titre="Décomposer une question"
1. Écris la grandeur cherchée avec son unité : par exemple, des tours par jour.
2. Écris-la comme un produit ou un quotient de facteurs plus simples. Recommence avec chaque facteur encore trop difficile, jusqu'à des valeurs connues ou faciles à encadrer.
3. Vérifie les unités : celles des facteurs doivent se combiner en l'unité cherchée. Sinon, un facteur manque ou est à l'envers.
4. Calcule en notation scientifique et garde un ou deux chiffres significatifs.
:::

:::exemple titre="Les tours de la Station spatiale"
La Station spatiale internationale vole à environ $400$ km d'altitude, à $7{,}7$ km/s. Le rayon équatorial de la Terre vaut $6\,378$ km. Combien de tours de la Terre fait-elle en un jour ?

--- solution ---

Grandeur cherchée : des tours par jour. Décomposition :
$$\text{tours par jour} = \dfrac{\text{distance parcourue en un jour}}{\text{longueur d'un tour}}.$$

Distance en un jour : $7{,}7 \, \dfrac{\text{km}}{\text{s}} \times 86\,400 \, \dfrac{\text{s}}{\text{jour}} \approx 6{,}65 \times 10^{5}$ km par jour.

Longueur d'un tour : l'orbite est à peu près un cercle centré sur le centre de la Terre, de rayon $6\,378 + 400 = 6\,778$ km, donc $2\pi \times 6\,778 \approx 4{,}26 \times 10^{4}$ km par tour.

Résultat : $\dfrac{6{,}65 \times 10^{5}}{4{,}26 \times 10^{4}} \approx 15{,}6$ tours par jour. Les unités se combinent : $\dfrac{\text{km par jour}}{\text{km par tour}}$ donne des tours par jour. Un tour dure donc environ $\dfrac{24 \times 60}{15{,}6} \approx 92$ minutes.
:::

:::exemple titre="La Terre sur son orbite"
L'orbite de la Terre autour du Soleil est presque un cercle de rayon $1$ ua $\approx 1{,}496 \times 10^{8}$ km, parcouru en une année de $365{,}25$ jours. Combien de kilomètres la Terre parcourt-elle en un jour ?

--- solution ---

$$\text{km par jour} = \dfrac{\text{longueur de l'orbite}}{\text{nombre de jours d'une année}} = \dfrac{2\pi \times 1{,}496 \times 10^{8}}{365{,}25} \approx \dfrac{9{,}40 \times 10^{8}}{365{,}25} \approx 2{,}57 \times 10^{6} \text{ km}.$$

En divisant par les $86\,400$ s d'un jour, on trouve environ $30$ km/s : la Terre file autour du Soleil quatre fois plus vite que la Station autour de la Terre.
:::

:::attention
Le rayon d'une orbite se mesure depuis le **centre** de la Terre : pour la Station, $6\,378 + 400 = 6\,778$ km, et non $400$ km. Et vérifie toujours les unités de ta décomposition : une vitesse en km/s multipliée par une durée en jours ne donne des kilomètres qu'une fois la durée convertie en secondes.
:::

:::point id=P1 type=nombre reponse="2000"
Exemple fictif. Une bibliothèque compte $40$ étagères de $2$ m de long, et un livre occupe en moyenne $4$ cm d'étagère. Combien de livres peut-elle ranger ?
:::

## Bornes basse et haute {#S2}

Un facteur estimé n'est jamais sûr. Plutôt que de choisir une valeur au hasard, on l'encadre.

:::definition id=def-fourchette titre="Fourchette et facteur d'incertitude"
Une **fourchette** $[x_{\text{bas}} \, ; x_{\text{haut}}]$ encadre une grandeur positive $x$ : la **borne basse** $x_{\text{bas}}$ et la **borne haute** $x_{\text{haut}}$ sont choisies pour que tu sois presque sûr que $x_{\text{bas}} \leq x \leq x_{\text{haut}}$. Le **facteur d'incertitude** de la fourchette est le rapport $f = \dfrac{x_{\text{haut}}}{x_{\text{bas}}} \geq 1$. Une fourchette de $10$ à $1\,000$ a un facteur d'incertitude de $100$. Une grandeur connue « à un facteur $2$ près » est entre la moitié et le double de la valeur annoncée : sa fourchette a donc un facteur d'incertitude de $4$, pas de $2$.
:::

:::propriete id=prop-fourchette-produit titre="Fourchette d'un produit et d'un quotient"
Soient $x$ et $y$ deux grandeurs positives, avec $x_{\text{bas}} \leq x \leq x_{\text{haut}}$ et $y_{\text{bas}} \leq y \leq y_{\text{haut}}$, de facteurs d'incertitude $f_x$ et $f_y$. Alors
$$x_{\text{bas}} \, y_{\text{bas}} \leq xy \leq x_{\text{haut}} \, y_{\text{haut}} \qquad \text{et} \qquad \dfrac{x_{\text{bas}}}{y_{\text{haut}}} \leq \dfrac{x}{y} \leq \dfrac{x_{\text{haut}}}{y_{\text{bas}}}.$$
Dans les deux cas, le facteur d'incertitude du résultat vaut $f_x \times f_y$ : les facteurs d'incertitude se multiplient.
:::

:::demonstration de=prop-fourchette-produit
**Idée.** Multiplier des inégalités entre nombres positifs, puis calculer le rapport des bornes.

1. Produit. Comme $y > 0$, l'inégalité $x \leq x_{\text{haut}}$ donne $xy \leq x_{\text{haut}} \, y$ ; comme $x_{\text{haut}} > 0$, l'inégalité $y \leq y_{\text{haut}}$ donne $x_{\text{haut}} \, y \leq x_{\text{haut}} \, y_{\text{haut}}$. Donc $xy \leq x_{\text{haut}} \, y_{\text{haut}}$. On obtient de même $x_{\text{bas}} \, y_{\text{bas}} \leq xy$.
2. Quotient. La fonction inverse est décroissante sur les nombres positifs : $y_{\text{bas}} \leq y \leq y_{\text{haut}}$ donne $\dfrac{1}{y_{\text{haut}}} \leq \dfrac{1}{y} \leq \dfrac{1}{y_{\text{bas}}}$. On applique l'étape 1 au produit $x \times \dfrac{1}{y}$ : la borne basse prend le plus petit numérateur et le plus grand dénominateur, la borne haute l'inverse.
3. Facteurs. Pour le produit, $\dfrac{x_{\text{haut}} \, y_{\text{haut}}}{x_{\text{bas}} \, y_{\text{bas}}} = f_x \, f_y$. Pour le quotient, $\dfrac{x_{\text{haut}} / y_{\text{bas}}}{x_{\text{bas}} / y_{\text{haut}}} = \dfrac{x_{\text{haut}}}{x_{\text{bas}}} \times \dfrac{y_{\text{haut}}}{y_{\text{bas}}} = f_x \, f_y$.
:::

:::exemple titre="Les ergols du Falcon 9"
Le lanceur Falcon 9 de SpaceX mesure $70$ m de haut et $3{,}7$ m de diamètre. Ses ergols, les liquides qu'il brûle, remplissent une partie de son volume. Estime leur masse avec deux hypothèses : les ergols occupent entre $0{,}5$ et $0{,}8$ du volume, et leur masse volumique est entre $800$ et $1\,200$ kg/m³.

--- solution ---

Décomposition : $\text{masse} = \text{volume} \times \text{fraction remplie} \times \text{masse volumique}$. Le lanceur est à peu près un cylindre de rayon $1{,}85$ m : $V = \pi \times 1{,}85^{2} \times 70 \approx 753$ m³.

Borne basse : $753 \times 0{,}5 \times 800 \approx 3{,}0 \times 10^{5}$ kg, soit environ $300$ t. Borne haute : $753 \times 0{,}8 \times 1\,200 \approx 7{,}2 \times 10^{5}$ kg, soit environ $720$ t.

Facteur d'incertitude : $\dfrac{0{,}8}{0{,}5} \times \dfrac{1\,200}{800} = 1{,}6 \times 1{,}5 = 2{,}4$, et l'on retrouve $\dfrac{720}{300} = 2{,}4$. Le volume vient de dimensions publiées : il n'ajoute presque pas d'incertitude, sauf celle de la forme, qui n'est pas tout à fait un cylindre.
:::

:::exemple titre="La durée d'un voyage : un quotient"
Exemple fictif. Une sonde doit parcourir entre $1{,}5 \times 10^{8}$ et $3 \times 10^{8}$ km, à une vitesse moyenne comprise entre $25$ et $50$ km/s. Entre quelles durées, en jours, se trouve son voyage ?

--- solution ---

$\text{durée} = \dfrac{\text{distance}}{\text{vitesse}}$. La durée la plus courte associe la plus petite distance à la plus grande vitesse : $\dfrac{1{,}5 \times 10^{8}}{50} = 3 \times 10^{6}$ s, soit $\dfrac{3 \times 10^{6}}{86\,400} \approx 35$ jours. La plus longue associe la plus grande distance à la plus petite vitesse : $\dfrac{3 \times 10^{8}}{25} = 1{,}2 \times 10^{7}$ s, soit environ $139$ jours. Facteur d'incertitude : $2 \times 2 = 4$, et $\dfrac{139}{35} \approx 4$.
:::

:::attention
Pour un quotient, la borne basse n'est **pas** le quotient des bornes basses : diviser par un petit nombre donne un grand résultat. Pour la sonde, $\dfrac{1{,}5 \times 10^{8}}{25}$ s font environ $69$ jours, une valeur du milieu de la fourchette, pas une borne. Et une incertitude ne se divise jamais : même pour un quotient, les facteurs d'incertitude se multiplient.
:::

Les mêmes règles servent hors de la physique. En 2024, Meta a entraîné son modèle de langue Llama 3 sur plus de $15\,000$ milliards de jetons, des morceaux de mots. Avec deux hypothèses, un jeton vaut à peu près un mot et une personne qui lit beaucoup lit entre $10^{8}$ et $10^{9}$ mots dans sa vie, le nombre de vies de lecture est un quotient : entre $\dfrac{1{,}5 \times 10^{13}}{10^{9}} = 15\,000$ et $\dfrac{1{,}5 \times 10^{13}}{10^{8}} = 150\,000$. Un modèle de langue apprend sur des milliers de fois plus de texte qu'un humain n'en lira jamais.

:::point id=P2 type=nombre reponse="7.5"
Exemple fictif. La longueur d'un champ est comprise entre $200$ et $500$ m, sa largeur entre $100$ et $300$ m. Quel est le facteur d'incertitude de son aire ?
:::

## La moyenne géométrique {#S3}

Une fourchette est honnête, mais on demande souvent une seule valeur. Laquelle annoncer ?

:::definition id=def-moyenne-geometrique titre="Moyenne géométrique de deux bornes"
La **moyenne géométrique** de deux nombres positifs $x_{\text{bas}}$ et $x_{\text{haut}}$ est $\sqrt{x_{\text{bas}} \, x_{\text{haut}}}$. Pour une fourchette de $10$ à $1\,000$, elle vaut $\sqrt{10 \times 1\,000} = \sqrt{10\,000} = 100$, alors que la moyenne ordinaire, appelée moyenne arithmétique, vaut $\dfrac{10 + 1\,000}{2} = 505$.
:::

:::propriete id=prop-moyenne-geometrique titre="Le milieu en rapport"
Soit une fourchette de facteur d'incertitude $f = \dfrac{x_{\text{haut}}}{x_{\text{bas}}}$, et $m = \sqrt{x_{\text{bas}} \, x_{\text{haut}}}$ sa moyenne géométrique. Alors
$$\dfrac{m}{x_{\text{bas}}} = \dfrac{x_{\text{haut}}}{m} = \sqrt{f},$$
et $m$ est au milieu de la fourchette sur une échelle logarithmique. Si la vraie valeur est dans la fourchette, $m$ est juste à un facteur $\sqrt{f}$ près.
:::

:::demonstration de=prop-moyenne-geometrique
**Idée.** Calculer les deux rapports, puis lire le résultat sur une échelle logarithmique.

1. $\dfrac{m}{x_{\text{bas}}} = \dfrac{\sqrt{x_{\text{bas}} \, x_{\text{haut}}}}{\sqrt{x_{\text{bas}}^{2}}} = \sqrt{\dfrac{x_{\text{haut}}}{x_{\text{bas}}}} = \sqrt{f}$, et de même $\dfrac{x_{\text{haut}}}{m} = \sqrt{\dfrac{x_{\text{haut}}^{2}}{x_{\text{bas}} \, x_{\text{haut}}}} = \sqrt{f}$.
2. Sur une échelle logarithmique, l'écart entre deux points mesure leur rapport (chapitre *Les échelles de l'Univers*). Les rapports $\dfrac{m}{x_{\text{bas}}}$ et $\dfrac{x_{\text{haut}}}{m}$ sont égaux : $m$ est à la même distance des deux bornes, donc au milieu.
3. Si $x_{\text{bas}} \leq x \leq m$, alors $\dfrac{m}{x} \leq \dfrac{m}{x_{\text{bas}}} = \sqrt{f}$ ; si $m \leq x \leq x_{\text{haut}}$, alors $\dfrac{x}{m} \leq \dfrac{x_{\text{haut}}}{m} = \sqrt{f}$. Dans les deux cas, le rapport entre $m$ et $x$, pris supérieur ou égal à $1$, ne dépasse pas $\sqrt{f}$.
:::

Pour la fourchette de $10$ à $1\,000$, la valeur $100$ est à un facteur $10$ de chaque borne. La valeur $505$ est à un facteur $50{,}5$ de la borne basse et à moins d'un facteur $2$ de la borne haute : annoncer $505$, c'est parier sur le haut de la fourchette.

:::exemple titre="Une valeur pour les ergols du Falcon 9"
La masse d'ergols du Falcon 9 est entre environ $300$ t et $720$ t. Quelle valeur unique annoncer, et à quel facteur près est-elle sûre ?

--- solution ---

$m = \sqrt{300 \times 720} = \sqrt{216\,000} \approx 465$ t. Contrôle : $\dfrac{465}{300} \approx 1{,}55$, $\dfrac{720}{465} \approx 1{,}55$, et $\sqrt{2{,}4} \approx 1{,}55$. Si la vraie masse est dans la fourchette, $465$ t est juste à un facteur $1{,}55$ près. La moyenne ordinaire, $510$ t, est plus près de la borne haute en rapport.
:::

:::exemple titre="Des bornes en puissances de dix"
Quelle est la moyenne géométrique d'une fourchette de $10^{2}$ à $10^{8}$ ?

--- solution ---

$\sqrt{10^{2} \times 10^{8}} = \sqrt{10^{10}} = 10^{5}$, car $\left(10^{5}\right)^{2} = 10^{10}$. Pour deux puissances de dix, la moyenne géométrique a pour exposant la moyenne des exposants : $\dfrac{2 + 8}{2} = 5$.
:::

:::finance faits="sp500_var_2022_pct,sp500_var_2023_pct,sp500_var_2022_2023_pct"
Le S&P 500, indice de prix de 500 grandes entreprises américaines, a baissé de 19,44 % en 2022, puis monté de 24,23 % en 2023 ; sur les deux ans, il a varié de +0,08 %. Quel est son taux annuel moyen ? Tu l'as vu en algèbre : c'est le taux $t$ tel que $(1 + t)^{2}$ soit le coefficient multiplicateur des deux années, donc $1 + t = \sqrt{0{,}8056 \times 1{,}2423} \approx \sqrt{1{,}0008} \approx 1{,}0004$. Le coefficient annuel moyen est la moyenne géométrique des coefficients de chaque année : environ $+0{,}04$ % par an. La moyenne ordinaire des deux taux, $\dfrac{-19{,}44 + 24{,}23}{2} \approx 2{,}4$ %, ferait croire à une croissance qui n'a pas eu lieu. Ces chiffres décrivent le passé ; ils ne disent rien des années futures.
:::

:::python
```python
import math

volume = math.pi * 1.85**2 * 70        # m³ : cylindre de 3,7 m de diamètre et 70 m de haut
bornes = {                             # hypothèses : (borne basse, borne haute)
    "fraction remplie": (0.5, 0.8),
    "masse volumique": (800, 1200),    # kg/m³
}
bas = haut = volume
for b, h in bornes.values():
    bas, haut = bas * b, haut * h
milieu = math.sqrt(bas * haut)
print(round(bas / 1000), round(haut / 1000), round(milieu / 1000))
```
```sortie
301 723 466
```
:::

Chaque hypothèse est un couple (borne basse, borne haute) ; la boucle multiplie toutes les bornes basses entre elles, et toutes les bornes hautes entre elles. Python garde tous les chiffres : il trouve $466$ t, contre $465$ t avec les bornes arrondies à $300$ et $720$ t. Pour une estimation, cette différence ne compte pas. Pour ajouter un facteur, il suffit d'ajouter une ligne au dictionnaire.

:::attention
La moyenne géométrique n'a de sens que si les bornes sont sérieuses : si la vraie valeur peut sortir de la fourchette, le facteur $\sqrt{f}$ ne garantit plus rien. Elle ne s'applique aussi qu'à des grandeurs positives : une fourchette qui contient zéro ou un nombre négatif se traite autrement.
:::

:::point id=P3 type=nombre reponse="400"
Une fourchette va de $2 \times 10^{4}$ à $8 \times 10^{6}$. Quelle est sa moyenne géométrique, en milliers ?
:::

## Vérifier et critiquer {#S4}

Une estimation sans contrôle n'est qu'un nombre. Il reste à dire si elle est juste, et pourquoi elle pourrait ne pas l'être.

:::definition id=def-facteur-pres titre="Juste à un facteur k près"
Une estimation $E$ d'une grandeur de valeur $V$ est **juste à un facteur $k$ près**, avec $k \geq 1$, si $\dfrac{E}{V} \leq k$ et $\dfrac{V}{E} \leq k$. Le **facteur d'écart** est le plus grand des deux rapports, $\max\left(\dfrac{E}{V}, \dfrac{V}{E}\right) \geq 1$. Une estimation de Fermi réussie a un facteur d'écart d'au plus $10$ : sur une échelle logarithmique, elle est à une décade au plus de la vraie valeur.
:::

Le facteur d'écart se compte en rapport, pas en différence. Estimer $3\,000$ quand la mesure donne $1\,200$, c'est un facteur $2{,}5$ : une estimation réussie, même si la différence vaut $1\,800$.

:::methode titre="Vérifier et critiquer une estimation"
1. Refais l'estimation par une **seconde décomposition**, avec d'autres facteurs. Si les deux résultats sont à un facteur $2$ ou $3$ l'un de l'autre, ta confiance grandit ; s'ils s'écartent bien plus, une hypothèse au moins est fausse.
2. Compare à une **mesure publiée** quand elle existe, et calcule le facteur d'écart.
3. Cherche le **facteur dominant**, celui qui a le plus grand facteur d'incertitude : c'est lui qu'il faut mieux connaître pour resserrer la fourchette.
4. Vérifie qu'aucune borne n'est impossible : une partie ne peut pas dépasser le tout.
5. Écris le résultat avec un ou deux chiffres significatifs, et dis quelles hypothèses le rendent incertain.
:::

:::exemple titre="La masse de l'atmosphère"
Au niveau de la mer, l'air presse sur le sol avec une pression d'environ $101\,325$ Pa. Le rayon équatorial de la Terre vaut $6\,378\,100$ m, et la pesanteur normale $g = 9{,}806\,65$ m/s², environ $9{,}81$ m/s². Estime la masse de toute l'atmosphère, puis compare-la à la valeur publiée par Trenberth et Smith en 2005, $5{,}148 \times 10^{18}$ kg.

--- solution ---

Une pression est une force par mètre carré : $101\,325$ Pa $= 101\,325$ N/m². Cette force est le poids de l'air au-dessus de chaque mètre carré, $m \times g$, d'où une masse par mètre carré de $\dfrac{101\,325}{9{,}81} \approx 1{,}03 \times 10^{4}$ kg, environ $10$ t.

Surface de la Terre, une sphère : $4\pi R^{2} = 4\pi \times (6{,}378 \times 10^{6})^{2} \approx 5{,}11 \times 10^{14}$ m².

Masse : $1{,}03 \times 10^{4} \times 5{,}11 \times 10^{14} \approx 5{,}3 \times 10^{18}$ kg.

Facteur d'écart avec la mesure : $\dfrac{5{,}28}{5{,}148} \approx 1{,}03$. L'estimation est trop haute d'environ $3$ %, et l'on sait pourquoi : $101\,325$ Pa est la pression au niveau de la mer, alors qu'une partie du sol, les continents et les montagnes, est plus haute, là où la pression est plus basse. Trenberth et Smith donnent d'ailleurs une pression moyenne à la surface de $985{,}50$ hPa, soit $98\,550$ Pa : environ $3$ % de moins que $101\,325$ Pa. Une estimation de Fermi n'a pas besoin de cette précision, mais comprendre l'écart montre que la décomposition est juste.
:::

:::exemple titre="Combien de satellites actifs ?"
Selon l'Agence spatiale européenne, plus de $4\,000$ nouvelles charges utiles, pour l'essentiel des satellites, ont été mises en orbite en 2025, et l'on comptait environ $11\,000$ satellites actifs fin 2024. Hypothèse : un satellite fonctionne entre $3$ et $10$ ans. Estime le nombre de satellites actifs, puis critique ton estimation.

--- solution ---

Décomposition : $\text{satellites actifs} \approx \text{satellites lancés par an} \times \text{durée de vie}$. Fourchette : de $4\,000 \times 3 = 12\,000$ à $4\,000 \times 10 = 40\,000$ ; moyenne géométrique $\sqrt{12\,000 \times 40\,000} \approx 22\,000$.

Facteur d'écart avec la mesure : $\dfrac{22\,000}{11\,000} = 2$. L'estimation est juste à un facteur $2$ près, mais trop haute, et la critique dit pourquoi elle pouvait l'être. La formule suppose que l'on lance le même nombre de satellites chaque année depuis plus de dix ans : si le rythme a beaucoup augmenté récemment, le nombre de satellites en service n'a pas encore rattrapé le rythme des lancements. Et les deux chiffres ne portent pas sur la même date : les lancements de 2025 ne sont pas dans le compte de fin 2024.
:::

:::attention
Une estimation qui tombe juste ne prouve pas que ses hypothèses sont justes : deux erreurs peuvent se compenser. Et une mesure publiée a ses limites elle aussi : dis toujours ce qu'elle compte et à quelle date.
:::

:::point id=P4 type=nombre reponse="4"
Exemple fictif. Une estimation vaut $8 \times 10^{3}$, et la valeur mesurée $2 \times 10^{3}$. Quel est le facteur d'écart ?
:::

## Ce qu'il faut retenir {#S5}

:::resume
- Une estimation de Fermi écrit la grandeur cherchée comme un produit ou un quotient de facteurs que l'on sait estimer ; les unités des facteurs doivent se combiner en l'unité cherchée.
- Chaque facteur incertain reçoit une borne basse et une borne haute. Pour un produit : basse fois basse, haute fois haute. Pour un quotient : basse divisée par haute, haute divisée par basse. Les facteurs d'incertitude se multiplient.
- On annonce la moyenne géométrique $\sqrt{x_{\text{bas}} \, x_{\text{haut}}}$, au milieu de la fourchette sur une échelle logarithmique : si la vraie valeur est dans la fourchette, elle est juste à un facteur $\sqrt{f}$ près.
- Une estimation est juste à un facteur $k$ près si son facteur d'écart, $\max\left(\dfrac{E}{V}, \dfrac{V}{E}\right)$, ne dépasse pas $k$ ; une estimation de Fermi vise $k \leq 10$.
- On vérifie par une seconde décomposition ou une mesure publiée, on cherche le facteur dominant et les bornes impossibles, et l'on dit quelles hypothèses rendent le résultat incertain.
:::

:::references
- [nobel-fermi-1938] couvre : le prix Nobel de physique 1938 d'Enrico Fermi ; en anglais.
- [esa-fiche-iss] couvre : l'altitude et la vitesse de la Station spatiale internationale ; en anglais.
- [uai-2015-b3] couvre : le rayon équatorial nominal de la Terre ; en anglais.
- [uai-2012-b2] couvre : la définition de l'unité astronomique ; version française.
- [uai-mesurer-univers] couvre : l'année julienne de 365,25 jours ; en anglais.
- [spacex-falcon9] couvre : la hauteur, le diamètre et la masse au décollage du lanceur Falcon 9 ; en anglais.
- [meta-llama3-2024] couvre : le nombre de jetons d'entraînement du modèle de langue Llama 3 ; en anglais.
- [iso-2533-atmosphere-type] couvre : la pression de l'atmosphère type internationale au niveau de la mer ; en anglais.
- [nist-guide-si] couvre : la valeur de la pesanteur normale ; en anglais.
- [trenberth-smith-2005] couvre : la masse totale de l'atmosphère terrestre ; en anglais.
- [esa-environnement-spatial-2025] couvre : le nombre de satellites actifs à la fin de 2024 ; en anglais.
- [esa-environnement-spatial-2026] couvre : le nombre de satellites mis en orbite en 2025 ; en anglais.
- [nasa-fiche-mars] couvre : le rayon de Mars, la pression à sa surface, sa pesanteur et la masse de son atmosphère ; en anglais.
:::
