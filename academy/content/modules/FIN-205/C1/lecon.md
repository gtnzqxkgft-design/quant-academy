## Un contrat, deux signatures {#S1}

:::presentation
Le cours du café s'effondre, un contrat perd $130\,000$ €, et un directeur cherche le coupable. L'enquête commence par le papier : qui a signé, avec qui, et pourquoi. En la suivant, tu apprendras ce qu'est un produit dérivé, à quoi il sert vraiment, et qui paie quand l'un des deux signataires disparaît. Les options, qui donnent un droit au lieu d'une obligation, auront leur propre chapitre.
:::

:::objectifs
- Calculer ce qu'un contrat à terme rapporte à l'acheteur et au vendeur, avec le bon signe.
- Juger une couverture sur la marge totale, pas sur le contrat seul.
- Reconnaître une couverture, une spéculation, un arbitrage.
- Choisir entre un contrat standard et un contrat sur mesure.
- Expliquer une chambre de compensation, et mesurer ce que l'on perd si l'autre ne paie pas.
:::

Dans tout le chapitre, les prix à terme sont donnés. D'où ils viennent est une autre histoire : elle est racontée au chapitre sur les contrats à terme.

:::definition id=def-derive titre="Un prix sur un autre prix"
Un **produit dérivé** (*derivative*) est un contrat dont la valeur dépend d'un autre prix, celui du **sous-jacent** (*underlying*) : une matière première, une action, un indice, un taux, une monnaie.

- **Cours au comptant** (*spot*) : le prix pour être livré maintenant.
- **Prix à terme** (*forward price*) : le prix fixé aujourd'hui, payé à une date prévue, l'**échéance**.
:::

Un **contrat à terme** oblige les deux signataires. L'acheteur doit acheter, le vendeur doit vendre, au prix signé. Aucun des deux ne peut renoncer parce que le cours lui déplaît.

:::definition id=def-gain-terme titre="Le gain de chacun"
$F_0$ est le prix à terme signé, $S_T$ le cours à l'échéance. Par unité :

- l'**acheteur** (position longue, *long*) gagne $S_T - F_0$ ;
- le **vendeur** (position courte, *short*) gagne $F_0 - S_T$.

Un résultat négatif est une perte. La somme des deux est toujours nulle.
:::

:::exemple titre="Le vendeur, quand le cours monte"
Exemple fictif. Une coopérative a vendu à terme $140$ t de café à $3\,060$ € la tonne. Le café finit à $3\,310$ €. Que lui rapporte le contrat ?

--- solution ---

1. Vendeur : prix signé moins cours final. $3\,060 - 3\,310 = -250$ € par tonne.
2. $140 \times (-250) = -35\,000$ €. Le signataire d'en face gagne $35\,000$ €.
:::

:::point id=P1 type=nombre reponse="-24000" unite="€"
Exemple fictif. Un négociant a acheté à terme $150$ t de café à $2\,980$ € la tonne. À l'échéance, le café vaut $2\,820$ €. Que lui rapporte ce contrat, en euros, avec le signe ?
:::

## Trois mobiles {#S2}

:::definition id=def-usages titre="Trois raisons de signer"
- **Couverture** (*hedging*) : le contrat compense un risque que l'on a déjà.
- **Spéculation** : le contrat crée un risque, que l'on prend pour gagner.
- **Arbitrage** : on achète et on vend la même chose, au même moment, à deux prix. Le gain est l'écart.
:::

Le même ordre peut servir aux trois. Pour trancher, regarde ce que la personne avait **avant** de signer.

:::definition id=def-couverture titre="La marge, contrat compris"
Une couverture se juge avec ce qu'elle protège : marge totale $=$ ventes $-$ achats au cours du jour $+$ résultat du contrat. Les tonnes achetées à terme ont un prix fixé ; les autres suivent le cours.
:::

:::exemple titre="Couvrir les deux tiers"
Exemple fictif. Un torréfacteur a vendu $90$ t de café à $3\,380$ € la tonne. Il en a acheté $60$ t à terme à $3\,020$ €. Le café finit à $3\,520$ €. Quelle est sa marge, autres coûts ignorés ?

--- solution ---

