## Tout baisse, et tu gagnes {#S1}

:::presentation
Un fonds *long/short equity* achète les actions qu'il préfère et vend à découvert celles qu'il juge trop chères. Ce chapitre va de l'idée à la position, puis apprend à dire quelle part du résultat vient du marché, et quelle part vient des choix du gérant.
:::

:::objectifs
- Transformer une thèse en position longue ou courte.
- Séparer la part du marché et la part de la sélection.
- Calculer le résultat d'une paire d'actions.
- Choisir une taille à partir de la perte acceptée.
- Repérer une position encombrée et un pari caché.
:::

Les entreprises, les fonds et les chiffres de ce chapitre sont inventés.

## De l'idée à la position {#S2}

:::propriete id=met-these titre="Le chemin d'une idée"
1. Ce que le marché **attend** déjà.
2. Ce que tu attends, **toi**, avec un chiffre et des raisons.
3. La **date** qui tranchera.
4. La **taille**, fixée d'après la perte si tu as tort.
:::

Un achat peut attendre. Une vente à découvert coûte chaque mois : sans date, elle est rarement une bonne idée.

:::point id=P1 type=nombre reponse="25" unite="%"
Une action cote 80 €. Tu l'estimes à 100 €. Quel est son potentiel ?
:::

## Marché ou talent ? {#S3}

:::propriete id=prop-attribution titre="Part du marché, part de la sélection"
Avec un résultat $R$, un bêta $\beta_P$ et une Bourse qui varie de $R_M$ :
$$R = \beta_P R_M + s$$
Le premier terme vient du marché. Le second, $s = R - \beta_P R_M$, vient de la **sélection** des titres. On néglige ici le taux sans risque et les frais.
:::

:::demonstration de=prop-attribution
Les achats, de poids $w_L$, rapportent $\beta_L R_M + s_L$. Les ventes, de poids $w_S$, coûtent $\beta_S R_M + s_S$. La différence vaut $(w_L \beta_L - w_S \beta_S) R_M + (w_L s_L - w_S s_S)$. La première parenthèse est le bêta du fonds, la seconde est sa sélection. Une vente ajoute donc de la valeur quand $s_S$ est **négatif** : l'action a fait moins bien que prévu par son bêta.
:::

:::point id=P2 type=nombre reponse="4" unite="%"
Un fonds gagne 7 %. Son bêta vaut 0,5, et la Bourse a gagné 6 %. Quelle est la part de la sélection ?
:::

## Une action contre une autre {#S4}

:::definition id=def-paire titre="Paire"
Acheter une action et vendre à découvert une action **comparable**, pour le même montant ou pour le même bêta. Avec le même montant $m$ de chaque côté, le résultat vaut $m (R_A - R_B)$.
:::

La paire efface les chocs communs. Elle garde les chocs propres à une seule entreprise, dont le plus brutal est une offre de rachat sur l'action vendue.

:::point id=P3 type=nombre reponse="50" unite="€"
1 000 € d'achat sur A, 1 000 € de vente sur B. A gagne 3 %, B perd 2 %. Quel est le résultat ?
:::

## Quelle taille ? {#S5}

:::propriete id=prop-taille titre="Taille et gain moyen"
- **Poids** d'une position : perte acceptée, divisée par la chute redoutée.
- **Gain moyen** d'une idée : $p\,g - (1 - p)\,l$, où $p$ est la part d'idées justes, $g$ le gain et $l$ la perte.
- **Équilibre** : $p = \frac{l}{g + l}$.
:::

:::point id=P4 type=nombre reponse="2.5" unite="%"
Tu acceptes de perdre 1 % du capital. L'action peut chuter de 40 %. Quel poids lui donnes-tu ?
:::

## Les paris que tu n'as pas vus {#S6}

:::definition id=def-foule titre="Position encombrée, pari caché"
- **Encombrée** (*crowded*) : beaucoup de fonds détiennent la même position. Si l'un sort, tous perdent.
- **Pari caché** : tous les achats partagent un trait que les ventes n'ont pas, comme la taille, le prix ou le pays.
- **Temps de sortie** : nombre de titres, divisé par la part du volume que l'on s'autorise chaque jour.
:::

:::point id=P5 type=nombre reponse="20"
Tu détiens 200 000 titres. Il s'en échange 50 000 par jour, et tu t'autorises 20 % des échanges. En combien de jours peux-tu tout vendre ?
:::

## Comme un quant {#S7}

:::exemple titre="Une idée de vente, en une page"
Un distributeur fictif cote 40 €. Le marché attend 12 % de bénéfice en plus. Écris l'idée.

--- solution ---

1. **Attente** : 12 % de plus, déjà dans le cours.
2. **Désaccord** : j'attends 4 %, car les loyers de ses magasins augmentent en janvier.
3. **Date** : résultats publiés en mars.
4. **Cible** : 32 € si j'ai raison, 46 € si j'ai tort. Gain de 20 %, perte de 15 %.
5. **Taille** : j'accepte 0,6 % de perte, donc $0{,}6 \div 0{,}15 = 4$ % du capital.
6. **Contre-pied** : j'achète un concurrent propriétaire de ses murs, pour effacer les chocs du secteur.
:::

**Ton tour.** Prends une entreprise que tu connais comme client. Écris les six lignes, avec tes propres chiffres.

## Récapitulatif {#S8}

:::resume
- Une position naît d'un désaccord chiffré et daté.
- Sélection : $R - \beta_P R_M$.
- Paire : $m (R_A - R_B)$.
- Poids : perte acceptée sur chute redoutée.
- Avoir raison souvent compte moins que la taille des gains.
- Bêta nul ne veut pas dire aucun pari.
:::

:::references
- [cfa-programme] couvre : les stratégies long/short sur actions et la mesure de leur performance ; en anglais.
- [bkm-investments] couvre : le modèle de marché, l'alpha et le bêta d'un portefeuille ; en anglais.
:::
