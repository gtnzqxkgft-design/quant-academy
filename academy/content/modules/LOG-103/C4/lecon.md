## Dix petites commandes {#S1}

:::presentation
Un client veut couper sa commande en dix, au même prix. Pour lui répondre, il faut savoir ce que coûte une ligne, ce que coûte une commande, et ce que coûte un colis dans un camion. Ce chapitre calcule les trois, avec des divisions et beaucoup d'attention à ce que l'on partage. Tous les prix sont inventés.
:::

:::objectifs
- Calculer le coût par ligne d'une équipe.
- Séparer ce qui dépend du volume et ce qui n'en dépend pas.
- Chiffrer l'effet d'une petite commande.
- Calculer le coût d'un colis, avec le remplissage et les retours.
:::

## Le prix d'une ligne {#S2}

:::definition id=def-ligne titre="Ligne de commande"
Un article différent demandé sur une commande, quelle que soit la quantité. Douze stylos identiques et une lampe font deux lignes.
:::

:::definition id=def-cout-ligne titre="Coût par ligne d'une équipe"
Les heures payées, multipliées par le coût d'une heure pour l'entreprise, puis divisées par le nombre de lignes préparées. Le coût d'une heure comprend le salaire et les cotisations.
:::

:::methode titre="Des heures aux lignes"
1. Compter les heures payées de toute l'équipe, pauses et réunions comprises si elles sont payées.
2. Multiplier par le coût d'une heure.
3. Diviser par le nombre de lignes.
4. Avant de comparer deux équipes, vérifier que le travail est semblable.
:::

:::exemple titre="Trois personnes le samedi"
Trois personnes travaillent 6 heures, à 30 € l'heure. Elles préparent 300 lignes. Combien coûte une ligne ?

--- solution ---

$3 \times 6 = 18$ heures, puis $18 \times 30 = 540$ €. Une ligne coûte $540 \div 300 = 1{,}80$ €.
:::

:::attention
Un coût par ligne peut baisser parce que l'on a retiré un contrôle ou accéléré le rythme. Suis en même temps les erreurs et les accidents. Une blessure ne se compense pas par quelques centimes.
:::

:::point id=P1 type=nombre reponse="1.5" unite="€"
Une équipe est payée 20 heures à 27 € l'heure. Elle prépare 360 lignes. Combien coûte une ligne ?
:::

## Quand le volume bouge {#S3}

:::definition id=def-fixe titre="Coût fixe, coût variable"
Sur une durée donnée, un coût fixe ne dépend pas du nombre de lignes : le loyer du mois, par exemple. Un coût variable le suit : les cartons, les heures de renfort.
:::

:::propriete id=prop-volume titre="Coût moyen et volume"
Avec des frais fixes $F$, un coût variable $v$ par ligne et $n$ lignes, une ligne coûte en moyenne $F \div n + v$. Tant que $F$ et $v$ ne changent pas, ce coût baisse quand $n$ augmente, sans descendre jusqu'à $v$.
:::

:::exemple titre="Le même entrepôt, deux jours"
Les frais fixes sont de 960 € par jour, et chaque ligne ajoute 0,30 €. Combien coûte une ligne un jour de 800 lignes, puis un jour de 1 600 lignes ?

--- solution ---

À 800 lignes : $960 \div 800 + 0{,}30 = 1{,}50$ €. À 1 600 lignes : $960 \div 1\,600 + 0{,}30 = 0{,}90$ €. Le volume a doublé, mais le coût n'a pas été divisé par deux, car la part variable est restée la même.
:::

:::attention
Le coût moyen ne dit pas ce que coûte une ligne de plus. S'il reste de la place et du temps, une ligne de plus n'ajoute que sa part variable. S'il faut louer ou embaucher, les frais fixes changent, et on refait le calcul.
:::

:::point id=P2 type=nombre reponse="0.8" unite="€"
Un entrepôt paie 500 € par jour quoi qu'il arrive, plus 0,30 € par ligne. Il prépare 1 000 lignes. Combien coûte une ligne ?
:::

## La petite commande {#S4}

