## Un joint à quarante euros {#S1}

:::presentation
Certaines pièces cassent rarement, coûtent cher, et peuvent clouer un avion au sol. Les méthodes habituelles, faites pour des ventes de tous les jours, ne conviennent pas. Ce chapitre apprend à compter les pannes pendant un délai, à choisir un nombre de pièces, et à mettre un prix sur l'attente. La compagnie aérienne est fictive.
:::

:::objectifs
- Estimer le nombre de pannes pendant un délai.
- Calculer le nombre de pièces à garder pour une probabilité choisie.
- Chiffrer un avion au sol, et décider.
- Comprendre pourquoi un avion manque plus souvent que chacune de ses pièces.
:::

## Des pannes qui ne préviennent pas {#S2}

:::definition id=def-poisson titre="Loi de Poisson"
Quand des pannes sont rares, indépendantes, et arrivent à un rythme régulier, leur nombre pendant une durée suit une **loi de Poisson**. Si l'on en attend $m$ en moyenne, la probabilité d'en avoir zéro vaut $e^{-m}$, et chaque probabilité se déduit de la précédente : on passe de $n - 1$ à $n$ pannes en multipliant par $\frac{m}{n}$.
:::

:::exemple titre="Une pompe qui met deux mois à venir"
Une flotte casse 6 pompes par an en moyenne. Une pompe neuve arrive en 2 mois. Quel est le risque d'attendre, sans stock ?

--- solution ---

Pendant le délai, on attend $6 \times \frac{2}{12} = 1$ panne. La probabilité de zéro panne vaut $e^{-1} \approx 0{,}368$. Celle d'au moins une panne vaut donc $0{,}632$. Un fournisseur qui livrerait en deux semaines ramènerait la moyenne à environ $0{,}23$, et ce risque à environ $0{,}2$.
:::

:::attention
Une panne en moyenne ne veut pas dire une panne à chaque fois. Et des pannes groupées ne prouvent rien seules : cherche une cause commune, puis accepte le hasard si tu n'en trouves pas.
:::

:::point id=P1 type=nombre unite="pannes" reponse="2"
Une pièce casse 12 fois par an en moyenne dans une flotte. Une neuve arrive en 2 mois. Combien de pannes attend-on pendant ce délai ?
:::

## Combien en garder {#S3}

:::definition id=def-niveau titre="Niveau de stock, une pour une"
Pour une pièce chère et rare, on fixe un **niveau** $S$. Dès qu'une pièce est utilisée, on en commande une autre. Les pièces en rayon et les pièces commandées font toujours $S$. On ne manque pas tant que le nombre de pannes pendant le délai ne dépasse pas $S$.
:::

:::exemple titre="Viser 90 fois sur 100"
On attend une panne en moyenne pendant le délai. Combien de pièces garder pour ne pas manquer au moins 90 fois sur 100 ?

--- solution ---

Les probabilités de 0, 1, 2 et 3 pannes valent 0,368, 0,368, 0,184 et 0,061.

- Avec 1 pièce : $0{,}368 + 0{,}368 = 0{,}736$.
- Avec 2 pièces : $0{,}736 + 0{,}184 = 0{,}920$.

Deux pièces suffisent. Une troisième donnerait 0,981 : elle coûte autant, et elle apporte trois fois moins que la deuxième.
:::

:::python
```python
def garder(m, but):
    p = 2.718281828 ** -m
    c = p
    s = 0
    while c < but:
        s = s + 1
        p = p * m / s
        c = c + p
    return s, round(c, 3)

for m in (0.5, 1, 2, 3):
    print(m, garder(m, 0.95))
```
```sortie
0.5 (2, 0.986)
1 (3, 0.981)
2 (5, 0.983)
3 (6, 0.966)
```
:::

:::attention
Garder le nombre moyen de pannes ne suffit pas. Avec 2 pannes en moyenne et 2 pièces, on manque une fois sur trois.
:::

:::point id=P2 type=nombre forme=probabilite reponse="0.9"
La probabilité de zéro panne est de 0,6, celle d'une panne est de 0,3. Avec une pièce en stock, quelle est la probabilité de ne pas manquer ?
:::

## Ce que coûte un avion au sol {#S4}

:::definition id=def-sol titre="Avion au sol"
Un **avion au sol** est un avion qui devrait voler, et qu'un problème technique empêche de repartir. Les professionnels écrivent « AOG » sur les colis qui lui sont destinés. Le coût d'une heure d'arrêt varie énormément : une page de Wikipédia cite une estimation attribuée à Boeing, de 10 000 à 20 000 dollars, et parfois jusqu'à 150 000. Prends le chiffre de ta compagnie, pas celui d'une page.
:::

