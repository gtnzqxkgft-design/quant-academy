## Compter sous une courbe {#S1}

:::presentation
Deux personnes comptent la même énergie avec les mêmes relevés, et trouvent $310$ et $370$. Aucune ne s'est trompée. Ce chapitre part de cette dispute : tu apprends à encadrer une quantité qu'on ne peut pas mesurer d'un coup, puis à promettre une précision **avant** de faire le calcul. En resserrant l'encadrement, un seul nombre survit : l'intégrale. Tu sauras ensuite la calculer avec un dessin, la découper, et la borner en dix secondes.
:::

:::objectifs
- Calculer une somme à gauche et une somme à droite, et dire laquelle est la borne du bas.
- Trouver le nombre de tranches qui garantit une erreur donnée.
- Lire $\int_a^b f(x)\,\mathrm{d}x$ comme la limite de ces sommes, et prouver que $\int_0^3 x^2\,\mathrm{d}x = 9$.
- Distinguer aire signée et aire totale.
- Utiliser la relation de Chasles, la linéarité et l'inégalité de la moyenne.
:::

Le four, l'artisane, son fournisseur d'électricité, le drone, le wagonnet et le compte bancaire sont des exemples fictifs.

Un four qui reste à $30$ kW pendant $2$ h, puis à $55$ kW pendant $3$ h, consomme $30 \times 2 + 55 \times 3 = 225$ kWh. Un kilowattheure (kWh) est l'énergie d'un appareil d'un kilowatt pendant une heure. Sur un graphique, chaque réglage est un rectangle : la hauteur est une puissance, la largeur une durée, l'**aire** une énergie. L'unité de l'aire est celle de la hauteur multipliée par celle de la largeur.

La vraie cuisson, elle, ne fait pas de paliers : la puissance grimpe sans cesse. On la relève de temps en temps et l'on fait comme si elle était constante entre deux relevés. Reste à choisir laquelle : celle du début, ou celle de la fin ?

:::definition id=def-sommes titre="Somme à gauche, somme à droite"
On coupe l'intervalle $[a \, ; b]$ en $n$ tranches de même largeur $\dfrac{b - a}{n}$. La **somme à gauche** $G_n$ est la somme des aires des $n$ rectangles qui ont pour hauteur la valeur de $f$ au bord gauche de leur tranche. La **somme à droite** $D_n$ prend la valeur au bord droit. On les appelle aussi **sommes de Riemann**.
:::

:::exemple titre="Deux comptes pour la même cuisson"
La puissance monte pendant $6$ h. Relevés toutes les $2$ h : $20$, $50$, $70$ puis $80$ kW. Encadre l'énergie consommée.

--- solution ---

1. Il y a quatre relevés, donc trois tranches de $2$ h.
2. Somme à gauche : $2 \times (20 + 50 + 70) = 280$ kWh. Chaque tranche est comptée à son niveau le plus bas : c'est trop peu.
3. Somme à droite : $2 \times (50 + 70 + 80) = 400$ kWh. Chaque tranche est comptée à son niveau le plus haut : c'est trop.
4. L'énergie est entre $280$ et $400$ kWh.
:::

:::attention
« À gauche » ne veut pas dire « trop petit ». Si la fonction descend, le bord gauche est le plus haut de la tranche : $G_n$ devient la borne du haut. Autre piège : avec $n$ tranches, il y a $n + 1$ relevés, mais chaque somme n'en emploie que $n$.
:::

:::point id=P1 type=nombre reponse="130" unite="kWh"
Exemple fictif. La puissance d'un four monte sans redescendre. Relevés toutes les $2$ h : $12$, $18$, $22$ puis $25$ kW. Que vaut la somme à **droite**, en kWh ?
:::

## Deux bords, un écart {#S2}

Avec des tranches de $2$ h, l'écart entre les deux comptes est de $120$ kWh. Avec des tranches d'une heure, il tombe à $60$. Et avec douze tranches, dont personne n'a les relevés ? Ce sera $30$, à coup sûr.

