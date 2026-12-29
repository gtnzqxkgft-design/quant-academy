## L'essai réussit, l'action tombe {#S1}

:::presentation
Une bonne thèse dit aussi comment elle peut mourir. Dans ce chapitre, tu cherches les dangers avant d'acheter, tu les pèses, et tu écris les signaux qui te feront vendre. Puis tu choisis une taille qui te laisse survivre à une erreur.
:::

:::objectifs
- Faire un pré-mortem, et peser chaque risque.
- Écrire des critères observables, avant toute décision.
- Trouver le point où la thèse casse.
- Choisir une taille, et décider sans regarder le prix payé.
:::

Les sociétés et les nombres sont inventés. Rien ici n'est un conseil d'achat ou de vente.

## L'autopsie avant le décès {#S2}

:::definition id=def-premortem titre="Pré-mortem"
On suppose que la thèse a échoué, puis on cherche pourquoi. Chacun écrit seul, on réunit les listes, on garde les causes les plus lourdes, et on donne à chacune un signal d'alerte.
:::

:::methode titre="Où chercher les dangers"
1. Dans la société : produit, dirigeants, usine.
2. Autour d'elle : clients, concurrents, règles.
3. Dans la caisse : dettes, trésorerie, besoin d'argent.
4. Dans ta propre thèse : quelle hypothèse n'as-tu jamais vérifiée ?
:::

:::point id=P1 type=nombre reponse="12"
Cinq personnes écrivent chacune $4$ causes d'échec. On barre $8$ répétitions. Combien de causes différentes ?
:::

## Combien pèse chaque danger ? {#S3}

:::definition id=def-perte titre="Perte attendue"
C'est la chance qu'un danger arrive, multipliée par ce qu'il ferait perdre. Elle sert à classer les dangers. Mais un danger qui peut **tout** emporter se surveille toujours, même rare.
:::

:::attention
Plusieurs dangers peuvent avoir la même cause. Dans ce cas, ils arrivent ensemble : ne les compte pas comme s'ils étaient séparés.
:::

:::point id=P2 type=nombre reponse="2" unite="€"
Un danger a $20$ % de chances d'arriver, et ferait perdre $10$ € par action. Quelle est la perte attendue ?
:::

## Une mesure, une date {#S4}

:::definition id=def-critere titre="Critère d'invalidation"
Une phrase écrite **avant** d'acheter, avec une mesure et une date, qui dit quand la raison d'acheter a disparu. Exemple : « moins de $4$ vols au $30$ juin ».
:::

:::attention
« L'action perd $20$ % » est une limite de perte. Elle protège ton argent, mais elle ne dit pas si ta thèse est fausse.
:::

:::point id=P3 type=nombre reponse="3"
Ta thèse demande $6$ contrats dans l'année, à un rythme régulier. Combien en attends-tu à la moitié de l'année ?
:::

## Là où ça casse {#S5}

:::definition id=def-rupture titre="Point de rupture et marge d'erreur"
Le point de rupture est la valeur d'une hypothèse qui ramène ton estimation au cours d'aujourd'hui. La marge d'erreur est l'écart entre ta prévision et ce point, divisé par ta prévision.
:::

:::point id=P4 type=nombre reponse="5" unite="€"
L'action cote $50$ €. Tu penses qu'elle mérite $10$ fois son bénéfice. Quel bénéfice par action justifie tout juste ce cours ?
:::

## Combien y mettre ? {#S6}

:::methode titre="Partir de la perte acceptée"
1. Fixe ce que tu acceptes de perdre sur cette idée, en part du portefeuille.
2. Convertis cette part en euros.
3. Calcule la perte par action si tu as tort.
4. Divise. Tu obtiens le nombre d'actions, au plus.
:::

:::attention
Le cours peut tomber plus bas que ton pire scénario, et d'un seul coup. Cette méthode limite la perte prévue, pas toutes les pertes possibles.
:::

:::point id=P5 type=nombre reponse="20"
Tu acceptes de perdre $200$ €. Tu achètes à $50$ €, et l'action vaudra $40$ € si tu as tort. Combien d'actions, au plus ?
:::

## Le jour où ça tombe {#S7}

:::definition id=def-passe titre="Coût passé"
Ce que tu as déjà payé, et que ta décision ne changera plus. Une seule comparaison compte : le cours d'aujourd'hui, et ce que l'action vaut pour toi maintenant.
:::

:::point id=P6 type=nombre reponse="10" unite="€"
Tu as payé une action $80$ €. Elle cote $50$ €. Tu l'estimes désormais à $40$ €. Combien gagnes-tu, par action, à vendre tout de suite plutôt que d'attendre cette valeur ?
:::

## Comme en entretien {#S8}

:::exemple titre="La page des risques de Kessara"
Tu proposes d'acheter Kessara. Portefeuille de $10\,000$ €, cours de $60$ €, valeur de $36$ € si tu as tort. Écris la partie « risques ».

--- solution ---

1. **Dangers.** Essai raté : $30$ %, $20$ € perdus, soit $6$ €. Procès : $10$ %, $40$ €, soit $4$ €. Retard : $50$ %, $6$ €, soit $3$ €.
2. **Cause commune.** Un essai raté crée aussi du retard : les deux se surveillent ensemble.
3. **Rupture.** La thèse prévoit $20$ vols. À $14$, l'action ne vaut plus que son cours : la marge d'erreur est de $30$ %.
4. **Critères.** Aucun essai réussi au $31$ janvier. Moins de $7$ vols au $30$ juin. Dette de mai non refinancée au $31$ mars.
5. **Taille.** Perte acceptée : $2$ %, soit $200$ €. Perte par action : $24$ €. $\frac{200}{24} \approx 8{,}3$ : huit actions au plus, soit $480$ €.
6. **Ce que je ferai.** Si un critère tombe, je relis la page le jour même. Je ne modifie pas le critère.
:::

**Ton tour.** Reprends la page écrite au chapitre précédent. Ajoute trois critères, avec une mesure et une date. Mets les dates dans ton agenda : un critère que personne ne vérifie ne sert à rien.

## Récapitulatif {#S9}

:::resume
- Suppose l'échec, puis cherche pourquoi.
- Perte attendue : la chance, fois la perte.
- Un critère : une mesure, une date, écrit avant.
- Point de rupture : là où ta valeur rejoint le cours.
- Taille : perte acceptée, divisée par perte par action.
- Le prix payé ne compte plus.
:::

:::references
- [cfa-programme] couvre : les risques d'une recommandation et les biais de l'investisseur ; en anglais.
- [bkm-investments] couvre : le risque, la diversification et les biais de comportement ; en anglais.
- [vernimmen] couvre : le risque et la valeur d'une action.
:::
