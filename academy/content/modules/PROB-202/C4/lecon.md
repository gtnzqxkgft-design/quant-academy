## Un chiffre sans marge {#S1}

:::presentation
Une moyenne, une variance ou un sondage ne valent rien sans une marge. Ce chapitre apprend à la calculer dans quatre cas : écart-type connu, écart-type estimé, variance, proportion. Il apprend aussi à dire ce que cette marge promet, et ce qu'elle ne promet pas.
:::

:::objectifs
- Construire un intervalle de confiance pour une moyenne, une variance ou une proportion.
- Choisir entre le nombre de la cloche et celui de Student.
- Expliquer ce que veut dire $95$ %.
- Prévoir combien de données il faut pour une marge voulue.
:::

Le fonds Aurélis et les sondages de ce chapitre sont fictifs.

:::propriete id=prop-connu titre="Moyenne, écart-type connu"
Pour $n$ mesures indépendantes de loi normale, d'écart-type connu $\sigma$, l'intervalle $\bar{X} \pm 1{,}96\,\frac{\sigma}{\sqrt{n}}$ contient la vraie moyenne avec une probabilité de $95$ %.
:::

:::demonstration de=prop-connu
$Z = \frac{\bar{X} - \mu}{\sigma/\sqrt{n}}$ suit une loi normale réduite : $P(-1{,}96 \leq Z \leq 1{,}96) = 0{,}95$. Or $-1{,}96 \leq Z \leq 1{,}96$ équivaut à $\bar{X} - 1{,}96\frac{\sigma}{\sqrt{n}} \leq \mu \leq \bar{X} + 1{,}96\frac{\sigma}{\sqrt{n}}$.
:::

:::point id=P1 type=nombre reponse="5.88"
Écart-type connu : $15$. Nombre de mesures : $25$. Quelle est la marge à $95$ % ?
:::

## Que veut dire 95 % ? {#S2}

:::attention
La probabilité de $95$ % porte sur l'intervalle, qui change d'un échantillon à l'autre. Une fois les nombres calculés, la vraie moyenne est dedans ou n'y est pas : on dit qu'on a « confiance à $95$ % » dans la méthode.
:::

La marge est proportionnelle à $\frac{1}{\sqrt{n}}$ : la diviser par $k$ demande $k^2$ fois plus de mesures.

## Quand la balance est inconnue {#S3}

:::propriete id=prop-student titre="Moyenne, écart-type estimé"
Si l'écart-type est estimé par $S$ sur $n$ mesures normales indépendantes, $\frac{\bar{X} - \mu}{S/\sqrt{n}}$ suit une loi de Student à $n - 1$ degrés de liberté. L'intervalle devient $\bar{X} \pm t\,\frac{S}{\sqrt{n}}$, où $t$ se lit dans la table de Student. Ce résultat est admis.
:::

Quelques valeurs de $t$ à $95$ % : $2{,}78$ pour $5$ mesures, $2{,}26$ pour $10$, $2{,}13$ pour $16$, $2{,}06$ pour $25$, $1{,}98$ pour $100$.

:::point id=P2 type=nombre reponse="4.26"
Seize mesures, écart-type estimé $8$, nombre de Student $2{,}13$. Quelle est la marge à $95$ % ?
:::

## La marge d'une variance {#S4}

:::definition id=def-khideux titre="Loi du khi-deux"
La somme des carrés de $k$ variables normales réduites indépendantes suit une loi du khi-deux à $k$ degrés de liberté. Son espérance est $k$. Pour $n$ mesures normales, $\frac{(n-1)S^2}{\sigma^2}$ suit un khi-deux à $n - 1$ degrés : les $n$ écarts à la moyenne ont une somme nulle, donc $n - 1$ seulement sont libres.
:::

:::propriete id=prop-variance titre="Intervalle pour une variance"
Si un khi-deux à $n - 1$ degrés est compris entre $a$ et $b$ avec une probabilité de $95$ %, alors $\left[\frac{(n-1)S^2}{b} ; \frac{(n-1)S^2}{a}\right]$ contient $\sigma^2$ avec la même probabilité.
:::

:::demonstration de=prop-variance
$a \leq \frac{(n-1)S^2}{\sigma^2} \leq b$. Tout est positif : on prend les inverses, ce qui change le sens des inégalités, puis on multiplie par $(n-1)S^2$.
:::

:::point id=P3 type=nombre reponse="15"
Six mesures donnent une variance corrigée de $3$. Que vaut $(n - 1)s^2$ ?
:::

## Sondages {#S5}

:::propriete id=prop-proportion titre="Intervalle pour une proportion"
Pour un grand échantillon tiré au hasard, l'intervalle $p \pm 1{,}96\sqrt{\frac{p(1-p)}{n}}$ contient la vraie proportion dans $95$ % des cas environ. Autour de $50$ %, la marge vaut à peu près $\frac{1}{\sqrt{n}}$.
:::

:::demonstration de=prop-proportion
Une proportion est une moyenne de zéros et de uns, de variance $p(1-p)$. Le théorème central limite donne la forme de cloche, et l'on remplace la vraie proportion par celle de l'échantillon. Pour $p = 0{,}5$ : $1{,}96 \times \frac{0{,}5}{\sqrt{n}} = \frac{0{,}98}{\sqrt{n}}$.
:::

:::point id=P4 type=nombre reponse="2.5"
Un sondage interroge $1\,600$ personnes. Avec l'astuce $\frac{1}{\sqrt{n}}$, quelle est la marge, en points de pourcentage ?
:::

:::attention
La marge ne mesure que le hasard du tirage. Elle ignore les personnes qui ne répondent pas, et les questions mal posées.
:::

## Comme un quant {#S6}

:::finance sans_donnees="fonds fictif, pour montrer le geste"
Un rendement moyen s'annonce avec sa marge. Avec un écart-type de $20$ % par an, il faut plus de soixante ans pour une marge de $5$ %. C'est la raison pour laquelle les quants cherchent des stratégies qui font beaucoup de petits paris, plutôt qu'un gros pari par an.
:::

:::resume
- Marge : $1{,}96$ erreur-type si l'écart-type est connu, nombre de Student sinon.
- $95$ % : la recette réussit $95$ fois sur $100$.
- Marge divisée par $2$ : $4$ fois plus de données.
- Variance : on divise $(n-1)s^2$ par les deux nombres du khi-deux.
- Sondage : environ $\frac{1}{\sqrt{n}}$, et seulement si les personnes sont tirées au hasard.
:::

:::references
- [mit-18-05] couvre : les intervalles de confiance et leur sens ; cours gratuit, en anglais.
- [bertsekas-tsitsiklis] couvre : l'estimation par intervalle ; en anglais.
:::
