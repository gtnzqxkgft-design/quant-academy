## Cent prêts, cinq absents {#S1}

:::presentation
Un taux de $7$ % est écrit en gros sur un dossier. Combien de clients peuvent faire défaut avant que ce prêt rapporte moins qu'un prêt à l'État ? Le nombre n'est écrit nulle part, mais il est déjà dans le taux. On va d'abord compter des dossiers, puis donner un prix à une promesse, puis faire le chemin à l'envers. En route, on verra pourquoi ce nombre n'est pas une prévision, et pourquoi deux titres de la même société n'ont pas le même taux.
:::

:::objectifs
- Calculer le rendement moyen d'un groupe de prêts, défauts et recouvrement compris.
- Trouver le prix d'une promesse incertaine, puis son spread de crédit.
- Extraire d'un taux la probabilité de défaut implicite, exactement et de tête.
- Séparer la perte moyenne et la prime de risque.
- Lire une note de crédit, un rang, et relier le rang au taux.
:::

Dans tout le chapitre, un titre fait un seul versement, dans un an, sauf mention contraire. On ignore impôts et frais. L'État est supposé sans défaut, par simplification. Entreprises, prix, taux et nombres de défauts sont des exemples fictifs.

:::definition id=def-recouvrement titre="Défaut et taux de recouvrement"
Un emprunteur fait **défaut** quand il ne paie pas ce qu'il doit à la date prévue.

Le **taux de recouvrement** $R$ est la part du **montant promis** que le prêteur récupère malgré tout. Ici, elle est reçue à l'échéance. La part perdue est $1-R$.
:::

Prêter $100$ € à $8$ %, c'est se faire promettre $108$ €. Avec $R = 30$ %, un défaut laisse $32{,}40$ € et fait perdre $75{,}60$ €.

:::exemple titre="Un tiroir de cent prêts"
Exemple fictif. Cent prêts de $100$ €, à $12$ % sur un an. Sept défauts, $R = 40$ %. Que rapporte l'ensemble ?

--- solution ---

1. Ceux qui paient : $93 \times 112 = 10\,416$ €.
2. Les sept autres : $7 \times 0{,}4 \times 112 = 313{,}60$ €.
3. Total : $10\,729{,}60$ € pour $10\,000$ € prêtés, soit $7{,}30$ %.
:::

:::attention
Le rendement **promis** est celui que l'on touche si tout le monde paie. Le rendement **moyen** compte aussi les défauts. On ne passe pas de l'un à l'autre en retirant un point par défaut.
:::

:::point id=P1 type=nombre reponse="103845" unite="€" tolerance="1"
Exemple fictif. Tu prêtes $1\,000$ € à chacune de $100$ entreprises, à $5$ % sur un an. Deux font défaut ; on récupère $45$ % du montant promis. Combien reçois-tu en tout, en € ?
:::

## Combien vaut une promesse qui peut casser ? {#S2}

:::definition id=def-prix-risque titre="Probabilité de défaut et prix d'une promesse"
La **probabilité de défaut** $p$ est la part des emprunteurs semblables qui font défaut dans l'année.

Pour $1$ € promis dans un an, on reçoit en moyenne $(1-p) + pR$. Ramené à aujourd'hui au taux de l'État $r$, son prix est
$$\frac{(1-p)+pR}{1+r}$$
À ce prix, le titre rapporte **en moyenne** autant que l'État.
:::

Le taux de l'État suffit, car les défauts sont déjà retirés du flux.

:::definition id=def-spread titre="Spread de crédit"
Le **spread de crédit** $s$ est l'écart entre le rendement promis d'un titre et celui de l'État à la même échéance :
$$s = \frac{\text{montant promis}}{\text{prix}} - 1 - r$$
On le compte en points de base (pb) : $100$ pb $= 1$ point.
:::

Sur les marchés, on mesure aussi ce spread par rapport à d'autres taux de référence. Ici, la référence est toujours l'État.

:::exemple titre="Du nombre de défauts au spread"
Exemple fictif. Un titre promet $100$ €. $p = 2$ %, $R = 25$ %, $r = 3{,}5$ %.

--- solution ---

1. Flux moyen : $98 + 2 \times 0{,}25 = 98{,}50$ €.
2. Prix : $\dfrac{98{,}50}{1{,}035} \approx 95{,}17$ €.
3. Rendement promis : $\dfrac{100}{95{,}17} - 1 \approx 5{,}08$ %.
4. Spread : $5{,}08 - 3{,}50 = 1{,}58$ point, soit $158$ pb.
:::

