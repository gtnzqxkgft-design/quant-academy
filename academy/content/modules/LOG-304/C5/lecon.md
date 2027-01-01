## Ces trois lignes, ou rien {#S1}

:::presentation
Acheter du transport ligne par ligne fait payer des retours à vide que l'on pourrait éviter. Ce chapitre montre comment recevoir des offres par lots, trouver la combinaison la moins chère, mesurer ce que coûte chaque règle que l'on ajoute, et vérifier que le prix signé devient le prix payé. Les offres des exemples sont fictives.
:::

:::objectifs
- Lire une offre par lot, et comprendre d'où vient son rabais.
- Trouver la combinaison valable la moins chère.
- Chiffrer une règle, ou un point de ponctualité.
- Calculer le prix moyen payé quand des voyages sont refusés.
:::

## L'offre par lot {#S2}

:::definition id=def-lot titre="Offre par lot"
Une **offre par lot** donne un seul prix pour plusieurs lignes, et ne vaut que si toutes sont attribuées ensemble. Elle permet au transporteur de promettre un rabais sur une boucle, sans risquer de n'en gagner qu'un morceau.
:::

:::exemple titre="Le triangle de Nadia"
Trois lignes de 300 km forment une boucle. Un kilomètre coûte 1 € à Nadia. Pourquoi peut-elle demander 1 200 € pour les trois, et 500 € pour chacune ?

--- solution ---

Une ligne seule, avec son retour à vide, lui coûte 600 € : à 500 €, elle parie déjà qu'elle trouvera un chargement de retour. Les trois ensemble lui coûtent 900 €. À 1 200 €, elle gagne 300 € sans rien parier. Et l'acheteur paie 300 € de moins que trois fois 500 €.
:::

Caplice et Sheffi, deux chercheurs du MIT, décrivent cette façon d'acheter dans un livre de 2006. Selon eux, elle avait alors servi pour plus de 8 milliards de dollars de transport, et fait économiser plus de 500 millions de dollars aux entreprises qui achetaient. Ces chiffres viennent de personnes qui ont participé à ces achats : lis-les avec cette information.

:::attention
Le prix moyen d'un lot n'est pas un prix. Si tu retires une ligne, redemande une offre.
:::

:::point id=P1 type=nombre unite="%" reponse="20"
Trois lignes coûtent 500 €, 450 € et 550 € séparément. Le lot des trois est proposé à 1 200 €. De quel pourcentage est-il moins cher ?
:::

## La combinaison la moins chère {#S3}

:::definition id=def-combinaison titre="Combinaison valable"
Une **combinaison** d'offres est valable si chaque ligne y figure **exactement une fois**. Parmi toutes les combinaisons valables, on cherche celle dont le total est le plus bas.
:::

:::propriete id=prop-lots titre="Le nombre de lots"
Avec $n$ lignes, on peut former $2^n - 1$ lots différents.
:::

:::demonstration de=prop-lots
Pour former un lot, on décide, ligne après ligne, si on la prend ou non : deux choix à chaque fois. Cela fait $2 \times 2 \times \ldots \times 2 = 2^n$ façons. Une seule ne convient pas : celle où l'on ne prend rien. Il reste $2^n - 1$ lots.
:::

:::exemple titre="Six offres, quatre plans"
Seules : 500, 450 et 550 €. Lots : 1 et 2 pour 800 € ; 2 et 3 pour 920 € ; les trois pour 1 380 €. Que choisir ?

--- solution ---

Séparées : 1 500 €. Lot 1 et 2, plus la ligne 3 : 1 350 €. Ligne 1, plus le lot 2 et 3 : 1 420 €. Les trois : 1 380 €. Le deuxième plan gagne. Les lots 1-2 et 2-3 ne peuvent pas être pris ensemble : la ligne 2 serait payée deux fois.
:::

:::python
```python
from itertools import combinations

offres = [((1,), 500), ((2,), 450), ((3,), 550),
          ((1, 2), 800), ((2, 3), 920),
          ((1, 2, 3), 1380)]
plans = []
for k in range(1, 4):
    for c in combinations(offres, k):
        lignes = sorted(x for lot, p in c for x in lot)
        if lignes == [1, 2, 3]:
            prix = sum(p for lot, p in c)
            plans.append((prix, [lot for lot, p in c]))
for prix, lots in sorted(plans):
    print(prix, lots)
```
```sortie
1350 [(3,), (1, 2)]
1380 [(1, 2, 3)]
1420 [(1,), (2, 3)]
1500 [(1,), (2,), (3,)]
```
:::

