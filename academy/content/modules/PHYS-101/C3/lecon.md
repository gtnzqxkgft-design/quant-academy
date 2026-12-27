## Facteurs de conversion {#S1}

:::presentation
Une horloge à balancier bat plus lentement quand on allonge son pendule. De combien ? On peut le trouver sans écrire aucune équation de mouvement, en regardant seulement les unités. Ce chapitre commence par l'outil le plus utile de la physique de tous les jours : convertir une grandeur d'une unité à une autre en la multipliant par des facteurs égaux à $1$, des kilomètres par heure aux mètres par seconde, des jours aux secondes, de l'unité astronomique à l'année-lumière. Il continue avec les dimensions, longueur, masse et temps : elles permettent de repérer une formule fausse, puis de deviner la forme d'une loi, comme la période d'un pendule.
:::

:::objectifs
- Convertir une grandeur en écrivant une chaîne de facteurs de conversion, y compris pour une unité au carré ou au cube.
- Passer de l'unité astronomique à l'année-lumière et au kilomètre, et situer le parsec.
- Donner la dimension d'une grandeur en $\mathrm{L}$, $\mathrm{M}$, $\mathrm{T}$ et vérifier l'homogénéité d'une formule.
- Retrouver par l'analyse dimensionnelle la forme d'une loi, et dire ce que cette méthode ne donne pas.
:::

Les valeurs de ce chapitre sont exactes par définition (vitesse de la lumière, unité astronomique, année julienne, parsec) ou publiées par l'Agence spatiale européenne (ESA) et par la NASA ; les exemples inventés sont signalés comme fictifs.

:::definition id=def-facteur-conversion titre="Facteur de conversion"
Un facteur de conversion est un quotient de deux écritures de la même grandeur dans deux unités différentes, par exemple
$$\dfrac{1\,000 \text{ m}}{1 \text{ km}} \quad \text{ou} \quad \dfrac{1 \text{ h}}{3\,600 \text{ s}}.$$
Son numérateur et son dénominateur désignent la même grandeur : il vaut $1$.
:::

:::propriete id=prop-facteur-un titre="Multiplier par un facteur de conversion"
Multiplier une grandeur par un facteur de conversion ne change pas la grandeur : seuls le nombre et l'unité changent. On peut enchaîner autant de facteurs qu'il le faut.
:::

:::demonstration de=prop-facteur-un
**Idée.** Multiplier par $1$ ne change rien.

1. Un facteur de conversion s'écrit $\dfrac{A}{B}$, où $A$ et $B$ sont deux écritures de la même grandeur. Donc $A = B$ et $\dfrac{A}{B} = 1$.
2. Pour toute grandeur $G$, $G \times 1 = G$ : la grandeur ne change pas.
3. Une chaîne de facteurs est un produit de facteurs égaux à $1$ ; ce produit vaut $1$, et la grandeur ne change toujours pas.
4. Les unités se simplifient comme des lettres : une unité présente au numérateur et au dénominateur disparaît. On choisit donc le sens de chaque facteur pour faire disparaître l'unité de départ.
:::

:::methode titre="Convertir avec des facteurs égaux à 1"
1. Écris la grandeur avec son unité, sous forme de quotient : $72 \text{ km/h} = \dfrac{72 \text{ km}}{1 \text{ h}}$.
2. Multiplie par un facteur qui porte l'unité à faire disparaître à la place opposée : au dénominateur si elle est au numérateur, et inversement.
3. Barre les unités qui se simplifient ; il ne doit rester que l'unité voulue.
4. Calcule, puis contrôle le sens du résultat.
:::

:::exemple titre="De 72 km/h à 20 m/s"
Une voiture roule à $72$ km/h. Quelle est sa vitesse en m/s ?

--- solution ---

On écrit la vitesse comme un quotient, puis on fait disparaître les kilomètres et les heures :
$$\dfrac{72 \, \cancel{\text{km}}}{1 \, \cancel{\text{h}}} \times \dfrac{1\,000 \text{ m}}{1 \, \cancel{\text{km}}} \times \dfrac{1 \, \cancel{\text{h}}}{3\,600 \text{ s}} = \dfrac{72 \times 1\,000}{3\,600} \text{ m/s} = 20 \text{ m/s}.$$
Les deux facteurs ensemble reviennent à diviser par $\dfrac{3\,600}{1\,000} = 3{,}6$. Contrôle : $1$ m/s vaut $3{,}6$ km/h, c'est une unité de vitesse plus grande que le km/h ; le nombre de m/s est donc plus petit que le nombre de km/h.
:::

