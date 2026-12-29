## Cinquante euros, tout de suite {#S1}

:::presentation
On peut dire beaucoup de choses sur le prix d'une option sans aucun modèle, juste en refusant les gains gratuits. Ce chapitre démontre ces limites, puis répond à une question très concrète : faut-il exercer une option américaine avant la fin ?
:::

:::objectifs
- Démontrer les limites des prix des calls et des puts.
- Construire le gain certain quand une limite est franchie.
- Dire pourquoi on n'exerce pas un call trop tôt, sauf avant un dividende.
- Dire quand il faut exercer un put avant la fin.
:::

Tous les prix de ce chapitre sont inventés. Rien ici n'est un conseil d'achat ou de vente. On suppose que l'on peut emprunter, placer, et vendre une action à découvert, sans frais.

**Notations.** $S$ est le cours de l'action, $K$ le prix d'exercice, et $f$ la valeur aujourd'hui de 1 € payé à l'échéance. $C$ et $P$ sont les prix du call et du put.

## Entre deux limites {#S2}

:::propriete id=prop-call titre="Limites d'un call européen"
Si l'action ne verse pas de dividende, $S - Kf \leq C \leq S$, et $C \geq 0$.
:::

:::demonstration de=prop-call
**Le haut.** L'action permet de faire tout ce que permet le call, sans rien payer de plus. Le call ne peut donc pas coûter plus cher.

**Le bas.** Compare deux paniers. Le premier contient le call, et $Kf$ euros placés. Le second contient l'action. À la fin, le premier vaut le plus grand des deux nombres, $S_T$ ou $K$. Le second vaut $S_T$. Le premier vaut donc toujours au moins autant : $C + Kf \geq S$.
:::

:::propriete id=prop-put titre="Limites d'un put européen"
Si l'action ne verse pas de dividende, $Kf - S \leq P \leq Kf$, et $P \geq 0$.
:::

:::demonstration de=prop-put
**Le haut.** Le put rapporte au mieux $K$, à la fin. Cela vaut $Kf$ aujourd'hui.

**Le bas.** Le panier « put et action » vaut à la fin le plus grand des deux nombres, $S_T$ ou $K$ : au moins $K$. Donc $P + S \geq Kf$.
:::

:::point id=P1 type=nombre reponse="24" unite="€"
Une action sans dividende vaut 100 €. Un call européen à 80 €, facteur 0,95. Quel est son prix minimum ? (exemple fictif)
:::

## Ne pas exercer un call {#S3}

:::propriete id=prop-callam titre="Call américain sans dividende"
Si l'action ne verse pas de dividende et si les taux ne sont pas négatifs, on n'a jamais intérêt à exercer un call américain avant la fin. Il vaut donc autant que le call européen.
:::

:::demonstration de=prop-callam
Le call américain donne au moins autant de droits que l'européen : $C \geq S - Kf$. Comme $f \leq 1$, on a $S - Kf \geq S - K$. Le vendre rapporte donc au moins autant que l'exercer. Le droit d'exercer tôt ne sert jamais : il ne vaut rien.
:::

:::attention
« Ne pas exercer » ne veut pas dire « garder ». Pour prendre son gain, on **vend** le call.
:::

:::point id=P2 type=nombre reponse="4" unite="€"
Un call américain se vend 34 €. L'exercer rapporterait 30 €. Combien perds-tu en l'exerçant ? (exemple fictif)
:::

## Exercer un put {#S4}

:::propriete id=prop-putam titre="Put américain"
$P \geq K - S$. Si l'action tombe assez bas et si les taux sont positifs, il faut exercer tout de suite. C'est certain dès que $S < K(1 - f)$.
:::

:::demonstration de=prop-putam
Si $P$ était plus petit que $K - S$, on achèterait le put et l'action, puis l'on exercerait aussitôt, avec un gain. Ensuite, un put gardé jusqu'à la fin rapporte au mieux $K$ à cette date, soit $Kf$ aujourd'hui. L'exercice immédiat rapporte $K - S$. Il est plus grand dès que $K - S > Kf$, donc dès que $S < K(1 - f)$.
:::

:::propriete id=prop-parite-am titre="Parité des options américaines"
Sans dividende, $S - K \leq C - P \leq S - Kf$.
:::

:::demonstration de=prop-parite-am
**À droite.** Le call américain vaut autant que l'européen, et le put américain vaut au moins autant que l'européen. La parité européenne donne $C - P_{eur} = S - Kf$, donc $C - P \leq S - Kf$.

