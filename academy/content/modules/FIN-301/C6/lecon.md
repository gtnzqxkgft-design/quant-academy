## Deux fins, c'est peu {#S1}

:::presentation
Avec une seule période, l'action n'a que deux fins possibles. En enchaînant les périodes, on obtient un arbre bien plus réaliste. On y calcule le prix d'une option en partant de la fin, et l'on peut enfin traiter les options que l'on exerce avant l'échéance.
:::

:::objectifs
- Construire un arbre à plusieurs étapes, et compter ses fins et ses chemins.
- Trouver le prix d'une option européenne, puis d'une option américaine.
- Suivre la couverture à chaque nœud, et choisir un découpage du temps.
:::

Tous les prix de ce chapitre sont inventés. Rien ici n'est un conseil d'achat ou de vente.

## Dessiner l'arbre {#S2}

:::definition id=def-arbre titre="Arbre binomial à plusieurs étapes"
À chaque étape, le cours est multiplié par $u$ (hausse) ou par $d$ (baisse). Après $n$ étapes, dont $k$ hausses, il vaut $S u^{k} d^{n-k}$. Seul compte le nombre de hausses : l'arbre a donc $n + 1$ fins.
:::

Le nombre de chemins, lui, est doublé à chaque étape. Après dix étapes : 1 024 chemins, mais 11 fins.

:::point id=P1 type=nombre reponse="198" unite="€"
Une action vaut 200 €. À chaque étape : × 1,1 ou × 0,9. Combien vaut-elle après une hausse et une baisse ? (exemple fictif)
:::

## Remonter vers aujourd'hui {#S3}

:::propriete id=prop-remonter titre="Récurrence arrière"
Soit $f$ le facteur d'une étape, et $q$ la probabilité risque-neutre d'une hausse. À chaque nœud, l'option vaut
$$V = f \times (q V_u + (1 - q) V_d),$$
où $V_u$ et $V_d$ sont ses deux valeurs suivantes. On part de l'échéance, où la valeur est connue.
:::

On calcule $q$ comme avec une seule période : $q = \frac{(1 + r) - d}{u - d}$, avec le taux $r$ **d'une étape**.

:::point id=P2 type=nombre reponse="13.3" unite="€"
À un nœud, l'option vaudra 20 € (hausse) ou 5 € (baisse). $q = 0{,}6$ et $f = 0{,}95$. Que vaut-elle ? (exemple fictif)
:::

## Suivre l'action pas à pas {#S4}

:::propriete id=prop-couvrir titre="Couverture à un nœud"
Pour copier l'option à un nœud, il faut détenir $\Delta = \frac{V_u - V_d}{S_u - S_d}$ actions. Cette dose change d'un nœud à l'autre.
:::

Le vendeur d'un call achète quand le cours monte, et vend quand il baisse. Ce coût est compris dans le prix de l'option : dans l'arbre, la somme de départ suffit, quel que soit le chemin.

:::point id=P3 type=nombre reponse="0.6"
L'action ira à 110 € ou à 90 €. L'option vaudra 12 € ou 0 €. Combien d'actions par option, à ce nœud ? (exemple fictif)
:::

## Exercer, ou attendre ? {#S5}

:::propriete id=prop-americaine titre="Option américaine"
À chaque nœud, une option américaine vaut le plus grand de deux nombres : ce que rapporte l'exercice immédiat, et la valeur de l'attente.
:::

:::attention
Le test se fait à **chaque** nœud, y compris le premier. On ne peut pas sauter directement à la fin.
:::

Pour un call sur une action sans dividende, le test ne change rien : attendre vaut au moins autant. Pour un put, l'exercice peut être préférable quand l'action a beaucoup baissé.

:::point id=P4 type=nombre reponse="30" unite="€"
Put américain à 100 €. À un nœud, l'action vaut 70 €, et attendre vaut 26 €. Que vaut le put ? (exemple fictif)
:::

## Affiner {#S6}

:::propriete id=prop-agitation titre="La taille d'un pas"
Si l'action bouge d'environ $\sigma$ par an, elle bouge d'environ $\frac{\sigma}{\sqrt{n}}$ à chaque étape, quand l'année est découpée en $n$ étapes.
:::

On choisit souvent $d = \frac{1}{u}$, pour qu'une hausse et une baisse ramènent au départ. Avec de plus en plus d'étapes, le prix se stabilise.

:::point id=P5 type=nombre reponse="6" unite="%"
Une action bouge d'environ 24 % par an. On découpe l'année en 16 étapes. De combien bouge-t-elle à chaque étape, environ ? (exemple fictif)
:::

## Comme un quant {#S7}

:::exemple titre="La question d'entretien"
« Explique-moi, sans tableau, comment tu donnerais un prix à un put américain. »

--- solution ---

1. **L'arbre.** Je découpe le temps en étapes, avec une hausse et une baisse à chaque fois.
2. **La fin.** À l'échéance, je connais la valeur du put : le prix d'exercice moins le cours, ou zéro.
3. **Le recul.** Je recule d'une étape avec la probabilité risque-neutre et le taux.
4. **Le choix.** À chaque nœud, je garde le maximum entre exercer et attendre.
5. **Le contrôle.** Mon prix doit dépasser celui du put européen, et ne plus bouger quand j'ajoute des étapes.
:::

**Ton tour.** Dessine un arbre de deux étapes sur une feuille. Choisis tes propres nombres, et calcule un put européen, puis américain.

## Récapitulatif {#S8}

:::resume
- $n$ étapes : $n + 1$ fins.
- Les cours vont vers l'avant, les valeurs vers l'arrière.
- À chaque nœud : moyenne risque-neutre, puis facteur.
- La couverture se recalcule à chaque étape.
- Option américaine : le maximum entre exercer et attendre.
- Mouvement d'une étape : celui de l'année, divisé par $\sqrt{n}$.
:::

:::references
- [hull-options] couvre : les arbres binomiaux, l'exercice anticipé et la couverture dynamique ; en anglais.
- [cfa-programme] couvre : l'évaluation dans un arbre à deux périodes ; en anglais.
:::
