## Deux heures du matin {#S1}

:::presentation
Tous les achats ne se ressemblent pas. Certains coûtent cher et se remplacent en une heure ; d'autres ne coûtent rien et arrêtent une usine. Ce chapitre apprend à les classer avec deux questions, à choisir une relation pour chaque case, et à faire sortir un achat d'une mauvaise case. Les données sont fictives.
:::

:::objectifs
- Mesurer le poids d'un achat et le coût de son absence.
- Placer douze achats dans une matrice à quatre cases.
- Choisir une relation adaptée à chaque case.
- Savoir ce que l'on représente pour son fournisseur.
:::

## Deux questions par achat {#S2}

:::definition id=def-axes titre="Poids et risque"
Le **poids** d'un achat est sa part dans la dépense totale. Son **risque d'approvisionnement** mesure la difficulté de le remplacer : nombre de fournisseurs possibles, temps pour en changer, conséquences d'une absence.
:::

:::methode titre="Trouver les deux listes courtes"
1. Classer les achats du plus gros au plus petit, et garder ceux qui font l'essentiel de la dépense.
2. Pour chaque achat, même minuscule, demander : « S'il manque demain, que se passe-t-il, et qui peut me livrer ? »
3. Noter le nombre de fournisseurs et le délai pour en changer.
4. Mettre côte à côte les deux listes : l'argent, et les trous.
:::

:::exemple titre="L'acier et le joint"
L'acier : 480 000 € par an, douze fournisseurs. Un joint : 600 € par an, un seul atelier, et la ligne s'arrête sans lui. Lequel est le plus important ?

--- solution ---

La question est mal posée. L'acier est le plus important pour le prix : 5 % de remise valent 24 000 €. Le joint est le plus important pour le risque : 24 heures d'arrêt à 4 000 € valent 96 000 €. On ne leur consacre pas le même genre de travail.
:::

:::attention
Un achat risqué et bon marché n'apparaît dans aucun rapport de dépense. Il faut aller le chercher.
:::

:::point id=P1 type=nombre unite="%" reponse="20"
Une entreprise achète pour 1 200 000 € par an, dont 240 000 € d'acier. Quelle part représente l'acier ?
:::

## Quatre cases {#S3}

:::definition id=def-matrice titre="La matrice des achats"
En croisant le poids et le risque, on obtient quatre cases, proposées par Peter Kraljic en 1983. **Courant** : petit et facile à remplacer. **Levier** : gros et facile. **Goulot** : petit et difficile. **Stratégique** : gros et difficile.
:::

:::propriete id=prop-risque titre="Coût moyen d'un manque"
Si une pièce manque avec une probabilité $p$ par an, et que l'arrêt coûte $L$, le coût moyen par an est $p \times L$.
:::

:::demonstration de=prop-risque
Sur un grand nombre $n$ d'années, l'arrêt arrive environ $n \times p$ fois, et coûte $L$ à chaque fois. Le total est proche de $n \times p \times L$. En divisant par $n$ années, on trouve $p \times L$ par an. C'est une espérance : une moyenne, pas une prévision pour l'an prochain.
:::

:::python
```python
# depense par an, fournisseurs possibles
achats = {
    'papier': (4000, 40), 'acier': (480000, 12),
    'carton': (150000, 30), 'puce': (260000, 1),
    'joint': (600, 1), 'vis': (9000, 25),
    'vernis': (30000, 2), 'moteur': (320000, 2),
    'cafe': (2000, 50), 'gazole': (210000, 20),
    'piles': (5000, 15), 'capteur': (12000, 1)}

def case(d, f):
    gros, rare = d >= 100000, f <= 2
    if gros and rare:
        return 'strategique'
    if gros:
        return 'levier'
    return 'goulot' if rare else 'courant'

for c in ('courant', 'levier',
          'goulot', 'strategique'):
    print(c, [a for a, (d, f) in achats.items()
              if case(d, f) == c])
```
```sortie
courant ['papier', 'vis', 'cafe', 'piles']
levier ['acier', 'carton', 'gazole']
goulot ['joint', 'vernis', 'capteur']
strategique ['puce', 'moteur']
```
:::

