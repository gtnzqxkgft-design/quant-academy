## Mille pas, quelle forme ? {#S1}

:::presentation
Un arbre de quatre pas se dessine à la main. Avec mille pas, une forme apparaît, toujours la même. Ce chapitre la nomme, la calcule et la simule. C'est la dernière marche avant la formule de Black et Scholes.
:::

:::objectifs
- Calculer la moyenne et la variance du logarithme du cours final.
- Expliquer pourquoi il suit presque une loi normale.
- Distinguer la moyenne et la médiane d'un cours lognormal.
- Valoriser une option par simulation, avec son erreur.
:::

## Additionner les pas {#S2}

:::propriete id=prop-moments titre="Moyenne et variance du logarithme"
Sous la probabilité risque-neutre, quand les pas deviennent très courts, $\ln(S_T / S_0)$ a pour moyenne $\left(r - \frac{\sigma^2}{2}\right) T$ et pour variance $\sigma^2 T$.
:::

:::demonstration de=prop-moments
Notons $h = \sigma \sqrt{\Delta t}$. Le cours moyen d'un pas est multiplié par $e^{r \Delta t} \approx 1 + r \Delta t$. Or $e^{h} \approx 1 + h + \frac{h^2}{2}$ et $e^{-h} \approx 1 - h + \frac{h^2}{2}$. La moyenne des deux vaut donc $1 + (2q - 1) h + \frac{h^2}{2}$. On en tire $(2q - 1) h \approx r \Delta t - \frac{\sigma^2}{2} \Delta t$ : c'est l'espérance d'un pas. On multiplie par le nombre de pas. Pour la variance, chaque pas apporte presque $h^2 = \sigma^2 \Delta t$.
:::

:::point id=P1 type=nombre reponse="0.02"
50 pas indépendants de $+0{,}02$ ou $-0{,}02$, à pile ou face. Quelle est la variance de leur somme ?
:::

## Vers la loi normale {#S3}

:::definition id=def-limite titre="La limite de l'arbre"
Une somme de nombreux petits mouvements indépendants suit presque une loi normale : c'est le **théorème central limite**, admis ici. Donc
$$\ln \frac{S_T}{S_0} \approx \left(r - \frac{\sigma^2}{2}\right) T + \sigma \sqrt{T} \, Z,$$
où $Z$ suit la loi normale centrée réduite. $N(z)$ est la probabilité que $Z$ soit en dessous de $z$.
:::

:::exemple titre="Dépasser un seuil"
Une action de 100 €, $r = 5$ %, $\sigma = 20$ %, un an. Quelle est la probabilité risque-neutre de finir au-dessus de 125,86 € ? On donne $\ln(1{,}2586) \approx 0{,}23$ et $N(1) \approx 0{,}84$.

--- solution ---

La moyenne du logarithme vaut $0{,}03$. Le seuil est à $(0{,}23 - 0{,}03) \div 0{,}2 = 1$ écart-type. La probabilité vaut $1 - 0{,}84 = 0{,}16$.
:::

:::point id=P2 type=nombre reponse="0.16" forme=probabilite
Un seuil est à un écart-type au-dessus de la moyenne, et $N(1) \approx 0{,}84$. Quelle est la probabilité de le dépasser ?
:::

## La loi du cours final {#S4}

:::propriete id=prop-lognormale titre="Loi lognormale"
Le cours final est l'exponentielle d'une loi normale : il est toujours positif, et sa loi s'étire vers le haut. Sous la probabilité risque-neutre :
- sa **moyenne** vaut $S_0 e^{rT}$ ;
- sa **médiane** vaut $S_0 e^{(r - \sigma^2/2)T}$, toujours plus petite.
:::

:::attention
Le mot « moyenne » cache deux choses : la moyenne du cours, et la moyenne de son logarithme. Elles diffèrent de $\frac{\sigma^2}{2} T$.
:::

:::point id=P3 type=nombre reponse="97" unite="€"
$S_0 = 100$ €, $e^{rT} = 1{,}05$ et $e^{(r - \sigma^2/2)T} = 0{,}97$. Quelle est la médiane du cours final ?
:::

## Simuler pour valoriser {#S5}

:::methode titre="Valoriser par simulation"
1. Tire un grand nombre de valeurs de $Z$.
2. Calcule chaque cours final : $S_0 e^{(r - \sigma^2/2)T + \sigma \sqrt{T} Z}$.
3. Vérifie que leur moyenne actualisée redonne $S_0$.
4. Calcule chaque gain, puis la moyenne actualisée.
5. Donne l'erreur-type : écart-type des gains actualisés, divisé par $\sqrt{N}$.
:::

:::python
```python
import random, math
random.seed(1)
s, r, v, t = 100, 0.05, 0.2, 1
m = (r - v * v / 2) * t
n, total = 20000, 0
for i in range(n):
    z = random.gauss(0, 1)
    f = s * math.exp(m + v * z)
    total += max(f - 100, 0)
prix = total / n
print(prix * math.exp(-r * t))
```
:::

:::point id=P4 type=nombre reponse="8" unite="€"
Taux nul. Quatre simulations d'une option paient 0 €, 0 €, 12 € et 20 €. Quel prix en déduis-tu ?
:::

## Comme un quant {#S6}

**Ton tour.** Sur un an, un actif a une volatilité de 30 % et le taux vaut 4,5 %. Quelle est la moyenne du logarithme ? Où se trouve la médiane ? Et la chance de finir au-dessus du départ ?

## Récapitulatif {#S7}

:::resume
- Les logarithmes changent l'arbre en une somme.
- Moyenne : $(r - \sigma^2/2)T$ ; variance : $\sigma^2 T$.
- Beaucoup de petits pas indépendants : une cloche.
- Cours lognormal : positif, étiré, moyenne au-dessus de la médiane.
- Simuler : gains, moyenne, actualisation, erreur en $1/\sqrt{N}$.
:::

:::references
- [hull-options] couvre : la loi lognormale des cours ; ouvrage non vérifié en ligne.
- [mit-18-s096] couvre : le passage de l'arbre au temps continu ; en anglais.
:::
