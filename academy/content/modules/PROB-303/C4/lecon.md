## La laisse {#S1}

:::presentation
Au chapitre 3, deux prix qui errent semblaient liés par accident. Il existe des cas où le lien est réel : le même blé dans deux ports, deux obligations presque identiques. Les prix errent, mais leur écart revient. Ce chapitre apprend à le prouver, à mesurer la vitesse du retour, et à rester prudent.
:::

:::objectifs
- Dire ce que signifie « cointégrées ».
- Conduire la méthode d'Engle et Granger.
- Écrire et lire un modèle à correction d'erreur.
- Calculer la demi-vie d'un écart.
- Juger si un écart est rare, et s'il est encore fiable.
:::

## Un écart qui revient {#S2}

:::definition id=def-coint titre="Cointégration"
Deux séries $x_t$ et $y_t$ qui errent (I(1)) sont cointégrées s'il existe un nombre $b$ tel que $y_t - b x_t$ soit stationnaire. Cette combinaison est l'**écart à l'équilibre**.
:::

:::propriete id=prop-commune titre="Une marche commune"
Si $x_t = w_t + u_t$ et $y_t = w_t + v_t$, où $w_t$ est une même marche aléatoire et $u_t$, $v_t$ des bruits stationnaires, alors $x$ et $y$ sont cointégrées. Leur écart vaut $v_t - u_t$.
:::

:::demonstration de=prop-commune
Dans $y_t - x_t = (w_t + v_t) - (w_t + u_t)$, la marche $w_t$ s'annule. Il reste $v_t - u_t$, qui ne contient aucune marche. Si les bruits sont sans lien, sa variance vaut $\mathrm{Var}(u) + \mathrm{Var}(v)$ : elle ne dépend pas du temps.
:::

:::attention
Corrélation et cointégration sont différentes. La corrélation des variations dit si deux prix bougent les mêmes jours. La cointégration dit s'ils restent proches pendant des années.
:::

:::point id=P1 type=nombre reponse="5"
A cote 30 et B cote 50. Combien vaut l'écart $B - 1{,}5A$ ?
:::

## La méthode en deux temps {#S3}

:::propriete id=met-engle titre="Méthode d'Engle et Granger"
Vérifier que chaque série erre. Régresser $y$ sur $x$, avec une constante. Calculer les restes. Leur appliquer un test de Dickey-Fuller, avec le seuil des restes : environ −3,34 à 5 %, pour deux séries. Si l'on rejette, les séries sont cointégrées.
:::

Le seuil est plus dur que −2,86, car la régression a choisi la droite qui rend les restes les plus petits. Avec plus de deux séries, ou pour traiter les deux prix de la même façon, on utilise la méthode de Johansen.

:::point id=P2 type=nombre reponse="-4"
Sur les restes d'une régression, $g$ vaut −0,16 et son erreur-type 0,04. Que vaut la statistique ?
:::

## Le rappel {#S4}

:::definition id=def-ecm titre="Modèle à correction d'erreur"
$\Delta y_t = c\,\Delta x_t + a\,z_{t-1} + e_t$, où $z = y - bx$ est l'écart à l'équilibre. Le nombre $a$, négatif, est la part de l'écart que $y$ referme chaque jour.
:::

:::propriete id=prop-ecm titre="L'écart d'un jour à l'autre"
Si $\Delta y_t = a_1 z_{t-1}$ et $\Delta x_t = a_2 z_{t-1}$, à des hasards près, alors $z_t = (1 + a_1 - b a_2)\,z_{t-1}$, à un hasard près.
:::

:::demonstration de=prop-ecm
$z_t = y_t - b x_t = z_{t-1} + \Delta y_t - b\,\Delta x_t$. On remplace : $z_t = z_{t-1} + a_1 z_{t-1} - b a_2 z_{t-1}$, et l'on met $z_{t-1}$ en facteur. L'écart est un AR(1).
:::

:::point id=P3 type=nombre reponse="-2"
B se corrige de −0,25 fois l'écart de la veille. Cet écart valait 8. Quelle variation prévois-tu pour B ?
:::

## À quelle vitesse ? {#S5}

:::definition id=def-demivie titre="Demi-vie de l'écart"
Si $g$ est le coefficient du test sur l'écart, celui-ci est multiplié par $1 + g$ chaque jour. Sa demi-vie vaut $\frac{\ln 0{,}5}{\ln(1 + g)}$.
:::

:::point id=P4 type=nombre reponse="4.9"
Un écart de 10 est multiplié par 0,7 chaque jour. Combien vaut-il dans deux jours, en moyenne ?
:::

## Avant de s'en servir {#S6}

:::definition id=def-score titre="Écart en écarts-types"
$\frac{z - m}{s}$, où $m$ et $s$ sont la moyenne et l'écart-type de l'écart sur la période d'estimation. On l'appelle souvent *z-score*.
:::

Avant d'utiliser une relation, on vérifie quatre points : une force économique la justifie, le test tient sur des données neuves, la demi-vie est assez courte, et le gain attendu dépasse les frais.

:::point id=P5 type=nombre reponse="3"
Un écart vaut 11. Sa moyenne est 5, son écart-type 2. À combien d'écarts-types de sa moyenne est-il ?
:::

## Comme un quant {#S7}

:::exemple titre="Une étude complète, sur un exemple fictif"
Deux obligations, 1 000 jours. Équilibre estimé : $B = 1 + 0{,}9A$. Restes : $g = -0{,}07$, erreur-type 0,0175, écart-type 0,4. Aujourd'hui, $A = 100$ et $B = 91{,}8$.

--- solution ---

1. **Test** : $-0{,}07 \div 0{,}0175 = -4$. C'est sous −3,34 : la relation tient.
2. **Demi-vie** : $\ln 0{,}5 \div \ln 0{,}93 \approx 9{,}6$ jours.
3. **Écart** : $91{,}8 - (1 + 90) = 0{,}8$, soit 2 écarts-types.
4. **Prudence** : l'écart se réduirait de 0,4 en une dizaine de jours, en moyenne. On compare aux frais, et l'on cherche une nouvelle qui expliquerait l'écart.
:::

**Ton tour.** Note pendant deux semaines le prix du litre d'essence dans deux stations proches. L'écart reste-t-il stable ? Qui rejoint l'autre ?

## Récapitulatif {#S8}

:::resume
- Cointégrées : chacune erre, l'écart revient.
- Régresser, puis tester les restes : seuil −3,34.
- Le rappel : une part négative de l'écart d'hier.
- Demi-vie : $\frac{\ln 0{,}5}{\ln(1 + g)}$.
- Corrélées n'est pas cointégrées.
- Un écart jamais vu : chercher la nouvelle d'abord.
:::

:::references
- [mit-18-s096] couvre : la cointégration et les modèles à correction d'erreur en finance ; en anglais.
- [hyndman-prevision] couvre : la stationnarité et la différenciation, utiles avant toute cointégration ; en anglais.
:::
