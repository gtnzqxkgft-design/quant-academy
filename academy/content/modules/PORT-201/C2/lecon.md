## Dix laboratoires, puis mille {#S1}

:::presentation
Mélanger des titres réduit la volatilité. Mais jusqu'où ? Tu vas compter les cases d'un tableau de covariances, en tirer la variance d'un portefeuille à parts égales, puis découvrir un plancher qu'aucun titre de plus ne perce. Tu sépareras ensuite ce que le marché impose à tous et ce qui n'appartient qu'à un titre.
:::

:::objectifs
- Compter les variances et les covariances d'un portefeuille de $n$ titres.
- Calculer la variance d'un portefeuille à parts égales, et le nombre de titres utile pour un objectif.
- Trouver le plancher de la volatilité, et dire ce qu'il devient en temps de crise.
- Séparer le risque systématique du risque spécifique.
:::

Les fonds, les laboratoires et les titres de ce chapitre sont des exemples fictifs. Seule la baisse d'un indice, dans la quatrième section, est un fait historique. Les volatilités sont annuelles, en pour cent ; les variances et les covariances sont des nombres décimaux.

La gérante d'un fonds détient dix petits laboratoires, à parts égales. Seul, chacun a une volatilité de $50$ %. Deux laboratoires ont une corrélation de $0{,}16$. Le fonds, lui, est à $24{,}7$ %. La règle du $\sqrt n$, vraie pour des tirages indépendants, donnerait $50 \div \sqrt{10} \approx 15{,}8$ % : les laboratoires ont donc un lien, et ce lien coûte cher.

:::exemple titre="Deux laboratoires, puis dix, puis cinquante-deux"
Volatilité de chacun : $50$ %, donc une variance de $0{,}25$. Covariance de deux d'entre eux : $0{,}16 \times 0{,}25 = 0{,}04$.

--- solution ---
1. À deux, moitié-moitié : $\dfrac{2 \times 0{,}25 + 2 \times 0{,}04}{4} = 0{,}145$, soit $38{,}1$ %.
2. À dix : $24{,}7$ %. À cinquante-deux : $21{,}0$ %.
3. Les neuf premiers ajouts retirent plus de vingt-cinq points, les quarante-deux suivants moins de quatre. La courbe s'approche de $20$ % sans l'atteindre.
:::

## Compter les cases {#S2}

:::definition id=def-cases titre="Les cases du tableau"
Le tableau $\Sigma$ d'un portefeuille de $n$ titres a $n^2$ cases. La case de la ligne $i$ et de la colonne $j$ contient la covariance $\sigma_{ij}$ des titres $i$ et $j$.

- Sur la diagonale, un titre est face à lui-même : ce sont les $n$ **variances**.
- Ailleurs, deux titres différents se croisent : ce sont les $n^2 - n = n(n - 1)$ **covariances**. Chaque paire de titres occupe deux cases.
:::

Le nombre de variances grandit comme $n$, celui des covariances presque comme $n^2$. À cinquante titres, les variances ne font plus que $2$ % des cases.

:::exemple titre="Cinq laboratoires, vingt-cinq cases"
Chaque laboratoire reçoit un cinquième de l'argent. Variance : $0{,}25$. Covariance : $0{,}04$.

--- solution ---
1. Ranger : $5$ variances et $20$ covariances.
2. Additionner : $5 \times 0{,}25 + 20 \times 0{,}04 = 2{,}05$.
3. Peser : chaque case est multipliée par $\dfrac15 \times \dfrac15 = \dfrac{1}{25}$, donc $\dfrac{2{,}05}{25} = 0{,}082$.
4. Volatilité : $\sqrt{0{,}082} \approx 28{,}6$ %.
:::

:::point id=P1 type=nombre reponse="56"
Un portefeuille contient huit titres. Combien de cases de son tableau $\Sigma$ croisent deux titres différents ?
:::

:::propriete id=prop-equipondere titre="Variance d'un portefeuille à parts égales"
On place $\dfrac1n$ de l'argent sur chacun de $n$ titres. Soit $\bar v$ la moyenne des $n$ variances, et $\bar c$ la moyenne des $n(n - 1)$ covariances entre titres différents. Alors
$$\sigma_p^2 = \frac1n\,\bar v + \left(1 - \frac1n\right)\bar c.$$