:::attention
Un risque se compte une seule fois. Soit on corrige le flux et l'on garde le taux de l'État, soit on garde la promesse et l'on prend le rendement promis. Corriger les deux donne un prix trop bas.
:::

:::point id=P2 type=nombre reponse="94.96" unite="€" tolerance="0.02"
Exemple fictif. Un titre promet $100$ € dans un an. $p = 2{,}5$ %, $R = 20$ %, et l'État emprunte à $3{,}2$ %. À quel prix rapporte-t-il en moyenne autant que l'État, en € ?
:::

## Les défauts cachés dans un taux {#S3}

:::definition id=def-implicite titre="Probabilité de défaut implicite"
La **probabilité de défaut implicite** est la valeur de $p$ que suppose un prix, si ce prix couvre juste la perte moyenne :
$$p = \frac{s}{(1+r+s)(1-R)}$$
De tête, quand les taux et les défauts sont petits : $p \approx \dfrac{s}{1-R}$.
:::

:::propriete id=prop-implicite titre="Perte moyenne et spread"
Si un titre à un an rapporte en moyenne autant que l'État, alors
$$p(1-R) = \frac{s}{1+r+s}$$
:::

:::demonstration de=prop-implicite
**Idée.** Le même prix s'écrit de deux façons.

1. En corrigeant le flux : prix de $1$ € promis $= \dfrac{(1-p)+pR}{1+r} = \dfrac{1-p(1-R)}{1+r}$.
2. En corrigeant le taux, par définition du rendement promis $r+s$ : prix $= \dfrac{1}{1+r+s}$.
3. On égale et l'on multiplie par $1+r$ : $1 - p(1-R) = \dfrac{1+r}{1+r+s}$.
4. Donc $p(1-R) = 1 - \dfrac{1+r}{1+r+s} = \dfrac{s}{1+r+s}$.
5. Si $r$ et $s$ sont petits, $1+r+s$ est proche de $1$ : $s \approx p(1-R)$.
:::

:::exemple titre="Lire les défauts dans un taux"
Exemple fictif. Un titre promet $4{,}8$ % ; l'État, $2$ %. $R = 60$ %.

--- solution ---

1. Spread : $2{,}8$ points. De tête : $2{,}8 / 0{,}4 = 7$ défauts sur $100$.
2. Exactement : $p = \dfrac{0{,}028}{1{,}048 \times 0{,}4} \approx 6{,}68$ %.
:::

À spread égal, un recouvrement plus élevé signifie donc **plus** de défauts supposés : chacun coûte moins, il en faut davantage pour épuiser le même spread.

:::attention
Le raccourci se trompe quand les défauts sont nombreux. Avec $p = 30$ %, $R = 20$ % et $r = 3$ %, il annonce $24$ points de spread ; il en faut $32{,}5$. Ceux qui paient encore doivent couvrir la perte de tous.
:::

:::point id=P3 type=nombre reponse="5.70" unite="%" tolerance="0.02"
Exemple fictif. Un titre à un an promet $5{,}2$ % ; l'État, $2{,}2$ %. $R = 50$ %. Quelle est la probabilité de défaut implicite, en % ? Calcul exact.
:::

## Le prix et les archives se disputent {#S4}

:::definition id=def-prime titre="Perte moyenne et prime de risque"
Un spread de crédit contient au moins deux parts :
$$s \approx \underbrace{p(1-R)}_{\text{perte moyenne}} + \text{prime de risque}$$
où $p$ est ici la probabilité de défaut que l'on attend vraiment. La **prime de risque** rémunère celui qui porte l'incertitude.
:::

Deux raisons de demander une prime. Les défauts arrivent souvent par paquets, quand l'économie va mal et que le prêteur a déjà d'autres pertes. Et un petit titre peut être difficile à revendre vite, même si l'emprunteur paie.

:::exemple titre="Séparer les deux étages"
Exemple fictif. Spread de $260$ pb. On attend $1$ défaut sur $100$ par an, avec $R = 40$ %.

--- solution ---

1. Perte moyenne : $1 \times 0{,}6 = 0{,}6$ point, soit $60$ pb.
2. Prime : $260 - 60 = 200$ pb.
:::

:::attention
Une probabilité implicite n'est pas une prévision. Elle attribue tout le spread aux défauts, prime comprise : elle dépasse donc en général la fréquence attendue.
:::

:::point id=P4 type=nombre reponse="200" unite="pb" tolerance="5"
Exemple fictif. Un titre à un an a un spread de $300$ points de base. On attend $2$ défauts sur $100$, avec $R = 50$ %. Avec le raccourci, combien de points de base reste-t-il pour la prime de risque ?
:::

## Trois lettres et une file d'attente {#S5}

