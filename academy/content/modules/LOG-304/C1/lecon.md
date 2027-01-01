## Dix-neuf jours de mer {#S1}

:::presentation
Un transport a un prix affiché, et un coût caché : celui des jours de voyage. Ce chapitre apprend à calculer la valeur de ce qui est en route, à comparer des modes sur leur coût total, à trouver la valeur du kilo à partir de laquelle l'avion gagne, et à mélanger bateau et avion. Les tarifs et les entreprises des exemples sont fictifs.
:::

:::objectifs
- Calculer le stock en route, et ce qu'il coûte.
- Comparer des modes de transport sur leur coût total par unité.
- Trouver la valeur par kilo où l'avion devient le moins cher.
- Répartir un flux entre un mode lent et un mode rapide.
:::

## Le stock qui voyage {#S2}

:::definition id=def-route titre="Stock en route"
Le **stock en route** est la marchandise partie et pas encore arrivée. En moyenne, sa quantité vaut le débit multiplié par la durée : ce que l'on expédie par jour, fois le nombre de jours de trajet. Elle ne dépend ni de la taille des envois, ni de celle du bateau.
:::

:::exemple titre="Quarante enceintes par jour"
Une marque expédie 40 enceintes par jour, à 100 € pièce. Le trajet dure 35 jours. Garder du stock coûte 20 % de sa valeur par an. Que coûte le voyage, en plus du billet ?

--- solution ---

En route : $40 \times 35 = 1\,400$ enceintes, soit 140 000 €. Coût de possession : $140\,000 \times 0{,}20 = 28\,000$ € par an. On expédie $40 \times 365 = 14\,600$ enceintes par an : cela fait environ 1,92 € par enceinte.
:::

:::attention
Gagner un jour de trajet libère une journée de ventes, **une seule fois**. Ensuite, chaque année, on n'économise que le coût de possession de ce montant.
:::

:::point id=P1 type=nombre unite="€" reponse="600000"
Une entreprise expédie 20 000 € de marchandise par jour. Le bateau met 30 jours. Quelle valeur est en route, en moyenne ?
:::

## Le vrai coût d'un trajet {#S3}

:::definition id=def-total titre="Coût total d'un mode"
Le **coût total** d'un mode, pour une unité, additionne le billet (le prix du transport), le coût des jours de voyage, et le coût du stock de sécurité que ce mode oblige à garder à l'arrivée. On y ajoute, selon le cas, l'assurance, l'emballage et la douane.
:::

:::methode titre="Comparer deux modes"
1. Estimer le coût d'un jour de voyage, en pourcentage de la valeur. Avec un coût de possession de 20 % par an, c'est au moins $\frac{20}{365} \approx 0{,}055$ % par jour.
2. Pour chaque mode, calculer billet + valeur × coût d'un jour × nombre de jours.
3. Ajouter le stock de sécurité, plus grand si le délai est long ou irrégulier.
4. Comparer les totaux, puis regarder ce qui changerait le résultat.
:::

:::exemple titre="Un appareil photo et une tasse"
Bateau : 0,40 €, 40 jours. Avion : 4 €, 5 jours. Un jour coûte 0,06 % de la valeur. Que choisir pour un appareil à 500 €, et pour une tasse à 20 € ?

--- solution ---

- Appareil : bateau $0{,}40 + 12 = 12{,}40$ €, avion $4 + 1{,}50 = 5{,}50$ €. L'avion gagne.
- Tasse : bateau $0{,}40 + 0{,}48 = 0{,}88$ €, avion $4 + 0{,}06 = 4{,}06$ €. Le bateau gagne.
:::

:::attention
Un délai moyen ne suffit pas. Deux modes au même prix et au même délai moyen n'ont pas le même coût si l'un est irrégulier : il faudra plus de stock de sécurité.
:::

:::point id=P2 type=nombre unite="€" reponse="7"
Un produit vaut 200 €. Un jour de voyage coûte 0,05 % de sa valeur. Le trajet dure 40 jours, et le billet coûte 3 €. Quel est le coût total du trajet ?
:::

## La valeur où l'avion gagne {#S4}

:::propriete id=prop-seuil titre="Le seuil de valeur"
Si l'avion coûte $g$ euros de plus par kilo, fait gagner $d$ jours, et qu'un jour de voyage coûte une part $t$ de la valeur, alors l'avion est le moins cher dès que le kilo vaut plus de $\frac{g}{d \times t}$.
:::

:::demonstration de=prop-seuil
Pour un kilo de valeur $v$, les $d$ jours gagnés valent $v \times t \times d$. L'avion est gagnant quand ce gain dépasse son surcoût : $v \times t \times d > g$. Comme $t \times d$ est positif, on divise sans changer le sens : $v > \frac{g}{d \times t}$.
:::