:::propriete id=prop-ecart titre="Un écart connu d'avance"
Si $f$ est croissante sur $[a \, ; b]$, l'aire sous la courbe est entre $G_n$ et $D_n$, et
$$D_n - G_n = \dfrac{(b - a)\,(f(b) - f(a))}{n}.$$
Si $f$ est décroissante, les rôles s'échangent : l'aire est entre $D_n$ et $G_n$, et l'écart vaut $G_n - D_n$.
:::

:::demonstration de=prop-ecart
**Idée.** Les deux sommes emploient presque les mêmes relevés. On soustrait : seuls les deux bouts restent.

1. Dans une tranche où $f$ monte, la valeur au bord gauche est la plus petite, celle au bord droit la plus grande. L'aire de la tranche est entre les deux rectangles. En additionnant, l'aire totale est entre $G_n$ et $D_n$.
2. Avec trois tranches et des relevés $r_0$, $r_1$, $r_2$, $r_3$ : $(r_1 + r_2 + r_3) - (r_0 + r_1 + r_2) = r_3 - r_0$.
3. Avec $n$ tranches, tous les relevés du milieu s'annulent de la même façon : il reste $f(b) - f(a)$.
4. On multiplie par la largeur $\dfrac{b - a}{n}$.
:::

:::exemple titre="Combien de tranches pour un kilowattheure ?"
La puissance monte de $20$ à $80$ kW en $6$ h. Combien de tranches égales garantissent un écart d'au plus $1$ kWh ?

--- solution ---

1. L'écart vaut $\dfrac{6 \times (80 - 20)}{n} = \dfrac{360}{n}$.
2. $\dfrac{360}{n} \leq 1$ équivaut à $n \geq 360$.
3. Il faut $360$ tranches : un relevé par minute. La forme de la courbe n'a servi à rien, seulement son sens.
:::

:::attention
Si la fonction monte puis redescend, l'écart entre $G_n$ et $D_n$ ne garantit plus rien. Pour $f(x) = x(4 - x)$ sur $[0 \, ; 4]$, une seule tranche donne $G_1 = D_1 = 0$, alors que l'aire dépasse $10$. La parade : couper là où la fonction change de sens, encadrer chaque morceau, puis additionner les écarts.
:::

:::exemple titre="Couper au sommet"
La puissance monte de $20$ à $80$ kW en $4$ h, puis descend à $30$ kW en $3$ h. On la relève toutes les $6$ minutes. Quel écart reste-t-il ?

--- solution ---

1. La largeur est de $0{,}1$ h.
2. Montée : $0{,}1 \times (80 - 20) = 6$ kWh. La borne du bas est la somme à gauche.
3. Descente : $0{,}1 \times (80 - 30) = 5$ kWh. La borne du bas est la somme à droite.
4. En tout, l'écart entre les deux bornes est de $11$ kWh.
:::

Un drone sous-marin qui compte son trajet avec sa dernière vitesse lue fait une somme à droite. Si sa vitesse augmente, il se croit toujours plus loin qu'il n'est. Diviser le pas par deux divise l'erreur par deux.

:::point id=P2 type=nombre reponse="2"
Une fonction croissante passe de $3$ à $11$ sur un intervalle de longueur $5$. Avec $20$ tranches égales, quel est l'écart entre $D_n$ et $G_n$ ?
:::

## De plus en plus fin {#S3}

Prenons $f(x) = x^2$ sur $[0 \, ; 3]$ : on connaît chaque hauteur, plus besoin de relevés. Avec trois tranches, $G_3 = 0 + 1 + 4 = 5$ et $D_3 = 1 + 4 + 9 = 14$. Laissons une machine continuer.

:::python
```python
for n in [3, 30, 300]:
    largeur = 3 / n
    gauche = 0
    droite = 0
    for k in range(n):
        gauche = gauche + largeur * (k * largeur)**2
        droite = droite + largeur * ((k + 1) * largeur)**2
    print(n, round(gauche, 3), round(droite, 3))
```
```sortie
3 5.0 14.0
30 8.555 9.455
300 8.955 9.045
```
:::

:::definition id=def-integrale titre="Intégrale d'une fonction continue"
Si $f$ est continue sur $[a \, ; b]$, les sommes $G_n$ et $D_n$ ont la même limite quand $n$ tend vers $+\infty$ : c'est **admis**. Cette limite est l'**intégrale** de $f$ entre $a$ et $b$. On la note
$$\int_a^b f(x)\,\mathrm{d}x.$$
Quand $f$ est positive, c'est l'aire sous la courbe. Son unité est celle de $f$ multipliée par celle de $x$.
:::

