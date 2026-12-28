## Deux avenirs {#S1}

:::presentation
Une société teste un médicament. Dans un an, l'essai aura réussi ou échoué, et l'action avec lui. Combien vaut aujourd'hui le droit de l'acheter à prix fixé ? Presque tout le monde répond avec une moyenne, et se trompe. Tu vas fabriquer une copie de ce droit, pièce par pièce, et lire son prix sur la facture.
:::

:::objectifs
- Décrire une action et une option par leurs deux valeurs possibles.
- Construire la copie d'une option, avec des actions et de l'argent emprunté ou placé.
- Calculer un prix par la copie, puis par la probabilité risque-neutre.
- Dire pourquoi la vraie probabilité de hausse n'entre pas dans ce prix.
- Repérer un arbre qui laisse un gain gratuit, et dire où le modèle s'arrête.
:::

Tous les prix sont inventés. Sauf mention contraire, l'échéance est dans un an, on prête et on emprunte au même taux $r$, l'action ne verse pas de dividende et se coupe en morceaux. On peut la vendre à découvert. Les frais et les impôts sont ignorés.

:::definition id=def-arbre titre="L'arbre binomial à une période"
L'action vaut $S_0$ aujourd'hui. À l'échéance, elle ne peut valoir que deux choses :

- dans la **fin haute**, $S_u = S_0 \times u$ (*up*) ;
- dans la **fin basse**, $S_d = S_0 \times d$ (*down*).

Un call de prix d'exercice $K$ vaut alors $C_u$ ou $C_d$, un put $P_u$ ou $P_d$. On calcule chaque valeur avec le cours de **sa** fin.
:::

:::exemple titre="Deux options, deux fins"
Exemple fictif. $S_0 = 40$ €, $u = 1{,}5$ et $d = 0{,}75$. Que valent à l'échéance un call de prix d'exercice $39$ € et un put de prix d'exercice $51$ € ?

--- solution ---

1. $S_u = 40 \times 1{,}5 = 60$ € et $S_d = 40 \times 0{,}75 = 30$ €.
2. Call : $60 - 39 = 21$ € en haut, $0$ en bas.
3. Put : $0$ en haut, $51 - 30 = 21$ € en bas.
:::

:::attention
On ne calcule pas l'option sur le cours moyen. L'action n'y sera jamais, et la soustraction compterait des pertes que le porteur ne subit pas.
:::

:::point id=P1 type=nombre reponse="5" unite="€"
Exemple fictif. Une action vaut $70$ €. En un an, elle peut gagner $20$ % ou perdre $10$ %. Que vaudra un put de prix d'exercice $68$ € si elle baisse, en euros ?
:::

## Copier l'option {#S2}

:::definition id=def-copie titre="Le portefeuille de réplication, ou « la copie »"
C'est un mélange de deux ingrédients qui vaut autant que l'option, **dans les deux fins** :

- $\Delta$ actions (négatif : on les vend à découvert) ;
- une somme $B$ placée aujourd'hui (négative : on l'emprunte).

Sa valeur à l'échéance est $\Delta S_T + B(1+r)$. Son coût aujourd'hui est $\Delta S_0 + B$.
:::

:::propriete id=prop-copie titre="Les doses et le prix"
$$\Delta = \frac{C_u - C_d}{S_u - S_d}$$

$$B = \frac{C_d - \Delta S_d}{1+r}$$

$$C = \Delta S_0 + B$$

Sans arbitrage, $C$ est le seul prix possible de l'option.
:::

:::demonstration de=prop-copie
**Idée.** Deux conditions, deux inconnues : on résout. Puis deux choses qui finissent pareil coûtent pareil.

On veut $\Delta S_u + B(1+r) = C_u$ et $\Delta S_d + B(1+r) = C_d$. On soustrait : $B$ disparaît, et $\Delta(S_u - S_d) = C_u - C_d$. La seconde équation donne alors $B$.

