## Retrouver ce qui s'est accumulé {#S1}

:::presentation
Dériver, c'est partir d'une quantité et trouver sa vitesse. Dans la vie, on a souvent l'inverse : un débit, un rythme de ventes, un taux de croissance, et l'on veut savoir combien il y a. Ce chapitre apprend à remonter. La méthode tient en trois verbes : **propose, dérive, corrige**. Elle retrouve le contenu d'une retenue d'eau, la hauteur d'une balle et la formule des intérêts continus.
:::

:::objectifs
- Dire si une fonction est une primitive d'une autre, sans l'avoir trouvée soi-même.
- Retrouver une quantité à partir de sa vitesse et d'une seule valeur connue.
- Connaître les primitives usuelles et remonter une somme terme par terme.
- Reconnaître trois formes cachées, et réparer le nombre qui manque.
- Savoir quand renoncer : un nombre se corrige, un $x$ manquant ne se corrige pas.
:::

La retenue d'eau, la neige, la balle, la dette et la cuve sont des exemples fictifs.

À l'heure $t$, une retenue reçoit $2t$ milliers de m³ par heure. Après $5$ heures, il n'en est pas entré $5 \times 10 = 50$ : le débit n'a valu $10$ qu'à la toute fin. Il en est entré $25$. La fonction $t^2$ donne ce résultat, et sa dérivée est $2t$ : ce n'est pas un hasard.

:::definition id=def-primitive titre="Primitive"
Soit $f$ une fonction définie sur un intervalle. Une fonction $F$ est **une primitive** de $f$ sur cet intervalle si $F'(x) = f(x)$ pour tout $x$ de l'intervalle.
:::

Si $f$ est une vitesse en milliers de m³ **par heure** et $x$ un temps en **heures**, $F$ est une quantité en milliers de m³.

