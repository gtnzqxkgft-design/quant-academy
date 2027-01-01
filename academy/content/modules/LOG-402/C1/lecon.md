## Le camion à moitié vide {#S1}

:::presentation
« Nos émissions de transport : zéro. » La phrase peut être exacte et ne rien vouloir dire. Ce chapitre apprend à choisir ce que l'on compte, à mesurer un transport en tonnes-kilomètres, à voir ce que change un camion à moitié vide, et à descendre jusqu'au colis. Les entreprises et les prix sont fictifs. Les facteurs réels portent leur source.
:::

:::objectifs
- Séparer les émissions directes et indirectes.
- Calculer des émissions en tonnes-kilomètres.
- Mesurer l'effet du remplissage et du retour à vide.
- Partager les émissions d'une tournée entre des colis.
:::

## Où s'arrête le compte {#S2}

:::definition id=def-perimetre titre="Direct, indirect"
Les émissions **directes** sortent de ce que l'entreprise possède : ses camions, ses chaudières. Les émissions **indirectes** sortent de chez les autres, à cause d'elle : l'électricité qu'elle achète, ses fournisseurs, ses transporteurs, ses clients. On les compte en **équivalent CO₂**, qui ramène tous les gaz à un seul.
:::

:::exemple titre="Trois étages"
La règle la plus utilisée dans le monde range les émissions en trois groupes : ce que l'on brûle soi-même, l'énergie que l'on achète, et tout le reste de la chaîne. Une librairie en ligne loue ses bureaux et paie un transporteur. Où est le plus gros groupe ?

--- solution ---

Dans le troisième : le papier, l'imprimerie, le transport, les cartons. Le premier est presque vide, puisqu'elle ne brûle rien. Dans cette règle, le troisième groupe est facultatif. Un rapport peut donc s'arrêter au deuxième étage, en toute honnêteté. Il faut le lire jusqu'aux petites lignes.
:::

:::attention
Deux entreprises peuvent compter le même camion, chacune dans son rapport. On n'additionne jamais ces rapports entre eux.
:::

:::point id=P1 type=nombre unite="%" reponse="80"
Une entreprise émet 40 tonnes elle-même, 10 tonnes par l'électricité achetée et 150 tonnes par ses transporteurs. Quelle part est indirecte ?
:::

## La tonne-kilomètre {#S3}

:::definition id=def-tkm titre="La tonne-kilomètre"
Une tonne déplacée sur un kilomètre. On obtient le nombre de tonnes-kilomètres en multipliant le poids par la distance. Un **facteur d'émission** dit combien de grammes on émet pour chacune.
:::

:::exemple titre="Quelques facteurs réels"
Carburant brûlé seul, par tonne-kilomètre : 51 g pour un camion articulé, 17 g pour un navire de moins de 10 000 tonnes, 494 g pour un avion-cargo sur longue distance. Combien de fois l'avion émet-il plus que le camion ? Et que le navire ?

--- solution ---

$494 \div 51 \approx 9{,}7$ : dix fois plus que le camion. $494 \div 17 \approx 29$ fois plus que le navire. Ces nombres viennent d'une base publique française, recopiée par la Banque de France. Avec d'autres règles de calcul, on trouve d'autres nombres, et le même classement.
:::

:::attention
Un facteur ne vaut que pour ce qu'il compte. Carburant brûlé seul, ou avec sa fabrication ? Camion plein, ou chargé comme d'habitude ? Compare seulement des nombres qui comptent la même chose.
:::

:::point id=P2 type=nombre unite="kg" reponse="480"
12 tonnes roulent sur 500 km. Le camion émet 80 g par tonne-kilomètre. Combien de kilos émet ce transport ?
:::

## Le remplissage {#S4}

:::propriete id=prop-remplissage titre="L'effet du remplissage"
Vide, un camion émet $v$ grammes par kilomètre. Chaque tonne en ajoute $a$. Avec $m$ tonnes, il émet $\frac{v}{m} + a$ grammes par tonne-kilomètre. Ce nombre baisse quand $m$ augmente, et ne descend jamais sous $a$.
:::

:::demonstration de=prop-remplissage
Par kilomètre, le camion émet $v + a \times m$. On divise par $m$ : $\frac{v + a \times m}{m} = \frac{v}{m} + a$. Quand $m$ augmente, $\frac{v}{m}$ diminue, et reste positif. Le nombre total reste donc au-dessus de $a$. Si le camion revient à vide sur la même distance, il émet encore $v$ par kilomètre, et l'on obtient $\frac{2v}{m} + a$.
:::

