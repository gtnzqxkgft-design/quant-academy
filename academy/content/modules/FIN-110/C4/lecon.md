## Première manche : seule sur l'eau {#S1}

:::presentation
Une seule compagnie traverse l'estuaire. Peut-elle afficher le prix qu'elle veut ? Une rivale arrive : le prix tombe-t-il au coût ? Et si les deux passaient un accord ? Trois manches, un seul outil : comparer ce qu'une décision rapporte à ce qu'elle abîme. À la fin, tu sauras trouver le prix d'une entreprise seule, celui de deux entreprises face à face, et dire pourquoi un pacte secret a tant de mal à tenir.
:::

:::objectifs
- Trouver le prix qui rapporte le plus à une entreprise seule sur son marché.
- Mesurer ce que la société y perd, et ne pas le confondre avec le gain de l'entreprise.
- Trouver ce que chacun répond à l'autre, et l'équilibre de deux entreprises.
- Reconnaître un dilemme du prisonnier et dire comment il finit.
:::

Mouette (exemple fictif) est seule à traverser l'estuaire. Au prix $P$, il monte $Q = 600 - 10P$ passagers par jour. Retournons la formule, car la compagnie choisit combien de places remplir : $P = 60 - 0{,}1Q$. Un passager de plus coûte $12$ €. L'achat des bateaux et les impôts sont à part.

:::definition id=def-recette-marginale titre="La recette marginale"
**Recette marginale** (*marginal revenue*), notée $R'(Q)$ : ce qu'une unité de plus ajoute à la recette. C'est le prix payé par le nouveau client, moins la baisse accordée à tous les autres. Avec $P = a - bQ$, la recette vaut $aQ - bQ^2$, donc $R'(Q) = a - 2bQ$.
:::

Dans cette écriture, $a$ est le prix où plus personne n'achète, et $b$ la baisse de prix nécessaire pour une vente de plus. Les lettres n'ont donc pas le même rôle qu'au chapitre sur l'offre et la demande. La recette aussi se lit autrement : $R$ dépendait du prix $P$, elle dépend ici de la quantité $Q$. Et sur les figures, le prix passe à la verticale.

:::definition id=def-monopole titre="Le prix d'un monopole"
**Monopole** : un seul vendeur. Il est **faiseur de prix** : pour vendre plus, il doit baisser son prix. S'il cherche le plus grand gain, il choisit la quantité où la recette marginale égale le coût marginal, puis lit le prix sur la demande.
:::

:::exemple titre="Mouette, seule"
Exemple fictif : $P = 60 - 0{,}1Q$, coût $12$ € par passager. Quel prix rapporte le plus ?

--- solution ---

1. $R'(Q) = 60 - 0{,}2Q$ : ce qu'ajoute un passager.
2. $60 - 0{,}2Q = 12$ donne $Q = 240$.
3. Le prix qui remplit $240$ places : $60 - 24 = 36$ €.
4. Gain : $240 \times (36 - 12) = 5\,760$ € par jour.
:::

:::attention
Les $12$ € ne sont pas la réponse. La recette marginale sert à choisir **combien** ; le prix se lit sur la demande.
:::

:::point id=P1 type=nombre reponse="18" unite="€"
Exemple fictif. Un seul loueur de kayaks sur un lac : $P = 30 - 0{,}2Q$, coût $6$ € par location. Quel prix lui rapporte le plus, en € ?
:::

:::propriete id=prop-lerner titre="Le prix et l'élasticité"
Au meilleur prix d'une entreprise seule, $\frac{P - c}{P} = -\frac{1}{e}$, où $c$ est le coût marginal et $e$ l'élasticité-prix de la demande à ce prix. Plus les clients sont captifs, plus la marge est grosse.
:::

:::demonstration de=prop-lerner
**Idée.** Écrire la recette marginale avec l'élasticité.

1. $R'(Q) = P + Q\,\frac{\mathrm{d}P}{\mathrm{d}Q}$ : le billet du nouveau, et la baisse sur tous les autres.
2. L'élasticité est $e = \frac{P}{Q}\,\frac{\mathrm{d}Q}{\mathrm{d}P}$, donc $Q\,\frac{\mathrm{d}P}{\mathrm{d}Q} = \frac{P}{e}$.
3. Au meilleur prix, $R'(Q) = c$ : $P + \frac{P}{e} = c$. On passe $P$ à droite et on divise par $P$ : $\frac{P - c}{P} = -\frac{1}{e}$.
4. Le coût est positif, donc la marge fait moins que le prix entier : $-\frac{1}{e} < 1$, et $e$ est plus petit que $-1$. Une entreprise seule ne reste pas là où la demande réagit peu.
:::

## Ce que la ville a perdu {#S2}