:::definition id=def-notation titre="Note de crédit"
Une **note de crédit** est l'avis d'une agence sur la capacité d'un emprunteur à payer.

| | S&P, Fitch | Moody's |
|---|---|---|
| Catégorie investissement | AAA, AA, A, BBB | Aaa, Aa, A, Baa |
| Haut rendement | BB, B, CCC… | Ba, B, Caa… |

La frontière passe entre BBB− et BB+, c'est-à-dire entre Baa3 et Ba1. Chez Moody's, 1, 2 et 3 classent dans une famille ; 3 est le plus fragile.
:::

:::attention
« Haut rendement » ne veut pas dire « en défaut ». Une note n'est ni un prix, ni une probabilité. Mais certains fonds, selon leur mandat, n'ont le droit de détenir que la catégorie investissement : franchir la frontière peut les obliger à vendre.
:::

Le risque de crédit ne se limite pas au défaut. Si le spread monte, le rendement exigé monte, et le prix baisse tout de suite : à peu près de la sensibilité multipliée par la hausse du spread, à taux de l'État inchangé.

:::definition id=def-rang titre="Rang d'une dette"
Le **rang** est l'ordre de passage au moment du partage. Une dette **garantie** est servie sur un gage. Une dette **senior** passe avant une dette **subordonnée**, qui a accepté d'attendre. Les actionnaires viennent en dernier.

Pour une même société, $p$ est le même ; un rang plus bas donne un $R$ plus faible, donc un spread plus élevé.
:::

L'ordre exact, et la part des créanciers servis avant tous les autres, dépendent du pays et du contrat.

:::exemple titre="Une file, trois recouvrements"
Exemple fictif. Il reste $45$ M€. Dette garantie : $20$ M€, avec un gage suffisant. Senior : $25$ M€. Subordonnée : $10$ M€.

--- solution ---

1. Garantis : $20$ sur $20$, $100$ %. Il reste $25$ M€.
2. Senior : $25$ sur $25$, $100$ %. Il ne reste rien.
3. Subordonnés : $0$ %. À un rang près, on récupère tout ou rien.
:::

:::point id=P5 type=nombre reponse="40" unite="%" tolerance="0.5"
Exemple fictif. Après un défaut, il reste $60$ M€. La société doit $24$ M€ à des prêteurs garantis (gage suffisant), $90$ M€ à des prêteurs senior et $30$ M€ à des subordonnés. Quel est le taux de recouvrement des prêteurs senior, en % ?
:::

## Comme en entretien {#S6}

Quatre réflexes. Ce rendement est-il promis, ou moyen ? Que récupère-t-on après un défaut ? Le nombre lu dans un prix est-il un seuil, ou une prévision ? Qu'est-ce qui peut faire bouger le prix sans aucun défaut ?

:::exemple titre="« Sept pour cent. On y va ? »"
Exemple fictif. Escalune promet $7$ % sur un an, l'État $3$ %, et $R = 40$ %.

--- solution ---

1. **Comment y penser.** Quatre points de spread, un défaut qui coûte $1{,}07 \times 0{,}6 = 0{,}642$ € par euro prêté : $p = 0{,}04 / 0{,}642 \approx 6{,}2$ %.
2. **À voix haute.** « Jusqu'à six défauts sur cent, ces prêts battent l'État ; au septième, non. C'est un seuil, pas une prévision. Je compare ce seuil à ce que j'attends pour des clients semblables, et je garde une marge pour les mauvaises années. »
:::

:::resume
- Rendement moyen : compter ceux qui paient, plus $R$ fois la promesse des autres.
- Prix de $1$ € promis : $\dfrac{(1-p)+pR}{1+r}$. Un risque se compte une seule fois.
- Spread : rendement promis moins taux de l'État, à la même échéance.
- $p = \dfrac{s}{(1+r+s)(1-R)}$ ; de tête, $s \approx p(1-R)$ pour de petits taux.
- Spread $\approx$ perte moyenne $+$ prime de risque. La probabilité implicite n'est pas une prévision.
- Frontière des notes : BBB− / BB+, soit Baa3 / Ba1.
- Même société, même $p$ ; un rang plus bas, un $R$ plus faible, un spread plus élevé.
- Un spread qui s'élargit fait baisser le prix, même sans défaut.
:::

:::references
- [bkm-investments] couvre : le risque de défaut des obligations, les notes de crédit, les rendements promis et attendus, en anglais.
- [hull-options] couvre : la probabilité de défaut tirée d'un spread et son écart avec les fréquences observées, en anglais.
- [cfa-programme] couvre : la place de l'analyse du crédit dans un programme professionnel, vue d'ensemble.
:::
