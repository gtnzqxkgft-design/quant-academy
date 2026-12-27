## Une question, un tableau {#S1}

:::presentation
Le taux de marge d'une entreprise baisse d'un point et demi. Le responsable des achats veut écrire à tous ses fournisseurs. Pourtant, aucun fournisseur n'a augmenté ses prix. Où est passée la marge ? Ce chapitre apprend à résumer un fichier avec un tableau croisé, à calculer un taux d'ensemble sans se tromper, à reconnaître un effet de mélange, puis à dire le résultat avec un graphique et une phrase. C'est le travail d'un analyste, et une belle histoire à raconter en entretien : une question, un fichier, une réponse prouvée.
:::

:::objectifs
- Traduire une question en lignes, colonnes, valeurs et filtre.
- Calculer le taux d'un ensemble à partir des totaux.
- Reconnaître un effet de mélange et séparer l'effet du volume de celui du taux.
- Choisir un graphique qui répond à la question, avec un axe honnête.
- Écrire une phrase que les chiffres prouvent, et rien de plus.
:::

La lecture et les questions se font sur téléphone. Une carte de la troisième partie demande un ordinateur et un tableur. Cadrelune (exemple fictif) est un grossiste en pièces et outillage de vélo ; tous les montants sont inventés.

:::definition id=def-croise titre="Tableau croisé dynamique"
Un **tableau croisé dynamique** résume un fichier : une case par croisement d'une ligne et d'une colonne. Il a quatre places : les **lignes** et les **colonnes** pour ce que l'on compare, les **valeurs** pour ce que l'on mesure (une somme, un nombre, une moyenne), le **filtre** pour ce que l'on garde.
:::

On l'ajoute depuis le menu « Insertion » du tableur. Selon le logiciel, il s'appelle « tableau croisé dynamique » ou « table dynamique ». On écrit la question avant de cliquer. « Combien de chaque famille a-t-on vendu en 2025, en atelier et en magasin ? » donne : familles en lignes, canaux en colonnes, somme des ventes dans les valeurs, 2025 dans le filtre.

Trois choses qu'il ne dit pas de lui-même. Il affiche parfois un **nombre** de lignes à la place d'une somme, quand la colonne contient du texte ou des cases vides. Il ne se met pas à jour tout seul : après une correction, on clique sur « Actualiser ». Un filtre laissé par quelqu'un d'autre cache des lignes : on compare toujours le total général à celui du fichier.

:::exemple titre="Trois pourcentages dans un même tableau"
Un atelier compte 60 pannes : 24 le soir sur la machine B, 6 le soir sur la machine A, 12 le matin sur B, 18 le matin sur A. Quelle part des pannes du soir vient de B ?

--- solution ---

1. **Le groupe.** « Des pannes du soir » : $24 + 6 = 30$ pannes.
2. **La part.** $24 \div 30 = 80$ %.
3. **Les deux autres nombres.** $24 \div 36 \approx 67$ % des pannes de B ont lieu le soir. $24 \div 60 = 40$ % de toutes les pannes viennent de B, le soir. Les trois sont justes ; un seul répond à la question.
:::

:::point id=P1 type=nombre reponse="75" unite="%"
Réparations d'un garage. Semaine 1 : 24 freins et 36 pneus. Semaine 2 : 27 freins et 9 pneus. Quelle part des réparations de la semaine 2 concerne les freins, en % ?
:::

## Un taux ne s'additionne pas {#S2}

:::definition id=def-taux-agrege titre="Taux d'un ensemble"
Le taux d'un ensemble est le **total du numérateur divisé par le total du dénominateur**. C'est une moyenne pondérée : chaque taux pèse la taille de son groupe.
:::

Deux magasins font 600 k€ de ventes avec 150 k€ de marge, et 200 k€ de ventes avec 90 k€ de marge. Leurs taux sont de 25 % et 45 %. L'ensemble fait $240 \div 800 = 30$ %, et non 35 %, la moyenne des deux. Le résultat est toujours entre les deux taux, plus près de celui du plus gros groupe : ce contrôle se fait de tête.

Dans la ligne « Total » d'un tableau, on additionne donc les ventes et les marges, puis on **recalcule** le taux avec la même formule que sur les autres lignes.

