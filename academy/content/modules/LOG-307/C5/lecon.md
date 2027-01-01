## Payé plus tôt, par la banque {#S1}

:::presentation
Un fournisseur livre, puis attend d'être payé. Pendant ce temps, quelqu'un avance l'argent, et cela a un prix. Ce chapitre calcule ce prix, compare trois façons d'être payé plus tôt, regarde qui y gagne, puis montre comment une dette peut se cacher derrière ces montages. Les données sont fictives, sauf celles qui portent une source. On compte 360 jours par an.
:::

:::objectifs
- Calculer ce que coûte un délai de paiement.
- Comparer une remise, un affacturage et un affacturage inversé.
- Voir qui gagne quand le délai s'allonge.
- Repérer la dette cachée dans les comptes.
:::

## Ce que coûte d'attendre {#S2}

:::definition id=def-delai titre="Le délai de paiement"
C'est le temps entre la facture et son paiement. Pendant ce temps, le fournisseur **prête** à son client la valeur de la livraison. Le coût de ce prêt dépend du taux auquel le fournisseur emprunte.
:::

:::propriete id=prop-cout titre="Le coût d'une attente"
Une somme $M$ attendue pendant $j$ jours, au taux annuel $t$, coûte $M \times t \times \frac{j}{360}$.
:::

:::demonstration de=prop-cout
Emprunter $M$ pendant une année entière coûte $M \times t$. On n'emprunte que pendant $j$ jours sur 360, c'est-à-dire pendant la part $\frac{j}{360}$ de l'année. On ne paie donc que cette part des intérêts : $M \times t \times \frac{j}{360}$.
:::

:::exemple titre="Trente jours de plus"
Un client qui achète 40 000 € par mois passe de 30 à 90 jours. Combien d'argent faut-il trouver ? Que cela coûte-t-il par an, à 9 % ?

--- solution ---

Deux mois de ventes en plus sont dehors : 80 000 €. À 9 %, cela coûte 7 200 € par an, tant que dure cette habitude. Le prix de vente, lui, n'a pas changé.
:::

:::attention
En France, le délai entre entreprises est en général limité à 60 jours après la facture. En 2023, selon la Banque de France, plus d'une grande entreprise sur deux payait après cette limite, et le délai moyen était de 51 jours.
:::

:::point id=P1 type=nombre unite="€" reponse="4000"
Une facture de 200 000 € est payée dans 90 jours. Le fournisseur emprunte à 8 % par an. Que lui coûte l'attente ?
:::

## Trois façons d'être payé plus tôt {#S3}

:::definition id=def-facons titre="Remise, affacturage, affacturage inversé"
La **remise** : le client paie tout de suite, un peu moins. L'**affacturage** : le fournisseur cède sa facture à une société financière, qui l'avance contre une commission et des intérêts. L'**affacturage inversé** : le client confirme la facture à une banque, elle paie le fournisseur tout de suite, et le client la rembourse à l'échéance.
:::

:::methode titre="Comparer des offres"
1. Écrire la somme, et le nombre de jours gagnés.
2. Calculer le coût de chaque offre, en euros, pour cette facture.
3. Ramener une remise à une année : la multiplier par 360 et diviser par les jours gagnés.
4. Comparer au taux de sa propre banque.
5. Lire ce que chaque offre couvre : l'attente seule, ou aussi le risque de ne pas être payé.
:::

:::exemple titre="Pourquoi l'inversé est moins cher"
Un fournisseur emprunte à 9 %, son client à 3 %. Une banque propose de payer le fournisseur à 4 %. Pourquoi accepte-t-elle ?

--- solution ---

Parce que le client la remboursera. Elle prend donc le risque du client, qui est faible, et non celui du fournisseur. À 4 %, elle gagne un peu plus qu'en prêtant au client, et le fournisseur paie moins de la moitié de son ancien taux.
:::

:::attention
Le calcul « remise multipliée par 360, divisée par les jours » est une approximation. Le taux exact est un peu plus élevé, parce que l'on reçoit une somme réduite. Pour choisir, l'approximation suffit presque partout.
:::

:::point id=P2 type=nombre unite="%" reponse="9"
Un fournisseur accorde 1 % de remise pour être payé 40 jours plus tôt. À quel taux annuel cela revient-il, à peu près ?
:::

## Qui gagne, au bout du compte {#S4}

:::definition id=def-gain titre="Le gain du fournisseur"
C'est le coût de l'attente avant le programme, moins son coût après. Le taux a baissé, mais le délai a parfois augmenté : il faut refaire les deux calculs en entier.
:::

