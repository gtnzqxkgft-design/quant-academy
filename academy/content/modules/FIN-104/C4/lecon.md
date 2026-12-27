## La commande qui vide la caisse {#S1}

:::presentation
Une entreprise rentable double ses ventes et ne peut plus payer ses salaires. La raison tient souvent au calendrier : elle achète et produit avant d'encaisser. Ce chapitre mesure cette avance, puis aide à décider si une grosse commande est finançable.
:::

:::objectifs
- Calculer un besoin en fonds de roulement simplifié et son effet sur la trésorerie.
- Mesurer les délais clients, fournisseurs et de stock avec des montants cohérents.
- Calculer le cycle de conversion et le financement créé par une hausse des ventes.
:::

Toutes les entreprises et données chiffrées de ce chapitre sont fictives. Les montants sont en milliers d'euros, notés k€, et l'année compte conventionnellement $360$ jours. « TTC » signifie toutes taxes comprises ; « hors taxe » exclut la taxe sur la valeur ajoutée.

:::definition id=def-bfr titre="Besoin en fonds de roulement"
Dans ce chapitre, le besoin en fonds de roulement, ou BFR, vaut :
$$\text{BFR} = \text{stocks} + \text{créances clients} - \text{dettes fournisseurs}.$$

Les stocks et les créances sont des emplois : ils immobilisent de l'argent. Les dettes fournisseurs sont une ressource temporaire : elles financent une partie de l'activité.
:::

Le BFR est un niveau à une date. Sa variation sur une période produit un effet de trésorerie de signe contraire : quand le BFR augmente, davantage d'argent est immobilisé et la trésorerie diminue, toutes choses égales par ailleurs.

:::exemple titre="Le niveau n'est pas la variation"
Exemple fictif. Le BFR passe de $420$ k€ à $510$ k€.

--- solution ---
Le BFR augmente de $510 - 420 = 90$ k€. L'effet sur la trésorerie est donc de $-90$ k€, et non de $-510$ k€.
:::

## Le temps d'attente des clients {#S2}

:::definition id=def-delais titre="Délai clients"
Le délai clients mesure les créances moyennes en jours de ventes :
$$\text{délai clients} = \frac{\text{créances clients TTC}}{\text{ventes annuelles TTC}} \times 360.$$

Le numérateur et le dénominateur comprennent la même taxe. Si les ventes sont données hors taxe avec un taux $t$, on calcule d'abord : ventes TTC = ventes hors taxe × $(1+t)$.
:::

Avec une créance TTC et des ventes hors taxe, le dénominateur est trop petit : le délai calculé est trop long. Cette erreur ne se corrige pas en multipliant la durée par le taux de taxe ; il faut rendre les montants cohérents avant le rapport.

:::definition id=def-autres-delais titre="Stocks et fournisseurs"
Pour un stock de marchandises :
$$\text{délai de stock} = \frac{\text{stock moyen}}{\text{coût annuel des marchandises vendues}} \times 360.$$

Pour les fournisseurs :
$$\text{délai fournisseurs} = \frac{\text{dettes fournisseurs TTC}}{\text{achats annuels TTC}} \times 360.$$

Chaque solde est rapporté au flux qui le fait naître. Pour un stock de produits fabriqués, la base de coût doit être cohérente avec la production analysée.
:::

:::exemple titre="Un délai fournisseurs"
Exemple fictif. Les dettes fournisseurs TTC sont de $450$ k€ et les achats annuels TTC de $5\,400$ k€.

--- solution ---
Le délai vaut $450 / 5\,400 \times 360 = 30$ jours. Les fournisseurs financent donc en moyenne trente jours d'achats dans ce modèle.
:::

## Le cycle complet {#S3}

:::propriete id=def-cycle titre="Cycle de conversion de trésorerie"
$$\text{cycle} = \text{délai de stock} + \text{délai clients} - \text{délai fournisseurs}.$$

Le cycle mesure un nombre de jours à financer dans le modèle simplifié. Il ne correspond pas nécessairement au délai d'une facture particulière.
:::

:::demonstration de=def-cycle
**Idée.** Suivre l'argent engagé dans une unité d'activité.

