## Un poste jamais vide {#S1}

:::presentation
Une machine ou un accueil peut tourner jour et nuit. Une personne, non. Ce chapitre passe des heures d'un poste au nombre de personnes, puis à un planning que l'équipe peut tenir. Les règles citées sont les limites générales du secteur privé en France, lues en décembre 2026. Un accord collectif, un métier ou une urgence peut les changer : avant d'agir, on vérifie avec le service du personnel. Équipes et montants sont des exemples fictifs.
:::

:::objectifs
- Passer des heures à couvrir au nombre de contrats.
- Tenir compte des absences dans la taille d'une équipe.
- Contrôler la durée du travail et le repos dans un planning.
- Partager les nuits et préparer les relèves.
:::

## Combien de personnes ? {#S2}

:::definition id=def-effectif titre="Effectif nécessaire"
Le nombre de contrats qui couvrent un poste :

$$\frac{\text{heures par jour} \times \text{jours par semaine} \times \text{personnes à la fois}}{\text{heures d'un contrat par semaine}}$$

Sur un an, un temps plein à 35 heures vaut 1 607 heures, congés payés et jours fériés déjà retirés.
:::

:::point id=P1 type=nombre reponse="3" unite="contrats"
Un accueil ouvre 15 heures par jour, 7 jours par semaine. Une personne à la fois, contrats de 35 heures. Combien de contrats faut-il ?
:::

## Compter les absents {#S3}

:::propriete id=prop-absences titre="La taille de l'équipe"
Si une part $a$ des heures est perdue en absences, alors pour avoir $n$ personnes présentes en moyenne, il faut une équipe de

$$\frac{n}{1 - a}$$
:::

:::demonstration de=prop-absences
Une équipe de $E$ personnes en a, en moyenne, $E \times (1 - a)$ de présentes. On veut que ce nombre vaille $n$ : $E \times (1 - a) = n$. On divise par $1 - a$.
:::

:::attention
Avec 10 % d'absents en moyenne, certains jours ont zéro absent et d'autres trois. La formule donne la taille de l'équipe. Elle ne remplace pas une personne de réserve, prévenue d'avance.
:::

:::point id=P2 type=nombre reponse="20" unite="personnes"
Il faut 18 personnes présentes. Le taux d'absence est de 10 %. Combien de personnes dans l'équipe ?
:::

## Contrôler le planning {#S4}

:::methode titre="Quatre contrôles, du plus court au plus long"
1. **La journée** : 10 heures de travail au plus.
2. **Entre deux journées** : 11 heures de repos d'affilée au moins.
3. **La semaine** : 48 heures au plus.
4. **Douze semaines** : 44 heures par semaine en moyenne au plus.

Un planning passe si les quatre passent, pour chaque personne. Des dérogations existent, chacune avec sa procédure.
:::

:::point id=P3 type=nombre reponse="9" unite="heures"
Une personne finit à 21 h et reprend le lendemain à 6 h. Combien d'heures de repos a-t-elle ?
:::

## Un planning qui tient {#S5}

:::methode titre="Avant d'afficher un planning"
1. Compte les nuits, les week-ends et les fêtes de chacun. Affiche ce compte.
2. Prévois quelques minutes où les deux équipes sont là ensemble, à chaque relève.
3. Publie plusieurs semaines avant, puis change le moins possible.
4. Écris la règle des jours que personne ne veut, avant d'en avoir besoin.
:::

:::point id=P4 type=nombre reponse="14" unite="nuits"
Une nuit à tenir chaque jour, pendant 8 semaines, partagée entre 4 personnes. Combien de nuits chacun ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Combien de personnes pour tenir un poste jour et nuit ? »"
On montre le chemin, pas seulement le nombre.

--- solution ---

« Une semaine a 168 heures, un contrat 35 : cela fait 4,8. Sur un an, avec 1 607 heures par temps plein, je trouve 5,5. J'ajoute les absences : à 5 %, on arrive à presque 6. Ensuite, je contrôle le repos entre deux journées et je regarde qui fait les nuits. Ma limite : votre accord d'entreprise peut changer la durée annuelle. Je commencerais par le lire. »
:::

## Récapitulatif {#S7}

:::resume
- Un poste se compte en heures, puis en contrats.
- Une équipe se divise par la part de présents.
- Quatre contrôles : journée, repos, semaine, douze semaines.
- Une dérogation suit une procédure, pas une envie.
- Un planning légal peut rester injuste : on compte les nuits de chacun.
:::

:::references
- [code-travail-temps-plein] couvre : les durées du travail d'un temps plein, par jour, par semaine et par an.
- [travail-emploi-repos-quotidien] couvre : le repos entre deux journées et ses dérogations.
- [mit-15-761] couvre : la gestion des opérations et des stocks. En anglais.
:::
