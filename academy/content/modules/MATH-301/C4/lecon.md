## Faut-il tout recommencer ? {#S1}

:::presentation
Tu as trouvé le meilleur plan. Puis un prix bouge, une limite se desserre, un taux monte. Ce chapitre montre comment connaître le nouveau résultat sans refaire l'optimisation, et comment lire un multiplicateur comme un prix que l'on peut négocier.
:::

:::objectifs
- Calculer la dérivée d'une valeur optimale par rapport à une donnée.
- Lire le prix d'une limite, et savoir jusqu'où il reste fiable.
- Dire si une offre qui desserre une limite est intéressante.
- Repérer quand le meilleur plan change.
:::

Dans tout le chapitre, les entreprises, les prix et les portefeuilles sont fictifs.

## Garder le même plan {#S2}

:::propriete id=prop-enveloppe titre="Théorème de l'enveloppe"
Soit $V(t)$ la meilleure valeur de $f(x \,; t)$, atteinte en un point $x(t)$ qui dépend de $t$ de façon dérivable, sans être sur un bord. Alors
$$V'(t) = f_t(x(t) \,; t)$$
On dérive par rapport à la donnée, en gardant le choix fixe.
:::

:::demonstration de=prop-enveloppe
$V(t) = f(x(t) \,; t)$. La règle de la chaîne donne $V'(t) = f_x x'(t) + f_t$. Au meilleur point, $f_x = 0$. Il reste $f_t$.
:::

:::point id=P1 type=nombre reponse="6" unite="€" tolerance="0.01"
Ta meilleure production est de 30 tonnes. Le prix monte de 0,20 € la tonne. De combien monte ton meilleur gain, à peu près ?
:::

## Le prix d'une limite {#S3}

:::propriete id=prop-prix titre="Le multiplicateur est un prix"
On maximise un gain sous la limite $g(x) \leq c$. Si $V(c)$ est le meilleur gain, et $\lambda$ le multiplicateur de la limite, alors, là où $V$ est dérivable, $V'(c) = \lambda$. Quand on **minimise** un coût, desserrer la même limite le fait baisser : $V'(c) = -\lambda$.
:::

Trois règles de lecture :

1. Desserrer une limite ne peut pas nuire. La resserrer ne peut pas aider.
2. Une limite dormante a un prix nul.
3. Le prix change quand la limite bouge : il n'est fiable que pour un petit déplacement.

:::point id=P2 type=nombre reponse="14" tolerance="0.01"
Le prix d'une limite est de 7 par unité. On la desserre de 2 unités. Quel gain peut-on attendre, à peu près ?
:::

## Une limite de portefeuille {#S4}

:::methode titre="Faut-il payer pour desserrer une limite ?"
1. Lire son prix $\lambda$, et l'estimation $\lambda \times$ déplacement.
2. Si l'offre coûte plus que l'estimation, refuser : le vrai gain est encore plus petit, dans un problème concave.
3. Si l'offre coûte un peu moins, refaire le calcul exact.
4. Si elle coûte beaucoup moins, accepter.
:::

:::point id=P3 type=nombre reponse="2"
On maximise $10x - x^2$ avec $x \leq 4$. Quel est le prix de cette limite ?
:::

## Quand le plan change {#S5}

Si l'on choisit, pour chaque prix, le meilleur parmi plusieurs plans, la courbe du meilleur gain passe **au-dessus** de toutes les autres : elle les enveloppe. Là où deux plans se croisent, sa pente saute, et le théorème ne s'applique pas.

:::point id=P4 type=nombre reponse="3"
Le plan A rapporte $6 + p$, le plan B rapporte $3p$. À quel prix $p$ les deux plans se valent-ils ?
:::

## Comme un quant {#S6}

:::exemple titre="La question d'entretien"
« Notre fonds limite chaque position à 2 %. Cette règle nous coûte-t-elle cher ? » (exemple fictif)

--- solution ---

1. **Le bon nombre.** Je lis le multiplicateur de la limite sur chaque position.
2. **Le tri.** Nul : la règle ne gêne pas. Positif : c'est le gain par point de liberté.
3. **La prudence.** Ce prix dépend des rendements prévus. S'ils sont trop optimistes, il l'est aussi.
4. **Le rôle de la règle.** Elle protège contre mes erreurs de prévision. Son prix est celui d'une assurance.
:::

**Ton tour.** Cite une limite de ta semaine : temps, argent ou sommeil. Que ferais-tu d'une unité de plus ? Donne-lui un prix.

## Récapitulatif {#S7}

:::resume
- Optimum : garder le même plan donne presque le bon résultat.
- Dérivée de la meilleure valeur : le choix reste fixe.
- Multiplicateur : prix d'une unité de liberté.
- Dormante : prix nul.
- Grand déplacement : refaire le calcul.
:::

:::references
- [mit-18-02] couvre : la règle de la chaîne et les multiplicateurs de Lagrange ; en anglais.
- [mit-18-06] couvre : les systèmes linéaires utilisés pour trouver les points ; en anglais.
:::
