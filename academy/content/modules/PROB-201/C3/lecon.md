## Faut-il jeter les vieux serveurs ? {#S1}

:::presentation
Quarante serveurs ont trois ans. Faut-il les remplacer ? La réponse dépend d'une histoire : s'usent-ils, ou non ? Une loi de probabilité est le résumé d'une histoire. Ce chapitre en raconte quatre, celles qu'on rencontre partout, et montre comment choisir, calculer, puis se méfier.
:::

:::objectifs
- Calculer avec la loi uniforme, et dire ce qui est uniforme.
- Calculer une attente avec la loi exponentielle, et utiliser l'absence de mémoire.
- Lire la moyenne et l'écart-type d'une loi normale, centrer et réduire.
- Calculer avec un prix log-normal, sans confondre médiane et moyenne.
- Choisir une loi à partir d'une situation, et dire ce qu'elle rate.
:::

Dans l'exemple du chapitre, les serveurs ne s'usent pas : seules des surtensions les détruisent, une fois tous les cinq ans en moyenne. La probabilité de panne dans l'année est alors $1 - e^{-0{,}2} \approx 18{,}1$ %, pour un serveur neuf comme pour un vieux. Remplacer n'évite aucune panne.

## Premier pari : sans préférence {#S2}

:::definition id=def-uniforme titre="Loi uniforme"
$X$ suit la **loi uniforme** sur $[a \,; b]$ si sa densité vaut $\frac{1}{b - a}$ entre $a$ et $b$, et $0$ ailleurs. Alors
$$E(X) = \frac{a + b}{2} \qquad\text{et}\qquad V(X) = \frac{(b - a)^2}{12}.$$
:::

Une probabilité est une longueur divisée par une longueur, à condition de ne garder que la partie qui tombe entre $a$ et $b$.

:::attention
« Je ne sais rien, donc c'est uniforme » est un piège. Si la vitesse est uniforme entre $100$ et $200$, la durée du trajet ne l'est pas. Il faut dire **quelle** grandeur est sans préférence.
:::

:::point id=P1 type=nombre reponse="0.25" forme=probabilite
Un contrôle a lieu à un instant uniforme entre $14$ h et $16$ h. Quelle est la probabilité qu'il ait lieu avant $14$ h $30$ ?
:::

## Deuxième pari : attendre {#S3}

:::definition id=def-exponentielle titre="Loi exponentielle"
$T$ suit la **loi exponentielle** de paramètre $\lambda > 0$ si $P(T > t) = e^{-\lambda t}$ pour tout $t \geq 0$. Sa densité est $\lambda e^{-\lambda t}$ pour $t \geq 0$, et $0$ avant.
:::

**D'où vient cette formule ?** Des événements arrivent au hasard, à un rythme constant de $\lambda$ par unité de temps. On coupe la durée $t$ en $n$ tranches. Chacune est vide avec une probabilité d'environ $1 - \frac{\lambda t}{n}$, indépendamment des autres. Toutes sont vides avec la probabilité $\left(1 - \frac{\lambda t}{n}\right)^n$, qui tend vers $e^{-\lambda t}$.

:::propriete id=prop-moments-exp titre="Moyenne et écart-type"
Si $T$ suit la loi exponentielle de paramètre $\lambda$, alors $E(T) = \frac{1}{\lambda}$ et $\sigma = \frac{1}{\lambda}$.
:::

:::demonstration de=prop-moments-exp
$E(T) = \int_0^{+\infty} P(T > t)\,\mathrm{d}t = \int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t = \frac{1}{\lambda}$. Par parties, $E(T^2) = \int_0^{+\infty} 2t\,e^{-\lambda t}\,\mathrm{d}t = \frac{2}{\lambda}E(T) = \frac{2}{\lambda^2}$. Donc $V(T) = \frac{2}{\lambda^2} - \frac{1}{\lambda^2} = \frac{1}{\lambda^2}$.
:::

:::exemple titre="L'instant du milieu"
Une attente dure $10$ ms en moyenne. Quelle est sa médiane ?

--- solution ---

1. $\lambda = 0{,}1$ par ms, et on cherche $t$ tel que $e^{-0{,}1t} = 0{,}5$.
2. $t = 10\ln 2 \approx 6{,}93$ ms.
3. La médiane est sous la moyenne : quelques longues attentes tirent la moyenne vers le haut.
:::

:::point id=P2 type=nombre reponse="0.717" tolerance="0.005" forme=probabilite
Des messages arrivent au hasard, un toutes les $6$ minutes en moyenne. Quelle est la probabilité de n'en recevoir aucun pendant $2$ minutes ? Au millième.
:::

:::propriete id=prop-sans-memoire titre="Sans mémoire"
Si $T$ suit une loi exponentielle, alors $P(T > s + t \mid T > s) = P(T > t)$ pour tous $s, t \geq 0$.
:::

:::demonstration de=prop-sans-memoire
Dépasser $s + t$, c'est aussi dépasser $s$. Donc $P(T > s + t \mid T > s) = \frac{P(T > s + t)}{P(T > s)} = \frac{e^{-\lambda(s + t)}}{e^{-\lambda s}} = e^{-\lambda t} = P(T > t)$.
:::

