## Une seule plage {#S1}

:::presentation
Certaines lois sont trop compliquées pour être calculées. On les remplace alors par une loi simple, la plus proche possible. Il faut dire ce que « proche » veut dire, savoir calculer cet écart, et connaître le défaut que ce choix entraîne.
:::

:::objectifs
- Calculer une divergence de Kullback-Leibler entre deux lois simples.
- Montrer qu'elle n'est jamais négative.
- Relier la borne, la vérité et l'écart.
- Choisir la meilleure approximation dans une famille, et dire ce qu'elle rate.
:::

## L'écart entre deux lois {#S2}

:::definition id=def-kl titre="Divergence de Kullback-Leibler"
Pour deux lois q et p sur les mêmes résultats, KL(q‖p) est la moyenne, sous q, de $\ln\frac{q}{p}$ :

$$\sum_z q(z) \ln\frac{q(z)}{p(z)}$$

q tire, p est ce que l'on croit. Un résultat que q ne tire jamais compte pour 0. Un résultat que q tire et que p exclut rend l'écart infini. Avec le logarithme népérien, l'unité s'appelle le nat.

Pour des lois continues, comme les lois normales, q et p sont des densités, et la somme devient une intégrale :

$$\int q(x) \ln\frac{q(x)}{p(x)}\,dx$$
:::

:::propriete id=prop-positif titre="Jamais négative"
KL(q‖p) est positif ou nul. Il est nul seulement si q et p sont la même loi.
:::

:::demonstration de=prop-positif
On additionne seulement sur les $z$ où $q(z) > 0$ : les autres comptent pour 0. Si $p(z) = 0$ pour l'un d'eux, l'écart est infini, donc positif. Sinon, on utilise $\ln t \le t - 1$, vrai pour tout $t > 0$, avec égalité seulement en $t = 1$. On prend $t = p(z)/q(z)$, on multiplie par $q(z)$ et on additionne :

$$\sum_{q(z) > 0} q(z)\ln\frac{p(z)}{q(z)} \le \sum_{q(z) > 0} p(z) - \sum_{q(z) > 0} q(z) \le 1 - 1 = 0$$

La somme des $p(z)$ vaut au plus 1, car il peut manquer des résultats que q ne tire jamais. Le membre de gauche est l'opposé de KL(q‖p), donc KL(q‖p) $\ge 0$.

Pour l'égalité, il faut $p(z) = q(z)$ partout où $q(z) > 0$. Ces $p(z)$ ont alors un total de 1 : p ne donne rien ailleurs, et les deux lois sont les mêmes.

Pour des densités, la preuve est la même avec des intégrales. L'égalité demande alors $p(x) = q(x)$ presque partout, c'est-à-dire sauf sur un ensemble de longueur nulle : c'est encore la même loi.
:::

:::attention
Ce n'est pas une distance : l'ordre compte. Avec q = (1 ; 0) et p = (0,98 ; 0,02), KL(q‖p) vaut environ 0,02, et KL(p‖q) est infini.
:::

:::point id=P1 type=nombre reponse="0.15"
q donne 0,5 à chacun des deux résultats. Les logarithmes de q/p valent, arrondis, 0,7 et −0,4. Calcule KL(q‖p) avec ces arrondis.
:::

## L'écart entre deux cloches {#S3}

Une cloche est une loi continue : on utilise donc la version avec l'intégrale. Elle se lit toujours comme une moyenne sous q.

:::propriete id=prop-cloche titre="Écart à la cloche standard"
Soit q une loi normale de moyenne $m$ et de variance $s^2$, et p la loi normale de moyenne 0 et de variance 1. Alors KL(q‖p) vaut

$$\frac{m^2 + s^2 - 1 - \ln s^2}{2}$$
:::

:::demonstration de=prop-cloche
À une même constante près, $\ln q(x) = -\ln s - \frac{(x-m)^2}{2s^2}$ et $\ln p(x) = -\frac{x^2}{2}$. On prend les moyennes sous q. Celle de $(x-m)^2$ est $s^2$, donc la moyenne de $\ln q$ donne $-\ln s - \frac12$. Celle de $x^2$ est $m^2 + s^2$, donc la moyenne de $-\ln p$ donne $\frac{m^2+s^2}{2}$. On additionne, avec $\ln s = \frac12 \ln s^2$.
:::

L'écart est nul seulement pour $m = 0$ et $s^2 = 1$.

Un cas réel : dans le modèle de diffusion de 2020, la donnée entièrement bruitée est comparée à une cloche standard. L'écart est d'environ 0,00001 bit par dimension, c'est-à-dire par coordonnée. Le bit est l'unité obtenue avec le logarithme en base 2 : il vaut $\ln 2 \approx 0{,}69$ nat. Pour l'écart total, on multiplie par le nombre de coordonnées : environ 0,01 bit pour mille coordonnées. Partir d'un tirage standard coûte donc très peu.

