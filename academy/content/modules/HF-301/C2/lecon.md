## Le pari à l'envers {#S1}

:::presentation
La vente à découvert permet de gagner quand une action baisse, mais sa perte n'a pas de limite. Ce chapitre explique sa mécanique, ses coûts et ses dangers, puis apprend à mesurer un portefeuille qui achète et qui vend en même temps.
:::

:::objectifs
- Décrire une vente à découvert, et calculer son gain net.
- Expliquer la garantie, le rappel et l'étranglement.
- Calculer les expositions brute et nette.
- Calculer le bêta d'un fonds, et le rendre nul.
:::

Les cours, les taux et les fonds de ce chapitre sont inventés.

## Emprunter, vendre, racheter {#S2}

:::definition id=def-short titre="Vente à découvert"
On **emprunte** une action, on la **vend**, on la **rachète** plus tard, on la **rend**. Le gain par action est le prix de vente, moins le prix de rachat. L'emprunteur verse au prêteur les dividendes tombés entre-temps.
:::

Le gain est au plus égal au prix de vente. La perte n'a pas de limite, car un cours peut monter sans plafond.

:::point id=P1 type=nombre reponse="60" unite="€"
Tu vends à découvert 10 actions à 30 €, et tu les rachètes à 24 €. Quel est ton gain ?
:::

## Ce que coûte l'emprunt {#S3}

:::definition id=def-couts titre="Garantie et coût d'emprunt"
- **Garantie** (*collateral*) : un dépôt un peu supérieur à la valeur des titres, ajusté chaque jour.
- **Coût d'emprunt** : un taux annuel sur la valeur des titres. Presque nul pour une grande société, très élevé quand les titres sont rares.
:::

:::point id=P2 type=nombre reponse="1200" unite="€"
Tu empruntes pour 40 000 € de titres pendant un an, à 3 %. Combien coûte l'emprunt ?
:::

## Ce qui peut mal tourner {#S4}

:::definition id=def-risques titre="Trois dangers"
- **Hausse sans limite** : la position grossit à mesure qu'elle perd.
- **Rappel** : le prêteur peut reprendre ses titres. Il faut alors en trouver d'autres, ou racheter au cours du jour.
- **Étranglement** (*short squeeze*) : les vendeurs rachètent tous ensemble, et leurs achats font monter le cours.
:::

:::point id=P3 type=nombre reponse="60" unite="%"
Une action vendue à découvert à 25 € monte à 40 €. Quelle est la perte, en % du prix de vente ?
:::

## Brute et nette {#S5}

:::definition id=def-expo titre="Expositions"
Avec un capital $C$, des achats $L$ et des ventes à découvert $S$ :
$$\text{brute} = \frac{L + S}{C} \qquad \text{nette} = \frac{L - S}{C}$$
La brute mesure la taille des paris. La nette dit de quel côté le fonds penche. Le mot « levier » désigne souvent la brute, mais chaque fonds a sa définition : demande laquelle.
:::

:::point id=P4 type=nombre reponse="25" unite="%"
Capital : 100 M€. Achats : 70 M€. Ventes à découvert : 45 M€. Quelle est l'exposition nette ?
:::

## Neutre, vraiment ? {#S6}

:::propriete id=prop-beta titre="Bêta d'un portefeuille long-short"
Avec des achats de poids $w_L$ et de bêta $\beta_L$, et des ventes de poids $w_S$ et de bêta $\beta_S$ :
$$\beta_P = w_L \beta_L - w_S \beta_S$$
Il est nul pour $w_S = w_L \frac{\beta_L}{\beta_S}$.
:::

:::demonstration de=prop-beta
Le rendement du fonds est la somme des rendements, chacun multiplié par son poids. Une vente a un poids négatif, $-w_S$. Le bêta est une covariance divisée par une variance, donc il s'additionne de la même façon : $w_L \beta_L + (-w_S) \beta_S$. En posant ce nombre égal à 0, on trouve $w_S \beta_S = w_L \beta_L$, puis $w_S$.
:::

Les deux neutralités, en montant et en bêta, ne se confondent que si $\beta_L = \beta_S$.

:::point id=P5 type=nombre reponse="-0.4"
Achats : une fois le capital, bêta 0,6. Ventes : une fois le capital, bêta 1. Quel est le bêta du fonds ?
:::

## Comme un quant {#S7}

:::exemple titre="Lire la fiche d'un fonds"
Un fonds annonce : brute 250 %, nette 10 %, bêta 0,05. Que comprends-tu ?

--- solution ---

1. **Taille** : 2,50 € en jeu pour 1 € de capital. Le fonds emprunte, ou utilise des dérivés.
2. **Côté** : 130 % d'achats, 120 % de ventes. Il penche à peine vers la hausse.
3. **Marché** : si la Bourse perd 20 %, il devrait perdre environ 1 %.
4. **Conclusion** : son résultat dépend presque entièrement du choix des titres. Il peut donc perdre beaucoup, un jour où la Bourse ne bouge pas.
:::

**Ton tour.** Choisis deux entreprises du même secteur. Laquelle achèterais-tu, laquelle vendrais-tu ? Écris ce qui te donnerait tort.

## Récapitulatif {#S8}

:::resume
- Emprunter, vendre, racheter, rendre.
- Coûts : emprunt, garantie, dividendes.
- Perte sans limite, rappel, étranglement.
- Brute : la taille. Nette : le côté.
- Bêta : $w_L \beta_L - w_S \beta_S$.
- Neutre en montant n'est pas neutre en bêta.
:::

:::references
- [cfa-programme] couvre : la vente à découvert, le levier et les expositions d'un fonds ; en anglais.
- [bkm-investments] couvre : la vente à découvert, ses garanties et le bêta d'un portefeuille ; en anglais.
:::
