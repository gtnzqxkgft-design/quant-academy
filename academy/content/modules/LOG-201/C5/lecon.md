## Quatre bâtiments, un camion {#S1}

:::presentation
Réunir quatre entrepôts en un seul réduit le stock de sécurité, parfois de moitié. Mais les colis font plus de route et certains clients attendent. Ce chapitre calcule la sécurité dans les deux cas, vérifie si les demandes sont liées, ajoute le transport et le délai, puis décide. Tous les nombres sont inventés.
:::

:::objectifs
- Calculer le stock de sécurité, réparti ou réuni.
- Dire ce que change un lien entre les demandes.
- Mettre en face l'économie de stock et le transport en plus.
- Décider sans oublier le client le plus éloigné.
:::

## Réunir, c'est partager l'imprévu {#S2}

:::propriete id=prop-racine titre="Règle de la racine"
On réunit $n$ dépôts semblables, aux demandes indépendantes, avec le même service et le même délai de fournisseur, **fixe et connu**. Si chacun garde $s$ pièces de sécurité, le centre en garde $\sqrt{n} \times s$, au lieu de $n \times s$ en tout.
:::

La raison tient en trois lignes. Quand le délai est fixe, seules les ventes varient, et les variances de demandes indépendantes s'ajoutent : la variance réunie vaut $n$ fois celle d'un dépôt. L'écart-type est la racine de la variance : il est multiplié par $\sqrt{n}$. Le stock de sécurité est proportionnel à l'écart-type : il suit.

:::exemple titre="Quatre dépôts, facteur 1,65"
Le délai est fixe. Pendant ce délai, la demande de chaque dépôt a un écart-type de 100 pièces. On vise 95 % de chances de ne pas manquer entre deux livraisons, donc un facteur de 1,65. Combien de sécurité dans les deux cas ?

--- solution ---

Répartis : $4 \times 1{,}65 \times 100 = 660$ pièces. Réunis : l'écart-type vaut $\sqrt{4} \times 100 = 200$, donc $1{,}65 \times 200 = 330$ pièces. La sécurité est divisée par deux. Les ventes moyennes, elles, ne changent pas.
:::

:::propriete id=prop-delai titre="Si le délai du fournisseur varie"
Un camion en retard fait attendre toutes les régions à la fois : ces surprises-là ne se compensent pas. Quand on réunit $n$ dépôts semblables, l'écart-type dû à la demande est multiplié par $\sqrt{n}$, mais celui dû au délai est multiplié par $n$. Le gain est donc plus faible que ne le dit la règle de la racine.
:::

:::exemple titre="Quatre dépôts, un camion irrégulier"
Dans chaque dépôt, la demande cause un écart-type de 100 pièces, et le délai irrégulier un autre de 100 pièces. Les deux causes sont indépendantes. Que gagne-t-on à réunir les quatre dépôts, si le délai central varie autant ?

--- solution ---

Répartis : chaque dépôt a un écart-type de $\sqrt{100^2 + 100^2} \approx 141$, soit environ 566 pour les quatre. Réunis : la demande donne $2 \times 100 = 200$ et le délai $4 \times 100 = 400$, donc $\sqrt{200^2 + 400^2} \approx 447$. La sécurité, proportionnelle à ces nombres, baisse d'environ 21 %, et non de 50 %.
:::

:::attention
Ici, le taux de service est la probabilité de ne pas manquer entre deux livraisons. La part des pièces demandées que l'on sert est un autre taux, en général plus élevé. La formule suppose aussi des demandes indépendantes d'un jour à l'autre et proches de la loi normale : elle convient mal aux pièces de rechange rares.
:::

:::point id=P1 type=nombre reponse="150" unite="pièces"
Neuf dépôts semblables et indépendants gardent chacun 50 pièces de sécurité. Combien en faut-il dans un dépôt unique, pour le même délai fixe et le même service ?
:::

## Quand les demandes bougent ensemble {#S3}

:::definition id=def-correlation titre="Corrélation"
Un nombre entre −1 et 1 qui dit si deux demandes bougent ensemble. À 1, leurs surprises vont exactement dans le même sens. À 0, on ne voit aucun lien en ligne droite. À −1, elles vont exactement en sens contraire.
:::

:::propriete id=prop-lien titre="Deux dépôts, avec un lien"
Le délai est fixe. Deux dépôts ont pour écarts-types $a$ et $b$, et une corrélation $c$. La variance réunie vaut $a^2 + b^2 + 2 \times c \times a \times b$. Sans lien, il reste $a^2 + b^2$. Avec $c = 1$, l'écart-type réuni vaut $a + b$ : réunir ne fait rien gagner sur la sécurité.
:::

:::exemple titre="Quatre dépôts un peu liés"
Quatre dépôts ont chacun un écart-type de 100. Chaque paire a une corrélation de 0,25. Que vaut l'écart-type réuni ?