:::attention
Un facteur écrit à l'envers vaut aussi $1$, mais il ne fait disparaître aucune unité : $\dfrac{72 \text{ km}}{1 \text{ h}} \times \dfrac{1 \text{ km}}{1\,000 \text{ m}}$ donne des $\dfrac{\text{km}^2}{\text{h} \cdot \text{m}}$, une unité absurde. Si les unités ne se simplifient pas, retourne le facteur. Retiens aussi : $1$ m/s $= 3{,}6$ km/h ; des km/h aux m/s, on divise par $3{,}6$ ; des m/s aux km/h, on multiplie par $3{,}6$.
:::

:::point id=P1 type=nombre reponse="40" unite="m/s"
Convertis $144$ km/h en m/s.
:::

## Chaînes de conversions {#S2}

Une conversion passe souvent par plusieurs unités : des jours aux heures, puis aux minutes, puis aux secondes. On enchaîne alors les facteurs, chacun faisant disparaître une unité.

:::exemple titre="Une année-lumière en kilomètres"
L'année-lumière est la distance parcourue par la lumière dans le vide en une année julienne de $365{,}25$ jours. La vitesse de la lumière vaut exactement $299\,792\,458$ m/s. Calcule l'année-lumière en kilomètres.

--- solution ---

On convertit d'abord la durée en secondes, par une chaîne de trois facteurs :
$$365{,}25 \, \cancel{\text{j}} \times \dfrac{24 \, \cancel{\text{h}}}{1 \, \cancel{\text{j}}} \times \dfrac{60 \, \cancel{\text{min}}}{1 \, \cancel{\text{h}}} \times \dfrac{60 \text{ s}}{1 \, \cancel{\text{min}}} = 31\,557\,600 \text{ s}.$$
Puis la distance, en faisant disparaître les secondes et les mètres :
$$299\,792\,458 \, \dfrac{\cancel{\text{m}}}{\cancel{\text{s}}} \times 31\,557\,600 \, \cancel{\text{s}} \times \dfrac{1 \text{ km}}{1\,000 \, \cancel{\text{m}}} \approx 9{,}461 \times 10^{12} \text{ km}.$$
C'est près de dix mille milliards de kilomètres. Les deux données sont exactes, donc le résultat l'est aussi : $9\,460\,730\,472\,580{,}8$ km.
:::

:::propriete id=prop-facteur-puissance titre="Unité au carré ou au cube"
Si $1 \text{ A} = k \text{ B}$, alors $1 \text{ A}^2 = k^2 \text{ B}^2$ et $1 \text{ A}^3 = k^3 \text{ B}^3$ : pour une unité au carré ou au cube, le facteur de conversion s'élève à la même puissance. Ainsi, $1 \text{ m} = 100 \text{ cm}$ donne $1 \text{ m}^3 = 10^{6} \text{ cm}^3$.
:::

:::demonstration de=prop-facteur-puissance
**Idée.** Un mètre cube est un cube d'un mètre de côté, c'est-à-dire de $100$ cm de côté.

1. Une unité au cube est le produit de trois fois la même unité : $\text{A}^3 = \text{A} \times \text{A} \times \text{A}$.
2. On remplace chaque $\text{A}$ par $k \text{ B}$ : $(k \text{ B}) \times (k \text{ B}) \times (k \text{ B}) = k^3 \text{ B}^3$, car on peut regrouper les nombres et les unités dans un produit.
3. Même raisonnement pour un carré : $(k \text{ B})^2 = k^2 \text{ B}^2$.
4. Avec $k = 100$ : $1 \text{ m}^3 = 100^3 \text{ cm}^3 = 10^{6} \text{ cm}^3$ et $1 \text{ m}^2 = 10^{4} \text{ cm}^2$. Le facteur $\dfrac{10^{6} \text{ cm}^3}{1 \text{ m}^3}$ vaut donc $1$.
:::

:::exemple titre="Une masse volumique"
Exemple fictif. Un échantillon de roche a une masse volumique de $3$ g/cm³. Exprime-la en kg/m³.

--- solution ---