1. Tonnes à prix fixé : $60 \times (3\,380 - 3\,020) = 21\,600$ €.
2. Les autres : $30 \times (3\,380 - 3\,520) = -4\,200$ €.
3. Marge : $21\,600 - 4\,200 = 17\,400$ €. Sans contrat, il aurait perdu $90 \times 140 = 12\,600$ €.
:::

:::attention
Ne rien signer n'est pas être prudent. Celui qui a promis un prix de vente sans fixer son prix d'achat parie déjà. À l'inverse, celui qui couvre plus que son besoin parie aussi, sur les tonnes en trop. Et un contrat engage dans les deux sens : si le cours part du mauvais côté, on paie toute la différence, même très grande.
:::

:::point id=P2 type=nombre reponse="26100" unite="€"
Exemple fictif. Un torréfacteur a vendu $90$ t de café à $3\,300$ € la tonne, et les a toutes achetées à terme à $3\,010$ €. À l'échéance, le café vaut $2\,700$ €. Quelle est sa marge totale, contrat compris, en euros ? (Autres coûts ignorés.)
:::

## Sur mesure ou en rayon {#S3}

:::definition id=def-deux-marches titre="Deux façons de signer"
- **Marché organisé** (*exchange*) : contrats identiques, tailles et dates imposées, prix public. Le contrat à terme s'y appelle un *future*.
- **De gré à gré** (*over the counter*, OTC) : deux signataires négocient le montant, la date et les clauses. Le contrat à terme s'y appelle un *forward*.
:::

Un contrat standard ne tombe presque jamais juste. En échange, il se revend en quelques secondes : acheter puis vendre le même contrat annule les deux engagements. Un contrat sur mesure colle au besoin, mais il faut négocier pour en sortir.

De gré à gré ne veut pas dire sans règles : dans l'Union européenne, le règlement EMIR impose la compensation centrale de certains dérivés de gré à gré et la déclaration des transactions.

:::finance sans_donnees="seule la taille du contrat est réelle ; les prix sont inventés"
Sur Euronext, le contrat à terme de blé porte sur $50$ tonnes et se négocie en euros par tonne. Un céréalier qui attend $620$ t ne peut pas les vendre exactement : $12$ contrats en couvrent $600$. Si le blé baisse de $9$ € par tonne, ces contrats lui rapportent $600 \times 9 = 5\,400$ €, qui compensent la baisse sur $600$ t. Les $20$ dernières restent au cours du jour. [euronext-ble]
:::

:::point id=P3 type=nombre reponse="31500" unite="€"
Exemple fictif. Une coopérative a vendu à terme $14$ lots de $25$ t de café à $3\,080$ € la tonne. Un mois plus tard, elle rachète les mêmes contrats à $2\,990$ €. Que lui rapporte l'ensemble, en euros, avec le signe ? (Frais ignorés.)
:::

## Et si l'autre ne paie pas ? {#S4}

:::definition id=def-chambre titre="La chambre de compensation"
La **chambre de compensation** (*clearing house*) se place dans chaque contrat : elle devient l'acheteur de chaque vendeur et le vendeur de chaque acheteur. Chaque participant n'a plus qu'un **solde net** avec elle : ce qu'il doit recevoir, moins ce qu'il doit payer.
:::

:::python
```python
dettes = [("A", "B", 65),
          ("B", "C", 40),
          ("C", "A", 25)]
solde = {"A": 0, "B": 0,
         "C": 0}
for qui, vers, m in dettes:
    solde[qui] -= m
    solde[vers] += m
print(solde, sum(solde.values()))
```

```sortie
{'A': -40, 'B': 25, 'C': 15} 0
```
:::

:::definition id=def-exposition titre="Ce que l'on risque vraiment"
Le **risque de contrepartie** est le risque que l'autre signataire ne paie pas. L'**exposition** est la valeur $V$ du contrat pour soi, si elle est positive : $\max(V ; 0)$. Le **montant notionnel** (*notional*) est la base de calcul du contrat, par exemple quantité $\times$ prix signé. Il ne dit pas ce que l'on peut perdre.
:::

Avec plusieurs contrats, un **accord de compensation** permet de n'en garder que le solde. Sans lui, chaque contrat gagnant compte seul, et ce que l'on doit reste dû.

