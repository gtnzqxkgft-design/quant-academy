## Un camion sur l'autoroute {#S1}

:::presentation
Pour bien acheter du transport, il faut savoir comment un transporteur gagne sa vie. Ce chapitre passe de son côté : ce que coûte un kilomètre, ce que coûte un retour à vide, à partir de quel prix un chargement de retour vaut la peine, et pourquoi un quai lent se paie. Les tarifs des exemples sont fictifs.
:::

:::objectifs
- Calculer le coût moyen d'un kilomètre, avec une part fixe.
- Passer au coût du kilomètre utile.
- Trouver le prix plancher d'un trajet retour.
- Chiffrer l'attente à quai et l'intérêt d'une boucle.
:::

## Ce que coûte un kilomètre {#S2}

:::definition id=def-fixe titre="Coût du jour et coût de la route"
Un camion a un **coût du jour**, qui court même à l'arrêt (chauffeur, véhicule, assurance), et un **coût de la route**, qui suit les kilomètres (gazole, pneus, péages). S'il coûte $F$ par jour et $c$ par kilomètre, et fait $k$ kilomètres, un kilomètre coûte en moyenne $\frac{F}{k} + c$.
:::

:::exemple titre="La même journée, à moitié"
Un camion coûte 450 € par jour et 0,90 € par kilomètre. Combien coûte un kilomètre, s'il en fait 500 ? Et 300 ?

--- solution ---

À 500 km : $0{,}90 + 0{,}90 = 1{,}80$ €. À 300 km : $1{,}50 + 0{,}90 = 2{,}40$ €. Le coût de la route n'a pas changé. C'est le coût du jour qui se partage moins.
:::

En France, selon le Comité national routier cité par la presse professionnelle, le gazole représente près de 30 % du coût d'un gros camion sur longue distance, et ce coût a augmenté de 9,5 % en 2026.

:::attention
Un prix au kilomètre est une moyenne. Il ne vaut plus pour un trajet court qui occupe le camion toute la journée. Pour ceux-là, compte les heures.
:::

:::point id=P1 type=nombre unite="€" reponse="1.6"
Un camion coûte 400 € par jour, plus 0,80 € par kilomètre. Il fait 500 km dans la journée. Combien coûte un kilomètre, en moyenne ?
:::

## Le kilomètre utile {#S3}

:::definition id=def-utile titre="Coût au kilomètre utile"
Un **kilomètre utile** est parcouru avec un chargement payé. Le **coût au kilomètre utile** est la dépense totale, kilomètres à vide compris, divisée par les seuls kilomètres utiles.
:::

:::propriete id=prop-vide titre="Ce que le vide ajoute"
Si une part $e$ des kilomètres est faite à vide, le coût au kilomètre utile vaut le coût d'un kilomètre divisé par $1 - e$.
:::

:::demonstration de=prop-vide
Sur $k$ kilomètres au coût $c$, la dépense est $c \times k$. Les kilomètres utiles sont $k \times (1 - e)$. Le quotient est $\frac{c \times k}{k \times (1 - e)} = \frac{c}{1 - e}$.
:::

:::exemple titre="Un kilomètre sur cinq"
Dans l'Union européenne, en 2020, environ 20 % des kilomètres des camions étaient faits à vide : 24 % pour les transports nationaux, 13 % pour les internationaux. Combien cela ajoute-t-il au coût du kilomètre utile ?

--- solution ---

Avec $e = 0{,}20$ : $\frac{1}{0{,}80} = 1{,}25$, soit 25 % de plus. Avec 24 % : environ 32 % de plus. Avec 13 % : environ 15 % de plus. À 50 % de vide, un aller simple chargé, le coût double.
:::

:::python
```python
def utile(c, vide):
    return round(c / (1 - vide), 2)

for vide in (0, 0.13, 0.2, 0.24, 0.5):
    print(vide, utile(1.5, vide))
```
```sortie
0 1.5
0.13 1.72
0.2 1.88
0.24 1.97
0.5 3.0
```
:::

:::attention
Le vide n'est pas toujours évitable. Une région qui reçoit plus qu'elle n'envoie laisse repartir des camions vides. C'est aussi pour cela que l'aller et le retour n'ont pas le même prix.
:::

:::point id=P2 type=nombre unite="€" reponse="2"
Un camion fait 1 000 km, dont 750 chargés. Chaque kilomètre coûte 1,50 €. Combien coûte un kilomètre utile ?
:::