On fait disparaître les grammes, puis les centimètres cubes :
$$3 \, \dfrac{\cancel{\text{g}}}{\cancel{\text{cm}^3}} \times \dfrac{1 \text{ kg}}{1\,000 \, \cancel{\text{g}}} \times \dfrac{10^{6} \, \cancel{\text{cm}^3}}{1 \text{ m}^3} = \dfrac{3 \times 10^{6}}{10^{3}} \, \dfrac{\text{kg}}{\text{m}^3} = 3\,000 \, \dfrac{\text{kg}}{\text{m}^3}.$$
Oublier le cube donnerait le facteur $100$ au lieu de $10^{6}$, et un résultat $10\,000$ fois trop petit.
:::

:::exemple titre="Une journée de la Station spatiale"
D'après la fiche de l'Agence spatiale européenne, la Station spatiale internationale tourne autour de la Terre à une vitesse de $7{,}6$ à $7{,}7$ km/s, à une altitude de $370$ à $460$ km. Avec $7{,}7$ km/s, quelle est sa vitesse en km/h, et quelle distance parcourt-elle en un jour ?

--- solution ---

En km/h, on fait disparaître les secondes : $7{,}7 \, \dfrac{\text{km}}{\cancel{\text{s}}} \times \dfrac{3\,600 \, \cancel{\text{s}}}{1 \text{ h}} = 27\,720$ km/h. Avec $7{,}6$ km/s, on trouverait $27\,360$ km/h ; la fiche arrondit à environ $27\,500$ km/h.

En un jour : $7{,}7 \, \dfrac{\text{km}}{\cancel{\text{s}}} \times \dfrac{86\,400 \, \cancel{\text{s}}}{1 \text{ j}} = 665\,280$ km par jour. C'est environ $1{,}73$ fois la distance moyenne de la Terre à la Lune, $384\,400$ km.
:::

Dans un programme, les nombres n'ont pas d'unité : seul le nom de la variable peut la porter. Écrire l'unité dans le nom et nommer chaque facteur rend la chaîne de conversions lisible et facile à vérifier. Le premier chapitre du module racontait la perte de la sonde Mars Climate Orbiter : deux logiciels n'y parlaient pas des mêmes unités.

:::python
```python
vitesse_km_s = 7.7          # Station spatiale, borne haute de la fiche de l'ESA
S_PAR_H = 3_600             # secondes par heure
S_PAR_JOUR = 86_400         # secondes par jour
vitesse_km_h = vitesse_km_s * S_PAR_H
distance_km_par_jour = vitesse_km_s * S_PAR_JOUR
print(vitesse_km_h)
print(distance_km_par_jour)
print(round(distance_km_par_jour / 384_400, 2))   # en distances Terre-Lune
```
```sortie
27720.0
665280.0
1.73
```
:::

:::finance faits="spy_2025_moyenne_pct,spy_2025_nb_rendements,spy_2025_somme_rendements_pct,spy_var_2025_pct"
Un rendement est un taux par unité de temps : il se convertit comme une vitesse. Sur les 250 séances de bourse de 2025, le rendement journalier moyen du fonds indiciel SPY vaut 0,0727 % par séance. Avec le facteur $\dfrac{250 \text{ séances}}{1 \text{ an}}$, on obtient $0{,}0727 \times 250 \approx 18{,}2$ % par an ; la somme exacte des 250 rendements vaut 18,17 %. Pourtant, le cours a progressé de 17,72 % sur l'année : chaque rendement s'applique à un capital qui a déjà changé, les rendements se composent et ne s'additionnent pas exactement. De même, un taux de $0{,}5$ % par mois, exemple fictif, donne $6$ % par an si on l'additionne et $1{,}005^{12} - 1 \approx 6{,}17$ % avec les intérêts composés. Convertir un taux, c'est d'abord savoir s'il est simple ou composé. Ces chiffres décrivent l'année 2025 ; ils ne disent rien des rendements futurs.
:::

:::point id=P2 type=nombre reponse="2500" unite="kg/m³"
Convertis $2{,}5$ g/cm³ en kg/m³.
:::

## Unités de l'astronomie {#S3}

Le kilomètre est trop petit pour l'espace : la distance de la Terre au Soleil s'écrit avec neuf chiffres en kilomètres. Les astronomes utilisent trois unités plus grandes.