**À gauche.** Compare « call et $K$ euros placés » avec « action et put américain ». Si le put est exercé en route, le second panier vaut $K$ à cet instant : les $K$ euros placés valent déjà au moins autant. S'il ne l'est pas, le second vaut à la fin le plus grand de $S_T$ et $K$, et le premier au moins autant. Donc $C + K \geq S + P$.
:::

:::point id=P3 type=nombre reponse="6" unite="€"
Tu exerces un put, et tu reçois 200 € un an plus tôt que prévu. Tu les places à 3 %. Combien d'intérêts reçois-tu ? (exemple fictif)
:::

## La veille d'un dividende {#S5}

:::propriete id=prop-div titre="Call américain et dividende"
Le seul moment où l'on peut avoir intérêt à exercer un call tôt est juste avant un dividende. Si ce dividende est plus petit que $K(1 - f)$, où $f$ va jusqu'à l'échéance, on n'exerce pas.
:::

:::demonstration de=prop-div
Entre deux dividendes, on peut toujours attendre la veille du suivant : on paie plus tard, et l'on garde le choix. La veille d'un dernier dividende $D$, exercer donne $S - K$. Ne pas exercer laisse un call sur une action qui vaudra $S - D$, donc au moins $S - D - Kf$. Attendre est meilleur dès que $S - D - Kf \geq S - K$, donc dès que $D \leq K(1 - f)$.
:::

:::point id=P4 type=nombre reponse="3" unite="€"
Demain, un dividende de 5 €. Exercer ton call aujourd'hui te coûte 2 € d'intérêts. Quel est l'avantage, dividende moins intérêts ? (exemple fictif)
:::

## Plusieurs prix d'exercice {#S6}

:::propriete id=prop-ecart titre="Deux calls européens"
Pour deux prix d'exercice $K_1 < K_2$ et la même échéance, $0 \leq C_1 - C_2 \leq (K_2 - K_1)f$.
:::

:::demonstration de=prop-ecart
À la fin, le premier call rapporte au moins autant que le second, et l'écart ne dépasse jamais $K_2 - K_1$. Aujourd'hui, l'écart des prix est donc entre 0 et $(K_2 - K_1)f$.
:::

:::propriete id=prop-milieu titre="Trois calls régulièrement espacés"
Si $K_2$ est au milieu de $K_1$ et $K_3$, alors $C_2 \leq \frac{C_1 + C_3}{2}$.
:::

:::demonstration de=prop-milieu
Le montage « un call $K_1$, un call $K_3$, moins deux calls $K_2$ » s'appelle un papillon. À la fin, il rapporte 0 sous $K_1$, monte jusqu'en $K_2$, redescend jusqu'en $K_3$, puis vaut 0. Il n'est jamais négatif : son prix ne l'est pas non plus.
:::

:::point id=P5 type=nombre reponse="9.5" unite="€"
Deux calls européens, à 60 € et 70 €, facteur 0,95. De combien leurs prix peuvent-ils différer, au maximum ? (exemple fictif)
:::

## Comme un quant {#S7}

:::exemple titre="La question d'entretien"
« Tu as un call américain très gagnant. L'exerces-tu ? »

--- solution ---

1. **Je demande s'il y a un dividende.** Sans dividende, non : je le vends.
2. **Je le prouve.** $C \geq S - Kf$, et $S - Kf$ est au moins égal à $S - K$.
3. **Avec un dividende**, je regarde la veille. Je compare le dividende à $K(1 - f)$.
4. **Je parle du put.** Là, on reçoit $K$ : si l'action est très basse, on exerce.
5. **Je donne une limite.** En vrai, vendre coûte des frais, et les options très gagnantes se vendent parfois mal. Le raisonnement reste le même, avec un petit écart.
:::

**Ton tour.** Explique à voix haute, sans aucune formule, pourquoi la réponse change entre un call et un put. Une phrase suffit.

## Récapitulatif {#S8}

:::resume
- Call : entre $S - Kf$ et $S$. Put européen : entre $Kf - S$ et $Kf$.
- Une limite franchie donne un gain certain.
- Call sans dividende : on le vend, on ne l'exerce pas.
- Put américain : exercer tôt si l'action est très basse.
- Dividende : comparer à $K(1 - f)$, la veille.
:::

:::references
- [hull-options] couvre : les limites des prix et l'exercice anticipé, avec ou sans dividende ; en anglais.
- [cfa-programme] couvre : les facteurs qui font bouger le prix d'une option ; en anglais.
:::