## Le prix du retour {#S4}

:::definition id=def-plancher titre="Prix plancher"
Le **prix plancher** d'un chargement est la dépense supplémentaire qu'il provoque. Pour un camion qui rentrerait à vide de toute façon, il ne comprend que le détour, les heures en plus et le gazole en plus. En dessous, mieux vaut rentrer vide.
:::

:::methode titre="Décider d'un chargement de retour"
1. Décrire ce qui se passera si l'on refuse : retour à vide, ou autre chargement possible.
2. Compter seulement les dépenses que l'on ajoute en acceptant.
3. Refuser en dessous de ce plancher.
4. Au-dessus, négocier selon le nombre de camions qui cherchent, ce jour-là.
5. Vérifier que, sur l'année, les autres voyages paient bien le jour et le camion.
:::

:::exemple titre="450 €, ou le vide"
On propose 450 € pour un chargement de retour. Détour : 40 km à 1 €. Temps : 3 heures à 35 €. Gazole en plus : 15 €. Accepter ?

--- solution ---

Dépenses en plus : $40 + 105 + 15 = 160$ €. Gain : $450 - 160 = 290$ €. On accepte. Le plancher est à 160 €. Mais si ce chargement fait manquer un départ à 600 € demain matin, la réponse change : il faut compter aussi ce que l'on perd.
:::

:::attention
Un prix plancher couvre ce trajet, pas l'entreprise. Une flotte qui vend tout à ce prix ne paie plus ses chauffeurs ni ses camions.
:::

:::point id=P3 type=nombre unite="€" reponse="120"
Un camion rentre à vide. Un chargement demande 60 km de détour à 1 € le kilomètre, et 2 heures à 30 € l'heure. Quel est son prix plancher ?
:::

## Attendre, ou tourner {#S5}

:::definition id=def-boucle titre="Boucle"
Une **boucle** enchaîne des trajets de plusieurs clients de façon à revenir au départ avec peu de kilomètres à vide. Chaque trajet paie une partie du retour des autres.
:::

:::exemple titre="L'attente, en euros"
Chez un client, 200 camions par an attendent chacun 2 h 30. Une heure vaut 60 €. Combien coûte l'attente, et par voyage ?

--- solution ---

$200 \times 2{,}5 = 500$ heures, soit 30 000 € par an, et 150 € par voyage. Un transporteur attentif ajoute cette somme à son prix, ou garde ses camions pour un autre client quand ils manquent.
:::

:::attention
Le prix signé n'est pas le prix payé. Ajoute les voyages refusés, rachetés plus cher le jour même. Un contrat un peu plus cher et toujours honoré coûte parfois moins.
:::

:::point id=P4 type=nombre unite="€" reponse="20000"
Chaque livraison fait attendre un camion 2 heures. Il y a 200 livraisons par an, et une heure coûte 50 €. Combien coûte cette attente par an ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le panier du retour"
Chaque samedi, mon père portait des courses à sa mère. Il revenait les mains vides. Elle, elle s'excusait de ne jamais rien avoir à donner. Que pouvait-il faire ?

--- solution ---

Un samedi, il lui a demandé un bouton. Il en manquait un à sa veste. Le samedi suivant, c'était un ourlet. Puis mes pulls, puis les rideaux des voisins. À la fin, le panier revenait plus lourd qu'à l'aller. Elle avait retrouvé ses lunettes, et ses horaires. À sa mort, on a trouvé dans le tiroir de la machine un petit sac en papier. Dessus, elle avait écrit : « Boutons de Daniel ». C'était lui. Il les arrachait avant de venir.
:::

## Récapitulatif {#S7}

:::resume
Un camion coûte par jour et par kilomètre. Les kilomètres à vide se paient sur les kilomètres utiles. Un chargement de retour vaut la peine dès qu'il dépasse les dépenses qu'il ajoute, mais tous les voyages ne peuvent pas être vendus à ce prix. Et l'attente à ton quai finit dans ton tarif.
:::

:::references
- [eurostat-camions-vides-2021] couvre : la part des kilomètres à vide dans l'Union européenne, en 2020.
- [cnr-couts-2026] couvre : le poids du gazole et la hausse des coûts en 2026.
- [caplice-sheffi-2006] couvre : l'intérêt des transporteurs pour des lignes qui s'enchaînent.
:::
