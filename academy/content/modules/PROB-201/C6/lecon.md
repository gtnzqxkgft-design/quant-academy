## Une nuit suffit-elle ? {#S1}

:::presentation
Une caméra bruyante mesure une étoile. Une pose se trompe de $10$ unités environ ; la moyenne de nombreuses poses, bien moins. De combien, et avec quelle certitude ? Ce chapitre donne deux sortes de réponses : des garanties qui valent pour toutes les lois, et une approximation par la cloche, bien plus fine.
:::

:::objectifs
- Borner une queue avec la moyenne, puis avec la variance.
- Calculer l'écart-type d'une moyenne, et le nombre de mesures nécessaires.
- Démontrer la loi des grands nombres.
- Utiliser le théorème central limite, et vérifier qu'il s'applique.
- Reconnaître une erreur commune, qui ne se moyenne pas.
:::

## Des garanties sans connaître la loi {#S2}

:::propriete id=prop-markov titre="Inégalité de Markov"
Si $X \geq 0$ et $a > 0$, alors $P(X \geq a) \leq \dfrac{E(X)}{a}$.
:::

:::demonstration de=prop-markov
On écrit la moyenne, et on ne garde que la partie au-delà de $a$ :
$$E(X) = \int_0^{+\infty} x f(x)\,\mathrm{d}x \geq \int_a^{+\infty} x f(x)\,\mathrm{d}x \geq a\int_a^{+\infty} f(x)\,\mathrm{d}x = a\,P(X \geq a).$$
Pour une variable discrète, la preuve est la même avec une somme.
:::

:::attention
La condition $X \geq 0$ est indispensable. Et si $a \leq E(X)$, la borne dépasse $1$ : elle n'apprend rien.
:::

:::propriete id=prop-tchebychev titre="Inégalité de Tchebychev"
Si $X$ a pour moyenne $\mu$ et pour variance $\sigma^2$, alors, pour tout $\varepsilon > 0$, $P(\lvert X - \mu \rvert \geq \varepsilon) \leq \dfrac{\sigma^2}{\varepsilon^2}$. À $k$ écarts-types ou plus, il y a donc au plus $\frac{1}{k^2}$.
:::

:::demonstration de=prop-tchebychev
On applique Markov à $(X - \mu)^2$, qui n'est jamais négatif, avec le seuil $\varepsilon^2$. Sa moyenne est $\sigma^2$.
:::

:::exemple titre="Peut-on faire mieux ?"
Une loi vaut $\mu - 2\sigma$ ou $\mu + 2\sigma$, avec la probabilité $\frac18$ chacun, et $\mu$ sinon. Comparer avec la garantie à deux écarts-types.

--- solution ---

1. Sa variance est $\frac14 \times 4\sigma^2 = \sigma^2$ : c'est cohérent.
2. La probabilité d'être à deux écarts-types ou plus vaut $\frac14$, exactement la borne.
3. On ne peut donc pas donner mieux **pour toutes les lois**. Pour une loi normale, c'est seulement $4{,}6$ %.
:::

:::point id=P1 type=nombre reponse="0.25" forme=probabilite
Un temps d'attente dure $4$ min en moyenne. Au plus, quelle est la probabilité d'attendre $16$ min ou plus ?
:::

:::point id=P2 type=nombre reponse="0.04" forme=probabilite
Une mesure a un écart-type de $4$, et une loi inconnue. Au plus, quelle est la probabilité qu'elle soit à $20$ ou plus de sa moyenne ?
:::

## La moyenne se calme {#S3}

Dans la suite, $X_1, \dots, X_n$ sont indépendantes, de même loi, de moyenne $\mu$ et de variance finie $\sigma^2$. $S_n$ est leur total, et $M_n = \frac{S_n}{n}$ leur moyenne.

