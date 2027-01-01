## Le fournisseur du fournisseur {#S1}

:::presentation
Tu connais tes fournisseurs. Connais-tu les leurs ? En mars 2011, une seule usine s'arrête au Japon, et des constructeurs américains limitent les commandes de voitures dans certaines couleurs. Ce chapitre apprend à compter les rangs, à trouver l'usine cachée derrière deux fournisseurs, à mesurer ce qu'un arrêt coûte, et à dresser une carte utile. Les données sont fictives, sauf celles qui portent une source.
:::

:::objectifs
- Dessiner trois rangs de fournisseurs.
- Trouver le point unique d'une chaîne.
- Mesurer l'effet d'un arrêt, sans en deviner la cause.
- Dresser une carte, et la tenir à jour.
:::

## Compter les rangs {#S2}

:::definition id=def-rang titre="Le rang d'un fournisseur"
Le **premier rang** te vend directement. Le **deuxième rang** vend au premier. Le **troisième** vend au deuxième. Plus on remonte, plus les noms sont nombreux, et moins on les connaît.
:::

:::exemple titre="Un maximum, et non un compte"
Un fabricant a 15 fournisseurs directs, qui en ont chacun 8. Il relève 97 noms différents. Combien attendait-il de noms au plus, et que dit la différence ?

--- solution ---

Au plus $15 \times 8 = 120$ noms. Il en trouve 97. Il y a donc 23 répétitions : des sociétés qui servent plusieurs de ses fournisseurs. Ce sont les premières à regarder.
:::

:::attention
Un fournisseur est une société. Un incendie touche une usine. Chez Ford, une étude de 2015 comptait 1 400 fournisseurs directs, et 4 400 sites. Note les sites.
:::

:::point id=P1 type=nombre unite="noms" reponse="1000"
Un constructeur a 40 fournisseurs directs. Chacun en a 25. Combien de fournisseurs de deuxième rang a-t-il, au plus ?
:::

## Le point unique {#S3}

:::definition id=def-unique titre="Un point unique"
Un lieu, une société ou une personne que rien ne remplace à temps. S'il s'arrête, tout ce qui vient après s'arrête aussi.
:::

:::propriete id=prop-commun titre="Ce que deux fournisseurs partagent"
Deux fournisseurs s'arrêtent chacun avec une probabilité $p$, sans lien entre eux. Ils achètent à une même usine, qui s'arrête avec une probabilité $c$ et les arrête alors tous les deux. La probabilité de les perdre ensemble vaut $c + (1 - c)\, p^2$. Elle n'est donc jamais plus petite que $c$.
:::

:::demonstration de=prop-commun
Deux cas. Si l'usine commune s'arrête, avec une probabilité $c$, les deux s'arrêtent. Sinon, avec une probabilité $1 - c$, il faut que chacun s'arrête de son côté : sans lien, cela fait $p \times p$. On additionne : $c + (1 - c)\, p^2$. Le second terme n'est pas négatif, donc le total est au moins égal à $c$. Ajouter un troisième fournisseur derrière la même usine n'y change rien.
:::

:::exemple titre="Le prix d'un détail"
Deux fournisseurs ont chacun 10 % de chances de s'arrêter. Leur usine commune en a 4 %. Comparer avec deux fournisseurs qui n'auraient rien en commun.

--- solution ---

Sans lien : $0{,}10 \times 0{,}10 = 1\,\%$. Avec l'usine commune : $0{,}04 + 0{,}96 \times 0{,}01 = 0{,}0496$, soit environ 5 %. Cinq fois plus, avec les mêmes contrats.
:::

:::python
```python
listes = {
    'A': ['mine 1', 'usine 7'],
    'B': ['usine 7', 'port 2'],
    'C': ['mine 4', 'port 2'],
}
compte = {}
for nom, sites in listes.items():
    for s in sites:
        compte.setdefault(s, [])
        compte[s].append(nom)
for s, noms in compte.items():
    if len(noms) > 1:
        print(s, noms)
```
```sortie
usine 7 ['A', 'B']
port 2 ['B', 'C']
```
:::

:::point id=P2 type=nombre unite="%" reponse="70"
Trois fournisseurs livrent 50 %, 30 % et 20 % d'une pièce. Le premier et le troisième achètent leur résine à la même usine. Quelle part de la pièce dépend d'elle ?
:::

## Mesurer ce qui s'arrête {#S4}

:::definition id=def-effet titre="L'effet d'un arrêt"
Ce que l'on perd si un site s'arrête pendant une durée donnée : machines non livrées, marge, clients. On le calcule **sans** demander pourquoi le site s'arrête, ni avec quelle probabilité.
:::