Si l'option se vendait plus cher que sa copie, on la vendrait et on monterait la copie : la différence reste en poche aujourd'hui, et la copie paie le client dans les deux fins. Si elle se vendait moins cher, on ferait l'inverse. Seul le coût de la copie ne laisse aucun gain gratuit.
:::

:::exemple titre="La copie d'un put"
Exemple fictif. $S_0 = 40$ €, $S_u = 60$ €, $S_d = 30$ €, $r = 5$ %. Prix d'un put de prix d'exercice $51$ € ?

--- solution ---

1. Le put vaudra $0$ ou $21$ €. $\Delta = -21/30 = -0{,}7$ : on vend $0{,}7$ action.
2. $B = (21 + 0{,}7 \times 30)/1{,}05 = 42/1{,}05 = 40$ € à placer.
3. Prix : $-0{,}7 \times 40 + 40 = 12$ €.
4. Contrôle en haut : $42 - 0{,}7 \times 60 = 0$. C'est bien le put.
:::

:::methode titre="Quatre lignes, dans l'ordre"
1. Les deux valeurs de l'option.
2. $\Delta$ : écart de l'option divisé par écart de l'action. Positif pour un call, négatif pour un put.
3. $B$ : ce qu'il faut ajouter ou retirer dans la fin basse, ramené à aujourd'hui.
4. Prix : $\Delta S_0 + B$. Contrôle ensuite la **fin haute**, que tu n'as pas utilisée pour $B$.
:::

:::point id=P2 type=nombre reponse="0.75"
Exemple fictif. Dans un an, une action vaudra $96$ € ou $72$ €. Combien d'actions la copie d'un call de prix d'exercice $78$ € contient-elle ?
:::

:::point id=P3 type=nombre reponse="6" unite="€"
Exemple fictif. Une action vaut $70$ €. Dans un an, elle vaudra $84$ € ou $63$ €. Le taux est de $5$ % par an. Quel est le prix d'un put de prix d'exercice $75{,}60$ €, en euros ?
:::

## Une probabilité qui n'en est pas une {#S3}

:::propriete id=prop-q titre="La probabilité risque-neutre"
Soit
$$q = \frac{(1+r) - d}{u - d}.$$

C'est le poids de la hausse avec lequel l'action rapporte en moyenne le taux $r$ : $qS_u + (1-q)S_d = S_0(1+r)$. Alors, pour toute option de l'arbre,

$$C = \frac{qC_u + (1-q)C_d}{1+r}.$$
:::

:::demonstration de=prop-q
**Idée.** On part du coût de la copie, et on range les termes par fin.

Une copie se compose d'actions et d'argent. Avec les poids $q$ et $1-q$ :

- la moyenne de l'action est $S_0(1+r)$, par définition de $q$ ;
- la moyenne d'une somme placée $B$ est $B(1+r)$, puisqu'elle est certaine.

La moyenne de la copie est donc $\Delta S_0(1+r) + B(1+r) = (\Delta S_0 + B)(1+r) = C(1+r)$. Or la copie vaut $C_u$ en haut et $C_d$ en bas : sa moyenne est $qC_u + (1-q)C_d$. On divise par $1+r$.
:::

On dit « risque-neutre » parce que ce poids serait la vraie probabilité dans un monde où personne ne demanderait de salaire pour prendre un risque. Tout y rapporterait $r$ en moyenne.

:::exemple titre="Le même prix, sans construire la copie"
Exemple fictif. $S_0 = 40$ €, $S_u = 60$ €, $S_d = 30$ €, $r = 5$ %. Prix du call de prix d'exercice $39$ € ?

--- solution ---

1. $q = (42 - 30)/(60 - 30) = 0{,}4$.
2. Moyenne dans un an : $0{,}4 \times 21 + 0{,}6 \times 0 = 8{,}40$ €.
3. Aujourd'hui : $8{,}40/1{,}05 = 8$ €.
:::