:::propriete id=prop-moyenne titre="Moyenne de mesures indépendantes"
$E(M_n) = \mu$, $V(M_n) = \dfrac{\sigma^2}{n}$, donc $\sigma(M_n) = \dfrac{\sigma}{\sqrt{n}}$. Pour le total, $\sigma(S_n) = \sigma\sqrt{n}$.
:::

:::demonstration de=prop-moyenne
Les moyennes s'additionnent : $E(S_n) = n\mu$. Les variables sont indépendantes, donc leurs covariances sont nulles et les variances s'additionnent : $V(S_n) = n\sigma^2$. En divisant par $n$, la variance est divisée par $n^2$.
:::

:::propriete id=prop-lgn titre="Loi des grands nombres"
Pour toute marge $\varepsilon > 0$ fixée, $P(\lvert M_n - \mu \rvert \geq \varepsilon)$ tend vers $0$ quand $n$ tend vers $+\infty$.
:::

:::demonstration de=prop-lgn
Tchebychev, appliqué à $M_n$, donne $P(\lvert M_n - \mu \rvert \geq \varepsilon) \leq \dfrac{\sigma^2}{n\varepsilon^2}$, et cette borne tend vers $0$.
:::

:::attention
Le hasard ne compense pas. Pour une pièce, l'écart habituel entre le nombre de piles et la moitié des lancers vaut $5$ après $100$ lancers, et $50$ après $10\,000$. C'est la **proportion** qui se calme : $5$ %, puis $0{,}5$ %.
:::

:::exemple titre="La garantie de l'astronome"
Écart-type d'une pose : $10$. Combien de poses pour être à moins de $1$ de la vérité, avec une probabilité d'au moins $0{,}95$, quelle que soit la loi du bruit ?

--- solution ---

1. La borne est $\frac{100}{n}$. On veut $\frac{100}{n} \leq 0{,}05$.
2. Il faut $2\,000$ poses, soit $33$ h $20$ : plus de quatre nuits de $480$ poses.
:::

:::point id=P3 type=nombre reponse="1"
On fait $225$ mesures indépendantes, d'écart-type $15$. Quel est l'écart-type de leur moyenne ?
:::

## La cloche sort de n'importe quoi {#S4}

:::propriete id=prop-tcl titre="Théorème central limite"
Si $X_1, X_2, \dots$ sont indépendantes, de même loi, de moyenne $\mu$ et de variance finie $\sigma^2 > 0$, alors, pour tout $z$,
$$P\left(\frac{M_n - \mu}{\sigma / \sqrt{n}} \leq z\right) \to \Phi(z) \quad \text{quand } n \to +\infty.$$
Ce théorème est admis ici.
:::

:::attention
Ce sont les moyennes et les totaux qui suivent à peu près une cloche, jamais les mesures elles-mêmes.
:::

:::exemple titre="Une nuit suffit"
Même question que l'astronome, avec la cloche.

--- solution ---

1. On veut $1{,}96 \times \frac{10}{\sqrt{n}} \leq 1$, donc $\sqrt{n} \geq 19{,}6$.
2. $n \geq 384{,}16$ : $385$ poses, soit $6$ h $25$.
3. Avec les $480$ poses d'une nuit, $z = \frac{1}{0{,}456} \approx 2{,}19$ : le risque d'erreur tombe à $2{,}8$ %. La garantie, elle, ne promet que « moins de $20{,}8$ % ».
:::

:::point id=P4 type=nombre reponse="0.023" forme=probabilite tolerance="0.002"
Des mesures indépendantes ont pour moyenne $100$ et pour écart-type $20$. Quelle est la probabilité que la moyenne de $64$ mesures dépasse $105$ ? On donne $\Phi(2) \approx 0{,}977$.
:::

## Quand y croire {#S5}

:::propriete id=prop-controles titre="Deux contrôles d'usage"
Pour un nombre de succès, de loi binomiale $\mathcal{B}(n \,; p)$, on accepte en général la cloche si $np \geq 5$ et $n(1 - p) \geq 5$. C'est une règle d'usage : la qualité dépend de ce qu'on calcule.
:::