:::attention
Cette propriété décrit des pannes **sans usure**. Pour une durée de vie uniforme entre $0$ et $10$ ans, le risque annuel passe de $10$ % la première année à $\frac17 \approx 14$ % après trois ans.
:::

:::point id=P5 type=nombre reponse="0.607" tolerance="0.005" forme=probabilite
La durée de vie d'une ampoule suit la loi exponentielle, de moyenne $2$ ans. Elle éclaire depuis $5$ ans. Quelle est la probabilité qu'elle tienne encore $1$ an ? Au millième.
:::

## Troisième pari : mille petites causes {#S4}

:::definition id=def-normale titre="Loi normale"
$X$ suit la **loi normale** $\mathcal{N}(\mu \,; \sigma^2)$, avec $\sigma > 0$, si sa densité est
$$f(x) = \frac{1}{\sigma\sqrt{2\pi}}\,e^{-\frac{(x - \mu)^2}{2\sigma^2}}.$$
Alors $E(X) = \mu$ et $V(X) = \sigma^2$. La loi $\mathcal{N}(0 \,; 1)$ est dite **centrée réduite**, et sa répartition se note $\Phi$.
:::

**L'aire vaut $1$.** On sait que $\int_{-\infty}^{+\infty} e^{-u^2}\,\mathrm{d}u = \sqrt{\pi}$. Avec $x = \sqrt{2}\,u$, on obtient $\int_{-\infty}^{+\infty} e^{-x^2/2}\,\mathrm{d}x = \sqrt{2\pi}$. Avec $y = \mu + \sigma x$, l'aire est encore multipliée par $\sigma$ : on divise donc par $\sigma\sqrt{2\pi}$.

**La variance de $Z$ vaut $1$.** La moyenne est nulle par symétrie. Par parties, $\int_{-\infty}^{+\infty} x \times x\,e^{-x^2/2}\,\mathrm{d}x = \int_{-\infty}^{+\infty} e^{-x^2/2}\,\mathrm{d}x = \sqrt{2\pi}$.

À moins de un, deux, trois écarts-types de la moyenne, on trouve $68{,}3$ %, $95{,}4$ % et $99{,}7$ % des cas.

:::propriete id=prop-centrer titre="Centrer et réduire"
Si $X$ suit $\mathcal{N}(\mu \,; \sigma^2)$, alors $Z = \frac{X - \mu}{\sigma}$ suit $\mathcal{N}(0 \,; 1)$. Donc $P(X \leq x) = \Phi\left(\frac{x - \mu}{\sigma}\right)$. De plus, $\Phi(-z) = 1 - \Phi(z)$.
:::

:::demonstration de=prop-centrer
$P(Z \leq z) = P(X \leq \mu + \sigma z) = \int_{-\infty}^{\mu + \sigma z} f(x)\,\mathrm{d}x$. On pose $x = \mu + \sigma u$ : il reste $\frac{1}{\sqrt{2\pi}}\int_{-\infty}^{z} e^{-u^2/2}\,\mathrm{d}u = \Phi(z)$. La courbe est symétrique autour de $0$, donc l'aire à gauche de $-z$ est l'aire à droite de $z$.
:::

:::exemple titre="Perdre plus de 4 % en une semaine"
La variation d'un titre suit $\mathcal{N}(0{,}5 \,; 3^2)$, en %. Quelle est la probabilité de perdre plus de $4$ % ? Quelle perte n'est dépassée qu'une semaine sur cent ?

--- solution ---

1. $z = \frac{-4 - 0{,}5}{3} = -1{,}5$, et $\Phi(-1{,}5) = 1 - \Phi(1{,}5) \approx 6{,}7$ %.
2. À l'envers : $\Phi(-2{,}33) \approx 0{,}01$, donc $0{,}5 - 2{,}33 \times 3 \approx -6{,}5$ %.
:::

:::attention
Le second nombre de $\mathcal{N}(0{,}5 \,; 3^2)$ est la **variance**. Python demande l'**écart-type** : `NormalDist(0.5, 3)`.
:::

:::point id=P3 type=nombre reponse="0.159" tolerance="0.005" forme=probabilite
La masse d'un sachet suit la loi $\mathcal{N}(250 \,; 16)$, en grammes. Quelle est la probabilité qu'il pèse moins de $246$ g ? On donne $\Phi(1) \approx 0{,}841$.
:::

:::point id=P6 type=nombre reponse="26"
$X$ suit la loi $\mathcal{N}(20 \,; 9)$. Quel seuil n'est dépassé que dans $2{,}3$ % des cas environ ?
:::

## Quatrième pari : un prix ne descend pas sous zéro {#S5}

:::definition id=def-log-normale titre="Loi log-normale"
$S$ suit une **loi log-normale** si $S = s_0\,e^X$, avec $s_0 > 0$ et $X$ de loi normale. Le nombre $X = \ln\frac{S}{s_0}$ est le **rendement logarithmique**. Pour $s > 0$ : $P(S \leq s) = P\left(X \leq \ln\frac{s}{s_0}\right)$.
:::