C'est la moyenne de toutes les cases du tableau. Les cases n'ont pas besoin d'être égales entre elles : seules les parts doivent l'être.
:::

:::demonstration de=prop-equipondere
**Idée.** Additionner deux paquets de cases, chacune avec le même poids.

1. La variance du portefeuille est la somme des cases, chacune multipliée par la part de sa ligne et par celle de sa colonne : ici $\dfrac1n \times \dfrac1n = \dfrac{1}{n^2}$.
2. Les $n$ variances ont pour somme $n\bar v$. Leur paquet pèse $\dfrac{n\bar v}{n^2} = \dfrac1n\,\bar v$.
3. Les $n(n - 1)$ covariances ont pour somme $n(n - 1)\bar c$. Leur paquet pèse $\dfrac{n(n - 1)}{n^2}\,\bar c = \left(1 - \dfrac1n\right)\bar c$.
4. On additionne les deux paquets : c'est la formule.
5. Si les titres n'ont aucun lien, $\bar c = 0$. Quand ils ont en plus tous la même volatilité $\sigma$, il reste $\sigma_p = \dfrac{\sigma}{\sqrt n}$ : la règle connue n'était qu'un cas particulier.
:::

:::attention
Diviser par $\sqrt n$ demande une covariance moyenne nulle. Pour des actions d'un même marché, elle est en général positive : le résultat serait beaucoup trop bas.
:::

:::point id=P2 type=nombre reponse="0.0335"
Exemple fictif : vingt titres à parts égales, une variance moyenne de $0{,}1$ et une covariance moyenne de $0{,}03$. Quelle est la variance du portefeuille ?
:::

## Le plancher {#S3}

:::propriete id=prop-plancher titre="Le plancher de la diversification"
La formule des parts égales s'écrit aussi
$$\sigma_p^2 = \bar c + \frac{\bar v - \bar c}{n}.$$

Si l'on ajoute des titres semblables aux premiers, $\bar v$ et $\bar c$ restent les mêmes et $\sigma_p^2$ tend vers $\bar c$. La volatilité s'approche donc de $\sqrt{\bar c}$ : c'est son **plancher**. Avec des titres de même volatilité $\sigma$ et de même corrélation $\rho \geq 0$, il vaut $\sigma\sqrt{\rho}$.
:::

:::demonstration de=prop-plancher
**Idée.** Isoler le seul morceau qui contient $n$.

1. $\dfrac1n\,\bar v + \left(1 - \dfrac1n\right)\bar c = \bar c + \dfrac{\bar v - \bar c}{n}$.
2. L'écart entre $\sigma_p^2$ et $\bar c$ vaut donc $\dfrac{\bar v - \bar c}{n}$. Quand $n$ grandit, il devient aussi petit qu'on veut.
3. La limite de $\sigma_p^2$ est $\bar c$. La racine carrée est continue : la limite de $\sigma_p$ est $\sqrt{\bar c}$.
:::

Le plancher de la gérante est $\sqrt{0{,}04} = 20$ %. Un client qui exige $15$ % ne l'obtiendra avec aucun nombre de laboratoires semblables.

:::exemple titre="Combien de titres pour passer sous 22 % ?"
Titres à $40$ % de volatilité, corrélés deux à deux à $0{,}25$, à parts égales.

--- solution ---
1. Variance : $0{,}16$. Covariance : $0{,}25 \times 0{,}16 = 0{,}04$. Le plancher est à $20$ % : le but est possible.
2. Cible en variance : $0{,}22^2 = 0{,}0484$. On retire ce qui reste toujours : $0{,}0484 - 0{,}04 = 0{,}0084$.
3. $\dfrac{0{,}16 - 0{,}04}{n} \leq 0{,}0084$ donne $n \geq 14{,}3$ : quinze titres.
:::

:::point id=P3 type=nombre reponse="17" unite="%"
Exemple fictif : un très grand fonds à parts égales a une covariance moyenne de $0{,}0289$. De quelle volatilité s'approche-t-il quand on ajoute des titres semblables, en % ?
:::