:::methode titre="Remplacer des barres par une aire"
1. Vérifier les deux contrôles.
2. Moyenne $np$, écart-type $\sqrt{np(1 - p)}$.
3. Élargir d'un demi : « $60$ ou plus » se lit à partir de $59{,}5$.
4. Centrer, réduire, lire la table.
:::

Pour $100$ lancers d'une pièce, $P(X \geq 60)$ vaut $0{,}0284$. La cloche donne $0{,}0287$ à partir de $59{,}5$, et seulement $0{,}0228$ à partir de $60$.

:::attention
Deux situations où rien ne se calme. **Une moyenne infinie** : pour $\frac{1}{1 - U}$, avec $U$ uniforme, un seul tirage peut tout faire sauter. **Une erreur commune** : un voile d'écart-type $3$, partagé par toutes les poses, laisse un écart-type de $\sqrt{9 + \frac{100}{480}} \approx 3{,}03$, quel que soit l'effort.
:::

:::finance faits="spy_2025_ecart_type_pct,spy_2025_vol_annualisee_pct"
En 2025, l'écart-type des rendements journaliers du fonds SPY a été de $1{,}2275$ %. Multiplié par $\sqrt{252}$, il donne la volatilité annualisée, $19{,}49$ %. Cette racine suppose des séances indépendantes et de même variance : c'est une convention, pas une loi des marchés.
:::

:::point id=P5 type=nombre reponse="4.12" tolerance="0.005"
Toutes les mesures d'un appareil partagent une erreur de réglage, d'écart-type $4$. S'y ajoute un bruit indépendant, d'écart-type $30$. Quel est l'écart-type de la moyenne de $900$ mesures, au centième ?
:::

## Comme un quant {#S6}

1. **Plus de $5\,100$ piles sur $10\,000$** : écart-type $50$, donc $z = 2$ et environ $2{,}3$ %.
2. **$1\,200$ arrondis au centime** : $600$ centimes au pire, mais un écart-type de $\sqrt{\frac{1\,200}{12}} = 10$ centimes.
3. **Douze uniformes moins six** : moyenne $0$, variance $1$. Une bonne imitation de la cloche, qui ne dépasse jamais $6$.
4. **Multiplier sa mise par $1{,}5$ ou par $0{,}6$, cent fois** : en moyenne $131$ fois la mise ; dans le cas typique, $0{,}9^{50} \approx 0{,}005$ fois. On gagne dans $13{,}6$ % des cas. La loi des grands nombres s'applique au logarithme du résultat.
5. **« $95$ % de confiance » sous un même voile** : demander la part d'erreur commune. Ici, la marge passe de $\pm\,0{,}9$ à $\pm\,5{,}9$.

:::resume
- Markov : $P(X \geq a) \leq \frac{E(X)}{a}$, pour $X \geq 0$.
- Tchebychev : au plus $\frac{1}{k^2}$ à $k$ écarts-types ou plus, pour toute loi.
- $\sigma(M_n) = \frac{\sigma}{\sqrt{n}}$ : deux fois plus précis, quatre fois plus de mesures.
- Loi des grands nombres : le risque de s'écarter d'une marge fixée tend vers $0$.
- Théorème central limite : la **moyenne** suit à peu près une cloche.
- Contrôler : indépendance, variance finie, et $np \geq 5$, $n(1 - p) \geq 5$ pour un comptage.
- Une erreur commune ne se moyenne pas.
:::

:::references
- [mit-6-041] couvre : inégalités, loi des grands nombres et théorème central limite ; en anglais.
- [bertsekas-tsitsiklis] couvre : théorèmes limites, avec des exercices corrigés ; en anglais.
- [mit-18-05] couvre : théorème central limite et loi des grands nombres ; en anglais.
:::
