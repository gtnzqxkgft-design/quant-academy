## Parler au directeur financier {#S1}

:::presentation
Un entrepôt parle en palettes et en taux de service. Un directeur financier compte en euros, en années et en risques. Ce chapitre traduit de l'un à l'autre : la rentabilité du capital, l'effet d'un stock plus petit, la valeur d'un produit disponible, et la page qui permet de décider. Les données sont fictives, sauf celles qui portent une source.
:::

:::objectifs
- Relier la marge, la rotation et la rentabilité.
- Calculer l'effet d'un stock plus petit.
- Chiffrer des ventes perdues, avec leur incertitude.
- Écrire une phrase et un chiffre pour un directeur financier.
:::

## Marge fois rotation {#S2}

:::definition id=def-rotation titre="Trois rapports"
La **marge** est le résultat divisé par les ventes. La **rotation** est les ventes divisées par le capital utilisé : murs, machines, stock. La **rentabilité** est le résultat divisé par le capital.
:::

:::propriete id=prop-produit titre="Le produit des deux"
La rentabilité du capital est égale à la marge multipliée par la rotation.
:::

:::demonstration de=prop-produit
Notons $B$ le résultat, $V$ les ventes et $K$ le capital. La marge est $\frac{B}{V}$ et la rotation est $\frac{V}{K}$. Leur produit est $\frac{B}{V} \times \frac{V}{K}$. Les ventes se simplifient, et il reste $\frac{B}{K}$ : c'est la rentabilité.
:::

:::python
```python
magasins = {
  'epicerie': (2, 8),
  'meubles': (10, 1.2),
  'bijoux': (20, 0.5),
  'vins': (30, 0.3),
}
for nom in magasins:
    marge, tours = magasins[nom]
    print(nom, round(marge*tours, 1),
          '%')
```
```sortie
epicerie 16 %
meubles 12.0 %
bijoux 10.0 %
vins 9.0 %
```
:::

:::exemple titre="Un cas réel"
Sur son exercice 2025, Costco annonce 275,2 milliards de dollars de revenus, 8,1 milliards de résultat, 239,9 milliards de coût des marchandises et 18,1 milliards de stock. Que lit-on ?

--- solution ---

Une marge d'environ 2,9 %. Et un stock de $365 \times 18{,}1 \div 239{,}9$, soit 28 jours : il se renouvelle environ treize fois par an. Une petite marge, et beaucoup de tours.
:::

:::attention
Ne compare pas les marges de deux métiers différents sans regarder leurs rotations. Compare une entreprise à ses concurrents, et à elle-même l'an dernier.
:::

:::point id=P1 type=nombre unite="%" reponse="10"
Une entreprise vend pour 10 000 000 € par an. Son résultat est de 400 000 € et elle utilise 4 000 000 € de capital. Quelle est la rentabilité de ce capital, en pour cent ?
:::

## Ce que change un stock plus petit {#S3}

:::definition id=def-levier titre="Deux chemins"
Une décision de logistique change la rentabilité par le haut, en économisant des frais, et par le bas, en libérant du capital. Un stock plus petit fait les deux, si les ventes ne baissent pas.
:::

:::exemple titre="Et si les ventes baissent ?"
Un stock plus petit libère 1 000 000 € et économise 90 000 € par an. Mais 1 % des ventes, sur 24 000 000 €, disparaît, avec 30 % de marge. Que reste-t-il du gain annuel ?

--- solution ---

On perd $240\,000 \times 0{,}30 = 72\,000$ € de marge. Il reste 18 000 € par an. Un point de ventes a mangé les quatre cinquièmes de l'économie. Le stock en trop coûte, et le stock qui manque aussi.
:::

:::attention
Une étude sur les industriels américains entre 1981 et 2000 associe un stock anormalement élevé à de mauvais résultats en bourse. Le stock le plus bas n'allait qu'avec des résultats ordinaires. C'est un lien, et non la preuve d'une cause.
:::

:::point id=P2 type=nombre unite="%" reponse="13.75"
Une entreprise a 400 000 € de résultat et 4 000 000 € de capital. Elle retire 800 000 € de stock et économise 40 000 € par an. Quelle est sa nouvelle rentabilité, en pour cent ?
:::

## Ce que vaut un rayon plein {#S4}