:::methode titre="Classer ses pièces"
1. Pour chaque pièce, supposer que son fournisseur s'arrête.
2. Compter combien de temps le stock tient.
3. Calculer la marge perdue par jour, ensuite.
4. Trier par marge perdue, et non par montant des achats.
:::

:::exemple titre="Un plastique que l'on ne voit pas"
Le 31 mars 2012, une explosion et un incendie tuent deux personnes dans une usine chimique d'Evonik, en Allemagne. Elle fabriquait la matière de base d'un plastique des conduites de carburant et de frein. Les constructeurs s'inquiètent. Pourquoi n'étaient-ils pas clients directs ?

--- solution ---

Le chimiste vend à celui qui fait le plastique, qui vend à celui qui fait le tuyau, qui vend au constructeur. L'usine était à trois ou quatre rangs. Le groupe a proposé des plastiques de remplacement, et il a reçu en décembre 2012 l'autorisation de redémarrer. Une matière achetée pour quelques euros par voiture pouvait arrêter la voiture.
:::

:::attention
Estimer la probabilité d'un événement très rare est presque impossible. Estimer ce qu'il coûterait est un calcul. Commence par ce que tu sais faire.
:::

:::point id=P3 type=nombre unite="€" reponse="900000"
Il manque une pièce à 2 €. Chaque jour, 300 machines ne sortent plus, et chacune rapportait 500 € de marge. L'arrêt dure 6 jours. Quelle marge est perdue ?
:::

## Dresser la carte {#S5}

:::definition id=def-carte titre="La carte des fournisseurs"
Pour chaque pièce importante : les usines qui la fabriquent, ce dont elles dépendent, et la personne à appeler. Avec une date.
:::

:::exemple titre="Ce que Toyota a changé"
Après le séisme de 2011, Toyota découvre qu'il ne connaît pas tous ses sous-traitants. Qu'a-t-il fait ?

--- solution ---

D'après le magazine Fortune et l'agence Reuters, l'entreprise a dressé une liste d'environ 1 500 pièces à sécuriser, et elle a demandé à des fournisseurs de garder de deux à six mois de puces. Elle a aussi construit une base de données des fournisseurs de ses fournisseurs. Selon un ancien cadre, trouver l'origine d'un problème est passé de deux semaines à douze heures.
:::

:::attention
Un fournisseur peut craindre que tu le contournes. Dis-lui ce que tu cherches : un lieu et un numéro, pour réagir ensemble. Et respecte ce qu'il te confie.
:::

:::point id=P4 type=nombre unite="usines" reponse="11"
Tu interroges 80 fournisseurs. 55 % répondent, et un quart des réponses nomme une usine de deuxième rang. Combien d'usines connais-tu alors ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le portail du jardin"
Mon grand-père était le seul à savoir ouvrir le vieux portail. Il fallait soulever, tourner, et pousser avec le genou. Il le faisait sans y penser. Quand il est mort, personne n'a pu l'ouvrir. Pendant deux étés, on est passés par-dessus le mur, avec les chaises. Et au troisième ?

--- solution ---

Ma nièce avait six ans. Elle s'est levée de table, elle est allée au portail, et elle l'a ouvert. Soulever, tourner, genou. Puis elle a dit un gros mot, très clairement. On l'a tous regardée. « C'est papi qui m'a montré. Il a dit que sans le gros mot, ça marche pas. » Ma grand-mère a ri, puis elle a dû s'asseoir. Depuis, tout le monde sait l'ouvrir. Tout le monde dit le mot.
:::

## Récapitulatif {#S7}

:::resume
Compte les rangs, et note les usines plutôt que les sociétés. Un nom qui revient chez plusieurs fournisseurs est un point unique. Deux fournisseurs ne protègent que s'ils ne partagent rien. Classe les pièces par ce que leur absence arrête. Dresse la carte en demandant, date-la, et refais-la.
:::

:::references
- [xirallic-merck-2011] couvre : l'unique usine d'un pigment, arrêtée en mars 2011.
- [evonik-marl-2012] couvre : l'accident de Marl et le plastique concerné.
- [simchi-levi-hbr-2014] couvre : mesurer l'effet d'un arrêt plutôt que sa probabilité.
- [simchi-levi-ford-2015] couvre : le nombre de fournisseurs et de sites chez Ford.
- [toyota-puces-2021] couvre : la liste des pièces, le stock de puces et la base de données de Toyota.
:::