1. Il reste d'abord immobilisé dans le stock pendant le délai de stock.
2. Après la vente, il reste chez le client pendant le délai clients.
3. Le fournisseur attend le délai fournisseurs avant d'être payé : cette ressource réduit l'avance à financer.
4. Le cycle net est donc stock + clients − fournisseurs.
:::

Un cycle négatif peut survenir si le financement fournisseur dépasse les deux autres délais. Cette configuration n'est ni forcément une bonne nouvelle ni une erreur : il faut examiner les contrats, la saisonnalité et la pérennité des délais.

:::attention
Les ratios annuels donnent des moyennes. Une entreprise saisonnière peut avoir un délai de fin d'exercice très différent de son délai moyen réel. Avant une décision, il faut alors des données mensuelles et les échéances précises.
:::

:::point id=P1 type=nombre reponse="450" unite="k€"
Exemple fictif. Stocks $300$ k€, créances $450$ k€, dettes fournisseurs $300$ k€. Quel est le BFR ?
:::

:::point id=P2 type=nombre reponse="45" unite="jours"
Exemple fictif. Créances TTC $750$ k€, ventes TTC $6\,000$ k€. Quel est le délai clients sur $360$ jours ?
:::

## Accepter sans manquer de trésorerie {#S4}

:::definition id=def-croissance titre="BFR en jours de ventes"
Dans un modèle où tous les flux et les bases de taxe restent cohérents :
$$\text{BFR} = \text{ventes annuelles TTC} \times \frac{\text{cycle}}{360}.$$

Pour une hausse de ventes $\Delta V$, le besoin supplémentaire est donc :
$$\Delta \text{BFR} = \Delta V \times \frac{\text{cycle}}{360}.$$

Cette relation suppose marges, structure de coûts et délais constants. Elle suppose aussi que les trois délais du cycle sont exprimés en jours de ventes : un stock se rapporte d'habitude à un coût et une dette fournisseur à des achats, donc le résultat reste un ordre de grandeur.
:::

Des délais constants ne signifient pas un BFR constant. Le nombre de jours reste fixe, mais il s'applique à davantage de ventes. Une croissance rentable peut donc épuiser la caisse avant de produire ses encaissements.

Pour une commande, on compare ce besoin supplémentaire à la trésorerie réellement mobilisable, après les autres engagements. Un acompte réduit le financement externe à trouver, mais ne supprime pas le risque sur le solde.

:::exemple titre="Un acompte qui rend la commande finançable"
Exemple fictif. Le BFR supplémentaire est de $360$ k€, la trésorerie disponible de $250$ k€ et le client accepte un acompte de $140$ k€.

--- solution ---
Le besoin externe devient $360 - 140 = 220$ k€. Il reste $250 - 220 = 30$ k€. La commande devient finançable dans ce modèle, sous réserve des autres risques et engagements.
:::

:::point id=P3 type=nombre reponse="65" unite="jours"
Exemple fictif. Délai de stock $40$ jours, clients $55$ jours, fournisseurs $30$ jours. Quel est le cycle ?
:::

:::point id=P4 type=nombre reponse="240" unite="k€"
Exemple fictif. Les ventes augmentent de $1\,200$ k€ avec un BFR de $72$ jours de ventes. Quel financement supplémentaire faut-il sur $360$ jours ?
:::

## Comme en entretien {#S5}

Commence par le calendrier des flux, pas par le résultat. Calcule le BFR initial et final, vérifie la taxe dans chaque délai, puis chiffre seulement la variation. Termine par une décision conditionnelle : accepter, négocier un acompte, réduire un délai ou trouver un financement.

:::resume
- BFR simplifié = stocks + créances clients − dettes fournisseurs.
- Une hausse du BFR consomme de la trésorerie ; une baisse en libère.
- Les délais clients et fournisseurs utilisent des montants TTC cohérents.
- Cycle = stock + clients − fournisseurs.
- À structure constante, le besoin de croissance vaut hausse des ventes × cycle / nombre de jours de l'année.
:::

:::references
- [vernimmen] couvre : le besoin en fonds de roulement, les délais d'exploitation et le cycle de conversion de trésorerie.
- [openstax-finance] couvre : le cycle d'exploitation et les mesures de liquidité opérationnelle ; manuel gratuit, en anglais.
:::
