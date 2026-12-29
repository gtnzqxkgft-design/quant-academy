## La veille d'une annonce {#S1}

:::presentation
Une option seule parie sur une hausse ou sur une baisse. En en combinant deux, trois ou quatre, on parie sur un mouvement, sur le calme, ou sur un petit morceau de hausse. Ce chapitre construit les montages les plus utilisés, et montre où chacun fait mal.
:::

:::objectifs
- Construire un écart, un straddle, un strangle, un papillon et un tunnel.
- Tracer leur gain net, avec ses seuils, son maximum et son minimum.
- Dire sur quoi chaque montage gagne, et ce qu'il risque.
:::

Tous les prix de ce chapitre sont inventés. Rien ici n'est un conseil d'achat ou de vente. Vendre des options à découvert peut faire perdre bien plus que la somme encaissée.

**La méthode, toujours la même.** On calcule ce que rapporte chaque option à l'échéance, on additionne, puis on retire le prix payé au départ. On néglige ici les intérêts sur ce prix.

## L'écart {#S2}

:::definition id=def-ecart titre="Écart"
Un écart haussier est un call acheté à $K_1$, et un call vendu plus haut, à $K_2$. Il coûte $c = C_1 - C_2$. Son gain net va de $-c$ à $K_2 - K_1 - c$, avec un seuil à $K_1 + c$.
:::

L'écart baissier fait la même chose avec des puts : on achète celui du haut, on vend celui du bas.

:::point id=P1 type=nombre reponse="7" unite="€"
Écart haussier 100-110, payé 3 €. Quel est le gain net maximum ? (exemple fictif)
:::

## Parier sur le mouvement {#S3}

:::definition id=def-straddle titre="Straddle et strangle"
Un straddle est un call et un put achetés au même prix d'exercice $K$. Payé $c$, il gagne en dessous de $K - c$ et au-dessus de $K + c$. Un strangle utilise un put plus bas et un call plus haut : il coûte moins, mais demande un plus grand mouvement.
:::

:::attention
Celui qui **vend** un straddle encaisse $c$, mais sa perte n'a pas de limite si l'action s'envole.
:::

:::point id=P2 type=nombre reponse="56" unite="€"
Straddle à 50 €, payé 6 € en tout. Au-dessus de quel cours final gagnes-tu ? (exemple fictif)
:::

## Parier sur le calme {#S4}

:::definition id=def-papillon titre="Papillon"
Un papillon est un call acheté à $K - d$, deux calls vendus à $K$, et un call acheté à $K + d$. Payé $c$, il gagne au mieux $d - c$, au centre, et il perd au pire $c$.
:::

:::propriete id=prop-papillon titre="Deux écarts"
Un papillon est un écart $K - d$, $K$ acheté, et un écart $K$, $K + d$ vendu.
:::

:::demonstration de=prop-papillon
L'écart acheté donne : plus un call à $K - d$, moins un call à $K$. L'écart vendu donne : moins un call à $K$, plus un call à $K + d$. La somme a bien deux calls vendus au centre, et un acheté de chaque côté.
:::

:::point id=P3 type=nombre reponse="8.5" unite="€"
Papillon 90-100-110, payé 1,50 €. Quel est son gain net maximum ? (exemple fictif)
:::

## Protéger sans payer {#S5}

:::definition id=def-tunnel titre="Tunnel"
Un tunnel protège une action que l'on possède : on achète un put en bas, et l'on vend un call en haut pour le payer. La valeur finale reste entre les deux prix d'exercice. On renonce aux hausses au-delà du plus haut.
:::

:::point id=P4 type=nombre reponse="5" unite="€"
Ton action vaut 100 €. Tunnel gratuit : put à 95 €, call vendu à 108 €. Quelle est ta perte maximum ? (exemple fictif)
:::

## Choisir son montage {#S6}

| Je pense que l'action… | Montage | Pire cas |
|---|---|---|
| montera un peu | écart haussier | le prix payé |
| baissera un peu | écart baissier | le prix payé |
| bougera fort, sans savoir où | straddle, strangle | le prix payé |
| ne bougera pas | papillon | le prix payé |
| pourrait chuter, et je la possède | tunnel | la chute jusqu'au put |

:::propriete id=prop-agitation titre="L'agitation attendue"
Le prix d'une option monte avec l'agitation que le marché attend. Un straddle acheté gagne donc aussi quand cette attente augmente, et il perd quand elle retombe, même si l'action ne bouge pas.
:::

:::point id=P5 type=nombre reponse="5" unite="%"
Une action vaut 120 €, et le straddle à ce prix coûte 6 €. Quel mouvement minimum, en pour cent, faut-il pour ne rien perdre ? (exemple fictif)
:::

## Comme un quant {#S7}

:::exemple titre="La question d'entretien"
« Une entreprise publie ses résultats demain. Le straddle coûte 8 % du cours. Tu l'achètes ? » (exemple fictif)

--- solution ---

1. **Traduire.** Il faut un mouvement de plus de 8 %, dans un sens ou dans l'autre.
2. **Comparer.** De combien l'action a-t-elle bougé, lors des annonces précédentes ? Si c'est 5 % en moyenne, le prix est élevé.
3. **Nommer le piège.** Après l'annonce, l'agitation attendue retombe : je ne peux pas compter sur une revente au même prix.
4. **Proposer.** Si je pense que c'est trop cher, je ne vends pas un straddle nu. J'ajoute des options aux bords, pour limiter la perte.
5. **Dire ma limite.** Je donne la somme maximum que j'accepte de perdre, avant de parler du gain.
:::

**Ton tour.** Dessine, sans aucun nombre, le profil d'un straddle vendu. Puis ajoute un put acheté plus bas et un call acheté plus haut. Quelle forme reconnais-tu ?

## Récapitulatif {#S8}

:::resume
- Gain net : la somme des options, moins le prix payé.
- Écart : une marche, entre deux prix d'exercice.
- Straddle : un V, pour un grand mouvement.
- Papillon : une tente, pour le calme.
- Tunnel : un plancher, payé par un plafond.
- Toujours chercher le pire cas en premier.
:::

:::references
- [hull-options] couvre : les écarts, les combinaisons et leurs profils de gain ; en anglais.
- [cfa-programme] couvre : le tunnel et la couverture d'une action que l'on possède ; en anglais.
:::