:::definition id=def-unites-astronomie titre="Unité astronomique, année-lumière, parsec"
- L'unité astronomique (ua) vaut exactement $149\,597\,870\,700$ m, par une résolution de l'Union astronomique internationale (UAI) de 2012. C'est environ la distance moyenne de la Terre au Soleil.
- L'année-lumière (al) est la distance parcourue par la lumière dans le vide en une année julienne de $365{,}25$ jours : $1$ al $= 9\,460\,730\,472\,580\,800$ m exactement.
- Le parsec (pc) est la distance à laquelle une unité astronomique est vue sous un angle d'une seconde d'arc, c'est-à-dire $\dfrac{1}{3\,600}$ de degré. Une résolution de l'UAI de 2015 précise qu'il vaut exactement $\dfrac{648\,000}{\pi}$ ua.
:::

Le parsec est présenté ici seulement : le facteur $\dfrac{648\,000}{\pi}$ vient de la mesure des angles en radians, et tu le retrouveras dans le module *Lumière et astronomie d'observation*, avec la parallaxe des étoiles.

:::propriete id=prop-conversions-astro titre="Conversions entre unités de l'astronomie"
$$1 \text{ al} \approx 63\,241 \text{ ua}, \qquad 1 \text{ pc} \approx 206\,265 \text{ ua} \approx 3{,}26 \text{ al} \approx 3{,}086 \times 10^{13} \text{ km}.$$
:::

:::demonstration de=prop-conversions-astro
**Idée.** Chaque conversion est un quotient de deux longueurs exprimées dans la même unité.

1. $\dfrac{1 \text{ al}}{1 \text{ ua}} = \dfrac{9\,460\,730\,472\,580\,800 \text{ m}}{149\,597\,870\,700 \text{ m}} \approx 63\,241{,}08$, donc $1$ al $\approx 63\,241$ ua.
2. $\dfrac{648\,000}{\pi} \approx 206\,264{,}8$, donc $1$ pc $\approx 206\,265$ ua.
3. $1 \text{ pc} \approx 206\,264{,}8 \, \cancel{\text{ua}} \times \dfrac{1 \text{ al}}{63\,241{,}08 \, \cancel{\text{ua}}} \approx 3{,}2616$ al.
4. En kilomètres : $206\,264{,}8 \times 149\,597\,870{,}7 \text{ km} \approx 3{,}0857 \times 10^{13}$ km.
:::

:::exemple titre="La Lune en secondes-lumière"
D'après la NASA, le demi-grand axe de l'orbite de la Lune, sa distance moyenne à la Terre, vaut $384\,400$ km. Combien de temps la lumière met-elle pour parcourir cette distance ?

--- solution ---

On convertit la vitesse de la lumière en km/s : $299\,792\,458 \, \dfrac{\cancel{\text{m}}}{\text{s}} \times \dfrac{1 \text{ km}}{1\,000 \, \cancel{\text{m}}} = 299\,792{,}458$ km/s.

La durée est la distance divisée par la vitesse : $t = \dfrac{384\,400 \text{ km}}{299\,792{,}458 \text{ km/s}} \approx 1{,}28$ s. La Lune est à un peu plus d'une seconde-lumière de la Terre.
:::

:::exemple titre="Une étoile à dix parsecs"
Exemple fictif. Un catalogue place une étoile à $10$ pc. Exprime cette distance en années-lumière, puis en kilomètres.

--- solution ---

$10 \, \cancel{\text{pc}} \times \dfrac{3{,}2616 \text{ al}}{1 \, \cancel{\text{pc}}} \approx 32{,}6$ al.

$10 \, \cancel{\text{pc}} \times \dfrac{3{,}0857 \times 10^{13} \text{ km}}{1 \, \cancel{\text{pc}}} \approx 3{,}086 \times 10^{14}$ km. La lumière de cette étoile a voyagé environ $32{,}6$ ans pour nous parvenir.
:::

:::attention
L'année-lumière est une distance, pas une durée : « à $4$ années-lumière » signifie que la lumière met $4$ ans à nous parvenir, pas qu'il faudrait $4$ ans pour y aller. Et le parsec est plus grand que l'année-lumière : $1$ pc $\approx 3{,}26$ al.
:::