Le nombre de lignes ne dit rien du plancher. Trois cents banques d'un même pays, avec une covariance moyenne de $0{,}05$, ne descendront pas sous $22{,}4$ %. Douze titres de métiers différents peuvent faire bien mieux.

:::definition id=def-crise titre="La diversification pendant une crise"
Pendant une crise, les investisseurs vendent beaucoup de titres à la fois : les corrélations montent souvent, les volatilités aussi. La covariance moyenne grossit, donc le **plancher monte**. Un risque mesuré en temps calme sous-estime alors celui des mauvais jours.
:::

:::exemple titre="Le lundi où tout se vend"
Dix laboratoires à parts égales, $50$ % de volatilité chacun. Leur corrélation passe de $0{,}16$ à $0{,}6$. On suppose que les volatilités ne bougent pas.

--- solution ---
1. Covariance : de $0{,}04$ à $0{,}6 \times 0{,}25 = 0{,}15$.
2. Variance du fonds : $\dfrac{0{,}25}{10} + 0{,}9 \times 0{,}15 = 0{,}16$, soit $40$ % au lieu de $24{,}7$ %.
3. Nouveau plancher : $\sqrt{0{,}15} \approx 38{,}7$ %. Mille laboratoires n'auraient presque rien changé.
:::

:::point id=P4 type=nombre reponse="3"
Exemple fictif : un fonds à parts égales contient un très grand nombre de titres. Pendant une crise, sa covariance moyenne passe de $0{,}01$ à $0{,}09$. Par combien sa volatilité est-elle multipliée, à peu près ?
:::

## Ce qui est à tous, ce qui est à toi {#S4}

:::finance faits="sp500_baisse_2007_2009_pct"
L'indice S&P 500 suit cinq cents grandes sociétés américaines, de tous les métiers. Entre son plus haut de clôture du 9 octobre 2007 et son plus bas du 9 mars 2009, il a perdu $56{,}78$ %, dividendes non comptés. Le nombre de lignes ne protège pas d'une baisse qui les touche toutes.
:::

:::definition id=def-commun-propre titre="Risque systématique, risque spécifique"
On découpe le rendement d'un titre en trois morceaux :
$$R_i = a_i + \beta_i R_m + e_i.$$

- $R_m$ est le rendement du marché. $\beta_i$ est la **sensibilité au marché** : quand le marché bouge d'un point, le titre bouge en moyenne de $\beta_i$ point. Ici, elle est donnée ; un prochain chapitre l'estime.
- $\beta_i R_m$ porte le **risque systématique** (*systematic risk*), ou part commune.
- $e_i$ porte le **risque spécifique** (*idiosyncratic risk*), ou part propre : nul en moyenne, sans lien avec le marché, ni avec la part propre des autres titres.
- $a_i$ est un nombre fixe : il n'ajoute aucun risque.
:::

Une hausse des taux touche tous les laboratoires. Un essai raté n'en touche qu'un. Pour ranger une nouvelle, demande-toi qui d'autre est concerné.

:::propriete id=prop-decomposition titre="Deux parts sans lien : les variances s'ajoutent"
Avec $\sigma_m$ la volatilité du marché et $\sigma_e$ celle de la part propre :
$$\sigma_i^2 = \beta_i^2\,\sigma_m^2 + \sigma_e^2.$$

Les volatilités, elles, ne s'ajoutent pas : elles forment les côtés d'un triangle rectangle. La part de la variance qui vient du marché est $\dfrac{\beta_i^2\,\sigma_m^2}{\sigma_i^2}$.
:::

:::demonstration de=prop-decomposition
**Idée.** Développer la variance d'une somme.

1. La constante $a_i$ ne change pas la variance : $V(R_i) = V(\beta_i R_m + e_i)$.
2. $V(\beta_i R_m + e_i) = \beta_i^2\,V(R_m) + V(e_i) + 2\beta_i\,\mathrm{Cov}(R_m, e_i)$.
3. La dernière covariance est nulle, puisque $e_i$ n'a pas de lien avec le marché.
:::

:::exemple titre="Dix-huit, vingt-quatre, trente"
Un titre a une volatilité de $30$ %. Le marché lui en donne $18$ %.

