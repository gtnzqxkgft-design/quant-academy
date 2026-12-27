## Un classeur qui a l'air propre {#S1}

:::presentation
Une société de café et de thé (exemple fictif) envoie ce soir son rapport du trimestre. Le classeur est aligné, les totaux tombent, une intelligence artificielle a rédigé l'analyse. Huit erreurs s'y cachent. Aucune ne saute aux yeux en lisant ligne à ligne. Ce chapitre donne huit contrôles qui les trouvent, puis apprend à dire ce qu'un rapport prouve.
:::

:::objectifs
- Recalculer un total par un second chemin.
- Trouver une valeur collée, une unité mêlée et une date restée en texte.
- Contrôler un signe, un doublon, une formule décalée et une clé sans correspondance.
- Trier les phrases d'une analyse : prouvées, contredites, sans source.
- Écrire ce que tu as vérifié, et ce que tu n'as pas vérifié.
:::

La lecture et les questions se font sur téléphone. Trois cartes et un travail demandent un ordinateur et un tableur. La société, ses clients, ses factures et tous les montants sont des exemples fictifs.

:::definition id=def-controle titre="Contrôle"
Un **contrôle** est un calcul dont on connaît d'avance la réponse si le classeur est juste : un écart nul, un nombre de lignes, un signe, une borne. Il porte sur toute une colonne, pas sur les lignes que l'on a envie de relire.
:::

:::propriete id=prop-deux-chemins titre="Deux chemins vers un total"
Si deux calculs indépendants du même total donnent des résultats différents, au moins l'un des deux est faux. L'égalité, elle, ne prouve pas que le total est juste.
:::

:::demonstration de=prop-deux-chemins
Supposons les deux calculs justes. Chacun vaut alors le vrai total, donc ils sont égaux entre eux. Par contraposée, s'ils sont différents, les deux ne peuvent pas être justes. La réciproque est fausse : une facture saisie deux fois est comptée deux fois par les deux chemins, qui s'accordent sur un nombre faux.
:::

:::exemple titre="Le total et la somme des mois"
Un tableau affiche 940 € de ventes pour le trimestre. Les trois mois font 300, 320 et 370 €. Que conclure ?

--- solution ---

1. **Second chemin.** $300 + 320 + 370 = 990$ €.
2. **Écart.** $990 - 940 = 50$ €.
3. **Conclusion.** L'un des deux est faux. On cherche 50 € : une ligne hors de la plage du total, ou comptée deux fois dans un mois.
:::

:::point id=P1 type=nombre reponse="120" unite="€"
La colonne des montants compte 40 lignes et sa somme complète fait 8 620 €. La cellule « Total » affiche 8 500 €. Quel montant le total oublie-t-il ?
:::

## Les erreurs de saisie {#S2}

:::definition id=def-saisie titre="Valeur collée, unité, date en texte"
Une **valeur collée** est un nombre à la place d'une formule : il ne suit plus ses cellules. Une **unité mêlée** compte des grammes parmi des kilogrammes. Une **date en texte** ressemble à une date, mais le tableur ne peut ni la comparer ni la classer.
:::

Trois fonctions les trouvent. `ESTFORMULE(H2)` répond VRAI si la cellule contient une formule. `MIN` et `MAX` donnent les extrêmes d'une colonne. `ESTNUM(B2)` répond VRAI pour une vraie date, car une date est un nombre.

:::point id=P2 type=nombre reponse="3" unite="lignes"
Une colonne de 200 dates. `=NB(B2:B201)` affiche 197, et aucune cellule n'est vide. Combien de dates sont restées en texte ?
:::

## Les erreurs de logique {#S3}

:::definition id=def-cle titre="Clé sans correspondance"
Une **clé** est le code qui relie deux tableaux. Elle est **sans correspondance** quand la table de référence ne la contient pas. `SIERREUR(…;0)` remplace alors l'erreur par un zéro, et la cache.
:::

Un avoir annule une vente : il se soustrait. Un doublon se voit avec `NB.SI.ENS` sur le numéro de facture. Une formule décalée lit la ligne du voisin : on recalcule la colonne autrement, avec `RECHERCHEX` ou `INDEX` et `EQUIV`, et l'on compare.

:::python
```python
factures = ['F-1', 'F-2', 'F-3', 'F-3', 'F-4']
codes = ['CAF-01', 'THE-01', 'CAF-O1', 'CAF-O1', 'THE-01']
tarifs = ['CAF-01', 'THE-01']

for i in range(len(factures)):
    if factures.count(factures[i]) > 1:
        print('doublon', factures[i])
    if codes[i] not in tarifs:
        print('inconnu', codes[i])
```

```sortie
doublon F-3
inconnu CAF-O1
doublon F-3
inconnu CAF-O1
```
:::

:::point id=P3 type=nombre reponse="500" unite="€"
Un avoir de 250 € a été saisi en positif. De combien d'euros le chiffre d'affaires est-il trop haut ?
:::

## Vérifier une analyse {#S4}

:::definition id=def-affirmation titre="Prouvée, contredite, sans source"
Une phrase est **prouvée** si un calcul sur les données la redonne. **Contredite** si ce calcul donne autre chose. **Sans source** si les données n'en parlent pas : une cause, un chiffre de marché, un avenir.
:::

Une intelligence artificielle écrit la phrase juste et la phrase inventée avec la même assurance. Son texte se vérifie comme un travail non signé : chaque nombre recalculé, chaque « parce que » demandé à un tableau.

:::finance sans_donnees="la société est fictive ; la méthode vaut pour des comptes réels"
Dans une banque ou un cabinet, celui qui transmet un fichier en répond. Une note de contrôle dit ce qui a été recalculé, ce qui a été corrigé et ce qui reste non vérifié. Cette dernière liste protège autant que les deux autres.
:::

## Comme en entretien {#S5}

:::exemple titre="Répondre à voix haute"
« On vous donne un classeur dix minutes avant une réunion. Que faites-vous ? »

--- solution ---

1. **Comment y penser.** D'abord ce qui peut déplacer le plus d'argent.
2. **À voix haute.** « Je recalcule le total par un second chemin et je regarde les valeurs extrêmes. Puis je dis clairement ce que je n'ai pas eu le temps de vérifier. »
:::

:::resume
- Total : un second chemin, sur toute la colonne.
- Formule ou nombre collé : `ESTFORMULE`.
- Unités : `MIN` et `MAX`. Dates : `ESTNUM`.
- Signe selon le type de ligne. Doublon : compter la clé.
- Formule décalée : recalculer la colonne autrement.
- Clé sans correspondance : la compter, ne pas la masquer.
- Analyse : prouvée, contredite ou sans source.
:::

:::references
- [icaew-modelling] couvre : contrôler un classeur, repérer les nombres écrits à la place de formules et le faire relire ; en anglais.
:::