:::python
```python
v, a = 700, 15
for m in (2, 5, 10, 20, 25):
    aller = v / m + a
    retour = 2 * v / m + a
    print(m, aller, retour)
```
```sortie
2 365.0 715.0
5 155.0 295.0
10 85.0 155.0
20 50.0 85.0
25 43.0 71.0
```
:::

:::exemple titre="Le dernier gain est petit"
Dans ce tableau, passer de 2 à 5 tonnes change tout. Passer de 20 à 25 change peu. Qu'est-ce que cela dit de l'ordre des choses à faire ?

--- solution ---

De 2 à 5 tonnes, on passe de 365 à 155 g. De 20 à 25, de 50 à 43. On cherche donc d'abord les camions presque vides et les retours sans marchandise. Peaufiner un camion déjà plein rapporte peu. En 2020, un kilomètre sur cinq se faisait à vide dans l'Union européenne.
:::

:::attention
Un camion « plein » peut l'être par la place, et non par le poids. Un chargement d'oreillers remplit le camion bien avant d'atteindre vingt tonnes.
:::

:::point id=P3 type=nombre unite="g" reponse="150"
Un camion émet 900 g par kilomètre et porte 6 tonnes. Combien de grammes émet-il par tonne-kilomètre ?
:::

## Les émissions d'un colis {#S5}

:::definition id=def-allocation titre="Partager une tournée"
Attribuer à chaque colis une part des émissions du véhicule. On peut partager **au nombre**, **au poids** ou **au volume**. La règle s'écrit avant le calcul, et reste la même pour tous.
:::

:::methode titre="Du navire à la porte"
1. Écrire ce que l'on compte, et ce que l'on ne compte pas.
2. Pour chaque étape, prendre les kilomètres, retour à vide compris.
3. Calculer ce qu'émet le véhicule.
4. Partager entre les marchandises à bord, avec la règle choisie.
5. Additionner les étapes.
6. Dire la marge d'erreur.
:::

:::exemple titre="Une sonnette dans le vide"
Une tournée de 72 km, à 250 g par kilomètre, livre 90 colis. Dix clients sont absents. Le livreur refait 18 km le lendemain pour eux. Que coûte une absence ?

--- solution ---

La tournée : $72 \times 250 \div 90 = 200$ g par colis. Le second passage : $18 \times 250 \div 10 = 450$ g de plus pour chaque absent. Un colis raté émet plus de trois fois un colis réussi. Un voisin gentil, ou un point de retrait sur le chemin, fait mieux qu'un moteur neuf.
:::

:::attention
« Livraison en une heure » veut dire peu de colis par tournée. La même camionnette, le lendemain, aurait partagé sa route avec tout le quartier.
:::

:::point id=P4 type=nombre unite="g" reponse="400"
Une tournée émet 60 kg et livre 150 colis. Combien de grammes émet chaque colis ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La place à côté"
Mon grand-père conduisait un camion. Il partait le lundi, il rentrait le vendredi. Sur le siège d'à côté, il y avait toujours un petit coussin jaune. Personne ne s'y asseyait jamais. Ma grand-mère le lavait le samedi, et il le remettait le lundi. À quoi servait-il ?

--- solution ---

On l'a compris en vidant le garage. Derrière le coussin, dans une pochette cousue à la main, il y avait des billets. Un par semaine. « Attention au verglas. » « La petite a marché. » « Rentre. » Elle les glissait le samedi, en remettant la housse. Il ne lui en avait jamais parlé. Mais dans sa boîte à gants, il y en avait mille neuf cents, tous, dans l'ordre. Il n'a jamais roulé à vide.
:::

## Récapitulatif {#S7}

:::resume
Dis d'abord ce que tu comptes : le direct, puis l'indirect, souvent bien plus gros. Mesure le transport en tonnes-kilomètres, et multiplie par un facteur dont tu connais la définition. Un camion à moitié vide émet presque le double par tonne, et son retour compte. Partage enfin la tournée entre les colis, avec une règle écrite.
:::

:::references
- [ghg-perimetres] couvre : les trois groupes d'émissions, et ce qui est facultatif.
- [bdf-fret-facteurs] couvre : les facteurs du camion, du navire et de l'avion-cargo.
- [glec-facteurs] couvre : le train et le gros navire, par une source secondaire.
- [eurostat-camions-vides-2021] couvre : la part des kilomètres à vide en 2020.
:::
