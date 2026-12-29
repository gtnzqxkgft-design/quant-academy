## Un gain qui s'évapore {#S1}

:::presentation
Un backtest sans frais répond à une question que personne ne se pose. Chaque échange coûte : une moitié de fourchette, une commission, un impact qui grandit avec la taille, parfois un emprunt de titres. Ce chapitre chiffre chacun de ces coûts et cherche celui qui efface tout le gain.
:::

:::objectifs
- Calculer le coût d'un aller-retour.
- Estimer l'impact d'un ordre selon sa part du volume.
- Relier la rotation d'un portefeuille à ses frais annuels.
- Trouver le coût et la taille qui annulent le gain.
:::

## La fourchette {#S2}

:::definition id=def-fourchette titre="Fourchette, commission, glissement"
- **Fourchette** : écart entre le prix demandé par les vendeurs et le prix proposé par les acheteurs. Un ordre immédiat paie la moitié, par rapport au milieu.
- **Commission** : somme prise par l'intermédiaire, souvent un pourcentage du montant.
- **Glissement** : écart entre le prix prévu par ton programme et le prix obtenu.
:::

:::exemple titre="Un aller-retour"
Achat à 100,10 €, vente à 99,90 €, commission de 0,05 % par ordre. Que coûte un aller-retour, en % du milieu ?

--- solution ---

La fourchette vaut $0{,}20 \div 100 = 0{,}2$ %. Les deux commissions valent $0{,}1$ %. Total : 0,3 %.
:::

Pour un gros ordre, le meilleur prix ne suffit pas : on sert les quantités disponibles l'une après l'autre, et le prix moyen s'éloigne.

:::point id=P1 type=nombre reponse="0,05" unite=%
La fourchette vaut 0,10 % du cours. Combien coûte **un seul** ordre, par rapport au milieu, en % ?
:::

## L'impact {#S3}

:::propriete id=prop-impact titre="Modèle en racine carrée"
Pour un ordre de $Q$ titres, sur une action qui en échange $V$ par jour, avec une volatilité quotidienne $\sigma$ :
$$\text{impact} \approx Y \, \sigma \sqrt{\frac{Q}{V}}.$$
$Y$ est un nombre proche de 1, à estimer sur ses propres ordres. Ce chapitre prend $Y = 1$.
:::

C'est une régularité observée, pas une loi exacte. Elle dit deux choses : le premier titre coûte plus que le dernier, et le coût total en euros grandit plus vite que la taille.

:::exemple titre="Un ordre quatre fois plus gros"
Que devient le coût d'impact, en euros ?

--- solution ---

L'impact en % double, car $\sqrt{4} = 2$. Le montant est multiplié par 4. Le coût en euros est donc multiplié par 8.
:::

:::attention
Limite la taille de chaque ordre de ton backtest à une petite part du volume. Au-delà, le modèle lui-même n'est plus fiable.
:::

:::point id=P2 type=nombre reponse="0,4" unite=%
Volatilité du jour : 2 %. Ton ordre représente 4 % du volume. Quel impact donne le modèle, en % ?
:::

## La rotation {#S4}

:::definition id=def-rotation titre="Rotation"
Entre deux dates, avec les poids $w_i$ avant et $w_i'$ après, sans apport ni retrait :
$$\text{rotation} = \frac{1}{2} \sum_i \lvert w_i' - w_i \rvert.$$
C'est la part du portefeuille vendue, puis rachetée ailleurs. Une rotation de 100 % correspond à un aller-retour sur tout le portefeuille.
:::

:::methode titre="Du brut au net"
1. Calcule la rotation de chaque date, puis additionne sur l'année.
2. Multiplie par le coût d'un aller-retour.
3. Retire ce total du gain brut.
:::

Une **bande d'inaction** réduit la rotation : on ne bouge que si l'écart avec la cible dépasse un seuil.

:::point id=P3 type=nombre reponse="6" unite=%
Une stratégie renouvelle tout son portefeuille 24 fois par an. Un aller-retour coûte 0,25 %. Combien paie-t-elle par an, en % ?
:::

## Le point mort {#S5}

:::propriete id=prop-pointmort titre="Coût qui annule le gain"
Si le gain brut annuel est $G$ et le nombre de rotations $n$, le gain net est $G - n\,c$. Il s'annule pour
$$c^{*} = \frac{G}{n}.$$
:::

:::demonstration de=prop-pointmort
Le gain net est une fonction affine de $c$, de pente $-n$. Elle s'annule quand $n\,c = G$, donc quand $c = G/n$.
:::

La vente à découvert ajoute un coût qui court tous les jours : l'emprunt des titres, plus les dividendes à rembourser au prêteur. Il est faible pour les grandes actions, et peut être très élevé pour les titres rares.

:::point id=P4 type=nombre reponse="0,2" unite=%
Gain brut : 9 % par an. Rotations : 45 par an. Quel coût par rotation annule le gain, en % ?
:::

## Comme un quant {#S6}

:::exemple titre="La capacité d'une stratégie"
Une stratégie gagne 10 % brut. Son coût annuel, en %, vaut $2\sqrt{Q}$, avec $Q$ en millions d'euros. Jusqu'à quelle taille gagne-t-elle de l'argent ?

--- solution ---

On résout $2\sqrt{Q} = 10$, donc $\sqrt{Q} = 5$ et $Q = 25$ millions d'euros. Bien avant cette taille, le gain par euro investi a déjà beaucoup baissé.
:::

Avant de croire un résultat, relance-le avec des coûts doublés. S'il ne survit pas, il dépend surtout de ton estimation des frais.

## Récapitulatif {#S7}

:::resume
- Un ordre : demi-fourchette, commission, impact.
- Impact : volatilité fois racine de la part du volume.
- Frais annuels : rotations fois coût.
- Point mort : gain divisé par rotations.
- Vente à découvert : ajoute l'emprunt.
:::

:::references
- [python-tutoriel-fr] couvre : les fonctions, les conditions et les boucles des programmes.
- [openstax-finance] couvre : les frais et le fonctionnement des échanges de titres.
:::