:::python
```python
def cout(m, taux, jours):
    return m * taux * jours / 360

m = 120000
avant = cout(m, 0.09, 30)
for jours in (30, 60, 90, 120):
    apres = cout(m, 0.04, jours)
    print(jours, round(avant - apres))
```
```sortie
30 500
60 100
90 -300
120 -700
```
:::

:::exemple titre="Partager l'écart"
Une facture de 120 000 € à 60 jours coûte 1 800 € au fournisseur. Avec la banque du client, elle ne coûterait que 800 €. Comment partager les 1 000 € ?

--- solution ---

Si le délai ne change pas, le fournisseur garde tout. Le client peut demander une petite baisse de prix, par exemple 400 €. Chacun y gagne. S'il allonge plutôt le délai à 135 jours, le fournisseur n'y gagne plus rien, et le programme ne l'aide plus.
:::

:::attention
Vérifie qui paie les intérêts, et sur combien de jours. « Vous serez payé tout de suite » peut être vrai, et coûter plus cher qu'avant.
:::

:::point id=P3 type=nombre unite="€" reponse="600"
Une facture de 360 000 €. Avant, le fournisseur attendait 30 jours en empruntant à 10 %. Maintenant, la banque le paie tout de suite, à 3 %, sur 120 jours. De combien son coût augmente-t-il ?
:::

## La dette que l'on ne voit pas {#S5}

:::definition id=def-cachee titre="La dette cachée"
Quand une banque a payé les fournisseurs, l'entreprise doit rembourser cette banque. Si cette somme reste rangée avec les dettes fournisseurs, le lecteur ne voit pas qu'elle ressemble à un emprunt.
:::

:::methode titre="La chercher dans des comptes"
1. Calculer la dette nette : emprunts moins caisse.
2. Regarder si le délai fournisseurs s'allonge d'année en année.
3. Chercher dans les notes « affacturage inversé » ou « financement des fournisseurs ».
4. Ajouter à la dette nette ce que la banque a déjà payé.
5. Recalculer la dette en années de résultat.
:::

:::exemple titre="Carillion, janvier 2018"
Ce groupe britannique de construction payait ses fournisseurs à 120 jours, ou plus tôt par une banque. Que pouvait-on voir dans ses comptes ?

--- solution ---

D'après l'agence Moody's, citée par deux commissions du Parlement, jusqu'à 498 millions de livres étaient mal classés, dans une ligne d'« autres créanciers ». Une banque s'est retirée en décembre 2017. Le groupe s'est effondré en janvier 2018. Il avait d'autres problèmes : cette dette n'explique pas tout, mais elle a retardé l'alerte.
:::

:::attention
L'affacturage inversé n'est pas une tricherie. Bien montré, il aide des fournisseurs. Depuis les exercices ouverts en 2024, les règles comptables internationales demandent de décrire ces programmes et leurs montants.
:::

:::point id=P4 type=nombre unite="M€" reponse="250"
Une entreprise a 200 M€ de dette bancaire et 40 M€ en caisse. Une banque a payé 90 M€ de factures à ses fournisseurs, et il faudra la rembourser. Quelle est la dette nette corrigée ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le cahier de l'épicière"
Dans mon quartier, l'épicière notait les dettes dans un cahier. « Madame Ruiz, 14 euros. » Quand elle est morte, sa fille a ouvert le cahier. Elle voulait savoir qui devait encore quelque chose. Qu'a-t-elle trouvé ?

--- solution ---

À côté de chaque nom, il y avait écrit « payé ». Toutes les lignes. Le stylo était le même, et la date aussi : la veille de son entrée à l'hôpital. Sa fille a refermé le cahier. À l'enterrement, il y avait la queue jusqu'à l'arrêt du bus.
:::

## Récapitulatif {#S7}

:::resume
Un délai de paiement est un prêt du fournisseur. Son coût est la somme, multipliée par le taux et par la part de l'année. Remise, affacturage et affacturage inversé le font payer plus tôt, à des prix différents. Si le délai s'allonge, refais tout le calcul. Et cherche dans les notes ce qu'une banque a payé.
:::

:::references
- [bdf-delais-2023] couvre : les délais de paiement des fournisseurs en France en 2023.
- [bercy-delais-paiement] couvre : le délai légal entre entreprises.
- [mediateur-affacturage-inverse] couvre : le fonctionnement de l'affacturage inversé.
- [carillion-affacturage-2018] couvre : le cas de Carillion devant les députés britanniques.
- [iasb-fournisseurs-2023] couvre : ce que les entreprises doivent décrire depuis 2024.
- [ifric-affacturage-2020] couvre : la présentation de ces dettes dans les comptes.
:::
