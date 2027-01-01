## Le meilleur client perd de l'argent {#S1}

:::presentation
Deux clients achètent autant, avec la même marge. L'un fait gagner de l'argent, l'autre en fait perdre. Le compte de résultat ne le montre pas. Ce chapitre calcule le prix d'un geste, puis ce que coûte chaque client, et cherche ce que l'on change sans renvoyer personne. Les données sont fictives, sauf les études citées.
:::

:::objectifs
- Calculer le coût d'un geste à partir du coût d'une activité.
- Répartir des coûts par activité entre les clients.
- Lire une courbe des profits cumulés.
- Proposer un changement, et compter ce qu'il rapporte.
:::

## Le prix d'un geste {#S2}

:::definition id=def-geste titre="Le coût d'une activité, par geste"
Une activité, comme saisir, préparer ou livrer, a un coût par an. On choisit ce qui la fait grossir : le nombre de commandes, de lignes, d'arrêts. Le coût d'un geste est le coût de l'activité divisé par le nombre de gestes que l'équipe peut faire.
:::

:::methode titre="Trouver le prix des gestes"
1. Lister quatre à six activités, avec leur coût par an.
2. Choisir pour chacune ce qui la fait grossir.
3. Compter les gestes possibles dans l'année.
4. Diviser, puis arrondir.
5. Mettre à part le temps non utilisé.
:::

:::exemple titre="Ne pas faire payer le vide"
Une équipe coûte 180 000 € par an. Elle peut traiter 20 000 commandes et elle en traite 15 000. Quel prix retenir ?

--- solution ---

$180\,000 \div 20\,000 = 9$ € par commande. Les 15 000 commandes expliquent 135 000 €. Les 45 000 € restants paient une capacité inutilisée : c'est une question pour le directeur, pas pour les clients.
:::

:::attention
Répartir les frais selon le chiffre d'affaires est simple, et cela fait payer les clients organisés pour les autres. Ils peuvent partir.
:::

:::point id=P1 type=nombre unite="€" reponse="20"
Traiter les commandes coûte 240 000 € par an, pour 12 000 commandes. Combien coûte une commande ?
:::

## Ce que coûte un client {#S3}

:::definition id=def-servir titre="Le coût de servir"
C'est la somme des gestes demandés par un client, chacun multiplié par son prix. Ce que laisse le client est sa marge, moins ce coût.
:::

:::python
```python
prix = {'cde': 15, 'ligne': 2,
        'liv': 40}
clients = {
  'ecole': (10000, 40, 400, 40),
  'hotel': (10000, 300, 900, 300),
  'agence': (4000, 50, 200, 25),
}
for nom in clients:
    m, c, l, v = clients[nom]
    cout = c*prix['cde']
    cout += l*prix['ligne']
    cout += v*prix['liv']
    print(nom, cout, m - cout)
```
```sortie
ecole 3000 7000
hotel 18300 -8300
agence 2150 1850
```
:::

:::exemple titre="Lire les trois lignes"
Dans ce programme, l'école et l'hôtel ont la même marge. Qu'est-ce qui les sépare ?

--- solution ---

L'hôtel se fait livrer 300 fois, l'école 40 fois. Ses livraisons coûtent 12 000 € à elles seules, plus que sa marge. L'agence achète bien moins, et elle laisse 1 850 €. Le plus petit des trois rapporte plus que le plus bruyant.
:::

:::attention
Une prime calculée sur les ventes pousse à défendre les grosses ventes, même quand elles coûtent plus qu'elles ne laissent. Change la mesure avant de blâmer la personne.
:::

:::point id=P2 type=nombre unite="€" reponse="2000"
Un client laisse 5 000 € de marge. Il passe 60 commandes à 20 € et reçoit 40 livraisons à 45 €. Que laisse-t-il à la fin ?
:::

## Qui fait le profit ? {#S4}

:::definition id=def-courbe titre="La courbe des profits cumulés"
On range les clients du meilleur au pire, et on additionne ce qu'ils laissent. La courbe monte, atteint un sommet, puis redescend avec ceux qui font perdre de l'argent. Sa fin est le profit de l'entreprise.
:::