:::exemple titre="Une faillite, deux contrats"
Exemple fictif, en M€. Deux contrats avec la même banque valent $+9$ et $-4$ pour une société. La banque fait faillite et ne rend que $25$ % de ce qu'elle doit. Que perd la société, avec et sans accord de compensation ?

--- solution ---

1. Avec accord : la banque doit $9 - 4 = 5$. Perte : $0{,}75 \times 5 = 3{,}75$ M€.
2. Sans accord : la banque doit $9$, et la société paie ses $4$. Perte : $0{,}75 \times 9 = 6{,}75$ M€.
:::

:::definition id=def-depot titre="Les garanties de la chambre"
- **Dépôt de garantie** (*initial margin*) : argent bloqué chez la chambre tant que la position est ouverte. Ce n'est ni un prix, ni une perte maximale.
- **Appel de marge** (*margin call*) : l'argent que la chambre réclame à celui dont le dépôt ne suffit plus, après les pertes du jour.
- **Fonds de défaut** (*default fund*) : pot commun alimenté par les membres.
:::

Si un membre disparaît, l'ordre habituel en Europe est : son dépôt, sa part du fonds, une partie du capital de la chambre, puis les parts des autres membres. Le détail dépend de chaque chambre.

:::attention
La chambre garantit un paiement, pas un résultat. Si le sous-jacent s'effondre, l'acheteur perd quand même. Et tout le risque de défaut passe désormais par elle.
:::

:::point id=P4 type=nombre reponse="-8" unite="M€"
Exemple fictif, en M€. A doit $48$ à B. B doit $75$ à C. C doit $19$ à B. Quel est le solde net de B, avec son signe, en M€ ? (Positif : elle reçoit.)
:::

:::point id=P5 type=nombre reponse="182000" unite="€"
Exemple fictif. Un contrat de gré à gré a un montant notionnel de $3$ millions d'euros. Il vaut $260\,000$ € pour toi. Ta contrepartie fait faillite et ne rendra que $30$ % de ce qu'elle doit. Combien perds-tu, en euros ?
:::

## Comme en entretien {#S5}

Devant un dérivé, trois questions dans l'ordre : qu'avait-il avant de signer ? Que vaut le contrat avec le reste ? Qui paie si l'autre disparaît ?

:::exemple titre="« Votre couverture vous a coûté de l'argent »"
Exemple fictif. Un torréfacteur a vendu $160$ t de café à $3\,420$ € la tonne, toutes achetées à terme à $3\,040$ €. Le café finit à $2\,640$ €. Que répondre à celui qui parle d'erreur ?

--- solution ---

1. **Comment y penser.** Deux nombres, pas un. Le contrat : $160 \times (2\,640 - 3\,040) = -64\,000$ €. La marge totale : $160 \times (3\,420 - 3\,040) = 60\,800$ €.
2. **À voix haute.** « Le contrat a perdu soixante-quatre mille euros, et la marge est exactement celle que nous avions choisie. Une couverture ne cherche pas à gagner, elle cherche à ne plus dépendre du cours. »
:::

:::resume
- Un dérivé est un prix sur un autre prix. L'acheteur gagne $S_T - F_0$, le vendeur l'inverse.
- Couverture : un risque déjà là est compensé. Spéculation : un risque est créé. Arbitrage : un écart entre deux prix est encaissé.
- On juge une couverture sur la marge totale, le jour où on la signe.
- Marché organisé : standard, facile à quitter. Gré à gré : sur mesure, négocié avec quelqu'un que l'on doit connaître.
- Chambre de compensation : un seul lien, un seul solde, des dépôts. Elle partage le risque de défaut et le concentre.
- Ce que l'on perd si l'autre disparaît : la valeur du contrat pour soi, si elle est positive. Pas le montant notionnel.
:::

:::references
- [hull-options] couvre : les marchés à terme, la couverture, la chambre de compensation et les garanties, en anglais.
- [mit-15-401] couvre : les contrats à terme et leurs usages, en anglais.
- [cfa-programme] couvre : la place des produits dérivés dans un programme professionnel, vue d'ensemble.
- [euronext-ble] couvre : la taille et l'unité de prix du contrat à terme de blé.
:::
