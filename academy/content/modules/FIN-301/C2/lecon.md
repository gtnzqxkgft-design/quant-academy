## Dormir ce mois-ci {#S1}

:::presentation
Se couvrir, c'est prendre à terme une position qui gagne quand la tienne perd. Ce chapitre donne le sens, la dose et le nombre de contrats, puis montre ce qu'une couverture ne peut pas enlever.
:::

:::objectifs
- Choisir entre acheter et vendre des futures.
- Calculer le prix obtenu, et comprendre le risque de base.
- Trouver le ratio de variance minimale et le nombre de contrats.
- Régler le bêta d'un portefeuille d'actions.
:::

Tous les prix et toutes les entreprises de ce chapitre sont inventés. Rien ici n'est un conseil d'achat ou de vente.

## Dans quel sens ? {#S2}

:::definition id=def-couverture titre="Couverture"
Une couverture est une position à terme qui compense les variations d'une autre position. Celui qui possède ou produira une marchandise **vend** à terme. Celui qui devra l'acheter **achète** à terme.
:::

:::point id=P1 type=nombre reponse="101" unite="€"
Tu as vendu un futures à 100 €. À la fin, tu vends ta marchandise 95 €, et le futures vaut 94 €. Combien reçois-tu en tout ? (exemple fictif)
:::

## Ce qui passe à travers {#S3}

:::definition id=def-base titre="Base"
La base est le prix comptant, moins le prix du futures : $b = S - F$.
:::

:::propriete id=prop-prix titre="Prix obtenu"
On vend un futures à $F_1$. À la fin, le prix total reçu est $F_1 + b_2$, où $b_2$ est la base finale.
:::

:::demonstration de=prop-prix
On vend la marchandise à $S_2$. Le futures rapporte $F_1 - F_2$. Le total est $S_2 + F_1 - F_2 = F_1 + (S_2 - F_2) = F_1 + b_2$. Le niveau du prix a disparu : seule la base finale reste inconnue.
:::

:::point id=P2 type=nombre reponse="48" unite="€"
Tu as vendu un futures à 50 €. La base finale est de −2 €. Quel prix total reçois-tu ? (exemple fictif)
:::

## La bonne dose {#S4}

:::propriete id=prop-ratio titre="Ratio de variance minimale"
Le ratio qui rend la position la moins agitée est $h^{*} = \rho\,\frac{\sigma_S}{\sigma_F}$, où $\rho$ est la corrélation entre les variations du comptant et du futures. La part de variance effacée est alors $\rho^2$.
:::

:::demonstration de=prop-ratio
Pour une unité de marchandise et $h$ futures vendus, la variance est $V(h) = \sigma_S^2 - 2h\rho\sigma_S\sigma_F + h^2\sigma_F^2$. C'est une parabole tournée vers le haut. Sa dérivée, $-2\rho\sigma_S\sigma_F + 2h\sigma_F^2$, s'annule en $h^{*} = \rho\sigma_S \div \sigma_F$. En remplaçant, il reste $\sigma_S^2(1 - \rho^2)$ : la part $\rho^2$ a disparu.
:::

$h^{*}$ est aussi la pente de la droite de régression des variations du comptant sur celles du futures : la covariance, divisée par la variance du futures.

:::point id=P3 type=nombre reponse="0.5" tolerance="0.001"
Corrélation : 0,6. Écart-type de la marchandise : 5 €. Écart-type du futures : 6 €. Quel est le ratio optimal ? (exemple fictif)
:::

## Compter les contrats {#S5}

:::propriete id=met-contrats titre="Nombre de contrats"
Pour couvrir une quantité $Q$ avec des contrats de taille $c$, on prend $N = h^{*} \times Q \div c$, arrondi à l'unité la plus proche.
:::

:::attention
Au-delà de ce nombre, on ne se protège plus : on parie dans l'autre sens.
:::

:::point id=P4 type=nombre reponse="20"
Tu couvres 4 000 tonnes, avec un ratio de 0,5. Un contrat porte sur 100 tonnes. Combien de contrats ? (exemple fictif)
:::

## Régler son bêta {#S6}

:::propriete id=prop-beta titre="Changer le bêta"
Un portefeuille de valeur $V$ a un bêta $\beta$. Un contrat sur l'indice vaut $A$. Pour l'amener au bêta $\beta'$, on vend $N = (\beta - \beta')\,V \div A$ contrats. Si ce nombre est négatif, on achète.
:::

:::demonstration de=prop-beta
Quand l'indice varie de $x$ %, le portefeuille varie en moyenne de $\beta x V$, et les $N$ contrats vendus de $-N x A$. L'ensemble varie de $x(\beta V - NA)$. On veut que ce soit $x\beta' V$ : donc $NA = (\beta - \beta')V$.
:::

:::point id=P5 type=nombre reponse="30"
Portefeuille de 2 millions d'euros, bêta de 1,5. Un contrat sur l'indice vaut 100 000 €. Combien en vendre pour un bêta nul ? (exemple fictif)
:::

## Comme un quant {#S7}

:::exemple titre="La question d'entretien"
« Tu gères 50 millions d'euros d'actions, avec un bêta de 0,9. Tu veux traverser une élection sans risque de marché. Que fais-tu ? » (exemple fictif, contrat de 45 000 €)

--- solution ---

1. **Le sens.** Je possède, donc je vends des futures sur l'indice.
2. **Le nombre.** 0,9 × 50 000 000 ÷ 45 000 = 1 000 contrats.
3. **Ce qui reste.** Mes actions ne suivent pas exactement l'indice : il reste leur risque propre.
4. **L'argent.** Si l'indice monte de 5 %, je dois verser 1 000 × 45 000 × 5 % = 2 250 000 €. Je garde cette somme de côté.
5. **La sortie.** Après l'élection, je rachète les contrats. Mes actions n'ont pas bougé de place.
:::

**Ton tour.** Choisis une entreprise que tu connais. Quel prix lui fait le plus peur : celui de l'énergie, d'une matière, d'une monnaie ? Achèterait-elle ou vendrait-elle à terme ? Quel futures ressemble le plus à ce prix ?

## Récapitulatif {#S8}

:::resume
- Je possède : je vends à terme. J'achèterai : j'achète à terme.
- Prix obtenu : $F_1$, plus la base finale.
- Dose : $h^{*} = \rho\,\sigma_S \div \sigma_F$.
- Part de variance effacée : $\rho^2$.
- Contrats sur indice : $(\beta - \beta')V \div A$.
- Une couverture se finance.
:::

:::references
- [hull-options] couvre : la couverture par futures, la base et le ratio de variance minimale ; en anglais.
- [cfa-programme] couvre : une vue d'ensemble de l'usage des produits dérivés ; en anglais.
:::