--- solution ---

Les quatre variances donnent $40\,000$. Il y a 6 paires, et chacune ajoute $2 \times 0{,}25 \times 100 \times 100 = 5\,000$, soit $30\,000$. La variance réunie vaut $70\,000$, et l'écart-type environ 265. C'est plus que 200, le cas sans lien, et moins que 400, le cas où tout bouge ensemble.
:::

:::methode titre="Vérifier le lien avant de promettre"
1. Prendre les ventes de chaque dépôt, semaine par semaine.
2. Retirer la prévision, pour ne garder que les surprises.
3. Calculer la corrélation des surprises au tableur.
4. Chercher la cause commune : météo, fête, promotion.
:::

:::point id=P2 type=nombre reponse="140" unite="pièces"
Deux dépôts gardent chacun 70 pièces de sécurité. Leurs demandes montent et baissent exactement ensemble, avec la même ampleur. Combien de pièces de sécurité faut-il au centre ?
:::

## Le transport et l'attente {#S4}

:::propriete id=prop-solde titre="Le solde d'une réunion"
Gain par an = économie de stock + économie de loyers − transport en plus − marge des clients perdus. Tout s'écrit en euros par an. Le coût du déménagement, payé une seule fois, se compare ensuite à ce gain.
:::

:::exemple titre="Un tableau complet"
Réunir retire 500 pièces à 60 €. Garder une pièce un an coûte 20 % de sa valeur. On économise 20 000 € de loyers. Les 10 000 colis coûtent 1,70 € de plus. Quel est le gain, avant de compter les clients perdus ?

--- solution ---

Stock : $500 \times 60 \times 0{,}2 = 6\,000$ €. Transport en plus : $10\,000 \times 1{,}70 = 17\,000$ €. Gain : $6\,000 + 20\,000 - 17\,000 = 9\,000$ € par an.
:::

:::attention
Deux délais portent le même nom. Le délai du fournisseur vers le dépôt entre dans le stock de sécurité. Le délai du dépôt vers le client n'y entre pas, mais il peut faire partir des clients.
:::

:::point id=P3 type=nombre reponse="3000" unite="€"
Réunir économise 12 000 € par an et ajoute 2 € de transport à chacun des 4 500 colis de l'année. Que reste-t-il, en euros par an ?
:::

## Un, quatre, ou un mélange {#S5}

:::propriete id=prop-seuil titre="Seuil de clients perdus"
Si réunir économise $e$ euros par an, et si les clients éloignés rapportent $m$ euros de marge par an, répartie également entre eux, le gain s'annule quand une part $e \div m$ de ces clients s'en va.
:::

:::methode titre="Choisir article par article"
1. Cher à garder, léger, difficile à prévoir : plutôt au centre.
2. Lourd, bon marché, régulier : plutôt près des clients.
3. Urgent : près de celui qui en a besoin, même si cela coûte plus de stock.
4. Entre les deux : garder les dépôts, partager l'information et se dépanner.
:::

:::exemple titre="Le client le plus éloigné"
Réunir économise 9 000 € par an. Les clients éloignés rapportent 36 000 € de marge par an. On pense en perdre 10 %. Que décider ?

--- solution ---

Le seuil est de $9\,000 \div 36\,000 = 25$ %. Avec 10 % de départs, on perd 3 600 € de marge et il reste 5 400 € par an. Le projet tient, mais l'estimation de 10 % est fragile. Un essai sur une région, ou quelques appels à ces clients, coûte peu et peut changer la décision.
:::

:::point id=P4 type=nombre reponse="3"
Quel article gagne le plus à être réuni au centre : 1, des briques ; 2, du lait frais ; 3, des montres chères aux ventes irrégulières ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Un entrepôt ou quatre ? »"
On nomme les nombres qui décident, puis on tranche.

--- solution ---

« Je compare l'économie de stock et de loyers à la somme du transport en plus et de la marge des clients qui partiraient. Ici, l'économie est de 40 000 € par an, le transport de 25 000 € et la marge perdue de 5 000 € : il reste 10 000 €, je réunis. Je garderais un petit stock proche pour les articles urgents, et je vérifierais d'abord que les demandes des régions ne montent pas ensemble. » L'exemple est fictif.
:::

## Récapitulatif {#S7}

:::resume
- Demandes sans lien et délai fixe : la sécurité suit la racine du nombre de dépôts semblables.
- Des demandes liées ou un délai irrégulier réduisent le gain.
- L'économie de stock se compare au transport en plus.
- Le délai du client règle sa patience, pas la sécurité.
- On choisit par type d'article, en comptant les clients à risque.
:::

:::references
- [mit-esd-260j] couvre : prévision, stocks et transport dans un système logistique. En anglais.
- [chopra-delais] couvre : l'effet d'un délai incertain sur le stock de sécurité. En anglais.
:::