:::point id=P3 type=nombre reponse="16.3" tolerance="0.05"
Exemple fictif. Une étoile est à $5$ pc du Soleil. À combien d'années-lumière est-elle ? Donne le résultat au dixième près.
:::

## Dimensions et homogénéité {#S4}

Une vitesse peut s'écrire en m/s, en km/h ou en ua par an : l'unité change, la nature de la grandeur reste. Cette nature s'appelle la dimension.

:::definition id=def-dimension titre="Dimension d'une grandeur"
La dimension d'une grandeur dit de quelles grandeurs de base elle est faite, quelle que soit l'unité choisie. En mécanique, trois dimensions de base suffisent : la longueur $\mathrm{L}$, la masse $\mathrm{M}$ et le temps $\mathrm{T}$. On écrit par exemple
$$\operatorname{dim}(v) = \mathrm{L}\,\mathrm{T}^{-1}, \qquad \operatorname{dim}(a) = \mathrm{L}\,\mathrm{T}^{-2}, \qquad \operatorname{dim}(F) = \mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-2}.$$
Un nombre pur, comme $2$ ou $\pi$, est sans dimension ; un angle en radians aussi.
:::

Les dimensions se calculent avec les règles des puissances. Une vitesse est une longueur divisée par une durée : $\mathrm{L}\,\mathrm{T}^{-1}$. Une accélération est une vitesse divisée par une durée : $\mathrm{L}\,\mathrm{T}^{-2}$. Une force est une masse multipliée par une accélération : $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-2}$. Une aire vaut $\mathrm{L}^{2}$, un volume $\mathrm{L}^{3}$, une masse volumique $\mathrm{M}\,\mathrm{L}^{-3}$.

:::definition id=def-homogeneite titre="Formule homogène"
Une égalité, une somme ou une différence est homogène quand tous ses termes ont la même dimension.
:::

:::propriete id=prop-homogeneite titre="Une loi physique est homogène"
Soit une égalité dont chaque membre est un produit de puissances de grandeurs, à un nombre pur près. Si elle reste vraie quelles que soient les unités choisies, ses deux membres ont la même dimension : elle est homogène. Autrement dit, une telle formule, si elle n'est pas homogène, ne peut pas être une loi physique : sa vérité dépendrait du choix des unités. Quand une loi contient une somme, chaque terme doit avoir la même dimension que les autres, sinon l'addition n'a pas de sens.
:::

:::demonstration de=prop-homogeneite
**Idée.** On change d'unité de longueur et on regarde ce que devient chaque membre.

1. Changeons l'unité de longueur de sorte que chaque longueur soit multipliée par un nombre $\lambda \neq 1$ : du kilomètre au mètre, $\lambda = 1\,000$. Une grandeur de dimension $\mathrm{L}^{p}$, multipliée éventuellement par des masses et des durées, voit alors son nombre multiplié par $\lambda^{p}$.
2. Si le membre de gauche contient $\mathrm{L}^{p}$ et le membre de droite $\mathrm{L}^{q}$ avec $p \neq q$, le changement multiplie le premier par $\lambda^{p}$ et le second par $\lambda^{q}$, deux nombres différents.
3. Une égalité entre deux nombres non nuls ne peut donc pas rester vraie après le changement : elle dépend de l'unité choisie. Exemple : une longueur $d = 1$ km et une durée $t = 1$ s vérifient « $d = t$ » en kilomètres et en secondes, mais plus en mètres, où $d = 1\,000$.
4. Le même raisonnement vaut pour les masses et pour les durées. Une égalité qui reste vraie dans toutes les unités a donc les mêmes exposants de $\mathrm{L}$, de $\mathrm{M}$ et de $\mathrm{T}$ dans ses deux membres : elle est homogène.
:::

:::exemple titre="Deux formules de chute"
Un objet lâché sans vitesse tombe d'une hauteur $d$ pendant une durée $t$ ; $g$ est l'accélération de la pesanteur. Laquelle de ces formules peut être juste : $d = g\,t$ ou $d = \dfrac{1}{2}\,g\,t^2$ ?

--- solution ---

$\operatorname{dim}(g\,t) = \mathrm{L}\,\mathrm{T}^{-2} \times \mathrm{T} = \mathrm{L}\,\mathrm{T}^{-1}$ : c'est une vitesse, pas une longueur. La première formule n'est pas homogène, elle est fausse.