:::attention
Les limites de ce programme, 100 000 € et deux fournisseurs, sont des choix. Un vernis à trois fournisseurs qui mettent un an à être agréés est plus proche du goulot que du courant.
:::

:::point id=P2 type=nombre unite="€" reponse="30000"
Une rondelle à 0,02 € manque. La ligne s'arrête 6 heures, et chaque heure coûte 5 000 €. Combien coûte ce manque ?
:::

## Une relation par case {#S4}

:::definition id=def-relation titre="Quatre relations"
**Courant** : simplifier, regrouper, automatiser. **Levier** : mettre en concurrence. **Goulot** : sécuriser, avec une réserve, puis chercher à en sortir. **Stratégique** : bâtir une relation longue, avec des engagements des deux côtés.
:::

:::exemple titre="Trois cents commandes"
Une entreprise passe 300 commandes de fournitures par an, pour 6 000 € en tout. Traiter une commande coûte 40 €. Que changer ?

--- solution ---

Le traitement coûte 12 000 €, deux fois les fournitures. Une commande par mois ramène ce coût à 480 €. On ne négocie pas le prix du stylo : on supprime 288 commandes.
:::

:::attention
Le même formulaire pour tous n'est pas une politique d'achat. L'enchère annuelle qui convient au carton fait fuir l'unique fabricant d'une puce.
:::

:::point id=P3 type=nombre unite="€" reponse="9720"
On passe de 240 à 24 commandes par an. Traiter une commande coûte 45 €. Combien économise-t-on par an ?
:::

## Faire bouger les cases {#S5}

:::definition id=def-deplacer titre="Sortir d'une case"
Un achat **change de case** quand le nombre de fournisseurs possibles change, ou quand la dépense change. On peut le provoquer : dessiner la machine autour d'une pièce courante, agréer un second fournisseur, regrouper des volumes.
:::

:::exemple titre="Le grand et le petit"
Tu achètes pour 60 000 € par an. Le groupe A vend pour 12 millions d'euros, l'atelier B pour 300 000 €. Que représentes-tu pour chacun ?

--- solution ---

0,5 % chez A, 20 % chez B. Un achat stratégique pour toi peut être un petit client pour lui. Chez A, il faut offrir autre chose que du volume : un projet intéressant, des prévisions honnêtes, des paiements à l'heure. Chez B, ton départ serait un accident : préviens tôt.
:::

:::attention
La carte vieillit. Un fournisseur ferme, un brevet expire, une usine ouvre. Refais-la chaque année, avec la date dessus.
:::

:::point id=P4 type=nombre unite="%" reponse="0.5"
Tu achètes pour 15 000 € par an chez un fournisseur qui vend pour 3 000 000 €. Quelle part de ses ventes représentes-tu ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La clé du cadenas"
Mon grand-père range son garage. Il classe tout : ce qui vaut cher à gauche, ce qui ne vaut rien à droite. À droite, il y a une petite clé rouillée, sans étiquette. Je lui demande si je peux la jeter. Que répondre ?

--- solution ---

Il l'a retournée dans sa main. Il ne savait plus. Nous avons essayé tous les cadenas, un par un, jusqu'au soir. Elle n'ouvrait rien. Alors il l'a remise à droite, puis il l'a reprise. Le mois suivant, en repeignant le banc du jardin, j'ai trouvé la boîte en fer, dessous. Il y avait les lettres de ma grand-mère. Il a dit : « Je savais bien que ce n'était pas pour un vélo. »
:::

## Récapitulatif {#S7}

:::resume
Deux questions pour chaque achat : combien pèse-t-il, et que se passe-t-il s'il manque ? Elles donnent quatre cases, et une relation pour chacune : simplifier, mettre en concurrence, sécuriser, s'allier. Regarde aussi ce que tu représentes pour le fournisseur, et refais la carte chaque année.
:::

:::references
- [kraljic-1983] couvre : l'idée de croiser le poids et le risque, et les quatre cases.
- [ericsson-histoire] couvre : une petite pièce, un incendie, et une entreprise qui s'arrête.
:::