:::python
```python
def poids(u, d, r):
    return (1 + r - d) / (u - d)

for r in [0.0, 0.05, 0.10]:
    q = poids(1.5, 0.75, r)
    c = q * 21 / (1 + r)
    print(r, round(q, 3), round(c, 2))
```

```sortie
0.0 0.333 7.0
0.05 0.4 8.0
0.1 0.467 8.91
```
:::

Quand le taux monte, la même dette de $21$ € dans un an permet d'emprunter moins aujourd'hui. Il faut sortir davantage de sa poche : le call vaut plus.

:::point id=P4 type=nombre reponse="0.25" forme="probabilite"
Exemple fictif. En un an, une action peut gagner $35$ % ou perdre $5$ %. Le taux est de $5$ % par an. Quelle est la probabilité risque-neutre de la hausse ?
:::

## Pourquoi 70 % n'entre pas {#S4}

:::definition id=def-deux-probas titre="Deux probabilités, deux métiers"
- La **probabilité réelle** $p$ décrit l'essai. Elle sert à prévoir : rendement espéré, pertes probables, décision d'acheter ou non.
- La **probabilité risque-neutre** $q$ se calcule avec des prix : $S_0$, $S_u$, $S_d$ et $r$. Elle sert à trouver un autre prix.

Quand les acheteurs demandent un salaire pour le risque, l'action rapporte en moyenne plus que $r$, et $p$ est plus grand que $q$.
:::

La copie demande des actions au cours du jour et de l'argent au taux du jour. Aucune probabilité n'y figure. Deux personnes qui ne sont d'accord sur rien, sauf sur les deux fins, le cours et le taux, trouvent donc le même prix.

L'opinion n'est pas perdue pour autant. Ceux qui y croient achètent l'action : $S_0$ monte, et le prix du call avec lui.

:::exemple titre="Ce que l'acheteur espère vraiment"
Exemple fictif. L'action vaut $40$ €, puis $60$ ou $30$ €. On croit au succès à $70$ %. Le call de prix d'exercice $39$ € vaut $8$ €. Quels rendements espère-t-on ?

--- solution ---

1. Action : $(0{,}7 \times 60 + 0{,}3 \times 30)/40 = 51/40$, soit $+27{,}5$ %.
2. Call : $0{,}7 \times 21/8 = 14{,}70/8$, soit $+83{,}75$ %.
3. Le call contient $28$ € d'actions pour $8$ € payés : il est $3{,}5$ fois plus exposé. Trois fois sur dix, il perd tout.
:::

:::finance sans_donnees="description générale du travail d'un vendeur d'options ; aucun nombre réel"
Dans une banque, celui qui vend une option achète ou vend en général une partie de l'action pour se couvrir. Cette quantité porte le même nom que dans ce chapitre : le **delta**. Quand le cours bouge, elle change, et il faut la corriger. C'est coûteux, et jamais tout à fait exact.
:::

:::point id=P5 type=nombre reponse="3" unite="€"
Exemple fictif. Dans un an, une action vaudra $75$ € ou $55$ €. Un call sur cette action vaudra alors $12$ € ou $0$. Ce matin, l'action prend $5$ € d'un coup ; ses deux fins possibles et le taux n'ont pas changé. De combien d'euros le prix du call monte-t-il ?
:::

## Quand le modèle casse {#S5}

:::propriete id=prop-condition titre="Quand un arbre ne laisse aucun gain gratuit"
L'arbre est sans arbitrage si, et seulement si,
$$d < 1 + r < u,$$
c'est-à-dire si $q$ est **strictement** entre $0$ et $1$.
:::

:::demonstration de=prop-condition
**Idée.** Si la banque est du mauvais côté, on gagne sans mise. Sinon, tout gain possible se paie.

Si $1 + r \leq d$, on emprunte $S_0$ et on achète l'action. En bas, il reste $S_0(d - (1+r)) \geq 0$ ; en haut, davantage, donc un gain. Aucune mise, aucune perte possible : c'est un arbitrage.