:::propriete id=prop-sommet titre="Le sommet et la fin"
Le sommet de la courbe est la somme de tous les clients qui laissent quelque chose. La différence entre le sommet et la fin est ce que perdent les autres.
:::

:::demonstration de=prop-sommet
Les clients sont rangés du plus grand au plus petit. Tant que le suivant laisse un montant positif, la somme augmente. Dès que l'un laisse un montant négatif, tous ceux qui viennent après sont négatifs aussi, et la somme ne fait que baisser. Le sommet est donc atteint juste après le dernier client positif. De là jusqu'à la fin, on ajoute toutes les pertes, et elles seules.
:::

:::exemple titre="Un cas publié"
Dans un cas extrême publié en 1991 par Robin Cooper et Robert Kaplan, 20 % des clients rapportaient 225 % du profit. Si le profit était de 100, où était le sommet ?

--- solution ---

À 225 au moins. Les autres clients, ensemble, faisaient redescendre la courbe de 125 au moins. Kaplan indique que, souvent, 15 à 20 % des clients apportent la totalité du profit, ou davantage.
:::

:::attention
La courbe dit où regarder. Elle ne prouve pas que l'on gagnerait davantage sans les derniers clients : une partie des frais qu'on leur attribue resterait après leur départ.
:::

:::point id=P3 type=nombre unite="€" reponse="200000"
Le profit total est de 400 000 €. Les meilleurs clients en rapportent 150 %. Combien les autres font-ils perdre, en tout ?
:::

## Changer sans chasser {#S5}

:::definition id=def-tarif titre="Un tarif qui suit les gestes"
Faire payer ce qui coûte, offrir ce qui économise : livraison offerte au-dessus d'un montant, remise pour une commande groupée, prix plus bas en ligne. Le client choisit, et son choix le moins cher est aussi le nôtre.
:::

:::exemple titre="Partir, ou rester ?"
Un client laisse 14 000 € de marge. On lui attribue 20 000 € de coûts, dont 12 000 € de loyer et de salaires fixes. Faut-il s'en séparer ?

--- solution ---

Sur le papier, il fait perdre 6 000 €. S'il part, on perd 14 000 € de marge et on évite seulement 8 000 €. L'entreprise gagnerait 6 000 € de moins. Il vaut mieux changer sa façon de commander, sauf si un meilleur client attend la place.
:::

:::attention
Un client coûteux l'ignore souvent. Commence par lui demander comment il commande. La séparation vient en dernier.
:::

:::point id=P4 type=nombre unite="€" reponse="3000"
Un client passe 200 petites commandes par an. Chacune coûte 20 € à traiter. Il accepte d'en passer 50, plus grosses. Combien économise-t-on par an ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le petit dernier"
Chez nous, il y avait quatre enfants et une seule salle de bains. Le petit y passait quarante minutes. Mon père avait mesuré. « Il nous coûte une heure de sommeil à tous. » Que fallait-il faire ?

--- solution ---

Ma mère a écouté à la porte. Il chantait. Il ne chantait nulle part ailleurs, il disait qu'il avait une voix laide. Mon père a avancé les réveils d'une demi-heure, sans rien expliquer. Le dimanche, nous nous asseyions tous les cinq dans le couloir, sur le carrelage, et nous ne faisions pas de bruit.
:::

## Récapitulatif {#S7}

:::resume
Le prix d'un geste est le coût d'une activité divisé par les gestes possibles. Ce que laisse un client est sa marge moins ses gestes. Rangés du meilleur au pire, les clients forment une courbe qui monte puis redescend. Parle aux derniers, change leurs habitudes, et vérifie quels coûts partiraient vraiment avant de te séparer.
:::

:::references
- [cooper-kaplan-1991] couvre : le calcul par activité et le cas des 225 %.
- [kaplan-clients-hbs] couvre : la concentration du profit et les très gros clients.
- [mit-15-762j] couvre : la place des coûts dans la planification d'une chaîne.
:::
