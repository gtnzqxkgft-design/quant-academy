## Quatre jours d'attente {#S1}

:::presentation
Entre une commande et sa livraison, les ventes continuent, et elles ne suivent pas la moyenne. Ce chapitre calcule la marge à garder : d'abord quand les ventes varient, puis quand le délai varie aussi. Il sépare deux taux de service que l'on confond souvent, et chiffre le passage de 95 à 99 %. Tous les exemples sont inventés.
:::

:::objectifs
- Calculer un stock de sécurité avec un délai fixe.
- Le recalculer quand le délai est incertain.
- Dire ce que mesure un taux de service.
- Chiffrer le passage de 95 à 99 %, et dire quand la formule ne convient pas.
:::

## Une marge au-dessus de la moyenne {#S2}

:::definition id=def-securite titre="Stock de sécurité"
La quantité gardée en plus des ventes moyennes attendues pendant le délai. Elle couvre les écarts. On recommande quand le stock atteint les ventes moyennes du délai plus le stock de sécurité.
:::

:::propriete id=prop-racine titre="Délai fixe"
Si les ventes d'un jour ont un écart-type $\sigma$ et si les jours sont indépendants, le total de $n$ jours a un écart-type $\sigma\sqrt{n}$. Le stock de sécurité vaut $z \times \sigma\sqrt{n}$, où $z$ est le coefficient du taux visé.
:::

:::exemple titre="Pourquoi une racine ?"
L'écart-type d'un jour est de 10 boîtes. Quel est celui de quatre jours indépendants ?

--- solution ---

Les variances s'ajoutent : $4 \times 10^2 = 400$. L'écart-type est $\sqrt{400} = 20$, et non 40. Les jours forts et les jours faibles se compensent en partie.
:::

:::point id=P1 type=nombre reponse="165" unite="boîtes"
Les ventes d'un jour ont un écart-type de 20 boîtes, sans lien d'un jour à l'autre. La livraison met 25 jours. Quel stock de sécurité avec un coefficient de 1,65 ?
:::

## Quand le camion aussi est irrégulier {#S3}

:::propriete id=prop-delai titre="Délai incertain"
Ventes d'un jour : moyenne $d$, écart-type $\sigma$. Délai : moyenne $L$ jours, écart-type $s$ jours. Si tout est indépendant, l'écart-type des ventes de toute l'attente vaut $\sqrt{L\sigma^2 + d^2 s^2}$. On le multiplie par le coefficient $z$.
:::

:::methode titre="Trouver le niveau où recommander"
1. Calculer la variance due aux ventes : $L\sigma^2$.
2. Calculer la variance due au délai : $d^2 s^2$.
3. Additionner, puis prendre la racine.
4. Multiplier par le coefficient du taux visé.
5. Ajouter la demande moyenne du délai : $d \times L$.
:::

:::exemple titre="D'où vient l'imprévu ?"
On vend 40 boîtes par jour, avec un écart-type de 15. Le délai est de 4 jours, avec un écart-type de 1 jour. Quelle source pèse le plus ?

--- solution ---

Ventes : $4 \times 15^2 = 900$. Délai : $40^2 \times 1^2 = 1\,600$. Le délai pèse plus. L'écart-type total est $\sqrt{2\,500} = 50$ boîtes. Avec un délai régulier, il tomberait à 30.
:::

:::point id=P2 type=nombre reponse="150" unite="boîtes"
Pendant l'attente, la variance vaut 8 100 à cause des ventes et 14 400 à cause du délai, sans lien. Quel est l'écart-type total ?
:::

## Deux taux de service {#S4}

:::definition id=def-cycle titre="Service par cycle"
Un cycle va d'une livraison à la suivante. Le service par cycle est la probabilité de ne pas manquer pendant un cycle. C'est lui que règle le coefficient $z$.
:::

:::definition id=def-part titre="Part servie"
La part des boîtes demandées qui sont servies tout de suite, sur le stock présent. Elle est en général plus élevée que le service par cycle, car un cycle avec rupture a quand même servi beaucoup de clients.
:::

:::attention
Un taux de service sans définition ne se compare à rien. Avant tout calcul, écris ce que l'on compte : des cycles, ou des boîtes.
:::

:::point id=P3 type=nombre reponse="99.2" unite="%"
On demande en moyenne 500 boîtes par cycle, et il en manque 4 en moyenne. Quelle est la part servie ?
:::

## De 95 à 99 %, et les limites du calcul {#S5}

:::propriete id=prop-coefficients titre="Coefficients de la loi normale"
La loi normale est une courbe en cloche. Service par cycle de 90 % : 1,28. De 95 % : 1,65. De 99 % : 2,33. De 99,9 % : 3,09. Dans un tableur en français, `LOI.NORMALE.STANDARD.INVERSE(0,95)` donne environ 1,6449. On prend ici 1,65, arrondi au-dessus par prudence : la marge est ainsi très légèrement plus grande.
:::

:::exemple titre="Le prix de quatre points"
L'écart-type pendant l'attente est de 200 boîtes. Garder une boîte un an coûte 2 €. Que coûte le passage de 95 à 99 % ?

--- solution ---

À 95 % : $1{,}65 \times 200 = 330$ boîtes. À 99 % : $2{,}33 \times 200 = 466$. Il faut 136 boîtes de plus, soit environ 41 %, et 272 € par an. Avec 50 cycles par an, on évite en moyenne 2 ruptures : le passage est rentable si une rupture coûte plus de 136 €.
:::

:::propriete id=prop-conditions titre="Quand la formule convient"
Elle suppose des ventes indépendantes d'un jour à l'autre, et une demande pendant le délai proche de la loi normale. Si les jours forts se suivent, elle donne trop peu de stock. Pour une pièce de rechange rare, elle convient mal.
:::

:::methode titre="Vérifier après coup"
1. Compter les cycles, puis ceux qui ont connu une rupture.
2. Comparer au nombre attendu : 5 % des cycles pour un service de 95 %.
3. Si l'écart est grand, mesurer de nouveau les ventes et les délais réels.
:::

:::point id=P4 type=nombre reponse="170" unite="boîtes"
L'écart-type pendant l'attente est de 250 boîtes. Combien de boîtes de plus pour passer de 95 % (coefficient 1,65) à 99 % (coefficient 2,33) ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Notre stock de sécurité est trop gros. Que faites-vous ? »"
On cherche d'où vient l'imprévu avant de couper.

--- solution ---

« Je sépare ce qui vient des ventes et ce qui vient du délai. Si le délai pèse le plus, je travaille avec le fournisseur sur la régularité de ses dates. Ensuite, je regarde le taux visé article par article : là où manquer est peu grave, je le baisse. » On n'a pas réduit la marge à l'aveugle.
:::

## Récapitulatif {#S7}

:::resume
- Commander pour la moyenne : une rupture sur deux environ.
- Jours indépendants : l'écart-type suit la racine du délai.
- Un délai irrégulier ajoute sa variance.
- Le coefficient règle le service par cycle.
- De 95 à 99 % : environ 41 % de sécurité en plus.
- Pièces rares, jours liés : formule à éviter.
:::

:::references
- [chopra-delais] couvre : le délai incertain et le stock de sécurité. En anglais.
- [mit-esd-260j] couvre : les stocks et la prévision. En anglais.
- [hyndman-prevision] couvre : la prévision et son erreur. En anglais.
:::
