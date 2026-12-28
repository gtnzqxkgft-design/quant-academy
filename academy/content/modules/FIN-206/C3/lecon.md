## Deux millions pour finir l'année {#S1}

:::presentation
Le résultat est prévu, la caisse de l'activité aussi. Restent les machines à payer et la banque à rembourser. Ce chapitre ajoute la dette et la caisse au modèle, montre d'où vient la célèbre référence circulaire, et transforme une caisse négative en décision.
:::

:::objectifs
- Dérouler une dette année par année et calculer ses intérêts.
- Faire avancer la caisse, et repérer son point le plus bas.
- Reconnaître une référence circulaire et la couper.
- Calculer le tirage nécessaire sur une ligne de crédit.
:::

Orvaline et toutes les entreprises de ce chapitre sont fictives. Montants en millions d'euros ; impôt de $25$ %. Les remboursements ont lieu le dernier jour de l'année.

:::definition id=def-echeancier titre="Échéancier de dette"
$$\text{dette de clôture} = \text{dette d'ouverture} - \text{remboursement} + \text{nouvel emprunt}$$
$$\text{intérêts} = \text{dette d'ouverture} \times \text{taux}.$$

Les intérêts sont une charge du résultat. Le remboursement ne passe pas par le résultat : il baisse la dette et la caisse.
:::

:::exemple titre="La dette d'Orvaline"
Dette de $200$ à $5$ %, remboursée de $40$ par an.

--- solution ---
Dette à la clôture : $160$, $120$, $80$. Intérêts : $10$, $8$, $6$.
:::

:::point id=P1 type=nombre reponse="18" unite="M€"
Exemple fictif : une dette de $500$ M€ à $6$ % est remboursée de $100$ M€ à chaque fin d'année. Quels sont les intérêts de l'année $3$, en M€ ?
:::

## La caisse avance {#S2}

:::definition id=def-caisse titre="Caisse de clôture"
$$\text{clôture} = \text{ouverture} + \text{activité} - \text{investissements} - \text{remboursements} - \text{dividendes} + \text{nouveaux emprunts}.$$

La clôture d'une année est l'ouverture de la suivante.
:::

:::exemple titre="Trois années d'Orvaline"
Activité : $60$, $77$, $94$. Investissements : $40$, $45$, $45$. Remboursement : $40$ par an. Caisse de départ : $30$.

--- solution ---
Variations : $-20$, $-8$, $+9$. Clôtures : $10$, $2$, $11$. Le point le plus bas est en année $2$.
:::

Une caisse se juge à son point le plus bas, pas à sa dernière valeur. Et une clôture annuelle cache encore les creux à l'intérieur de l'année.

:::point id=P2 type=nombre reponse="15" unite="M€"
Exemple fictif : caisse d'ouverture $25$ M€, activité $40$, investissements $30$, remboursement $20$. Quelle est la caisse à la clôture, en M€ ?
:::

## Le serpent qui se mord la queue {#S3}

:::definition id=def-boucle titre="Référence circulaire"
Une référence circulaire apparaît quand une case dépend d'elle-même, directement ou à travers d'autres cases. Dans un modèle financier, elle naît souvent des intérêts calculés sur la dette moyenne, quand le remboursement dépend de la caisse de l'année.
:::

Trois façons d'en sortir : calculer les intérêts sur la dette d'ouverture ; fixer les remboursements à l'avance ; ou accepter la boucle avec un calcul itératif et un interrupteur qui la coupe. La première est la plus simple. Son erreur reste petite tant que la dette bouge peu dans l'année.

:::point id=P3 type=nombre reponse="10" unite="M€"
Exemple fictif : une dette passe de $300$ à $200$ M€ dans l'année, à $4$ %. Quels intérêts trouve-t-on sur la dette moyenne, en M€ ?
:::

## Quand il manque de l'argent {#S4}

:::definition id=def-tirage titre="Tirage sur ligne de crédit"
$$\text{tirage} = \max(0\,;\ \text{caisse minimale} - \text{caisse avant tirage}).$$

Quand la caisse remonte, on rend le plus petit de deux montants : ce qui dépasse le minimum, et ce qui a été tiré.
:::

:::point id=P4 type=nombre reponse="22" unite="M€"
Exemple fictif : avant tirage, la caisse serait de $-7$ M€. La société veut garder $15$ M€. Combien tire-t-elle, en M€ ?
:::

## Dans le classeur {#S5}

:::methode titre="Ajouter la dette et la caisse"
1. Écris l'échéancier : ouverture, remboursement, clôture, intérêts sur l'ouverture.
2. Relie les intérêts au résultat : le résultat net change tout seul.
3. Écris la caisse : ouverture, activité, investissements, remboursement, dividendes, clôture.
4. Teste : remboursement à zéro, dette constante ; taux à zéro, intérêts nuls.
:::

## Comme en entretien {#S6}

Suis l'argent, pas les mots. Un emprunt reçu n'est pas un gain, un remboursement n'est pas une charge, un dividende n'est pas une perte. Annonce toujours le point bas de la caisse et sa date.

:::resume
- Intérêts : taux × dette d'ouverture.
- Le remboursement touche la dette et la caisse, jamais le résultat.
- Une caisse se juge à son point le plus bas.
- Dette moyenne et remboursement variable : référence circulaire.
- Tirage : ce qui manque pour atteindre le minimum, ou zéro.
:::

:::references
- [icaew-modelling] couvre : la prudence face aux références circulaires et les contrôles d'un modèle ; guide gratuit, en anglais.
- [vernimmen-feuilles] couvre : des plans de financement au tableur.
- [info-financiere] couvre : les rapports annuels, pour le travail personnel sur les échéances de la dette.
:::
