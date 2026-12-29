## Deux hasards différents {#S1}

:::presentation
Une équation différentielle dit où va un système. On y ajoute un mouvement brownien, et l'on obtient une équation différentielle stochastique. Deux d'entre elles servent partout en finance : le brownien géométrique pour les actions, et le processus rappelé d'Ornstein-Uhlenbeck pour les taux et les écarts entre cours. Tu vas les résoudre, puis les simuler.
:::

:::objectifs
- Lire la dérive et le hasard dans une équation.
- Résoudre le brownien géométrique et donner sa moyenne.
- Calculer un retour vers la moyenne, une demi-vie, un écart-type à long terme.
- Simuler une trajectoire, par Euler ou par la formule exacte.
- Choisir un modèle, et dire ce qu'il ne voit pas.
:::

:::definition id=def-eds titre="Équation différentielle stochastique"
$\mathrm{d}X_t = m(X_t)\,\mathrm{d}t + s(X_t)\,\mathrm{d}W_t$ veut dire : $X_t = X_0 + \int_0^t m(X_u)\,\mathrm{d}u + \int_0^t s(X_u)\,\mathrm{d}W_u$. Le premier morceau est la dérive, le second est une intégrale d'Itô.
:::

Si $m$ et $s$ ne varient pas trop vite, il existe une solution et une seule (résultat admis).

:::point id=P1 type=nombre reponse="1" unite="€"
Un cours de 200 € a une dérive de 5 % par an. Quelle est sa variation moyenne en un dixième d'année ?
:::

## Le brownien géométrique {#S2}

:::propriete id=prop-gbm titre="Solution et moyenne"
La solution de $\mathrm{d}S = m S\,\mathrm{d}t + \sigma S\,\mathrm{d}W$ est $S_t = S_0\,e^{(m - \sigma^2/2)t + \sigma W_t}$. Sa moyenne est $S_0\,e^{mt}$.
:::

:::demonstration de=prop-gbm
Au chapitre 4, la formule d'Itô a donné $\mathrm{d}(\ln S) = \left(m - \frac{\sigma^2}{2}\right)\mathrm{d}t + \sigma\,\mathrm{d}W$. Les coefficients sont constants : on additionne, et $\ln S_t = \ln S_0 + \left(m - \frac{\sigma^2}{2}\right)t + \sigma W_t$. On prend l'exponentielle. Pour la moyenne, $e^{\sigma W_t}$ a pour moyenne $e^{\sigma^2t/2}$, ce qui compense exactement le terme $-\frac{\sigma^2}{2}t$.
:::

:::point id=P2 type=nombre reponse="0.06"
Un cours a une dérive de 0,06 par an et une volatilité de 0,2. À quel rythme grandit sa **moyenne** ?
:::

## Un rappel {#S3}

:::definition id=def-ou titre="Processus d'Ornstein-Uhlenbeck"
$\mathrm{d}X = k\,(b - X)\,\mathrm{d}t + \sigma\,\mathrm{d}W$, avec $k > 0$. La valeur de rappel est $b$, la force est $k$.
:::

:::point id=P3 type=nombre reponse="3.5"
Un taux est rappelé vers 2. Il est à 5. Quelle est sa valeur moyenne après une demi-vie ?
:::

## À long terme {#S4}

:::propriete id=prop-ou titre="Moyenne, demi-vie et variance"
$X_t$ a pour moyenne $b + (X_0 - b)\,e^{-kt}$ et pour variance $\frac{\sigma^2}{2k}\left(1 - e^{-2kt}\right)$. La demi-vie est $\frac{\ln 2}{k}$. À long terme, la variance tend vers $\frac{\sigma^2}{2k}$.
:::

:::demonstration de=prop-ou
Posons $Y_t = e^{kt}(X_t - b)$. La fonction est affine en $X$, donc il n'y a pas de terme en plus : $\mathrm{d}Y = k e^{kt}(X - b)\,\mathrm{d}t + e^{kt}\,\mathrm{d}X = \sigma e^{kt}\,\mathrm{d}W$. On additionne : $X_t = b + (X_0 - b)e^{-kt} + \sigma\int_0^t e^{-k(t-u)}\,\mathrm{d}W_u$. L'intégrale d'Itô est de moyenne nulle. Par l'isométrie, sa variance vaut $\sigma^2\int_0^t e^{-2k(t-u)}\,\mathrm{d}u = \frac{\sigma^2}{2k}\left(1 - e^{-2kt}\right)$.
:::

## Simuler {#S5}

:::propriete id=met-euler titre="Méthode d'Euler, avec du hasard"
On choisit un pas $h$, et l'on tire $Z$ d'une loi normale de moyenne 0 et d'écart-type 1. Puis $X_{n+1} = X_n + m(X_n)\,h + s(X_n)\sqrt{h}\,Z$.
:::

Quand on connaît la solution, on simule sans erreur. Pour le brownien géométrique, $S_{t+h} = S_t\,e^{(m - \sigma^2/2)h + \sigma\sqrt{h}\,Z}$, même si $h$ est grand.

:::point id=P4 type=nombre reponse="0.1"
On simule un brownien avec un pas de 0,01. Par quel nombre multiplie-t-on un tirage d'écart-type 1 ?
:::

## Choisir {#S6}

:::propriete id=prop-limites titre="Ce que ces modèles ne voient pas"
Le brownien géométrique suppose une volatilité constante et des rendements normaux, sans saut. Les vrais cours ont des périodes agitées et des chutes brutales. Le modèle sous-estime donc les pertes extrêmes.
:::

:::point id=P5 type=nombre reponse="0" forme=probabilite
Dans le modèle du brownien géométrique, quelle est la probabilité que le cours devienne négatif ?
:::

## Comme un quant {#S7}

:::exemple titre="Simuler un an de cours, sur un exemple fictif"
Un cours part de 100 €, avec une dérive de 5 % et une volatilité de 20 %. On tire trois nombres : −1, 0 et 1,5.

--- solution ---

1. **Dérive du logarithme** : $0{,}05 - 0{,}02 = 0{,}03$.
2. **Exposants** : $-0{,}17$, puis $0{,}03$, puis $0{,}33$.
3. **Cours** : environ 84 €, 103 € et 139 €.
4. **Moyenne des trois** : environ 109 €. La vraie moyenne est $100\,e^{0{,}05} \approx 105$ €.
5. **Limite** : avec trois tirages, on est loin. Avec dix mille, l'erreur serait d'environ 0,20 €.
:::

**Ton tour.** Ouvre Python, et remplace la liste `Z` du programme `gbm` par `[random.gauss(0, 1) for _ in range(250)]`, avec un pas de 1/250. Lance-le cinq fois. Les cinq années se ressemblent-elles ?

## Récapitulatif {#S8}

:::resume
- Une équation, deux morceaux : dérive et hasard.
- Brownien géométrique : positif, moyenne au rythme de la dérive.
- Processus rappelé : l'écart fond, la variance se stabilise.
- Euler : la dérive avec la durée, le hasard avec sa racine.
- Limite : krachs et périodes agitées sont absents.
:::

:::references
- [mit-18-s096] couvre : les équations différentielles stochastiques, le brownien géométrique et le processus d'Ornstein-Uhlenbeck ; en anglais.
:::
