## Produire ici ou là-bas {#S1}

:::presentation
Une pièce coûte 20 € ici et 13 € à l'autre bout du monde. Le choix paraît fait. Il ne l'est pas : il manque le bateau, la douane, les semaines d'attente, la qualité, et une monnaie qui bouge. Dans ce chapitre, tu apprends à comparer des pays avec le même mètre, à trouver le point où ton choix se renverse, et à décider combien garder près de toi. Les pays et les usines sont fictifs.
:::

:::objectifs
- Calculer un coût rendu.
- Mettre un prix sur le stock en mer.
- Trouver le taux de change qui renverse le choix.
- Compter les pièces qui remboursent une installation.
:::

## Le coût rendu {#S2}

:::definition id=def-rendu titre="Coût rendu"
Le **coût rendu** est ce que coûte une pièce **arrivée chez toi**, prête à servir : prix à l'usine, transport, droits de douane. Dans l'Union européenne, les droits se calculent en général sur le prix **et** le transport jusqu'à la frontière.
:::

:::exemple titre="Trente-cinq pour cent de moins ?"
Ici, la pièce coûte 20 €. À Corail, 13 € à l'usine, 3 € de transport et 10 % de droits. Que reste-t-il de l'écart ?

--- solution ---

$(13 + 3) \times 1{,}1 = 17{,}6$ €. L'écart passe de 35 % à 12 %. Personne n'a menti : le devis s'arrêtait au quai de départ. Il reste à compter la mer et les pièces mauvaises.
:::

:::point id=P1 type=nombre reponse="25" unite="euros"
Une pièce coûte 20 € à l'usine, 3 € de transport et 2 € de droits. Quel est son coût rendu, en euros ?
:::

## Ce que coûte la mer {#S3}

:::propriete id=prop-attente titre="Le stock en mer"
Le nombre de pièces **en route** vaut les ventes d'une semaine **fois** la durée du trajet, en semaines. Ce stock est **payé** et **inutilisable**. Il coûte d'autant plus que la pièce est **chère** et que le trajet est **long**.
:::

:::exemple titre="Un jour vaut combien ?"
Deux économistes, Hummels et Schaur, ont étudié les importations américaines, par avion et par bateau. Qu'ont-ils trouvé ?

--- solution ---

Qu'un jour de trajet pèse, en moyenne, comme un droit de douane de 0,6 à 2,3 %. Vingt jours pèsent donc au moins douze pour cent. C'est une moyenne sur beaucoup de produits : elle donne un ordre de grandeur, pas le prix de ta pièce.
:::

:::python
```python
def en_route(ventes, semaines, valeur, taux):
    pieces = ventes * semaines
    return pieces, round(pieces * valeur * taux)

print(en_route(800, 5, 30, 0.15))
print(en_route(800, 1, 30, 0.15))
```
```sortie
(4000, 18000)
(800, 3600)
```
:::

:::attention
Le même produit, à cinq semaines puis à une semaine : 14 400 euros d'écart par an. Ce nombre ne figure sur aucun devis.
:::

:::point id=P2 type=nombre reponse="6000" unite="pièces"
Tu vends 1 000 pièces par semaine. Le trajet dure 6 semaines. Combien de pièces sont en mer en même temps ?
:::

## Quand la monnaie bouge {#S4}

:::propriete id=prop-change titre="Le taux d'équilibre"
Une pièce coûte $c$ couronnes, plus $b$ euros de transport ; ici, elle coûte $h$ euros. Les deux se valent quand un euro vaut $\dfrac{c}{h - b}$ **couronnes**. D'un côté de ce taux, on produit ici ; de l'autre, là-bas.
:::

:::exemple titre="Un choix avec sa limite"
Une pièce coûte 270 couronnes plus 2 €, contre 20 € ici. Un euro vaut 18 couronnes. Que dis-tu à ton directeur ?

--- solution ---

« Là-bas, la pièce revient à 17 €. Le choix se renverse à 15 couronnes pour un euro. » Tu n'as rien prédit. Tu as donné la distance entre aujourd'hui et le problème. C'est ce nombre qu'il faut afficher au mur.
:::

:::point id=P3 type=nombre reponse="10" unite="couronnes"
Une pièce coûte 120 couronnes, plus 3 € de transport. Ici, elle coûte 15 €. À combien de couronnes pour un euro les deux se valent-ils ?
:::

## Combien de pièces, et quelle porte de sortie {#S5}

:::propriete id=prop-choisir titre="Rembourser, et pouvoir revenir"
Une installation se rembourse après **dépense ÷ gain par pièce**. On compte le gain **réel**, défauts compris. Et l'on garde souvent **une partie** de la production près du client : ce qui **change** et ce qui **presse**.
:::

:::exemple titre="Trop cher de rester ?"
La professeure Suzanne de Treville défend une idée : beaucoup d'entreprises surestiment ce que coûte la production proche. Pourquoi ?

--- solution ---

Parce qu'elles comparent deux devis, et oublient ce que l'attente fait perdre : invendus, ruptures, prévisions ratées. Son outil calcule la remise que doit offrir un fournisseur lointain pour compenser le délai. Quand la demande est stable, une petite remise suffit. Quand elle saute, il en faut une grande.
:::

:::point id=P4 type=nombre reponse="50000" unite="pièces"
Installer coûte 350 000 €. Chaque pièce fait gagner 7 €. Combien de pièces pour rembourser l'installation ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« Alors, ici ou là-bas ? »"
Le jury veut une décision, pas un cours. Que réponds-tu ?

--- solution ---

« Les vis à Corail : même modèle depuis dix ans, douze pour cent d'écart une fois rendues. Les coques ici : la mode change avant l'arrivée du bateau. Je rouvre le dossier si l'euro passe sous quinze couronnes. » Un choix par produit, une raison chacun, une alarme.
:::

## Récapitulatif {#S7}

:::resume
- Compare des coûts rendus.
- La mer est un stock payé.
- Écris le taux qui renverse le choix.
- Dépense ÷ gain : le nombre de pièces.
- Garde ici ce qui change et presse.
:::

:::references
- [hummels-schaur-2012] couvre : le prix d'un jour de trajet.
- [de-treville-proche] couvre : la remise que doit offrir un fournisseur lointain.
:::