Une différence entre deux taux se dit en **points**. De 39 % à 37,5 %, le taux perd 1,5 point ; rapporté à 39, il baisse de 3,8 %. Un point de marge vaut un centième des ventes : c'est la traduction en euros qu'attend un dirigeant.

:::point id=P2 type=nombre reponse="8" unite="%"
Un atelier fabrique 240 pièces, dont 5 % sont refusées. Un autre en fabrique 60, dont 20 % sont refusées. Quel est le taux de refus des deux ateliers réunis, en % ?
:::

## Chaque morceau va bien, le total baisse {#S3}

:::definition id=def-melange titre="Effet de mélange"
Il y a **effet de mélange** quand un taux d'ensemble change parce que les **parts** des groupes ont changé, et non leurs taux.
:::

:::propriete id=prop-melange titre="Les deux seules causes"
Notons $p_1, p_2, \ldots, p_n$ les parts des familles dans les ventes, dont la somme vaut 1, et $t_1, t_2, \ldots, t_n$ leurs taux de marge. Le taux d'ensemble est
$$T = p_1 t_1 + p_2 t_2 + \cdots + p_n t_n.$$
Il ne peut changer que si une part change ou si un taux change.
:::

:::demonstration de=prop-melange
Notons $V$ les ventes totales. La famille $i$ vend $p_i V$ et garde une marge de $t_i \times p_i V$. La marge totale vaut donc $V \times (p_1 t_1 + \cdots + p_n t_n)$. En divisant par $V$, on trouve $T$. Cette formule ne contient ni $V$, ni un montant : si toutes les ventes doublent, les parts et les taux restent les mêmes, et $T$ aussi. Seuls les $p_i$ et les $t_i$ peuvent le faire bouger.
:::

:::exemple titre="Un café qui vend plus de plats"
Un café gagne 70 % sur les boissons et 30 % sur les plats. La part des boissons passe de 50 % à 25 % des ventes. Que devient son taux de marge ?

--- solution ---

1. Avant : $0{,}5 \times 70 + 0{,}5 \times 30 = 50$ %.
2. Après : $0{,}25 \times 70 + 0{,}75 \times 30 = 40$ %.
3. Le taux perd 10 points, et rien n'a empiré : ni les prix, ni les coûts.
4. **Contrôle.** 25 points de part se sont déplacés vers un produit qui rapporte 40 points de moins : $25 \times 40 \div 100 = 10$ points.
:::

La marge en euros, elle, dépend aussi du volume. Pour séparer les deux effets, on change **une seule chose à la fois** : d'abord le volume, à l'ancien taux ; puis le taux, sur le nouveau volume. La somme des deux effets redonne la variation totale.

:::exemple titre="Plus de ventes, moins de taux"
Un magasin passe de 400 à 500 k€ de ventes et de 30 % à 27 % de marge. D'où vient la variation de sa marge ?

--- solution ---

1. Marge avant : $120$ k€. Après : $135$ k€. Variation : $+15$ k€.
2. **Volume, à l'ancien taux** : $100 \times 30\,\% = +30$ k€.
3. **Taux, sur le nouveau volume** : $500 \times (-3\,\%) = -15$ k€.
4. **Contrôle** : $30 - 15 = 15$.
:::

Le calcul du mélange s'écrit en quelques lignes, avec les ventes en milliers d'euros.

:::python
```python
ventes_2024 = {'pièces': 1650, 'outillage': 3150, 'kits': 600}
ventes_2025 = {'pièces': 1875, 'outillage': 3525, 'kits': 1200}
taux = {'pièces': 0.44, 'outillage': 0.40, 'kits': 0.20}

def ensemble(ventes):
    marge = sum(ventes[f] * taux[f] for f in ventes)
    return 100 * marge / sum(ventes.values())

print('2024', round(ensemble(ventes_2024), 1), '%')
print('2025', round(ensemble(ventes_2025), 1), '%')
```

```sortie
2024 39.0 %
2025 37.5 %
```
:::

Les trois taux sont les mêmes pour les deux années. Le programme retrouve pourtant la baisse : elle vient des parts.

:::finance sans_donnees="Cadrelune est une entreprise fictive ; la méthode vaut pour des comptes réels"
Dans les commentaires de résultats, tu rencontreras le « mix », mot anglais pour le mélange des ventes : plus d'un produit moins rentable, moins d'un autre. Un analyste demande alors les chiffres par activité. Sans eux, il ne peut pas dire si l'entreprise gagne moins sur chaque vente ou si elle vend autre chose.
:::