$\operatorname{dim}\left(\dfrac{1}{2}\,g\,t^2\right) = \mathrm{L}\,\mathrm{T}^{-2} \times \mathrm{T}^{2} = \mathrm{L}$, car $\dfrac{1}{2}$ est sans dimension. La seconde est homogène : elle peut être juste, et c'est bien la loi de la chute sans frottement. Mais l'homogénéité ne prouve pas le facteur $\dfrac{1}{2}$ : $d = 2\,g\,t^2$ serait homogène aussi.
:::

:::attention
Homogène ne veut pas dire juste : un facteur sans dimension, comme $\dfrac{1}{2}$ ou $2\pi$, est invisible pour l'analyse des dimensions. En revanche, une formule non homogène est toujours fausse. Et on n'additionne jamais des grandeurs de dimensions différentes : $3$ m $+ 2$ s n'a pas de sens.
:::

:::point id=P4 type=nombre reponse="-2"
Une accélération a pour dimension $\mathrm{L}\,\mathrm{T}^{n}$. Que vaut $n$ ?
:::

## Deviner une loi par l'analyse dimensionnelle {#S5}

L'homogénéité sert aussi à deviner. Si l'on connaît les grandeurs dont dépend un phénomène, il n'y a souvent qu'une seule façon de les combiner pour obtenir la bonne dimension.

:::methode titre="Deviner la forme d'une loi"
1. Fais la liste des grandeurs dont le résultat peut dépendre.
2. Écris le résultat comme un produit de puissances de ces grandeurs, multiplié par une constante $k$ sans dimension.
3. Écris la dimension de chaque membre.
4. Égale les exposants de $\mathrm{M}$, de $\mathrm{L}$ et de $\mathrm{T}$ : tu obtiens un système d'équations.
5. Résous-le. La constante $k$ reste inconnue : elle vient d'un calcul complet ou d'une mesure.
:::

:::propriete id=prop-pendule titre="La période d'un pendule simple"
Un pendule simple est une petite masse $m$ suspendue à un fil de longueur $\ell$, qui oscille avec de petites amplitudes là où l'accélération de la pesanteur vaut $g$. On note $\tau$ (la lettre grecque tau) sa période, la durée d'un aller-retour. Si $\tau$ ne dépend que de $m$, $\ell$ et $g$, et s'écrit $\tau = k\,m^{a}\,\ell^{b}\,g^{c}$ avec $k$ sans dimension, alors
$$a = 0, \quad b = \dfrac{1}{2}, \quad c = -\dfrac{1}{2}, \qquad \text{donc} \qquad \tau = k \sqrt{\dfrac{\ell}{g}}.$$
La période ne dépend pas de la masse, et elle est proportionnelle à la racine carrée de la longueur.
:::

:::demonstration de=prop-pendule
**Idée.** On écrit que les deux membres ont la même dimension, puis on compare les exposants.

1. Dimensions des grandeurs : $\operatorname{dim}(\tau) = \mathrm{T}$, $\operatorname{dim}(m) = \mathrm{M}$, $\operatorname{dim}(\ell) = \mathrm{L}$, $\operatorname{dim}(g) = \mathrm{L}\,\mathrm{T}^{-2}$, et $k$ est sans dimension.
2. Dimension du membre de droite : $\mathrm{M}^{a}\,\mathrm{L}^{b}\,(\mathrm{L}\,\mathrm{T}^{-2})^{c} = \mathrm{M}^{a}\,\mathrm{L}^{b + c}\,\mathrm{T}^{-2c}$.
3. Elle doit être égale à $\mathrm{M}^{0}\,\mathrm{L}^{0}\,\mathrm{T}^{1}$. On égale les exposants : $a = 0$ pour $\mathrm{M}$, $b + c = 0$ pour $\mathrm{L}$, $-2c = 1$ pour $\mathrm{T}$.
4. On résout : $c = -\dfrac{1}{2}$, puis $b = -c = \dfrac{1}{2}$, et $a = 0$.
5. Donc $\tau = k\,\ell^{1/2}\,g^{-1/2} = k \sqrt{\dfrac{\ell}{g}}$. Comme $a = 0$, la masse n'intervient pas.
:::

