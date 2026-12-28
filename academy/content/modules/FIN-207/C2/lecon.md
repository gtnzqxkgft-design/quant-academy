## Neuf cents, vraiment ? {#S1}

:::presentation
Le prix d'une entreprise est souvent un multiple de son EBITDA. Avant de vendre, on « ajuste » cet EBITDA : on retire ce qui ne se reproduira pas. Chaque euro ajouté est multiplié dans le prix, et l'acheteur vérifie donc chaque ligne. Ce chapitre apprend à faire ce tri.
:::

:::objectifs
- Accepter ou refuser un ajustement avec trois questions.
- Corriger la paie et le loyer d'un dirigeant.
- Séparer un fait d'une promesse.
- Traduire un ajustement refusé en baisse de prix.
:::

Mirevane et Solmire sont des sociétés fictives.

:::definition id=def-ajuste titre="EBITDA ajusté"
EBITDA des comptes, corrigé pour montrer ce que la société gagne dans une année normale. Aucune règle comptable ne le définit : chaque correction doit donc être listée, expliquée et prouvée.
:::

## Trois questions {#S2}

:::methode titre="Trier un ajustement"
1. La charge est-elle **exceptionnelle** ? On regarde au moins trois années.
2. Est-elle **chiffrée** ? Il faut une facture, un contrat, un jugement.
3. Est-elle **sans suite** ? Les ventes de l'année n'en dépendent pas, et elle ne reviendra pas.

Un seul « non » suffit pour refuser.
:::

:::point id=P1 type=nombre reponse="570" unite="k€"
L'EBITDA des comptes est de $500$ k€. Le vendeur ajoute un procès terminé et prouvé, $70$ k€, et des réparations qui reviennent chaque année, $50$ k€. Quel EBITDA acceptes-tu, en k€ ?
:::

## Le patron, sa paie, son garage {#S3}

:::exemple titre="Deux sens possibles"
Un dirigeant se paie $160$ k€, et un remplaçant coûterait $120$ k€. Un autre ne se paie rien, et son remplaçant coûterait $100$ k€.

--- solution ---
Premier cas : la charge future est plus légère de $40$ k€, donc l'EBITDA monte de $40$ k€. Second cas : il manque une charge de $100$ k€, donc l'EBITDA baisse de $100$ k€. La même règle vaut pour un loyer payé au dirigeant : on le remplace par le loyer que paiera vraiment le nouveau propriétaire.
:::

:::point id=P2 type=nombre reponse="610" unite="k€"
L'EBITDA des comptes est de $700$ k€. Le dirigeant se paie $40$ k€ ; un remplaçant coûterait $130$ k€. Quel est l'EBITDA corrigé, en k€ ?
:::

## Les promesses {#S4}

:::definition id=def-synergie titre="Synergie"
Gain qui n'existe que si les deux sociétés sont réunies : achats groupés, entrepôt partagé, clients communs. Il dépend de l'acheteur, et ne fait donc pas partie de l'EBITDA de la société vendue.
:::

:::attention
Une économie déjà réalisée en cours d'année est en partie visible dans les comptes. On ne corrige que les mois où la dépense comptait encore, sinon on la compte deux fois.
:::

:::point id=P3 type=nombre reponse="830" unite="k€"
L'EBITDA des comptes est de $800$ k€. Une dépense supprimée, prouvée, pesait encore $30$ k€ dans l'année. Le vendeur espère aussi $120$ k€ d'économies futures. Quel EBITDA acceptes-tu, en k€ ?
:::

## Du tri au prix {#S5}

:::propriete id=prop-unique titre="Une fois, ou chaque année"
Avec un prix égal à $m$ fois l'EBITDA, une charge annuelle de $c$ euros oubliée dans l'EBITDA réduit la valeur de $m \times c$. Une dépense unique de $c$ euros, encore à payer, réduit la valeur de $c$ seulement.
:::

:::demonstration de=prop-unique
Si la charge revient chaque année, l'EBITDA vrai est $E - c$, et la valeur $m(E - c) = mE - mc$. Si la dépense est unique, l'EBITDA des années normales reste $E$ : la valeur est $mE$, dont l'acheteur retire une fois les $c$ euros qu'il devra payer.
:::

:::point id=P4 type=nombre reponse="630" unite="k€"
Tu refuses $90$ k€ d'ajustements, et le multiple est de $7$. De combien la valeur baisse-t-elle, en k€ ?
:::

## Vérifier son propre tri {#S6}

Comparer la marge d'EBITDA à celle d'entreprises semblables ne prouve rien à elle seule, mais signale où regarder. Et comme le vendeur ne propose presque jamais d'ajustement à la baisse, c'est à l'acheteur de les chercher : paie trop faible, loyer trop bas, client perdu, assurance oubliée.

## Comme en entretien {#S7}

:::finance sans_donnees="sociétés fictives, pour montrer le geste"
L'examen détaillé des comptes avant un rachat s'appelle la *due diligence* financière. Des équipes entières y passent plusieurs semaines, et leur rapport sert ensuite à discuter le prix.
:::

:::resume
- « Ajusté » veut dire : corrigé par le vendeur.
- Exceptionnel, chiffré, sans suite : trois « oui », ou rien.
- Paie et loyer du dirigeant : on prend le prix que paiera l'acheteur.
- Une synergie n'appartient pas au vendeur.
- Une charge annuelle est multipliée, une dépense unique ne l'est pas.
:::

:::references
- [macabacus-lbo] couvre : le calcul d'un rachat à partir de l'EBITDA ; en anglais.
- [vernimmen-operations] couvre : des notes sur de vraies opérations financières.
:::