:::point id=P3 type=nombre reponse="9" unite="points"
Un salon de thé gagne 60 % sur les thés et 30 % sur les gâteaux. La part des gâteaux dans ses ventes passe de 40 % à 70 %. De combien de points son taux de marge baisse-t-il ?
:::

## Un seul graphique, une seule phrase {#S4}

:::definition id=def-graphique titre="Quel graphique pour quelle question"
Une **courbe** montre une évolution dans le temps. Des **barres** comparent des catégories. Un **nuage de points** montre un lien entre deux mesures. Des barres partent toujours de zéro, parce que l'œil compare leurs hauteurs.
:::

Trois défauts reviennent sans cesse. L'**axe coupé** : 96 et 100 sur un axe qui part de 95 donnent une barre cinq fois plus haute que l'autre, pour un écart de 4 %. Les **deux axes** : le croisement des courbes dépend des échelles que l'auteur a choisies. Les **parts trop nombreuses** d'un camembert, que l'œil ne sait pas comparer.

:::definition id=def-phrase titre="Titre qui répond"
Un bon titre énonce **le résultat**, avec un nombre, et ne dit rien que le graphique ne prouve. « Ventes par famille » est un sujet. « Les kits passent de 11 % à 18 % des ventes » est un résultat.
:::

Deux choses arrivent ensemble : l'une cause l'autre, ou l'inverse, ou une troisième cause les deux, ou c'est un hasard. Un tableau de ventes ne tranche presque jamais. On écrit donc ce que l'on a mesuré, puis, à part, ce que l'on suppose.

:::attention
Un texte produit par une intelligence artificielle ajoute volontiers une cause et un adjectif : « explosent », « à cause de ». Pour chaque phrase, demande : quel tableau la prouverait ? S'il n'existe pas, la phrase s'en va.
:::

:::point id=P4 type=nombre reponse="8" unite="%"
Un transporteur écrit : « nos retards baissent de 20 % ». L'an dernier : 50 retards sur 1 000 livraisons. Cette année : 40 retards sur 500 livraisons. Quel est son taux de retard cette année, en % ?
:::

## Comme en entretien {#S5}

« La marge baisse. Pourquoi ? » On n'attend pas la bonne réponse tout de suite. On attend la bonne première question.

:::exemple titre="Répondre à voix haute"
« Le taux de marge d'une entreprise passe de 30 % à 28 %, pendant que ses ventes passent de 1 000 à 1 200 k€. Qu'en pensez-vous ? »

--- solution ---

1. **Comment y penser.** La marge passe de 300 à 336 k€. Volume : $200 \times 30\,\% = +60$. Taux : $1\,200 \times (-2\,\%) = -24$. Le total fait bien $+36$.
2. **À voix haute.** « La marge en euros monte de 36 000 €, grâce au volume. Je demanderais ensuite le détail par famille, pour savoir si le taux baisse partout ou si l'entreprise vend davantage de ce qui rapporte moins. »
:::

:::resume
- Une question d'abord. Ce que l'on compare en lignes et en colonnes, ce que l'on mesure dans les valeurs, ce que l'on garde dans le filtre.
- Un tableau croisé s'actualise, et son total se compare à celui du fichier.
- Taux d'un ensemble : total divisé par total. Il est entre les taux des groupes, plus près du plus gros.
- Un taux d'ensemble change parce que les parts changent (mélange) ou parce qu'un taux change.
- Volume à l'ancien taux, puis taux sur le nouveau volume : les deux effets redonnent la variation.
- Courbe pour le temps, barres pour comparer, nuage pour un lien. Des barres partent de zéro.
- Un titre dit un résultat avec un nombre. « Après » n'est pas « à cause de ».
:::

:::references
- [microsoft-excel-tableau-croise] couvre : créer un tableau croisé dynamique à partir d'un tableau, placer les champs en lignes, colonnes, valeurs et filtres, et l'actualiser.
- [icaew-modelling] couvre : présenter un classeur clair, séparer données, calculs et résultats, et faire relire par quelqu'un d'autre ; en anglais.
:::