:::attention
Ce programme essaie tout. Avec des centaines de lignes, il ne finirait pas : on écrit alors un modèle avec des variables qui valent 0 ou 1, et un solveur écarte d'un coup des familles entières de plans.
:::

:::point id=P2 type=nombre unite="€" reponse="1100"
Trois lignes coûtent 400 €, 500 € et 300 € séparément. Un lot propose les deux premières pour 800 €. Combien coûte, au total, le plan le moins cher ?
:::

## Le prix d'une règle {#S4}

:::definition id=def-regle titre="Prix d'une règle"
Le **prix d'une règle** est l'écart entre le meilleur plan qui la respecte et le meilleur plan sans elle. Exemples de règles : un nombre maximal de transporteurs, un transporteur à garder, au moins trois entreprises pour ne pas dépendre d'une seule.
:::

:::methode titre="Ajouter des règles sans se mentir"
1. Calculer d'abord le plan le moins cher, sans aucune règle.
2. Ajouter une règle, recalculer, noter l'écart.
3. Comparer cet écart à ce que la règle évite : du suivi, un risque, des retards.
4. Recommencer, une règle à la fois.
5. Donner un prix à chaque point de ponctualité, et réserver les seuils à ce qui est inacceptable.
:::

:::exemple titre="Dix transporteurs, ou vingt-trois"
Le plan le moins cher coûte 500 000 € avec 23 transporteurs. Avec 10 au plus : 512 000 €. Suivre un transporteur coûte 1 500 € par an. Que choisir ?

--- solution ---

La règle coûte 12 000 €. Elle évite $13 \times 1\,500 = 19\,500$ € de suivi. On la garde, avec 7 500 € de mieux. Le plan le moins cher sur le papier n'était pas le moins cher dans l'entreprise.
:::

:::attention
Une règle que personne n'a chiffrée coûte quand même. Le chiffre ne dit pas qu'il faut la supprimer. Il permet d'en parler.
:::

:::point id=P3 type=nombre unite="€" reponse="490"
Un transporteur demande 520 €, avec 98 % de livraisons à l'heure. Les autres sont à 95 %. Chaque point de ponctualité vaut 10 € par voyage. À quel prix faut-il le comparer aux autres ?
:::

## Après la signature {#S5}

:::definition id=def-guide titre="Liste d'appel"
La **liste d'appel** donne, pour chaque ligne, l'ordre dans lequel proposer un voyage : le premier transporteur, puis le deuxième s'il refuse, et ainsi de suite, chacun avec un prix signé à l'avance.
:::

:::exemple titre="Le prix signé et le prix payé"
Le premier demande 600 € et accepte 90 % des voyages. Le deuxième fait le reste à 720 €. Quel est le prix moyen ?

--- solution ---

$0{,}90 \times 600 + 0{,}10 \times 720 = 540 + 72 = 612$ €. Un transporteur à 605 € qui accepte tout serait moins cher. On ne le voit pas en comparant 600 et 605.
:::

:::attention
Annonce des volumes honnêtes, avec une fourchette. Un lot calculé sur dix voyages par semaine ne tient plus avec trois. Et pour juger un achat, compare-le au marché de la même période, pas à l'an dernier.
:::

:::point id=P4 type=nombre unite="€" reponse="620"
Le premier transporteur demande 600 € et accepte 80 % des voyages. Le deuxième fait les autres à 700 €. Combien coûte un voyage, en moyenne ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Tout le monde dort à la maison"
À Noël, ma tante avait une règle : tout le monde dort chez elle. Quatorze personnes, cinq lits, une baignoire. Mon cousin a chiffré la règle : trois nuits d'hôtel, 240 €, et aucun mal de dos. Fallait-il la supprimer ?

--- solution ---

L'année de son opération, on a pris l'hôtel. On a très bien dormi. À sept heures, j'ai entendu des pas dans le couloir. J'ai ouvert. Ils étaient presque tous là, en pyjama, avec leurs oreillers, sans trop savoir quoi se dire. On a appelé ma tante. « Ah, vous voyez », a-t-elle dit. Elle a raccroché très vite. L'année suivante, j'ai eu la baignoire.
:::

## Récapitulatif {#S7}

:::resume
Un lot vaut tout entier, ou pas du tout. Une combinaison est valable si chaque ligne est achetée une seule fois. Chaque règle a un prix : l'écart entre le meilleur plan avec elle et sans elle. Et le prix qui compte est celui que l'on paie en moyenne, refus compris, comparé au marché.
:::

:::references
- [caplice-sheffi-2006] couvre : les enchères par lots, et les économies annoncées par leurs auteurs.
- [mit-esd-260j] couvre : la séance sur l'achat de transport, avec les lots, les règles et la ponctualité.
:::