:::exemple titre="Le seuil, avec deux prix du temps"
L'avion coûte 4,50 € de plus par kilo et fait gagner 30 jours. Où est le seuil, si un jour coûte 0,06 % de la valeur ? Et s'il coûte 0,6 % ?

--- solution ---

Avec 0,06 % : $\frac{4{,}50}{30 \times 0{,}0006} = 250$ € le kilo. Avec 0,6 % : $\frac{4{,}50}{30 \times 0{,}006} = 25$ € le kilo. Le prix du temps change tout. David Hummels et Georg Schaur ont comparé des importations américaines par avion et par bateau : un jour de trajet y pèse comme un droit de douane de 0,6 à 2,3 %. C'est bien plus que l'argent qui dort, parce qu'attendre fait aussi perdre des ventes, ou arrête une usine.
:::

:::python
```python
def seuil(g, d, t):
    return round(g / (d * t), 1)

for t in (0.0006, 0.002, 0.006):
    print(t, seuil(4.5, 30, t))
```
```sortie
0.0006 250.0
0.002 75.0
0.006 25.0
```
:::

:::attention
Un avion se remplit souvent en volume avant de se remplir en poids. Un carton léger et encombrant est donc facturé comme s'il pesait plus. Vérifie le volume avant d'appliquer un seuil au kilo.
:::

:::point id=P3 type=nombre unite="€" reponse="200"
L'avion coûte 5 € de plus par kilo et fait gagner 25 jours. Un jour de voyage coûte 0,1 % de la valeur. À partir de quelle valeur par kilo l'avion gagne-t-il ?
:::

## Le bateau, et un peu d'avion {#S5}

:::definition id=def-melange titre="Mélange de modes"
Un **mélange de modes** confie la quantité que l'on vendra de toute façon au mode lent et peu cher, et le reste au mode rapide, une fois que les ventes sont mieux connues. On paie la vitesse seulement pour les unités qui en ont besoin.
:::

:::methode titre="Partager un flux"
1. Repérer la quantité vendue même pendant les mauvaises semaines : la base.
2. La faire partir par le mode lent, à rythme régulier.
3. Décider plus tard du complément, et le faire partir par le mode rapide.
4. Comparer le surcoût du mode rapide aux invendus et aux ruptures évités.
:::

:::exemple titre="Cinq mille unités"
Plan A : 4 500 unités par bateau à 2 €, 500 par avion à 12 €. Plan B : tout par bateau, en commandant deux mois plus tôt, avec 600 invendus qui font perdre 20 € chacun. Lequel choisir ?

--- solution ---

Plan A : $9\,000 + 6\,000 = 15\,000$ €. Plan B : $10\,000 + 12\,000 = 22\,000$ €. Le plan A gagne, parce que l'avion permet de décider plus tard. Si les invendus tombaient à 200, le plan B coûterait 14 000 € et passerait devant.
:::

:::attention
Interdire l'avion fait une économie visible, et des ventes perdues que personne n'écrit. Suis les deux nombres ensemble.
:::

:::point id=P4 type=nombre unite="€" reponse="2"
95 % des unités vont par bateau, à 1 €. Les 5 % restants vont par avion, à 21 €. Quel est le coût moyen par unité ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le colis de confitures"
Chaque automne, ma tante envoie douze pots de confiture à son fils. Par la route, c'est 9 €, et cinq jours. Par l'envoi rapide, c'est 38 €. La confiture se garde deux ans. Que choisir ?

--- solution ---

Neuf euros, sans hésiter. La confiture n'est pas pressée. Un automne, il venait de perdre son travail, et il ne l'avait dit à personne. Elle l'a entendu à sa voix, au téléphone, un lundi. Les pots sont partis le soir même, par l'envoi rapide. Trente-huit euros pour de la mûre. Il les a reçus le mardi, avant midi. Dans le carton, il n'y avait pas de mot. Il a compris au prix du timbre.
:::

## Récapitulatif {#S7}

:::resume
Ce qui voyage coûte chaque jour. Le stock en route vaut le débit fois la durée. Compare des totaux : billet, jours de voyage, stock de sécurité. L'avion gagne au-dessus d'une certaine valeur par kilo. Et rien n'oblige à choisir un seul mode : la base par mer, l'incertain par air.
:::

:::references
- [hummels-schaur-2012] couvre : ce que coûte un jour de trajet, mesuré sur des importations par avion et par bateau.
- [iata-valeur-fret] couvre : la part de l'avion dans le commerce mondial, en valeur et en volume.
- [cnuced-mer-rouge] couvre : les navires détournés du canal de Suez, début 2024.
- [mit-esd-260j] couvre : les stocks et le transport dans une chaîne logistique.
:::
