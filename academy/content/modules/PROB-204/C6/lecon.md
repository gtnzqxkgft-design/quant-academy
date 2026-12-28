## Le titre dit 0,8 {#S1}

:::presentation
Un article scientifique tient souvent dans un seul tableau : des colonnes, des étoiles, des parenthèses. Un site en tire un titre, un vendeur un argument, un juge une décision. Ce chapitre dissèque un tableau, un seul, jusqu'à ce que tu puisses dire en trois phrases ce qu'il établit, et en deux objections ce qu'il laisse ouvert.
:::

:::objectifs
- Dire ce que contient chaque case d'un tableau de régressions.
- Refaire l'intervalle caché derrière des étoiles.
- Traduire un coefficient en euros et le comparer à l'écart ordinaire.
- Expliquer pourquoi un coefficient change d'une colonne à l'autre.
- Résumer un résultat en trois phrases exactes, puis construire une objection qui a un mécanisme et un sens.
:::

L'étude de ce chapitre est un exemple fictif : le taux du crédit, en %, de PME clientes d'une même banque, une année donnée. Chaque **colonne** est une régression à part entière.

| | (1) | (2) | (3) |
|---|---|---|---|
| Années de relation avec la banque | $-0{,}080$*** ($0{,}010$) | $-0{,}050$*** ($0{,}010$) | $-0{,}030$** ($0{,}012$) |
| ln(chiffre d'affaires) | | $-0{,}30$*** ($0{,}03$) | $-0{,}22$*** ($0{,}04$) |
| Dossier noté « risqué » (1 = oui) | | | $0{,}90$*** ($0{,}11$) |
| Garantie demandée (1 = oui) | | | $0{,}25$** ($0{,}10$) |
| Exportatrice (1 = oui) | | | $-0{,}06$ ($0{,}10$) |
| Entreprises | $1\,240$ | $1\,240$ | $740$ |
| $R^2$ | $0{,}05$ | $0{,}12$ | $0{,}20$ |

Note du tableau : erreurs types entre parenthèses ; *** $1$ %, ** $5$ %, * $10$ %.

:::definition id=def-case titre="Lire une case"
Le nombre du haut est un **coefficient** : l'écart de $y$ qui va avec une unité de plus de la variable de la ligne, à égalité des autres variables **de la même colonne**. Devant une indicatrice, c'est l'écart avec le groupe de référence. Dessous, entre parenthèses, on trouve le plus souvent l'**erreur type**. Une case vide dit que la variable n'est pas dans cette régression.
:::

:::attention
La parenthèse ne contient pas toujours la même chose. Certains articles y mettent le rapport $t$, d'autres une p-valeur. La note sous le tableau le dit : on la lit en premier.
:::

:::exemple titre="La même case, trois fois"
Que veut dire $-0{,}030$, dans la colonne (3) ?

--- solution ---

1. **De quoi ?** Du taux du crédit, en points : $y$ est un taux en %.
2. **Pour quoi ?** Une année de relation de plus.
3. **À égalité de quoi ?** De taille, de note de risque, de garantie et d'export : les autres lignes de la colonne.
4. Phrase complète : à profil égal, une année de relation de plus va avec un taux plus bas de $0{,}030$ point.
:::

:::point id=P1 type=nombre reponse="3"
Dans un autre tableau, une case porte $1{,}2$ et, dessous, ($0{,}4$). La note dit : « erreurs types entre parenthèses ». Combien vaut le rapport $t$ ?
:::

## Les parenthèses et les étoiles {#S2}

:::definition id=def-etoiles titre="Étoiles"
Les **étoiles** disent seulement jusqu'où le rapport $t = \dfrac{\hat\beta}{\mathrm{ES}}$ s'éloigne de zéro. Avec beaucoup d'observations, l'usage est : une étoile au-delà de $1{,}65$ en valeur absolue, deux au-delà de $1{,}96$, trois au-delà de $2{,}58$.
:::

Pour la relation, colonne (3) : $t = \dfrac{-0{,}030}{0{,}012} = -2{,}5$. Deux étoiles. Mais l'intervalle en dit plus long :

$$-0{,}030 \pm 2 \times 0{,}012, \quad \text{soit de } -0{,}054 \text{ à } -0{,}006.$$

L'effet se distingue de zéro. Sa taille, elle, est mal connue : elle varie de un à neuf dans l'intervalle.

:::attention
L'absence d'étoile n'est pas une preuve d'absence. Exportatrice : $-0{,}06 \pm 0{,}20$, donc de $-0{,}26$ à $0{,}14$ point. L'écart peut être nul, favorable ou défavorable. On ne sait pas.
:::

:::propriete id=prop-hasard titre="Une étoile par hasard"
On essaie $k$ variables sans aucun effet et sans lien entre elles, au seuil de $5$ %. La probabilité qu'au moins une paraisse significative est $1 - 0{,}95^k$.
:::

:::demonstration de=prop-hasard
**Idée.** On passe par l'événement contraire : aucune ne décroche d'étoile.

1. Chaque variable a $0{,}95$ de chances de rester sans étoile.
2. Sans lien entre elles, ces chances se multiplient : $0{,}95^k$ pour qu'aucune n'en ait.
3. Au moins une : $1 - 0{,}95^k$. Pour $k = 13$, on trouve $48{,}7$ % ; pour $k = 14$, $51{,}2$ %.
:::

Un article qui montre une étoile après quinze essais n'a donc rien montré, sauf s'il annonce les quatorze autres. Un remède prudent consiste à diviser le seuil par le nombre d'essais : quels que soient les liens entre les tests, le risque total reste au plus celui qu'on s'est fixé.

:::point id=P2 type=nombre reponse="0.12"
Un coefficient vaut $0{,}42$, avec une erreur type de $0{,}15$. Prends le multiplicateur $2$. Quelle est la borne basse de l'intervalle à $95$ % ?
:::

## Est-ce beaucoup ? {#S3}

Un coefficient n'est ni petit ni grand tout seul. Deux traductions aident à décider.

:::definition id=def-ordre-grandeur titre="Mettre à l'échelle"
**En argent.** Un point de taux vaut un centième du capital par an. Sur $800\,000$ €, un point vaut $8\,000$ € par an.

**En écart ordinaire.** On multiplie le coefficient par l'écart-type de $x$, et l'on compare à l'écart-type de $y$.
:::

:::exemple titre="La relation, en euros et en écarts ordinaires"
D'une PME à l'autre, la durée de la relation s'écarte ordinairement de $4$ ans de sa moyenne, et le taux, de $1{,}4$ point. Une entreprise emprunte $800\,000$ €. Que vaut le coefficient $-0{,}030$ ?

--- solution ---

1. Dix ans de relation : $10 \times 0{,}030 = 0{,}30$ point, soit $0{,}30 \times 8\,000 = 2\,400$ € par an.
2. Avec l'intervalle : de $0{,}06$ à $0{,}54$ point, donc de $480$ à $4\,320$ € par an.
3. Quatre ans, un écart ordinaire : $0{,}12$ point, contre $1{,}4$ : environ $9$ %. L'ancienneté compte, mais presque tout ce qui sépare deux taux vient d'ailleurs.
:::

Devant $\ln x$, on pense en multiplications. Doubler le chiffre d'affaires ajoute $\ln 2 \approx 0{,}693$ à son logarithme : $-0{,}22 \times 0{,}693 \approx -0{,}15$ point, autant que cinq ans de relation.

:::attention
Le plus petit coefficient imprimé n'est pas le plus petit effet. $-0{,}030$ par année, sur dix ans, dépasse les $0{,}25$ point de la garantie. Un coefficient dépend de l'unité de sa variable.
:::

:::attention
Point et pour cent sont deux choses. Passer de $4{,}2$ % à $3{,}9$ %, c'est $0{,}3$ **point** de moins, et environ $7$ % d'intérêts en moins.
:::

:::point id=P3 type=nombre reponse="1200"
À profil égal, une année de relation de plus va avec $0{,}04$ point de taux en moins (exemple fictif). Deux PME empruntent chacune $600\,000$ € ; l'une est cliente depuis $5$ ans de plus. Combien d'euros d'intérêts de moins par an, d'après cette estimation ?
:::

## D'une colonne à l'autre {#S4}

De la colonne (1) à la colonne (3), l'effet de la relation fond de $0{,}080$ à $0{,}030$. Personne ne s'est trompé : les colonnes ne posent pas la même question.

:::propriete id=prop-colonnes titre="Pourquoi un coefficient bouge"
Sur les **mêmes** observations, le coefficient de $x$ sans la variable $z$ vaut

$$b_{\text{sans}} = b_{\text{avec}} + g \times d,$$

où $g$ est le coefficient de $z$, et $d$ ce que $z$ gagne en moyenne quand $x$ augmente de $1$.
:::

:::demonstration de=prop-colonnes
**Idée.** C'est la formule de la variable oubliée, appliquée aux droites ajustées.

1. Colonne complète : $\hat y = b_0 + b_{\text{avec}}\,x + g\,z$, avec des résidus sans lien avec $x$ ni avec $z$ dans l'échantillon.
2. On ajuste aussi $z$ sur $x$ : $z = d_0 + d\,x + r$, avec $r$ sans lien avec $x$.
3. On remplace : $y = (b_0 + g\,d_0) + (b_{\text{avec}} + g\,d)\,x + (g\,r + e)$.
4. Le dernier terme est sans lien avec $x$ : la droite de $y$ sur $x$ seul a donc pour pente $b_{\text{avec}} + g\,d$.
:::

Dans l'étude, une année de relation de plus va avec $+0{,}10$ sur le logarithme de la taille, et ce logarithme a pour coefficient $-0{,}30$. Donc $-0{,}050 + (-0{,}30) \times 0{,}10 = -0{,}080$. Les fidèles sont plus grosses, et les grosses paient moins : la colonne (1) donnait à la fidélité le mérite de la taille.

:::attention
De la colonne (2) à la colonne (3), l'effectif tombe de $1\,240$ à $740$ : la note de risque manque dans $500$ dossiers. Le coefficient a pu bouger parce que les **variables** ont changé, ou parce que les **entreprises** ont changé. Pour séparer les deux, on refait la colonne (2) sur les $740$ entreprises de la colonne (3).
:::

:::exemple titre="Séparer les deux raisons"
La régression de la colonne (2), refaite sur les $740$ PME notées, donne $-0{,}045$. Que doit-on aux variables ajoutées ?

--- solution ---

1. Remontée totale : de $-0{,}050$ à $-0{,}030$, soit $0{,}020$.
2. Changement d'entreprises : de $-0{,}050$ à $-0{,}045$, soit $0{,}005$, un quart.
3. Variables ajoutées : de $-0{,}045$ à $-0{,}030$, soit $0{,}015$, trois quarts.
:::

:::point id=P4 type=nombre reponse="0.30"
Avec $z$ dans le modèle, le coefficient de $x$ vaut $0{,}10$ et celui de $z$ vaut $0{,}8$. Quand $x$ augmente de $1$, $z$ augmente en moyenne de $0{,}25$. Quel coefficient de $x$ lirait-on sans $z$ ?
:::

## Trois phrases {#S5}

:::definition id=def-trois-phrases titre="Un résumé exact"
Trois phrases, dans cet ordre.

1. **La comparaison.** « À taille, risque, garantie et export égaux, une année de relation de plus va avec un taux plus bas de $0{,}030$ point. »
2. **Le doute.** « L'intervalle à $95$ % va de $0{,}006$ à $0{,}054$ point : l'écart se distingue de zéro, sa taille est mal connue. »
3. **La limite.** « L'étude porte sur les PME d'une seule banque, une année donnée ; elle ne dit pas qu'une entreprise qui reste plus longtemps paiera moins. »
:::

Trois fautes reviennent partout. Le **verbe** : « fait baisser » annonce une cause, quand l'étude compare des entreprises différentes. L'**unité** : « $0{,}03$ % » au lieu de « $0{,}03$ point ». La **population** : « les PME », quand on a vu celles d'une banque.

:::exemple titre="Dix ans de relation, en une phrase"
Comment annoncer l'effet de dix ans ?

--- solution ---

1. On multiplie tout par $10$ : l'écart, $0{,}30$, et l'erreur type, $0{,}12$.
2. Intervalle : $0{,}30 \pm 0{,}24$, de $0{,}06$ à $0{,}54$ point.
3. « À profil égal, dix ans de relation de plus vont avec un taux plus bas de $0{,}30$ point ; l'intervalle à $95$ % va de $0{,}06$ à $0{,}54$ point. »
:::

:::point id=P5 type=nombre reponse="3"
« Demander une garantie **fait monter** le taux de $0{,}25$ **%** chez **toutes** les PME. » Compare ce résumé à la ligne « Garantie demandée » du tableau. Combien de fautes contient-il ?
:::

## Deux objections {#S6}

« Une corrélation n'est pas une cause » : c'est vrai, et cela ne dit rien de cette étude-ci. « Il manque des variables » : toujours. Une objection utile se reconnaît à deux choses.

:::definition id=def-objection titre="Objection sérieuse"
Une **objection sérieuse** nomme un mécanisme **et** donne le sens de l'erreur : « Il manque …, lié à $x$ dans tel sens et à $y$ dans tel sens ; le coefficient est donc trop grand, ou trop petit. »
:::

:::definition id=def-selection titre="Biais de sélection"
On parle de **biais de sélection** quand les observations qu'on a sous les yeux ne sont pas restées là par hasard. Ici, les PME mal servies ont pu changer de banque : on ne voit plus que celles qui ont un bon taux.
:::

:::exemple titre="Personne n'a rien gagné, et pourtant"
Une banque accueille $100$ PME : $50$ à $3$ %, $50$ à $5$ %. Aucun taux ne change jamais. Chaque année, un cinquième des PME encore à $5$ % s'en va. Que devient le taux moyen de celles qui restent ?

--- solution ---

1. Au départ : $4$ %.
2. Après cinq ans, il reste $50 \times 0{,}8^5 \approx 16{,}4$ PME à $5$ %.
3. Moyenne : $\dfrac{50 \times 3 + 16{,}4 \times 5}{66{,}4} \approx 3{,}5$ %.
4. Les anciennes paient moins, et pourtant aucune n'a vu son taux baisser. L'étude exagère donc l'avantage de rester.
:::

La seconde objection va dans l'autre sens. Si la banque note mieux les entreprises qu'elle connaît, la note de risque est en partie une **conséquence** de la relation. Comparer à note égale efface alors une partie de l'avantage : $-0{,}030$ serait trop proche de zéro. Pour trancher, il faut savoir **quand** la note a été donnée.

:::point id=P6 type=nombre reponse="4"
Une banque accueille $80$ PME : $40$ à $3$ % et $40$ à $6$ %. Aucun taux ne change. Quelques années plus tard, la moitié des PME à $6$ % est partie, et toutes les autres sont restées. Quel est le taux moyen, en %, des PME qui restent ?
:::

## Comme en entretien {#S7}

On te tend un tableau et l'on te demande ce que tu en penses. Le réflexe : la note du tableau, l'unité, l'intervalle, puis ce qui a changé d'une colonne à l'autre.

:::attention
Attaquer le $R^2$ n'est pas une objection. $R^2 = 20$ % dit que l'essentiel des écarts de taux vient d'ailleurs ; cela n'empêche pas de bien mesurer un effet. Dans une régression simple, $R^2 = \dfrac{t^2}{t^2 + n - 2}$ : avec $1\,240$ entreprises, $t = -8$ ne donne que $4{,}9$ %.
:::

:::exemple titre="Colonne (2) ou colonne (3) ?"
La colonne (2) donne $-0{,}050$, la colonne (3), qui contient la note de risque, $-0{,}030$. Laquelle croire ?

--- solution ---

1. **Comment y penser.** Plus de contrôles n'est pas toujours mieux. La note est-elle une cause commune, ou une conséquence de la relation ?
2. Donnée le premier jour : cause commune, on la contrôle, colonne (3). Donnée après des années : elle fait partie de l'effet, et la contrôler en efface une partie.
3. **À dire.** « Quand la note de risque a-t-elle été donnée ? »
:::

:::exemple titre="La réponse à Claire"
Claire est cliente depuis dix ans et emprunte $800\,000$ €. L'offre concurrente enlève $0{,}4$ point tout de suite. Rester vaut-il autant ?

--- solution ---

1. **Comment y penser.** Le seuil utile n'est pas zéro. Pour valoir l'offre, dix ans de fidélité devraient aller avec $0{,}4$ point, soit $0{,}04$ par an.
2. L'estimation est $0{,}030$, au-dessous. Mais l'intervalle, de $0{,}006$ à $0{,}054$, contient $0{,}04$.
3. **À dire.** « L'étude penche pour l'offre, sans trancher. Et elle compare des entreprises : elle ne promet rien à celle qui reste. »
:::

:::resume
- Lis d'abord la note du tableau : elle dit ce que contient la parenthèse.
- Coefficient : une unité de plus de la ligne, à égalité des autres variables de la même colonne.
- Les étoiles disent « distinct de zéro » ; l'intervalle, coefficient $\pm\ 2$ erreurs types, dit de combien.
- Sans étoile : on ne sait pas. Ce n'est pas « aucun effet ».
- Un point de taux vaut un centième du capital par an. Compare aussi à l'écart ordinaire.
- D'une colonne à l'autre : $b_{\text{sans}} = b_{\text{avec}} + g \times d$, à condition que l'échantillon n'ait pas changé.
- Résumé : la comparaison, le doute, la limite. Objection : un mécanisme et un sens.
:::

:::references
- [mit-15-060] couvre : la lecture d'une sortie de régression, coefficients, erreurs types et $R^2$ ; en anglais.
- [openstax-business-statistics] couvre : l'intervalle et le test d'une pente ; en anglais.
:::