:::methode titre="Deux cloches quelconques"
1. Change d'unité pour que la seconde cloche devienne standard. L'écart ne change pas.
2. Le décalage au carré devient $\frac{(m_1 - m_2)^2}{v_2}$, et la variance devient $\frac{v_1}{v_2}$.
3. Applique la formule ci-dessus.
:::

:::point id=P2 type=nombre reponse="8"
Une cloche a pour moyenne 4 et pour variance 1. Quel est son écart à la cloche standard ?
:::

## Une borne sous la vérité {#S4}

On observe $x$, une cause $z$ est cachée. Calculer $p(x)$ demande d'additionner toutes les valeurs de $z$ : avec 30 interrupteurs cachés, environ un milliard de termes. Sans $p(x)$, la loi de $z$ sachant $x$ reste inconnue elle aussi.

:::propriete id=prop-borne titre="Vérité = borne + écart"
Pour toute loi $q(z)$, la borne est la moyenne sous q de $\ln\frac{p(x,z)}{q(z)}$. Elle vérifie

$$\ln p(x) = \text{borne} + \text{écart}$$

où l'écart est la divergence de q à la loi de $z$ sachant $x$, q étant la loi qui tire.
:::

:::demonstration de=prop-borne
On écrit $p(x,z) = p(x)\,p(z \mid x)$. Alors $\ln\frac{p(x,z)}{q(z)} = \ln p(x) + \ln\frac{p(z \mid x)}{q(z)}$. On prend la moyenne sous q. Le premier morceau ne dépend pas de $z$ : il reste $\ln p(x)$. Le second a pour moyenne l'opposé de l'écart. L'écart n'est jamais négatif, donc la borne reste sous $\ln p(x)$.
:::

Quand on règle q, $\ln p(x)$ ne bouge pas. Monter la borne revient donc exactement à réduire l'écart, sans jamais le calculer. En anglais, cette borne s'appelle ELBO, pour *evidence lower bound* : borne inférieure de l'évidence, l'évidence étant ici $\ln p(x)$.

:::attention
Une borne plus haute ne désigne pas forcément le meilleur modèle. Un modèle A de borne −60 et d'écart 5 est à −55. Un modèle B de borne −57 et d'écart 1 est à −56.
:::

:::point id=P3 type=nombre reponse="-3.5"
Le logarithme de p(x) vaut −3. L'écart entre q et la loi de z sachant x vaut 0,5. Combien vaut la borne ?
:::

## La meilleure d'une famille {#S5}

On choisit une famille de lois simples, puis le meilleur réglage. Le résultat dépend du sens de la divergence. Prends deux bosses très éloignées, et une seule cloche q.

- KL(q‖p) punit q quand il tire là où p est vide : q se pose sur une bosse et oublie l'autre.
- KL(p‖q) punit q quand il oublie un endroit où p tire : q s'étale sur les deux, vide compris.

:::propriete id=prop-moments titre="KL(p‖q) copie la moyenne et la variance"
Parmi toutes les cloches q, celle qui minimise KL(p‖q) a la moyenne et la variance de p.
:::

:::demonstration de=prop-moments
Seule la moyenne sous p de $-\ln q$ dépend de q. À une constante près, elle vaut $\ln s + \frac{M}{2s^2}$, où $M$ est la moyenne sous p de $(x-m)^2$. Quel que soit $s$, il faut $M$ le plus petit possible : c'est le cas quand $m$ est la moyenne de p, et $M$ est alors la variance de p.

La dérivée par rapport à $s$ est $\frac1s - \frac{M}{s^3} = \frac{s^2 - M}{s^3}$. Elle est négative quand $s^2 < M$ et positive quand $s^2 > M$. La quantité descend, puis remonte : $s^2 = M$ donne son unique minimum.
:::

La borne, elle, utilise KL(q‖p), où p est la loi de $z$ sachant $x$. C'est le sens que l'on sait réduire sans connaître $p(x)$ : cet écart est égal à une constante inconnue, $\ln p(x)$, moins la borne, et la borne se calcule. Son défaut se voit sur un cas simple.

:::propriete id=prop-etroit titre="Trop étroite"
Deux grandeurs normales, de variance 1 et de corrélation $\rho$, avec $-1 < \rho < 1$, sont approchées par deux cloches indépendantes. Minimiser KL(q‖p) donne à chacune la bonne moyenne, mais la variance $1 - \rho^2$.
:::