Vérifier une primitive est toujours plus facile que la trouver. $\dfrac{x}{x+1}$ est une primitive de $\dfrac{1}{(x+1)^2}$ sur $]-1 \, ; +\infty[$ : la règle du quotient le montre en une ligne.

:::exemple titre="Propose, dérive, corrige"
Le débit vaut $2t^3$ milliers de m³ par heure. Combien est entré pendant les $2$ premières heures ?

--- solution ---

1. **Proposer.** Dériver fait perdre $1$ à l'exposant : on part de $t^4$.
2. **Dériver.** On trouve $4t^3$, deux fois trop.
3. **Corriger.** $\dfrac{t^4}{2}$ a pour dérivée $2t^3$, et vaut $0$ au départ.
4. En $2$ : $\dfrac{16}{2} = 8$ milliers de m³.
:::

$t^2$ n'est pas la seule fonction de dérivée $2t$ : il y a aussi $t^2 + 7$. Ajouter un nombre fait glisser la courbe vers le haut ou vers le bas, sans changer aucune pente.

:::propriete id=prop-constante titre="Toutes les primitives, à une constante près"
Si $F$ est une primitive de $f$ **sur un intervalle**, toutes les primitives de $f$ sur cet intervalle sont les fonctions $F + C$, où $C$ est un nombre. Une valeur imposée en un point fixe $C$.
:::

:::demonstration de=prop-constante
**Idée.** Regarder l'écart entre deux primitives, pas les primitives elles-mêmes.

1. $F + C$ convient : sa dérivée est $F' + 0 = f$.
2. Soit $H$ une autre primitive. Alors $(H - F)' = f - f = 0$ en tout point de l'intervalle.
3. Une fonction de dérivée nulle sur un **intervalle** y est constante (conséquence des accroissements finis). Donc $H - F = C$.
:::

:::attention
« Vaut $0$ en $0$ » ne veut pas dire « constante nulle ». La primitive de $e^x$ qui vaut $0$ en $0$ est $e^x - 1$. Écris $+ C$, puis remplace.
:::

:::point id=P1 type=nombre reponse="20"
$F$ a pour dérivée $4x - 1$, et $F(1) = 6$. Que vaut $F(3)$ ?
:::

## Les primitives à connaître {#S2}

La pente de $x^4$ est $4x^3$ : quatre fois trop, si l'on voulait $x^3$. On divise donc par $4$.

:::propriete id=prop-usuelles titre="Primitives usuelles"
Pour tout entier $n \geq 0$, une primitive de $x^n$ sur $\mathbb{R}$ est $\dfrac{x^{n+1}}{n+1}$. La même formule vaut sur $]0 \, ; +\infty[$ pour tout exposant $n \neq -1$, entier ou non. Une primitive de $e^x$ sur $\mathbb{R}$ est $e^x$. Une primitive de $\dfrac{1}{x}$ sur $]0 \, ; +\infty[$ est $\ln x$.
:::

:::demonstration de=prop-usuelles
**Idée.** On ne démontre pas une primitive : on la dérive.

1. La dérivée de $\dfrac{x^{n+1}}{n+1}$ est $\dfrac{(n+1)x^n}{n+1} = x^n$. La division par $n + 1$ exige $n \neq -1$.
2. La dérivée de $e^x$ est $e^x$, et celle de $\ln x$ est $\dfrac{1}{x}$ pour $x > 0$.
:::

Deux cas reviennent souvent : $\dfrac{1}{x^2} = x^{-2}$ donne $-\dfrac{1}{x}$, et $\sqrt{x} = x^{1/2}$ donne $\dfrac{2}{3} x \sqrt{x}$. Pour les $x$ négatifs, $\ln x$ n'existe pas. Sur $]-\infty \, ; 0[$, une primitive de $\dfrac{1}{x}$ est $\ln(-x)$ ; on résume parfois les deux cas par $\ln \lvert x \rvert$.

:::propriete id=prop-somme titre="Une somme se remonte terme par terme"
Si $F$ et $G$ sont des primitives de $f$ et de $g$ sur un intervalle, alors $F + G$ est une primitive de $f + g$, et $kF$ est une primitive de $kf$ pour tout nombre $k$.
:::

:::demonstration de=prop-somme
**Idée.** Les règles de dérivation, lues à l'envers.

1. $(F + G)' = F' + G' = f + g$.
2. $(kF)' = kF' = kf$, car $k$ est un nombre fixe.
:::

:::attention
Rien de tel pour un produit. Avec $x \times x$, le produit des primitives donne $\dfrac{x^2}{2} \times \dfrac{x^2}{2} = \dfrac{x^4}{4}$, dont la dérivée est $x^3$ et non $x^2$. On développe d'abord, quand c'est possible.
:::

En physique, on remonte deux fois. Une balle part vers le haut à $5$ m/s, d'une hauteur de $30$ m, avec une pesanteur arrondie à $10$ m/s² et sans frottement. L'accélération $-10$ donne la vitesse $5 - 10t$, puis la hauteur $30 + 5t - 5t^2$. Chaque remontée demande sa constante : la vitesse de départ, puis la hauteur de départ. La balle touche le sol au bout de $3$ secondes.

:::point id=P2 type=expression variables=x reponse="2*x^3 + 4/x - 6"
Donne la primitive de $6x^2 - \dfrac{4}{x^2}$ sur $]0 \, ; +\infty[$ qui vaut $0$ en $1$. Tape seulement l'expression.
:::

## Trois formes cachées {#S3}

$2x \, e^{x^2}$ est un produit, mais on connaît une fonction qui a cette dérivée : $e^{x^2}$. Le facteur $2x$ est la trace laissée par la dérivation du dedans.

:::propriete id=prop-formes titre="Les trois formes"
Soit $u$ une fonction dérivable sur un intervalle.

- Une primitive de $u' e^{u}$ est $e^{u}$.
- Une primitive de $u' u^n$ est $\dfrac{u^{n+1}}{n+1}$, pour $n \neq -1$ ; si $n$ n'est pas un entier positif, on se place là où $u > 0$.
- Une primitive de $\dfrac{u'}{u}$ est $\ln u$, si $u > 0$ sur l'intervalle.
:::

:::demonstration de=prop-formes
**Idée.** Dériver la réponse, sans oublier la vitesse du dedans.

1. $(e^{u})' = u' e^{u}$.
2. $\left(\dfrac{u^{n+1}}{n+1}\right)' = \dfrac{(n+1) u' u^n}{n+1} = u' u^n$.
3. $(\ln u)' = \dfrac{u'}{u}$, là où $u > 0$.
:::

La dérivation **multiplie** par la vitesse du dedans. La remontée **divise** donc par elle, à condition que ce soit un nombre.

:::exemple titre="Réparer le nombre qui manque"
Trouve la primitive de $x(x^2+1)^3$ qui vaut $0$ en $0$.

--- solution ---

1. $u = x^2 + 1$ a pour dérivée $2x$. Devant, il y a $x$ : seul un nombre manque.
2. On propose $(x^2+1)^4$. Sa dérivée est $4 \times 2x(x^2+1)^3 = 8x(x^2+1)^3$, huit fois trop.
3. $\dfrac{(x^2+1)^4}{8}$ a la bonne dérivée, et vaut $\dfrac{1}{8}$ en $0$. La réponse est $\dfrac{(x^2+1)^4 - 1}{8}$.
:::

:::attention
Un $x$ qui manque ne se répare pas. $\dfrac{1}{x^2+1}$ n'est pas $\dfrac{u'}{u}$ : diviser $\ln(x^2+1)$ par $2x$ donne un quotient, dont la dérivée a deux termes. Et $e^{x^2}$ a bien des primitives, mais aucune ne s'écrit avec les fonctions que tu connais (admis).
:::

Un ordinateur ne devine pas la primitive à ta place, mais il contrôle vite. Ici, on mesure la pente de $\dfrac{x^4}{4}$ en trois points, sur un tout petit pas.

:::python
```python
for x in [1, 2, 3]:
    avant = x**4 / 4
    apres = (x + 0.001)**4 / 4
    print(x, round((apres - avant) / 0.001, 1))
```
```sortie
1 1.0
2 8.0
3 27.0
```
:::