Le calcul complet du mouvement, que tu feras en mécanique, donne $k = 2\pi$ pour de petites oscillations : $\tau = 2\pi \sqrt{\dfrac{\ell}{g}}$. L'analyse dimensionnelle ne pouvait pas trouver ce $2\pi$, mais elle a donné tout le reste sans aucune équation de mouvement. Conséquence : un pendule quatre fois plus long a une période $\sqrt{4} = 2$ fois plus longue.

:::exemple titre="La vitesse d'un objet qui tombe"
Un objet lâché sans vitesse tombe d'une hauteur $h$, sans frottement. On suppose que sa vitesse à l'arrivée ne dépend que de sa masse $m$, de $h$ et de $g$ : $v = k\,m^{a}\,h^{b}\,g^{c}$. Trouve $a$, $b$ et $c$.

--- solution ---

Dimensions : $\mathrm{L}\,\mathrm{T}^{-1} = \mathrm{M}^{a}\,\mathrm{L}^{b}\,(\mathrm{L}\,\mathrm{T}^{-2})^{c} = \mathrm{M}^{a}\,\mathrm{L}^{b + c}\,\mathrm{T}^{-2c}$.

On égale les exposants : $a = 0$ pour $\mathrm{M}$ ; $-2c = -1$ pour $\mathrm{T}$, donc $c = \dfrac{1}{2}$ ; $b + c = 1$ pour $\mathrm{L}$, donc $b = \dfrac{1}{2}$.

Donc $v = k \sqrt{g\,h}$ : quatre fois plus haut, deux fois plus vite à l'arrivée. Le calcul complet donne $k = \sqrt{2}$.
:::

:::attention
L'analyse dimensionnelle a trois limites. Elle ne donne jamais la constante $k$. Elle suppose la bonne liste de grandeurs : si l'on oublie une grandeur qui compte, le résultat est faux. Enfin, un rapport sans dimension peut intervenir sans qu'elle le voie : l'angle de départ $\theta_0$ du pendule, en radians, est sans dimension, et la vraie loi s'écrit $\tau = \sqrt{\dfrac{\ell}{g}} \times f(\theta_0)$, où la fonction $f$ vaut presque $2\pi$ pour les petits angles.
:::

:::point id=P5 type=nombre reponse="4"
Par combien faut-il multiplier la longueur d'un pendule simple pour doubler sa période ?
:::

## Ce qu'il faut retenir {#S6}

:::resume
- Un facteur de conversion vaut $1$ : multiplier par lui change le nombre et l'unité, pas la grandeur. On le place de sorte que l'unité à faire disparaître se simplifie.
- $1$ m/s $= 3{,}6$ km/h. Pour une unité au carré ou au cube, le facteur s'élève à la même puissance : $1 \text{ m}^3 = 10^{6} \text{ cm}^3$.
- $1$ ua $= 149\,597\,870\,700$ m ; $1$ al $\approx 9{,}461 \times 10^{12}$ km $\approx 63\,241$ ua ; $1$ pc $\approx 3{,}26$ al.
- Une grandeur mécanique a une dimension $\mathrm{M}^{a}\,\mathrm{L}^{b}\,\mathrm{T}^{c}$. Une loi physique est homogène ; homogène ne veut pas dire juste.
- L'analyse dimensionnelle donne la forme d'une loi, comme $\tau = k\sqrt{\dfrac{\ell}{g}}$ pour le pendule, mais jamais la constante sans dimension $k$.
:::

:::references
- [uai-2012-b2] couvre : la définition de l'unité astronomique, $149\,597\,870\,700$ m exactement ; version française.
- [uai-mesurer-univers] couvre : l'année julienne de $365{,}25$ jours et la définition de l'année-lumière ; en anglais.
- [uai-2015-b2] couvre : la valeur exacte du parsec, $\dfrac{648\,000}{\pi}$ ua ; en anglais.
- [bipm-constantes-si] couvre : la valeur exacte de la vitesse de la lumière dans le vide ; en anglais.
- [esa-fiche-iss] couvre : la vitesse et l'altitude de l'orbite de la Station spatiale internationale ; en anglais.
- [nasa-fiche-lune] couvre : le demi-grand axe de l'orbite de la Lune ; en anglais.
- [mit-8-01sc-pendule] couvre : le pendule en petites oscillations, où l'on retrouve la loi de ce chapitre et sa constante $2\pi$ ; en anglais, à lire après ce chapitre.
:::