:::definition id=def-perte-seche titre="La perte sèche"
**Perte sèche** (*deadweight loss*) : la valeur des échanges utiles qui n'ont pas lieu. Un échange est utile quand le client accepte de payer au moins ce qu'il coûte.
:::

À $36$ €, Mouette transporte $240$ passagers. Or $480$ personnes accepteraient de payer au moins $12$ €. Transporter les $240$ qui manquent valait au moins ce que cela coûte, et cette valeur n'est dans aucune poche.

:::attention
Le gain du monopole n'est pas la perte de la société. L'argent payé en trop **change de poche** : on peut trouver cela injuste, mais il existe encore. La perte sèche, elle, **disparaît**.
:::

:::propriete id=prop-perte titre="Monopole : moitié moins, et un triangle perdu"
Avec $P = a - bQ$ et un coût marginal constant $c < a$, le monopole vend $Q_m = \frac{a - c}{2b}$, la moitié de la quantité de concurrence, et la perte sèche vaut $\frac{(a - c)^2}{8b}$.
:::

:::demonstration de=prop-perte
**Idée.** Trouver les deux quantités, puis l'aire entre la demande et le coût.

1. Gain du monopole : $(a - bQ - c)Q$. Sa dérivée, $a - c - 2bQ$, est positive avant $Q_m = \frac{a - c}{2b}$ et négative après : c'est un maximum.
2. En concurrence, le prix descend au coût : $a - bQ = c$, donc $Q_c = \frac{a - c}{b} = 2Q_m$.
3. Au bord de la zone perdue, l'écart entre prix et coût est $a - bQ_m - c = \frac{a - c}{2}$.
4. Triangle de base $Q_c - Q_m = \frac{a - c}{2b}$ : aire $\frac{1}{2} \times \frac{a - c}{2b} \times \frac{a - c}{2} = \frac{(a - c)^2}{8b}$.
:::

:::point id=P2 type=nombre reponse="540" unite="€"
Exemple fictif. Un seul club loue des combinaisons de plongée : $60$ par mois, à $24$ €. Une location lui coûte $6$ €. Si le prix était égal au coût, il y en aurait $120$. La demande est une droite. Que vaut la perte sèche, en € par mois ?
:::

## Deuxième manche : répondre à l'autre {#S3}

Cormoran arrive, avec les mêmes coûts. Chaque matin, chacune choisit ses places, $q_1$ pour Mouette et $q_2$ pour Cormoran, et le prix s'ajuste pour tout remplir : $P = 60 - 0{,}1(q_1 + q_2)$.

:::definition id=def-meilleure-reponse titre="La meilleure réponse"
**Meilleure réponse** : le choix qui te rapporte le plus, une fois connu celui de l'autre. Pour Mouette, le prix restant est $60 - 0{,}1q_2 - 0{,}1q_1$. Sa recette marginale, $60 - 0{,}1q_2 - 0{,}2q_1$, vaut $12$ pour $q_1 = 240 - \frac{q_2}{2}$.
:::

:::point id=P3 type=nombre reponse="70"
Exemple fictif. Ta meilleure réponse est $q_1 = 90 - \frac{q_2}{2}$. Ton rival met $40$ unités en vente. Combien en mets-tu ?
:::

:::definition id=def-nash titre="L'équilibre de Nash"
**Équilibre de Nash** : une situation où personne ne gagnerait davantage en changeant **seul**. Chacun joue sa meilleure réponse au choix de l'autre. Un jeu peut avoir plusieurs équilibres dans son tableau, ou aucun.
:::

:::definition id=def-cournot titre="Le duopole de Cournot"
**Duopole de Cournot** : deux entreprises vendent le même produit et choisissent leurs **quantités** en même temps, et le prix s'ajuste au total. L'équilibre est l'endroit où les deux meilleures réponses se croisent.
:::

:::exemple titre="Mouette et Cormoran"
Exemple fictif : meilleures réponses $q_1 = 240 - \frac{q_2}{2}$ et $q_2 = 240 - \frac{q_1}{2}$. Où s'arrête-t-on ?

--- solution ---

1. Même règle pour les deux : on cherche $q_1 = q_2 = q$, avec $q = 240 - \frac{q}{2}$.
2. $\frac{3q}{2} = 240$, donc $q = 160$ chacune, $320$ en tout.
3. Prix : $60 - 32 = 28$ €. Gain : $16 \times 160 = 2\,560$ € chacune.
4. Contrôle : la réponse à $160$ est $240 - 80 = 160$. Personne ne bouge.
:::

On peut aussi laisser les deux compagnies se répondre, matin après matin.

:::python
```python
mouette, cormoran = 240, 0
for matin in range(12):
    cormoran = 240 - mouette / 2
    mouette = 240 - cormoran / 2
print(round(mouette), round(cormoran))
```

```sortie
160 160
```
:::