:::definition id=def-service titre="Le coût d'une rupture"
C'est la marge des clients qui s'en vont : ventes voulues dans le rayon vide, multipliées par la part des clients qui ne prennent rien d'autre, multipliées par la marge.
:::

:::exemple titre="Le nombre que l'on a deviné"
Une enseigne vend pour 40 000 000 €, avec 5 % de ruptures et 30 % de marge. Si 60 % des clients prennent autre chose, que perd-elle ? Et si c'est 80 % ?

--- solution ---

Avec 60 % : $2\,000\,000 \times 0{,}40 \times 0{,}30 = 240\,000$ €. Avec 80 % : 120 000 €. Le résultat a été divisé par deux, à cause d'un nombre que personne n'a mesuré. On présente donc une fourchette, et on va interroger des clients.
:::

:::attention
Des chercheurs ont associé l'annonce d'un incident de chaîne à une baisse du cours d'environ 10 %. Un travail plus récent trouve environ 2 %. Cite l'écart. Un seul nombre, choisi parce qu'il est gros, te coûtera ta crédibilité.
:::

:::point id=P3 type=nombre unite="€" reponse="75000"
Une enseigne vend pour 20 000 000 € par an. Elle perd l'équivalent de 3 % de ces ventes à cause des ruptures. Sa marge est de 25 %. Un projet récupère la moitié de ces ventes. Combien de marge gagne-t-elle ?
:::

## Une phrase, un chiffre {#S5}

:::definition id=def-page titre="La page de décision"
Cinq éléments : ce que l'on demande, ce que cela rapporte et quand, comment on l'a calculé, ce qui peut rater, et la date de la décision attendue.
:::

:::methode titre="Traduire un projet de stock"
1. Jours retirés, multipliés par le coût d'un jour : la somme libérée **une fois**.
2. Cette somme, multipliée par le coût annuel du stock : l'économie **par an**.
3. Prix du projet, divisé par l'économie annuelle : le délai.
4. Refaire le calcul avec la moitié des jours.
5. Écrire une phrase avec un verbe, un montant et une date.
:::

:::exemple titre="Trente secondes"
Un projet à 84 000 € retire 14 jours de stock, à 15 000 € le jour. Garder du stock coûte 20 % par an. Que dire ?

--- solution ---

« Je vous demande 84 000 €. Nous libérons 210 000 € cette année, une fois, puis nous économisons 42 000 € par an. Le risque est de manquer de douze articles ; je les suivrai chaque semaine. Pouvez-vous décider avant le 15 ? »
:::

:::attention
N'additionne pas une somme qui arrive une fois et une économie annuelle. C'est la première chose qu'un directeur financier vérifie.
:::

:::point id=P4 type=nombre unite="ans" reponse="2.5"
Un projet à 60 000 € libère 200 000 € de stock. Garder du stock coûte 12 % par an. En combien d'années l'économie annuelle rembourse-t-elle le projet ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le vocabulaire de ma mère"
Ma mère a appris le français à quarante ans. Elle avait peur de téléphoner. Avant chaque appel, elle écrivait une phrase sur un papier. Une seule. J'ai retrouvé la boîte où elle les gardait. Qu'y avait-il dedans ?

--- solution ---

« Bonjour, je voudrais un rendez-vous. » « Bonjour, il y a une fuite. » Et tout au fond, pour mon école, le jour où j'avais eu la fièvre : « Bonjour, mon fils est absent, il est précieux. » Elle avait cherché « malade » dans le dictionnaire. Elle s'était trompée de ligne. La secrétaire n'avait rien dit.
:::

## Récapitulatif {#S7}

:::resume
La rentabilité du capital est la marge multipliée par la rotation. Un stock plus petit augmente le résultat et réduit le capital, si les ventes tiennent. Une rupture coûte la marge des clients qui partent. Devant un directeur financier : une demande, une somme unique, une économie annuelle, un risque et une date.
:::

:::references
- [costco-resultats-2025] couvre : les revenus, le résultat et le stock de Costco pour l'exercice 2025.
- [chen-frank-wu-2005] couvre : le lien entre niveau de stock et résultats en bourse.
- [hendricks-singhal-2005] couvre : l'effet des incidents de chaîne sur les résultats et le cours.
- [zsidisin-2016] couvre : un effet plus faible sur une période plus récente.
:::
