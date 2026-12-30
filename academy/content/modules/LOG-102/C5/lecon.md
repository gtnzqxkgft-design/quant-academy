## Deux cents chaises de trop {#S1}

:::presentation
Les clients demandent 1 200 chaises, l'atelier peut en faire 1 000. Ce chapitre cherche l'étape qui limite, chiffre plusieurs réponses, choisit quoi produire quand les heures manquent, puis écrit la décision. L'atelier et les montants sont des exemples fictifs.
:::

:::objectifs
- Trouver l'étape qui limite et ce qu'elle permet de produire.
- Chiffrer trois plans, en comptant seulement ce qu'ils ajoutent.
- Choisir les produits par marge et par minute de l'étape qui limite.
- Écrire un arbitrage : options, coûts, choix, auteur, date.
:::

## L'étape qui limite {#S2}

:::definition id=def-goulot titre="Goulot"
L'étape la plus lente d'une chaîne. La production de l'ensemble ne dépasse pas

$$\text{rythme de l'étape la plus lente} \times \text{heures disponibles}$$

Accélérer une autre étape ne produit que des pièces en attente.
:::

:::point id=P1 type=nombre reponse="1200"
Une pièce passe par trois étapes : 20, 12 et 15 pièces par heure. L'atelier tourne 100 heures. Combien de pièces peut-il finir, au plus ?
:::

## Chiffrer plusieurs réponses {#S3}

:::methode titre="Comparer des plans"
1. Liste les réponses : heures supplémentaires, autre atelier, production en avance, retard, refus.
2. Pour chacune, compte seulement le coût ajouté.
3. Note sa limite : nombre de pièces, délai, information nécessaire.
4. Remplis du moins cher au plus cher, jusqu'à couvrir le manque.
:::

:::point id=P2 type=nombre reponse="1200" unite="€"
Il manque 150 pièces sur 1 150. En heures supplémentaires, chaque pièce coûte 8 € de plus. Combien coûte ce plan, en plus ?
:::

## Que produire d'abord ? {#S4}

:::propriete id=prop-marge titre="La marge par minute du goulot"
Quand une seule étape limite, on classe les produits selon

$$\frac{\text{marge par pièce}}{\text{minutes prises au goulot}}$$

et on les fabrique dans cet ordre, chacun jusqu'à ce que les clients en veulent.
:::

:::demonstration de=prop-marge
Supposons un plan qui fabrique du produit B alors que la demande de A n'est pas servie, avec une marge par minute plus grande pour A. Retirons une minute de B et donnons-la à A : le temps total ne change pas, et la marge augmente de la différence entre les deux marges par minute. Le plan n'était donc pas le meilleur. Ce raisonnement suppose que l'on peut fractionner les quantités et qu'une seule étape limite ; avec plusieurs limites, il faut la programmation linéaire.
:::

:::point id=P3 type=nombre reponse="100" unite="€"
Un produit laisse 25 € de marge et prend 15 minutes à l'étape qui limite. Combien rapporte une heure de cette étape ?
:::

## Décider et l'écrire {#S5}

:::definition id=def-service titre="Taux de service"
La part des commandes livrées à temps :

$$\frac{\text{pièces livrées à temps}}{\text{pièces demandées}} \times 100$$
:::

:::point id=P4 type=nombre reponse="80" unite="%"
Les clients demandent 900 pièces. 720 partent à temps. Quel est le taux de service, en % ?
:::

## Comme en entretien {#S6}

:::exemple titre="« La demande dépasse votre capacité. Que faites-vous ? »"
Une question, trois chiffres, une décision.

--- solution ---

« Je demande d'abord si c'est un pic ou un nouveau niveau. Pour un pic de 200 chaises, je compare : 120 en heures supplémentaires et 80 dans un autre atelier coûtent 1 920 € de plus. Refuser coûterait 4 000 €. Je propose le mélange, je le fais valider, et je préviens les clients dont la date bouge. Ma limite : ces coûts supposent que l'autre atelier tient la qualité. Je commencerais par une petite série. »
:::

## Récapitulatif {#S7}

:::resume
- L'étape la plus lente fixe la production de tout l'atelier.
- On compare des coûts ajoutés, pas des coûts totaux.
- Quand les heures manquent, on classe par marge et par minute du goulot.
- Le moins cher d'abord, jusqu'à sa limite, puis le suivant.
- Une décision s'écrit : options, coûts, choix, auteur, date.
:::

:::references
- [mit-15-761] couvre : la capacité, les goulots et la planification de la production. En anglais.
- [mit-esd-260j] couvre : la planification d'une chaîne quand la demande varie. En anglais.
:::