:::attention
Si les deux affichent des **prix** au lieu de choisir des quantités, tout change. Mêmes traversées, mêmes coûts, assez de bateaux pour tout le monde : celle qui passe un peu sous l'autre prend tous les clients. La baisse s'arrête alors au coût. La règle du jeu compte autant que le nombre de joueurs.
:::

:::point id=P4 type=nombre reponse="30"
Exemple fictif. Deux entreprises choisissent leurs quantités en même temps : $P = 48 - 0{,}4Q$, coût $12$ € par unité pour chacune. Combien d'unités vend **chacune**, à l'équilibre ?
:::

## Troisième manche : le pacte {#S4}

À deux, elles gagnent $5\,120$ € par jour. Seule, Mouette en gagnait $5\,760$. L'idée vient vite : s'entendre pour ne remettre que $240$ places, moitié-moitié, et gagner $2\,880$ € chacune.

:::definition id=def-prisonnier titre="Le dilemme du prisonnier"
**Dilemme du prisonnier** : trahir est la meilleure réponse à tout, et pourtant, si les deux trahissent, les deux gagnent moins que s'ils avaient tenu parole.
:::

Gains par jour, en €, Mouette d'abord (exemple fictif) :

| | Cormoran : $120$ | Cormoran : $160$ |
|---|---|---|
| **Mouette : $120$** | $2\,880$ ; $2\,880$ | $2\,400$ ; $3\,200$ |
| **Mouette : $160$** | $3\,200$ ; $2\,400$ | $2\,560$ ; $2\,560$ |

Quoi que fasse Cormoran, Mouette gagne plus avec $160$ places : $3\,200 > 2\,880$, et $2\,560 > 2\,400$. Cormoran fait le même calcul. Le pacte tombe.

:::attention
Ce raisonnement vaut quand on joue **une seule fois**. Si l'on rejoue chaque jour, sans savoir quand cela s'arrêtera, la peur des représailles suffit parfois à faire tenir un pacte. S'entendre sur les prix ou les quantités est interdit dans de nombreux pays.
:::

:::point id=P5 type=nombre reponse="35" unite="€"
Exemple fictif. Deux stands peuvent tenir un accord ou le trahir, une seule fois. Si les deux tiennent : $50$ € chacun. Si un seul trahit : $65$ € pour lui, $15$ € pour l'autre. Si les deux trahissent : $35$ € chacun. Combien gagne chacun à l'équilibre, en € ?
:::

## Comme en entretien {#S5}

Deux réflexes : demander combien de joueurs, puis demander ce qu'ils choisissent, un prix ou une quantité.

:::exemple titre="Une grosse marge, donc un monopole ?"
Exemple fictif. Une société vend $50$ € un logiciel dont une copie de plus coûte $1$ €. « C'est un monopole », dit ton voisin. Que réponds-tu ?

--- solution ---

1. **Comment y penser.** La marge sur une copie ne dit pas combien a coûté l'écriture du logiciel. Il faut une autre preuve : ce que font les clients quand le prix monte.
2. S'ils partent chez un autre dès la première hausse, la société a des rivaux, malgré sa marge.
3. **À voix haute.** « Une marge élevée peut simplement rembourser un gros investissement de départ. Pour parler de monopole, je regarderais où vont les clients quand le prix augmente. »
:::

:::exemple titre="Deux vendeurs, ou deux cents ?"
Un marché compte deux vendeurs. Un ami conclut : « Deux, c'est déjà de la concurrence, le prix est au coût. » Que réponds-tu ?

--- solution ---

1. **Comment y penser.** Deux questions : que choisissent-ils, et peuvent-ils servir tout le monde ?
2. S'ils choisissent des quantités, le prix reste entre celui du monopole et le coût. S'ils affichent des prix pour un produit identique, avec le même coût et sans limite de production, il descend au coût.
3. **À voix haute.** « Cela dépend de ce qu'ils choisissent. En quantités, deux vendeurs gardent une marge ; en prix, avec le même produit et assez de stock, ils peuvent la perdre entièrement. »
:::

:::resume
- Recette marginale : le billet du nouveau, moins la baisse accordée à tous les autres. Même départ que le prix, pente double.
- Monopole : recette marginale égale coût marginal, puis le prix sur la demande.
- Perte sèche : les échanges utiles qui n'ont pas lieu. Un triangle, qui ne va dans aucune poche.
- Équilibre de Nash : personne ne gagnerait davantage en changeant seul.
- Cournot : deux vendeurs, un prix entre celui du monopole et le coût.
- Dilemme du prisonnier : trahir est la meilleure réponse à tout, et les deux y perdent.
:::

:::references
- [cfa-programme] couvre : le thème Economics du niveau I ; la page décrit les thèmes, pas leur contenu.
:::