Le signe $\int$ est un S étiré, l'initiale de « somme ». $f(x)$ est une hauteur, $\mathrm{d}x$ rappelle la largeur d'une tranche très fine. La lettre $x$ ne sert qu'à parcourir l'intervalle : $\int_0^3 x^2\,\mathrm{d}x$ et $\int_0^3 t^2\,\mathrm{d}t$ sont le même nombre.

:::attention
L'aire de chaque rectangle tend vers $0$, mais il y en a de plus en plus : leur somme ne tend pas vers $0$. On additionne d'abord, on passe à la limite ensuite.
:::

Pour prouver que la limite est $9$, il faut savoir additionner des carrés.

:::propriete id=prop-somme-carres titre="Somme des premiers carrés"
Pour tout entier $n \geq 1$ : $1^2 + 2^2 + \dots + n^2 = \dfrac{n(n+1)(2n+1)}{6}$.
:::

:::demonstration de=prop-somme-carres
**Idée.** Écrire une somme où presque tout se barre, comme pour l'écart entre les deux comptes.

1. $(k + 1)^3 - k^3 = 3k^2 + 3k + 1$.
2. On additionne ces égalités pour $k = 1$, puis $2$, jusqu'à $n$. À gauche, tout s'annule sauf les bouts : $(n + 1)^3 - 1$.
3. À droite, en notant $S$ la somme des carrés et avec $1 + 2 + \dots + n = \dfrac{n(n+1)}{2}$ : $3S + \dfrac{3n(n+1)}{2} + n$.
4. $(n + 1)^3 - 1 - n = (n + 1)\left((n + 1)^2 - 1\right) = n(n + 1)(n + 2)$.
5. Donc $3S = n(n+1)\left(n + 2 - \dfrac{3}{2}\right) = \dfrac{n(n+1)(2n+1)}{2}$, et l'on divise par $3$.
:::

:::propriete id=prop-carre titre="L'aire sous la courbe du carré"
Pour tout $b > 0$ : $\int_0^b x^2\,\mathrm{d}x = \dfrac{b^3}{3}$. C'est le tiers du rectangle de côtés $b$ et $b^2$.
:::

:::demonstration de=prop-carre
**Idée.** Écrire la somme à droite avec la seule lettre $n$, puis enfermer l'aire. On le fait pour $b = 3$ ; pour un autre $b$, on remplace $27 = 3^3$ par $b^3$.

1. Chaque tranche a pour largeur $\dfrac{3}{n}$. Le bord droit de la tranche numéro $k$ est en $\dfrac{3k}{n}$, sa hauteur est $\dfrac{9k^2}{n^2}$.
2. $D_n = \dfrac{27}{n^3}\left(1^2 + 2^2 + \dots + n^2\right) = \dfrac{27}{n^3} \times \dfrac{n(n+1)(2n+1)}{6} = \dfrac{9(n+1)(2n+1)}{2n^2}$.
3. Le haut se comporte comme $18n^2$ : $D_n$ tend vers $9$.
4. La fonction est croissante sur $[0 \, ; 3]$ et $D_n - G_n = \dfrac{3 \times 9}{n} = \dfrac{27}{n}$ tend vers $0$ : $G_n$ tend aussi vers $9$.
5. L'aire est entre $G_n$ et $D_n$ pour tout $n$ : elle vaut $9$.
:::

Avec $27$ millions de tranches, l'écart descend à un millionième. Un programme qui additionne $10$ millions de rectangles par seconde y met moins de trois secondes : les machines calculent très souvent les intégrales de cette façon.

:::point id=P3 type=expression forme=limite reponse="8/3"
Pour une fonction $f$ continue sur $[0 \, ; 2]$, la somme à droite avec $n$ tranches vaut $D_n = \dfrac{4(n+1)(2n+1)}{3n^2}$. Que vaut $\int_0^2 f(x)\,\mathrm{d}x$ ?
:::

Refaire cette preuve pour chaque fonction serait long. Il existe un raccourci, et le prochain chapitre dit pourquoi il marche.