:::demonstration de=prop-etroit
On place l'origine au centre de p. L'inverse de sa matrice de covariance a pour diagonale $\frac{1}{1-\rho^2}$, et $\frac{-\rho}{1-\rho^2}$ en dehors. Sa densité vérifie donc

$$\ln p(x_1, x_2) = -\ln(2\pi) - \frac12\ln(1-\rho^2) - \frac{x_1^2 - 2\rho x_1 x_2 + x_2^2}{2(1-\rho^2)}$$

Soit q, avec des moyennes $m_1$, $m_2$ et des variances $v_1$, $v_2$. Sous q, la moyenne de $x_1^2$ est $v_1 + m_1^2$, celle de $x_2^2$ est $v_2 + m_2^2$. Les deux cloches sont indépendantes, donc celle de $x_1 x_2$ est $m_1 m_2$. La moyenne de $\ln q$ est $-\ln(2\pi) - \frac12\ln v_1 - \frac12\ln v_2 - 1$.

On soustrait. L'écart est la somme de deux morceaux. Le premier ne dépend que des variances :

$$\frac12\left(\frac{v_1 + v_2}{1-\rho^2} - 2 + \ln(1-\rho^2) - \ln v_1 - \ln v_2\right)$$

Le second ne dépend que des centres :

$$\frac{m_1^2 - 2\rho m_1 m_2 + m_2^2}{2(1-\rho^2)} = \frac{(m_1 - \rho m_2)^2 + (1-\rho^2)\,m_2^2}{2(1-\rho^2)}$$

Ce second morceau est positif, et nul seulement si $m_1 = m_2 = 0$ : le meilleur q est centré comme p.

Pour le premier, la dérivée par rapport à $v_1$ est $\frac12\left(\frac{1}{1-\rho^2} - \frac{1}{v_1}\right)$. Elle est négative quand $v_1 < 1-\rho^2$ et positive quand $v_1 > 1-\rho^2$ : le minimum est unique, en $v_1 = 1-\rho^2$. De même pour $v_2$.
:::

Avec $\rho = 0{,}8$, on trouve 0,36 au lieu de 1. L'écart restant vaut $-\frac12\ln 0{,}36 \approx 0{,}51$ : aucun réglage de cette famille ne fait mieux.

:::attention
Ici, il n'y a qu'un seul maximum de la borne. Ce n'est pas le cas en général. Avec deux bosses éloignées de poids inégaux, une cloche partie près de la plus petite peut y rester : la borne ne monte plus, alors qu'un autre réglage ferait mieux. On essaie donc plusieurs départs, et on garde la borne la plus haute.
:::

Une revue de 2017 (Blei, Kucukelbir et McAuliffe) confirme que ces approximations sous-estiment en général la variance. Elle nuance aussi : les prédictions n'en souffrent pas forcément. La comparaison de précision avec les méthodes par tirages restait ouverte à cette date.

:::point id=P4 type=nombre reponse="5"
Deux bosses de même poids sont centrées en −2 et 2, chacune de variance 1. Quelle est la variance de la cloche qui minimise KL(p‖q) ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Notre borne est montée, on met en service ? »"
Une équipe estime un risque avec une loi approchée. La borne ne monte plus. Elle veut publier les marges.

--- solution ---

Trois questions pour raisonner. Avec d'autres départs, la borne s'arrête-t-elle plus haut ? La famille permet-elle à des grandeurs liées de rester liées ? Que valent les marges sur un cas dont on connaît la réponse ?

Comment le dire en deux phrases : « La borne s'est arrêtée à un maximum, peut-être seulement local, et même la meilleure loi de la famille peut être loin de la vraie. Avant de publier les marges, je relance depuis plusieurs départs et je compte combien de fois la vraie valeur y tombe, car cette méthode les rend souvent trop étroites. »
:::

## Récapitulatif {#S7}

:::resume
- KL(q‖p) n'est jamais négative, et l'ordre compte.
- Entre une cloche et la cloche standard : $\frac{m^2 + s^2 - 1 - \ln s^2}{2}$.
- Vérité = borne + écart.
- Une borne arrêtée est à un maximum, peut-être local.
- La meilleure loi de la famille peut rester loin de la vraie.
- KL(q‖p) serre et oublie. KL(p‖q) couvre et déborde.
:::

:::references
- [blei-2017] couvre : l'inférence variationnelle, sa tendance à sous-estimer la variance, et les nuances sur ce défaut. En anglais.
- [ho-2020] couvre : l'article du modèle de diffusion de 2020, où l'écart final est donné en bits par dimension. En anglais.
- [ddpm-arizona-2024] couvre : l'écart d'environ 0,00001 entre la donnée entièrement bruitée et la cloche standard. En anglais.
:::