:::finance sans_donnees="exemple fictif : une dette de 5 000 € qui grandit de 4 % par an, à chaque instant"
Une dette $D$ grandit à chaque instant de $4$ % par an, sans remboursement : $\dfrac{D'(t)}{D(t)} = 0{,}04$. C'est la dérivée de $\ln D$. Donc $\ln D(t) = 0{,}04t + C$, avec $C = \ln 5\,000$, et $D(t) = 5\,000 \, e^{0{,}04t}$. Au bout de $10$ ans, on doit environ $7\,459$ €. L'exponentielle des intérêts continus vient d'une primitive.
:::

:::point id=P3 type=expression variables=x reponse="ln(e^x + 2) - ln(3)"
Donne la primitive de $\dfrac{e^x}{e^x + 2}$ sur $\mathbb{R}$ qui vaut $0$ en $0$. Tape seulement l'expression.
:::

## Choisir, ajuster, contrôler {#S4}

Devant une fonction, choisis le dedans le plus voyant, dérive-le, et cherche cette dérivée dans le reste.

- $(x^2+3)^2$ : la dérivée $2x$ n'est nulle part. On développe, puis on remonte terme par terme.
- $\dfrac{x}{x^2+5}$ : le haut est la moitié de la dérivée du bas. C'est $\dfrac{1}{2} \ln(x^2+5)$.
- $\dfrac{e^{\sqrt{x}}}{\sqrt{x}}$ : $\sqrt{x}$ a pour dérivée $\dfrac{1}{2\sqrt{x}}$. C'est $2e^{\sqrt{x}}$.
- $x^2 \sqrt{x^3+1}$ : une puissance $\dfrac{1}{2}$ et sa trace. C'est $\dfrac{2}{9}(x^3+1)^{3/2}$.

Certaines fonctions simples résistent encore, comme $\ln x$, $x e^x$ ou $\dfrac{1}{x(x+1)}$ : elles demandent d'autres outils, plus loin dans ce module.

Retour à la retenue. Elle contient $200$ milliers de m³ à minuit et gagne $12t - t^2$ milliers de m³ par heure. Donc $V(t) = 200 + 6t^2 - \dfrac{t^3}{3}$. À $9$ h, $V(9) = 443$ ; à $10$ h, $V(10) \approx 466{,}7$. Si elle déborde à $450$, l'équipe de $10$ h arrive trop tard.

:::attention
Deux réponses différentes peuvent être justes. Sur $]-1 \, ; +\infty[$, $\dfrac{x}{x+1}$ et $-\dfrac{1}{x+1}$ sont deux primitives de $\dfrac{1}{(x+1)^2}$ : leur écart vaut $1$ partout. Pour comparer ta réponse à un corrigé, dérive-la ou soustrais les deux.
:::

Une vitesse donne ce qui est **entré**. Pour savoir ce qu'il **y a**, il faut le stock de départ : c'est la constante.

:::point id=P4 type=expression variables=x reponse="((x^3 + 1)^5 - 1)/15"
Donne la primitive de $x^2(x^3+1)^4$ qui vaut $0$ en $0$. Tape seulement l'expression.
:::

## Comme un quant {#S5}

**Étudier l'écart.** Deux primitives différentes d'une même fonction, sur un intervalle, ne se croisent jamais : leur écart est constant, et il n'est pas nul.

**Séparer pour voir.** $\dfrac{\ln x}{x} = \dfrac{1}{x} \times \ln x$ est de la forme $u' u$ : une primitive est $\dfrac{(\ln x)^2}{2}$. Quand le logarithme est en bas, $\dfrac{1}{x \ln x} = \dfrac{1/x}{\ln x}$ est de la forme $\dfrac{u'}{u}$ : sur $]1 \, ; +\infty[$, une primitive est $\ln(\ln x)$.

**Diviser par la taille.** Si $f > 0$ et $f' = 3f$, alors $\dfrac{f'}{f} = 3$ est la dérivée de $\ln f$. Avec $f(0) = 2$, on obtient $f(t) = 2e^{3t}$.

**Ajouter et retirer.** $\dfrac{1}{1+e^x} = 1 - \dfrac{e^x}{1+e^x}$ : une primitive est $x - \ln(1+e^x)$.

:::resume
- $F$ est une primitive de $f$ sur un intervalle si $F' = f$. Vérifier, c'est dériver.
- Sur un intervalle, toutes les primitives sont $F + C$. Une valeur connue donne $C$.
- $x^n$ donne $\dfrac{x^{n+1}}{n+1}$, sauf pour $n = -1$ : $\dfrac{1}{x}$ donne $\ln x$, pour $x > 0$.
- Une somme se remonte terme par terme. Un produit, non.
- $u' e^u$ donne $e^u$ ; $u' u^n$ donne $\dfrac{u^{n+1}}{n+1}$ ; $\dfrac{u'}{u}$ donne $\ln u$, là où $u > 0$.
- Un nombre qui manque se répare en divisant. Un $x$ qui manque, non.
:::

:::references
- [mit-18-01] couvre : primitives et changement de variable élémentaire, en vidéo ; en anglais.
- [openstax-finance] couvre : intérêts composés et intérêts continus ; en anglais.
:::