--- solution ---
1. Part propre : $\sqrt{30^2 - 18^2} = \sqrt{576} = 24$ %.
2. Part de la variance venue du marché : $\dfrac{18^2}{30^2} = 36$ %. Part propre : $64$ %. Le total fait $100$ %.
3. En volatilités, on aurait trouvé $60$ % et $80$ % : ces deux rapports ne s'additionnent pas.
:::

:::propriete id=prop-foule titre="La foule n'efface que la part propre"
À parts égales, $n$ titres de même sensibilité $\beta$ et de même part propre donnent
$$\sigma_p^2 = \beta^2\,\sigma_m^2 + \frac{\sigma_e^2}{n}.$$

Le plancher est donc la part commune, $\beta\sigma_m$ (pour $\beta \geq 0$).
:::

:::demonstration de=prop-foule
**Idée.** Faire la moyenne des rendements, morceau par morceau.

1. La moyenne des $\beta R_m$ est $\beta R_m$ : tous les titres portent la même part commune.
2. La moyenne des $e_i$ a pour variance $\dfrac{n\sigma_e^2}{n^2} = \dfrac{\sigma_e^2}{n}$, car les $e_i$ n'ont pas de lien entre eux.
3. Les deux morceaux sont sans lien : leurs variances s'ajoutent.
:::

Les laboratoires de la gérante ont tous une sensibilité de $1{,}25$ à un marché dont la volatilité est de $16$ %. La part commune vaut $1{,}25 \times 16 = 20$ %. Le plancher trouvé en comptant des cases, c'était le marché.

:::attention
Trois hypothèses tiennent ce résultat. Des parts égales : avec la moitié de l'argent sur une ligne, vingt-six lignes n'en valent pas quatre dans la part propre. Des parts propres sans lien : trente laboratoires qui testent la même molécule tombent ensemble. Des sensibilités et des corrélations stables : en crise, elles bougent.
:::

:::point id=P5 type=nombre reponse="36" unite="%"
Exemple fictif : un titre a une volatilité de $39$ % et une sensibilité au marché de $0{,}6$. Le marché a une volatilité de $25$ %. Quelle est la volatilité de la part propre du titre, en % ?
:::

## Comme en entretien {#S5}

Quand on te demande « combien de titres faut-il pour être diversifié ? », ne donne pas un nombre. Demande ce que les titres ont en commun, écris la formule, et sépare ce qui fond de ce qui reste.

:::exemple titre="Un fonds dont on cache les corrélations"
Seize titres à parts égales, $40$ % de volatilité chacun. Le fonds est mesuré à $25$ %.

--- solution ---
1. $0{,}0625 = \dfrac{0{,}16}{16} + \dfrac{15}{16}\,\bar c$, donc $\bar c = 0{,}056$.
2. Corrélation moyenne : $\dfrac{0{,}056}{0{,}16} = 0{,}35$. Plancher : $\sqrt{0{,}056} \approx 23{,}7$ %.
3. À dire : « Il reste $1{,}3$ point à gagner, pas plus. Je chercherais des titres moins liés, pas des titres en plus. »
:::

:::resume
- $n$ titres : $n$ variances, $n(n - 1)$ covariances.
- À parts égales : $\sigma_p^2 = \dfrac1n\,\bar v + \left(1 - \dfrac1n\right)\bar c$. La règle du $\sqrt n$ demande $\bar c = 0$.
- Plancher de la volatilité : $\sqrt{\bar c}$. Le nombre de titres ne le perce pas.
- En crise, les corrélations montent souvent, et le plancher avec elles.
- $\sigma_i^2 = \beta_i^2\,\sigma_m^2 + \sigma_e^2$ : la foule efface la part propre, jamais la part commune.
- Question ouverte : si la part propre s'efface presque gratuitement, qui est payé pour la porter ?
:::

:::references
- [bkm-investments] couvre : la diversification, le risque systématique et le risque spécifique, la variance d'un portefeuille à parts égales ; manuel en anglais.
- [mit-15-401] couvre : le risque et le rendement d'un portefeuille, avec la limite de la diversification ; cours en anglais.
- [openstax-finance] couvre : le risque d'un portefeuille et la diversification ; manuel gratuit, en anglais.
:::
