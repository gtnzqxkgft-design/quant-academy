## Perdre, et bien travailler {#S1}

:::presentation
Une caisse de retraite confie de l'argent à un fonds en lui donnant un indice à battre. Le risque du gérant n'est plus de perdre de l'argent, mais de s'éloigner de cet indice. Ce chapitre mesure cet éloignement, le transforme en contrainte, puis partage un budget de risque entre plusieurs équipes.
:::

:::objectifs
- Calculer un écart de suivi et un ratio d'information.
- Lire un portefeuille comme une série de paris contre un indice.
- Respecter une limite d'écart de suivi.
- Partager un budget de risque entre des postes.
:::

Les fonds, les indices et les nombres de ce chapitre sont inventés.

## L'écart de suivi {#S2}

:::definition id=def-suivi titre="Écart de suivi"
Soit $d_t$ la différence entre le rendement du fonds et celui de l'indice à la période $t$. L'**écart de suivi** (*tracking error*) est l'écart-type des $d_t$. Le **ratio d'information** est la moyenne des $d_t$ divisée par l'écart de suivi, sur la même durée.
:::

Pour passer d'un écart de suivi mensuel à un écart annuel, on multiplie par $\sqrt{12}$, si les mois sont sans lien.

:::attention
Un écart de suivi nul veut dire que l'écart ne varie pas. Il peut être nul pour un fonds qui perd un point par an face à son indice.
:::

:::point id=P1 type=nombre reponse="2"
Le fonds rapporte 7 %, l'indice 5 %. Quel est l'écart, en points ?
:::

## Les paris actifs {#S3}

:::definition id=def-actif titre="Poids actif"
Le poids actif d'une ligne est $a_i = w_i - b_i$, où $w_i$ est son poids dans le fonds et $b_i$ son poids dans l'indice. Si tout l'argent est placé, $\sum a_i = 0$.
:::

:::propriete id=prop-suivi titre="Écart de suivi attendu"
Avec la matrice des covariances $\Sigma$, l'écart de suivi vaut $\sqrt{a^{T}\Sigma a}$. Pour un pari de taille $d$ sur A contre B :

$$d\sqrt{\sigma_A^2 + \sigma_B^2 - 2\rho\,\sigma_A\sigma_B}$$
:::

:::demonstration de=prop-suivi
L'écart de rendement est $w^{T}R - b^{T}R = a^{T}R$. Sa variance est $a^{T}\Sigma a$. Pour deux lignes, $a = (d \,; -d)$ : on développe, et on met $d^2$ en facteur.
:::

:::point id=P2 type=nombre reponse="-5"
Un fonds a trois lignes. Les deux premiers poids actifs valent 4 et 1 points. Quel est le troisième ?
:::

## Optimiser sous un budget {#S4}

Le gérant cherche les paris qui rapportent le plus, sans dépasser l'écart de suivi autorisé $T$ :

$$\text{maximiser } a^{T}\mu \quad \text{avec} \quad a^{T}\Sigma a \leq T^2 \quad \text{et} \quad \sum a_i = 0$$

:::propriete id=prop-taille titre="Changer la taille des paris"
Multiplier tous les paris par $k$ multiplie par $k$ le gain espéré et l'écart de suivi. Le ratio d'information ne change pas. Sans autre règle, on choisit donc les paris une fois, puis leur taille : $k = \frac{T}{\text{écart de suivi actuel}}$.
:::

:::attention
Si les poids négatifs sont interdits, un pari contre une ligne ne peut pas dépasser son poids dans l'indice. La réduction simple ne suffit plus toujours : on relance l'optimisation.
:::

:::point id=P3 type=nombre reponse="0.25"
Tes paris donnent un écart de suivi de 8 %. La limite est de 2 %. Par combien multiplies-tu tous tes paris ?
:::

## Répartir entre les postes {#S5}

:::propriete id=prop-budget titre="Des équipes sans lien"
Si les équipes ont des écarts de suivi pondérés $s_1, \dots, s_n$ sans lien entre eux, celui du fonds vaut $\sqrt{s_1^2 + \dots + s_n^2}$. Avec $n$ budgets égaux et un total $T$, chacun vaut $\frac{T}{\sqrt{n}}$.
:::

:::exemple titre="Deux équipes"
Un fonds a droit à 5 % d'écart de suivi. La première équipe utilise 3 %. Combien reste-t-il pour la seconde, sans lien avec elle ?

--- solution ---

$\sqrt{5^2 - 3^2} = \sqrt{16} = 4$ %. Les carrés s'additionnent : 9 et 16 font 25.
:::

Quand les paris n'ont pas de lien, le meilleur partage est proportionnel au ratio d'information de chaque équipe, et le ratio du fonds vaut $\sqrt{IR_1^2 + \dots + IR_n^2}$. En pratique, ces ratios sont mal connus : on reste prudent.

:::point id=P4 type=nombre reponse="5" unite="%"
Deux équipes sans lien ont des écarts de suivi de 3 % et 4 %. Quel est celui du fonds, en % ?
:::

## Comme un quant {#S6}

:::methode titre="Lire un fonds comparé à un indice"
1. Regarde les poids actifs, pas les poids.
2. Cherche les gros paris involontaires, surtout les absents.
3. Compare l'écart de suivi à la limite.
4. Compare les frais à l'écart de suivi : un fonds trop proche de l'indice coûte cher pour rien.
5. Vérifie que les équipes ne font pas toutes le même pari.
:::

**Ton tour.** Choisis un indice fictif de quatre lignes à 25 %. Construis un fonds avec deux paris pour et deux paris contre, puis calcule son écart de suivi avec `np.sqrt(a @ S @ a)`.

## Récapitulatif {#S7}

:::resume
- Écart de suivi : écart-type de la différence avec l'indice.
- Poids actif : fonds moins indice, somme nulle.
- Réduire les paris réduit le gain autant que le risque.
- Budgets : les carrés s'additionnent, sans lien.
- On contrôle chaque équipe et le total.
:::

:::references
- [mit-18-s096] couvre : la gestion de portefeuille et la mesure de son risque ; en anglais.
:::