:::definition id=def-commande titre="Coût fixe d'une commande"
Ce que coûtent les gestes faits une fois par commande, quelle que soit sa taille : l'ouvrir, l'emballer, l'étiqueter.
:::

:::propriete id=prop-commande titre="Une ligne dans une commande"
Si une commande coûte $f$ à ouvrir et emballer, et chaque ligne $v$, alors une commande de $n$ lignes coûte $f + n \times v$. Une de ses lignes coûte $f \div n + v$.
:::

:::exemple titre="Répondre au client"
Un client veut remplacer une commande de 12 lignes par 12 commandes d'une ligne. Ouvrir et emballer coûte 3,50 €. Quel est le surcoût, si le travail en rayon ne change pas ?

--- solution ---

Il y a 11 commandes de plus : $11 \times 3{,}50 = 38{,}50$ €. On peut proposer trois commandes au lieu de douze : le surcoût tombe à $2 \times 3{,}50 = 7$ €. En réalité, douze passages séparés ajoutent aussi de la marche.
:::

:::methode titre="Parler d'une petite commande"
1. Séparer les gestes par commande et les gestes par ligne.
2. Compter les commandes de plus.
3. Donner le surcoût au client.
4. Proposer un choix : regrouper, payer un supplément, ou fixer un minimum.
:::

:::point id=P3 type=nombre reponse="1.75" unite="€"
Une commande coûte 5 € à ouvrir et emballer, plus 0,50 € par ligne. Elle compte 4 lignes. Combien coûte une ligne ?
:::

## Du colis au camion {#S5}

:::definition id=def-remplissage titre="Taux de remplissage"
La part de la place utilisée dans un camion. Ici, on compte les places de palette. On peut aussi compter le volume ou le poids, et le résultat peut être différent.
:::

:::exemple titre="Un camion aux trois quarts plein"
Un camion facturé 720 € a 24 places. Il part avec 18 palettes de 40 colis. Combien coûte le transport d'un colis ?

--- solution ---

Une palette chargée coûte $720 \div 18 = 40$ €, et un colis $40 \div 40 = 1$ €. Avec 24 palettes, une palette coûterait $720 \div 24 = 30$ €, et un colis 0,75 €.
:::

:::propriete id=prop-retours titre="Compter les retours"
Si un envoi coûte $e$, si une part $q$ des colis revient et si un retour coûte $b$, un colis envoyé coûte en moyenne $e + q \times b$. Pour connaître le coût d'un colis gardé, on divise toute la dépense par les colis gardés.
:::

:::attention
Retarder un camion pour le remplir baisse le coût par palette, mais peut faire manquer un délai promis. Compare les deux avant de décider.
:::

:::point id=P4 type=nombre reponse="2" unite="€"
Un camion coûte 600 €. Il porte 15 palettes de 20 colis. Combien coûte le transport d'un colis ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment feriez-vous baisser notre coût par ligne ? »"
On décompose avant de proposer. Comment répondre sans promettre un résultat ?

--- solution ---

On cherche d'abord où est la dépense : les heures, les frais fixes, les petites commandes ou le transport. À dire : « Je commence par séparer ce qui se paie par jour, par commande et par ligne. Si les petites commandes pèsent le plus, je propose un regroupement aux clients concernés, et je suis en même temps les erreurs et les accidents. »
:::

## Récapitulatif {#S7}

:::resume
- Coût par ligne : les heures payées, divisées par les lignes.
- Quand le volume baisse, les frais fixes pèsent plus.
- Une ligne de plus ne coûte pas le coût moyen.
- Dans une petite commande, chaque ligne coûte plus cher.
- Les places vides et les retours se paient aussi.
- Un coût se lit avec la sécurité, les erreurs et les délais.
:::

:::references
- [warehouse-science] couvre : un manuel libre sur l'entrepôt, version de travail de 2019. En anglais.
- [mit-esd-260j] couvre : les stocks, le transport et les contrats, vus par un responsable. En anglais.
- [openclassrooms-supply-chain] couvre : un cours libre sur les stocks, l'approvisionnement et le transport. En français.
- [inrs-logistique] couvre : les risques du secteur et les mesures de prévention. En français.
:::