Si $1 + r \geq u$, on vend l'action à découvert et on place $S_0$. En haut, il reste $S_0((1+r) - u) \geq 0$ ; en bas, davantage. C'est encore un arbitrage.

Si $d < 1 + r < u$, alors $q$ et $1-q$ sont strictement positifs. Le coût d'un montage est la moyenne de ses deux fins avec ces poids, divisée par $1+r$. Si aucune fin n'est négative et que l'une est positive, ce coût est positif : ce gain n'est pas gratuit.
:::

:::exemple titre="Une probabilité négative"
Exemple fictif. $S_0 = 40$ €, $r = 5$ %, et les deux fins sont $60$ € et $44$ €. Que se passe-t-il ?

--- solution ---

1. $q = (42 - 44)/(60 - 44) = -0{,}125$ : impossible pour un poids.
2. $d = 1{,}1$ et $1 + r = 1{,}05$ : l'action bat la banque même en bas.
3. On emprunte $40$ € et on achète : il reste $2$ € au pire, $18$ € au mieux, sans mise.
:::

:::definition id=def-limites titre="Ce que l'arbre ne dit pas"
- **Deux fins, pas plus.** Avec une troisième fin, actions et argent ne suffisent plus à copier toutes les options, et le prix n'est plus unique.
- **Des fins supposées connues.** Le modèle ne dit pas d'où viennent $u$ et $d$.
- **Des frais absents**, et un seul taux pour prêter et emprunter.

Une copie calculée pour deux cours n'est exacte qu'à ces deux cours. Ailleurs, le vendeur garde un risque.
:::

:::point id=P6 type=nombre reponse="2" unite="€"
Exemple fictif. Une action vaut $75$ €. Dans un an, elle vaudra $90$ € ou $80$ €. Le taux est de $4$ % par an. Tu empruntes $75$ € et tu achètes l'action. Combien te reste-t-il au pire, une fois la dette rendue, en euros ?
:::

## Comme en entretien {#S6}

Trois réflexes. Remplir les deux cases avant de parler. Contrôler que la banque tombe entre les deux fins. Séparer la question « combien ça coûte » de la question « combien j'espère gagner ».

:::exemple titre="« Pourquoi la probabilité de hausse n'apparaît-elle pas dans le prix ? »"
Réponds sans aucune formule.

--- solution ---

1. **Comment y penser.** On ne demande pas une prévision, on demande un prix. Ce prix est celui d'une fabrication.
2. **À voix haute.** « Je peux fabriquer l'option avec des actions et un emprunt, et elle paie pareil dans les deux cas. Je connais le prix des ingrédients : je n'ai pas besoin de savoir lequel des deux cas arrivera. »
:::

:::resume
- Un titre de l'arbre se résume à deux nombres : sa valeur dans la fin haute, sa valeur dans la fin basse.
- Copie : $\Delta = (C_u - C_d)/(S_u - S_d)$ actions, et $B = (C_d - \Delta S_d)/(1+r)$ placés. $B$ négatif : un emprunt.
- Prix : $\Delta S_0 + B$. Tout autre prix laisse un arbitrage.
- $q = ((1+r) - d)/(u - d)$, et $C = [qC_u + (1-q)C_d]/(1+r)$ : le même prix, plus vite.
- $q$ sert à trouver un prix, $p$ à prévoir. L'opinion n'entre que par le cours $S_0$.
- Condition : $d < 1 + r < u$. Sinon, achat à crédit ou vente à découvert.
- Un modèle à deux états n'est pas le monde : hors des deux cours prévus, la copie se trompe.
:::

:::references
- [hull-options] couvre : les arbres binomiaux, la copie d'une option et la probabilité risque-neutre, en anglais.
- [mit-15-401] couvre : le prix d'une option dans un modèle à deux états, en anglais.
:::