:::methode titre="Garder, ou ne pas garder"
1. Calculer le coût annuel de la pièce qui dort : sa valeur, multipliée par le coût de possession.
2. Calculer le coût moyen du risque : probabilité par an, durée de l'arrêt, coût d'un jour.
3. Garder la pièce si le premier est plus petit que le second.
4. Vérifier ce que changerait un délai plus court.
:::

:::exemple titre="Une pièce à 80 000 €"
La garder coûte 15 % par an. Sans elle, un avion resterait au sol une fois tous les quatre ans, 2 jours, à 50 000 € le jour. Que décider ?

--- solution ---

Garde : $80\,000 \times 0{,}15 = 12\,000$ € par an. Risque : $\frac{1}{4} \times 2 \times 50\,000 = 25\,000$ € par an. On garde la pièce. Le seuil est à $\frac{12\,000}{100\,000} = 12$ % de risque par an, soit environ une panne tous les huit ans.
:::

:::attention
Le coût moyen du risque n'est payé aucune année. On paie zéro, ou 100 000 €. Une petite entreprise que 100 000 € mettraient en danger peut garder la pièce même quand la moyenne dit non.
:::

:::point id=P3 type=nombre unite="€" reponse="3000"
Chaque année, il y a 2 % de risque de perdre 150 000 €. Quel est le coût moyen de ce risque, par an ?
:::

## L'avion a besoin de toutes ses pièces {#S5}

:::definition id=def-dispo titre="Disponibilité d'un ensemble"
Un appareil qui a besoin de plusieurs pièces n'est prêt que si **toutes** sont là. Quand leurs absences sont indépendantes, sa disponibilité est le **produit** de celles des pièces. En 1966, la méthode METRIC de Craig Sherbrooke, pour des pièces réparables réparties entre des bases et un dépôt, règle toutes les pièces ensemble, au lieu de les régler une par une.
:::

:::propriete id=prop-produit titre="Plus bas que le plus bas"
La disponibilité d'un ensemble ne dépasse jamais celle de sa pièce la moins disponible.
:::

:::demonstration de=prop-produit
Chaque disponibilité est un nombre entre 0 et 1. Multiplier un nombre positif par un nombre au plus égal à 1 ne l'augmente pas. En partant de la plus faible et en multipliant par toutes les autres, on obtient donc un résultat au plus égal à la plus faible.
:::

:::exemple titre="Par quelle pièce commencer ?"
La pièce A coûte 80 000 € et évite 8 jours au sol par an. La pièce B coûte 2 000 € et en évite 1. Laquelle acheter d'abord ?

--- solution ---

A : $80\,000 \div 8 = 10\,000$ € par jour évité. B : 2 000 € par jour évité. On commence par B. Après chaque achat, on recalcule : la deuxième pièce B éviterait moins de jours que la première.
:::

:::attention
Cinquante pièces critiques à 95 % donnent $0{,}95^{50} \approx 0{,}077$. Un tableau plein de bonnes notes peut cacher un avion qui ne vole presque pas. Mesure les avions prêts.
:::

:::point id=P4 type=nombre unite="%" reponse="81"
Un appareil a besoin de deux pièces, chacune disponible 90 fois sur 100, de façon indépendante. Combien de fois sur 100 est-il prêt ?
:::

## Comme face à un proche {#S6}

:::exemple titre="L'ampoule de l'escalier"
Chez ma grand-mère, l'ampoule de l'escalier de la cave grille environ une fois tous les deux ans. Elle vaut 3 €. Le magasin est à vingt minutes. Elle disait : « J'irai demain. » Que faire ?

--- solution ---

Elle descendait dans le noir, une main sur le mur, en comptant les marches. Il y en a treize. Une nuit de février, elle en a compté douze. Rien de cassé, un bleu, et une heure assise sur la dernière, à écouter la chaudière. Maintenant, il y a une boîte d'ampoules en haut, à hauteur de main, et une autre en bas. Mon oncle a compté : de quoi tenir jusqu'en 2049. Elle a répondu qu'elle comptait bien les finir. Elle allume toujours avant de descendre. Mais elle compte encore.
:::

## Récapitulatif {#S7}

:::resume
Pour une pièce rare, compte les pannes attendues pendant le délai, puis lis la loi de Poisson : tu gardes assez de pièces pour atteindre la probabilité choisie. Compare le coût de garde au coût moyen de l'arrêt. Et regarde l'avion entier : il lui faut toutes ses pièces à la fois.
:::

:::references
- [sherbrooke-metric-1966] couvre : les pièces réparables réparties entre des bases et un dépôt.
- [wikipedia-avion-au-sol] couvre : la définition d'un avion au sol, et des ordres de grandeur de son coût.
- [mit-esd-273j] couvre : la planification et les stocks dans les chaînes logistiques.
:::