## Sous l'axe, et les règles {#S4}

Un wagonnet passe devant un repère à $4$ m/s et attaque une montée. Sa vitesse vaut $4 - t$ après $t$ secondes. Il s'arrête à $4$ s, puis redescend. La hauteur des rectangles devient négative : ils comptent en moins.

:::definition id=def-signee titre="Aire signée, aire totale"
L'intégrale $\int_a^b f(x)\,\mathrm{d}x$ est une **aire signée** : l'aire au-dessus de l'axe, moins l'aire au-dessous. L'**aire totale** entre la courbe et l'axe compte les deux en positif.
:::

:::exemple titre="Où est-il, combien a-t-il roulé ?"
La vitesse du wagonnet vaut $4 - t$, en m/s, de $t = 0$ à $t = 10$ s. Trouve sa position finale et la distance parcourue.

--- solution ---

1. De $0$ à $4$ s : un triangle au-dessus de l'axe, $\dfrac{4 \times 4}{2} = 8$ m.
2. De $4$ à $10$ s : un triangle au-dessous, $\dfrac{6 \times 6}{2} = 18$ m.
3. Position : $8 - 18 = -10$ m. Il est de l'autre côté du repère.
4. Distance parcourue : $8 + 18 = 26$ m.
:::

:::attention
Une intégrale nulle ne veut pas dire une fonction nulle. À $8$ s, le wagonnet est revenu devant le repère, mais il a roulé $16$ m.
:::

:::finance sans_donnees="exemple fictif : compte, soldes, taux et durées inventés"
Une banque ne facture un découvert que sur la partie sous l'axe. Un compte est à $+3\,000$ € pendant $5$ jours, à $-2\,000$ € pendant $6$ jours, puis à $-500$ € pendant $10$ jours. Sous l'axe : $2\,000 \times 6 + 500 \times 10 = 17\,000$ euros × jours. À $9$ % par an, avec une année de $360$ jours, les intérêts sont $17\,000 \times \dfrac{0{,}09}{360} = 4{,}25$ €. Les cinq premiers jours n'effacent rien.
:::

:::propriete id=prop-regles titre="Trois règles de calcul"
$f$ et $g$ sont continues, $k$ est un nombre.
1. **Relation de Chasles** : $\int_a^b f(x)\,\mathrm{d}x + \int_b^c f(x)\,\mathrm{d}x = \int_a^c f(x)\,\mathrm{d}x$.
2. **Linéarité** : $\int_a^b \left(k f(x) + g(x)\right)\mathrm{d}x = k\int_a^b f(x)\,\mathrm{d}x + \int_a^b g(x)\,\mathrm{d}x$.
3. **Convention** : $\int_b^a f(x)\,\mathrm{d}x = -\int_a^b f(x)\,\mathrm{d}x$, et $\int_a^a f(x)\,\mathrm{d}x = 0$.
:::

:::demonstration de=prop-regles
**Idée.** Vérifier la règle sur les rectangles, puis passer à la limite.

1. Linéarité : dans chaque tranche, la hauteur $k f(x) + g(x)$ donne $k$ fois le rectangle de $f$, plus celui de $g$. En additionnant : somme à gauche de $kf + g$ égale $k$ fois celle de $f$, plus celle de $g$. À la limite, les intégrales suivent la même égalité.
2. Chasles, pour $a < b < c$ : si $b$ tombe sur un bord de tranche, les tranches avant $b$ et celles après $b$ se rangent bout à bout, et les sommes s'additionnent.
3. C'est possible avec autant de tranches qu'on veut dès que $b$ partage $[a \, ; c]$ dans un rapport de deux entiers. Pour les autres $b$, on **admet** le résultat. La convention sur les bornes l'étend à tous les ordres.
4. La troisième règle est une convention : elle se choisit, elle ne se prouve pas. Sans elle, Chasles tomberait en panne dès que $b$ sort de $[a \, ; c]$.
:::

:::attention
On sépare une somme, pas un produit. $\int_0^3 x \times x\,\mathrm{d}x = 9$, alors que $\int_0^3 x\,\mathrm{d}x \times \int_0^3 x\,\mathrm{d}x = 4{,}5 \times 4{,}5 = 20{,}25$.
:::