:::exemple titre="Perdre plus de 20 % en un an"
$S = 100\,e^X$, avec $X$ de loi $\mathcal{N}(0 \,; 0{,}2^2)$. Calculer $P(S < 80)$.

--- solution ---

1. $S < 80$ veut dire $X < \ln 0{,}8 \approx -0{,}223$.
2. $z = \frac{-0{,}223}{0{,}2} \approx -1{,}12$, donc $P(S < 80) \approx 0{,}13$.
:::

:::propriete id=prop-moyenne-log titre="Médiane et moyenne"
Si $S = s_0\,e^{\sigma Z}$ avec $Z$ de loi $\mathcal{N}(0 \,; 1)$ et $\sigma > 0$, la médiane de $S$ est $s_0$, et sa moyenne est $s_0\,e^{\sigma^2/2}$.
:::

:::demonstration de=prop-moyenne-log
$S < s_0$ équivaut à $Z < 0$, de probabilité $\frac12$. Pour la moyenne, on complète le carré : $\sigma z - \frac{z^2}{2} = \frac{\sigma^2}{2} - \frac{(z - \sigma)^2}{2}$. Donc $E(e^{\sigma Z}) = e^{\sigma^2/2} \times \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{+\infty} e^{-(z - \sigma)^2/2}\,\mathrm{d}z = e^{\sigma^2/2}$, car la dernière aire est celle de $\mathcal{N}(\sigma \,; 1)$.
:::

La moyenne est toujours au-dessus de la médiane. Pour $\sigma = 1$, elle vaut $1{,}65$ fois la médiane, et seulement $31$ % des cas la dépassent.

:::point id=P4 type=nombre reponse="62.76" tolerance="0.005"
Un titre vaudra $S = 60\,e^{0{,}3Z}$, avec $Z$ de loi $\mathcal{N}(0 \,; 1)$. Quel est son prix moyen, en €, au centime ?
:::

## Choisir, et se méfier {#S6}

:::methode titre="Trois questions, dans cet ordre"
1. La grandeur est-elle coincée entre deux bornes, sans préférence ? **Uniforme.**
2. Est-ce une attente, à rythme constant et sans usure ? **Exponentielle.**
3. Beaucoup de petites causes s'**ajoutent** ? **Normale.** Elles se **multiplient** ? **Log-normale.**

Puis une dernière : que rate ce modèle ?
:::

:::finance faits="spy_2025_moyenne_pct,spy_2025_ecart_type_pct,spy_2025_min_pct,spy_2025_nb_rendements"
En 2025, les $250$ rendements journaliers du fonds SPY, qui suit l'indice S&P 500, ont eu pour moyenne $0{,}0727$ % et pour écart-type $1{,}2275$ %. La pire séance a perdu $5{,}85$ %, soit $z \approx -4{,}8$. Avec une loi normale, on attendrait une telle séance une fois tous les $5\,000$ ans ou plus. La cloche décrit bien les séances ordinaires, et mal les extrêmes.
:::

## Comme un quant {#S7}

1. **Le dernier à sortir** : deux guichets occupés, services exponentiels de même loi. Quand un guichet se libère, le client restant n'a aucune avance sur toi : une chance sur deux.
2. **Deux écrans, la même moyenne** : rythme régulier, $5$ ms d'attente moyenne ; rythme au hasard, $10$ ms.
3. **La volatilité monte de $20$ %** : le seuil de $4$ écarts-types passe à $3{,}33$, et la probabilité d'une telle chute est multipliée par environ $13{,}5$.
4. **La moitié droite de la cloche** : $E(\max(Z \,; 0)) = \frac{1}{\sqrt{2\pi}} \approx 0{,}4$. Pour un titre à $100$ €, une volatilité de $20$ % par an et trois mois : $0{,}4 \times 100 \times 0{,}2 \times 0{,}5 \approx 4$ €.
5. **$50$ centimes pour gagner $1$ €** si $100\,e^{0{,}2Z}$ dépasse $101$ € : la probabilité est d'environ $48$ %. On refuse, même si le prix moyen est $102{,}02$ €.

:::resume
- Uniforme : longueur favorable sur longueur totale.
- Exponentielle : $P(T > t) = e^{-\lambda t}$ ; moyenne et écart-type $\frac{1}{\lambda}$ ; sans mémoire.
- Normale : $\mu$ place, $\sigma$ élargit ; $68$ ; $95$ ; $99{,}7$ %.
- Centrer, réduire : $z = \frac{x - \mu}{\sigma}$, puis $\Phi$.
- Log-normale : médiane $s_0$, moyenne $s_0\,e^{\sigma^2/2}$.
- Une loi résume une histoire. Vérifier l'histoire avant de calculer.
:::

:::references
- [mit-6-041] couvre : lois uniforme, exponentielle et normale ; en anglais.
- [bertsekas-tsitsiklis] couvre : les mêmes lois, avec des exercices corrigés ; en anglais.
- [mit-18-05] couvre : galerie des lois continues, centrer et réduire ; en anglais.
:::
