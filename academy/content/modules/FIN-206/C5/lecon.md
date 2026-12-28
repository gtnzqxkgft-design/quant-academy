## « Et si ? » {#S1}

:::presentation
Un modèle qui ne montre qu'un avenir ne sert pas à décider. Ce chapitre ajoute des scénarios : quelques histoires cohérentes, un seul modèle, une case pour passer de l'une à l'autre. On y lit la caisse et la clause bancaire, on cherche les hypothèses qui comptent vraiment, et on prépare une décision.
:::

:::objectifs
- Écrire un scénario à partir d'un événement, et en tirer des hypothèses cohérentes.
- Brancher un modèle sur une case active.
- Vérifier la caisse et la clause dans chaque scénario.
- Mesurer la sensibilité à une hypothèse, et trouver un seuil.
- Préparer un plan de repli, avec son déclencheur.
:::

Orvaline est une entreprise fictive. Tous les montants sont en millions d'euros.

## Une histoire, pas un pourcentage {#S2}

:::definition id=def-scenario titre="Scénario"
Un scénario est un ensemble d'hypothèses reliées par une même histoire : un événement, et ses conséquences sur les ventes, la marge, les délais et les investissements. On en présente en général trois : central, bas et haut.
:::

:::point id=P1 type=nombre reponse="40.5" unite="M€"
Ventes de l'année passée : $250$ M€. Scénario : croissance de $8$ %, marge d'EBITDA de $15$ %. Quel EBITDA, en M€ ?
:::

## Un modèle, trois avenirs {#S3}

:::methode titre="Brancher des scénarios"
1. Écrire chaque histoire en une phrase.
2. Ranger les hypothèses dans une feuille, une colonne par scénario.
3. Créer une case active : 1, 2 ou 3.
4. Sur la feuille d'hypothèses, lire la bonne colonne : `=CHOISIR(case active;bas;central;haut)`.
5. Afficher le nom du scénario actif en haut de chaque feuille.
6. Relever la caisse et la clause de chaque scénario dans une synthèse.
:::

On ne copie jamais le modèle : une erreur se répare une seule fois.

## La caisse et la clause {#S4}

:::definition id=def-clause titre="Dette nette et clause bancaire"
La dette nette est la dette moins la caisse. Un découvert, c'est-à-dire une caisse négative, l'augmente. Une clause bancaire fixe une limite, souvent sur le rapport :
$$\frac{\text{dette nette}}{\text{EBITDA}}.$$
Si la limite est dépassée, la banque peut exiger d'être remboursée ou renégocier ses conditions.
:::

:::exemple titre="Orvaline, année 1, trois scénarios"
La dette est de $160$ dans les trois cas. La clause fixe la limite à $2$.

--- solution ---
Bas : caisse $-3{,}5$, EBITDA $72$, ratio $\frac{163{,}5}{72} \approx 2{,}27$. Clause rompue.

Central : caisse $10$, EBITDA $100$, ratio $1{,}5$.

Haut : caisse $10$, EBITDA $108$, ratio $\frac{150}{108} \approx 1{,}39$. Les ventes en plus n'ont pas rempli la caisse : le BFR a absorbé le résultat supplémentaire.
:::

:::point id=P2 type=nombre reponse="2.5"
Dette $120$ M€, caisse $15$ M€, EBITDA $42$ M€. Combien vaut le ratio dette nette sur EBITDA ?
:::

## Une hypothèse à la fois {#S5}

:::definition id=def-sensibilite titre="Sensibilité et seuil"
Mesurer une sensibilité, c'est changer une seule hypothèse, d'une quantité vraisemblable, et noter l'effet sur le résultat. Le seuil est la valeur de l'hypothèse à partir de laquelle le résultat devient inacceptable : caisse vide, ou clause rompue.
:::

:::exemple titre="La marge minimale d'Orvaline"
En année 1, un point de marge vaut $5$ M€ d'EBITDA, donc $3{,}75$ M€ de caisse après impôt. La caisse prévue est de $10$ M€.

--- solution ---
$\frac{10}{3{,}75} \approx 2{,}67$ points : la caisse est vide quand la marge tombe de $20$ % à $17{,}33$ % environ.
:::

:::point id=P3 type=nombre reponse="6" unite="jours"
Caisse prévue : $9$ M€. Chaque jour de BFR en plus bloque $1{,}5$ M€. Combien de jours la caisse supporte-t-elle avant d'être vide ?
:::

## Décider avant {#S6}

:::methode titre="Un plan de repli"
1. Choisir un signal visible tôt : commandes, délais de paiement, prix d'une matière.
2. Fixer son seuil, sa date et la personne qui le suit.
3. Écrire la décision, et ses effets sur la caisse **et** sur la dette nette.
4. Garder de la marge : un plan qui tient à un centième près ne tient pas.
:::

Repousser un investissement ou augmenter le capital améliore la caisse et la dette nette. Étaler un remboursement ou emprunter améliore seulement la caisse.

:::attention
Le modèle simplifie : avec moins de machines, les dotations baisseraient aussi un peu. On le dit, et on le corrige si la décision en dépend.
:::

:::point id=P4 type=nombre reponse="2"
Caisse prévue $-4$ M€, dette $100$ M€, EBITDA $46$ M€. On repousse $12$ M€ d'investissement. Combien vaut le nouveau ratio dette nette sur EBITDA ?
:::

## Comme en entretien {#S7}

:::finance sans_donnees="entreprise fictive, pour montrer le geste"
Une banque ou un investisseur regarde d'abord le scénario bas : il montre si l'entreprise peut survivre, et si ses dirigeants ont réfléchi. On le présente en trois temps : l'événement, ses conséquences sur la caisse et la clause, la décision.
:::

:::resume
- Un scénario est une histoire, pas un pourcentage.
- Un seul modèle, une case active.
- Une caisse négative augmente la dette nette.
- La moyenne des scénarios ne protège de rien : c'est le plus bas qui compte.
- Une sensibilité trouve le point faible ; un seuil dit combien il en reste.
- Un plan de repli a un signal, un seuil, une date et une décision.
:::

:::references
- [icaew-modelling] couvre : la séparation des hypothèses et des calculs, et les contrôles ; en anglais.
- [vernimmen-feuilles] couvre : des exemples de plans financiers sur tableur.
- [openstax-finance] couvre : les prévisions, les scénarios et l'analyse de sensibilité ; gratuit, en anglais.
:::
