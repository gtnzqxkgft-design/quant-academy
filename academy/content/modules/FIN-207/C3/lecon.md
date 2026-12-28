## La caisse est pleine {#S1}

:::presentation
On s'est mis d'accord sur la valeur de l'entreprise. Reste à savoir quel chèque signer, le jour où la caisse, les dettes et les stocks sont ce qu'ils sont. Ce chapitre suit le chemin de la valeur au prix, et les deux méthodes pour éviter les surprises.
:::

:::objectifs
- Passer de la valeur d'entreprise à la valeur des actions.
- Comparer le BFR réel au BFR normal, et corriger le prix.
- Expliquer pourquoi une caisse remplie à la hâte ne rapporte rien.
- Choisir entre des comptes à la réalisation et un prix fixé d'avance.
:::

Lorvane et Bréolis sont des sociétés fictives.

## De la valeur au chèque {#S2}

:::definition id=def-dette titre="Dette nette d'une cession"
Emprunts et sommes assimilées, moins la caisse disponible. Le contrat dresse la liste exacte : emprunts, intérêts courus, et souvent impôts ou factures très en retard. Les factures habituelles payées à l'heure restent dans le BFR.
:::

:::point id=P1 type=nombre reponse="6500" unite="k€"
Une entreprise vaut $8\,000$ k€. Elle a $2\,000$ k€ d'emprunts et $500$ k€ en caisse. Combien valent ses actions, en k€ ?
:::

## Rendre avec le plein {#S3}

:::definition id=def-normal titre="BFR normal"
Niveau de BFR dont la société a besoin pour fonctionner, fixé dans le contrat. On le calcule en général avec une moyenne sur plusieurs mois, pour tenir compte des saisons.
:::

:::propriete id=prop-prix titre="Prix des actions"
Prix = valeur d'entreprise − dette nette + (BFR réel − BFR normal).
:::

:::exemple titre="Lorvane"
Valeur $5\,000$ k€, dette nette $800$ k€, BFR normal $600$ k€, BFR réel $450$ k€.

--- solution ---
$5\,000 - 800 = 4\,200$. L'écart de BFR vaut $450 - 600 = -150$. Prix : $4\,200 - 150 = 4\,050$ k€.
:::

:::point id=P2 type=nombre reponse="2500" unite="k€"
Valeur $3\,000$ k€, dette nette $400$ k€, BFR normal $250$ k€, BFR réel $150$ k€. Quel est le prix des actions, en k€ ?
:::

## La ruse de la dernière semaine {#S4}

:::propriete id=prop-neutre titre="Les deux lignes se compensent"
Retarder un paiement de $a$ euros à un fournisseur, ou encaisser plus tôt $a$ euros d'un client, ne change pas le prix quand le contrat corrige à la fois la dette nette et le BFR.
:::

:::demonstration de=prop-neutre
La caisse monte de $a$ : la dette nette baisse de $a$, et le prix monte de $a$. En même temps, les dettes envers les fournisseurs montent de $a$, ou les créances sur les clients baissent de $a$ : le BFR réel baisse de $a$, et le prix baisse de $a$. Le total est nul.
:::

## Avant, ou après ? {#S5}

:::definition id=def-comptes titre="Comptes à la réalisation"
L'acheteur verse un prix estimé le jour de la vente. On établit ensuite les comptes exacts de ce jour, et celui qui a trop reçu, ou trop peu payé, règle la différence. En anglais : *completion accounts*.
:::

:::definition id=def-avance titre="Prix fixé d'avance"
Le prix est calculé sur des comptes déjà connus, à une date de référence antérieure à la signature. Il ne bouge plus. En échange, le vendeur s'engage à ne sortir aucun argent de la société, sauf les sorties listées au contrat. Toute autre sortie est une fuite, qu'il doit rembourser. En anglais : *locked box*.
:::

:::point id=P3 type=nombre reponse="70" unite="k€"
L'acheteur a versé un acompte de $3\,200$ k€. Les comptes exacts donnent un prix de $3\,130$ k€. Combien le vendeur rend-il, en k€ ?
:::

:::point id=P4 type=nombre reponse="90" unite="k€"
Avec un prix fixé d'avance, le vendeur a touché un dividende imprévu de $90$ k€ et un salaire de $60$ k€ prévu au contrat. Combien doit-il rendre, en k€ ?
:::

## Le matin de la vente {#S6}

:::attention
Les définitions exactes de la dette, de la caisse disponible et du BFR normal sont écrites dans chaque contrat, et varient d'une vente à l'autre. En pratique, avocats et comptables les négocient ligne par ligne.
:::

## Comme en entretien {#S7}

:::finance sans_donnees="sociétés fictives, pour montrer le geste"
Un analyste prépare souvent le tableau qui va de la valeur au prix, en anglais *equity bridge*. Y oublier une ligne de dette ou se tromper de sens sur le BFR change directement le chèque.
:::

:::resume
- Prix : valeur, moins dette nette, plus l'écart de BFR.
- Le BFR normal est une moyenne, écrite dans le contrat.
- Remplir la caisse en vidant le BFR ne rapporte rien si les deux sont comptés.
- Comptes à la réalisation : on recompte après.
- Prix fixé d'avance : on gèle avant, et l'on interdit les fuites.
:::

:::references
- [hogan-bfr] couvre : le BFR dans une cession d'entreprise, par un cabinet d'avocats ; en français.
- [vernimmen-operations] couvre : des notes sur de vraies opérations financières.
:::