:::propriete id=prop-moyenne titre="Inégalité de la moyenne"
Si $a < b$, si $f$ est continue et si $m \leq f(x) \leq M$ sur $[a \, ; b]$, alors
$$m(b - a) \leq \int_a^b f(x)\,\mathrm{d}x \leq M(b - a).$$
En particulier, une fonction positive a une intégrale positive.
:::

:::demonstration de=prop-moyenne
**Idée.** L'encadrement est vrai pour chaque rectangle, donc pour leur somme, donc à la limite.

1. Chaque hauteur de $G_n$ est entre $m$ et $M$, et chaque largeur vaut $\dfrac{b - a}{n}$.
2. En additionnant les $n$ rectangles : $m(b - a) \leq G_n \leq M(b - a)$.
3. $G_n$ tend vers l'intégrale. Les inégalités larges passent à la limite.
4. Avec $m = 0$, on obtient que l'intégrale d'une fonction positive est positive ou nulle.
:::

Conséquence utile : si $f \leq g$ sur $[a \, ; b]$, alors $\int_a^b f(x)\,\mathrm{d}x \leq \int_a^b g(x)\,\mathrm{d}x$, car $g - f$ est positive. Et si $a > b$, tout s'inverse : ces inégalités demandent des bornes dans l'ordre.

:::point id=P4 type=nombre reponse="6"
Une courbe est au-dessus de l'axe sur $[0 \, ; 3]$, avec une aire de $10$, puis au-dessous sur $[3 \, ; 5]$, avec une aire de $4$. Que vaut $\int_0^5 f(x)\,\mathrm{d}x$ ?
:::

## Comme un quant {#S5}

Quatre façons de répondre à une question d'intégrale sans la calculer.

**Annoncer le milieu.** Entre $G_n$ et $D_n$, la vérité est au pire à la moitié de l'écart du milieu. Pour $1$ kWh d'erreur, $180$ tranches suffisent au lieu de $360$.

**Chercher une symétrie.** Dans $\int_{-3}^{3} \left(x^5 e^{x^2} + 2\right)\mathrm{d}x$, le premier terme change de signe avec $x$ : les deux moitiés se compensent. Il reste un rectangle de hauteur $2$ et de largeur $6$ : $12$.

**Reconnaître une somme de rectangles.** $\dfrac{1^2 + 2^2 + \dots + n^2}{n^3}$ est la somme à droite de $x^2$ sur $[0 \, ; 1]$. Sa limite est donc l'aire : $\dfrac{1}{3}$.

**Comparer une somme et une aire.** Sur $[n \, ; n + 1]$, $\dfrac{1}{x}$ est entre $\dfrac{1}{n+1}$ et $\dfrac{1}{n}$, donc $\dfrac{1}{n+1} \leq \int_n^{n+1} \dfrac{1}{x}\,\mathrm{d}x \leq \dfrac{1}{n}$. En additionnant, $1 + \dfrac{1}{2} + \dots + \dfrac{1}{n}$ dépasse l'aire sous $\dfrac{1}{x}$ de $1$ à $n + 1$.

:::resume
- $G_n$ prend la hauteur au bord gauche de chaque tranche, $D_n$ au bord droit. Largeur fois hauteur, puis on additionne.
- Fonction croissante : l'aire est entre $G_n$ et $D_n$. Décroissante : entre $D_n$ et $G_n$.
- Écart : longueur de l'intervalle, fois montée totale, divisé par $n$. Si la fonction change de sens, couper d'abord.
- $\int_a^b f(x)\,\mathrm{d}x$ est la limite commune des deux sommes. $\int_0^b x^2\,\mathrm{d}x = \dfrac{b^3}{3}$.
- L'intégrale est une aire signée : elle compte en moins ce qui est sous l'axe.
- Chasles et linéarité, oui. Produit des intégrales, non.
- Si $m \leq f \leq M$ et $a < b$ : $m(b - a) \leq \int_a^b f(x)\,\mathrm{d}x \leq M(b - a)$.
:::

:::references
- [mit-18-01] couvre : les sommes de Riemann, la définition de l'intégrale et ses propriétés, en vidéo ; en anglais.
:::
