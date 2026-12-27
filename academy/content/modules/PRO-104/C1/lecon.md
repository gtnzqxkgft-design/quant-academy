## Une ligne, un fait {#S1}

:::presentation
Une directrice te demande si elle peut payer 80 000 € ce soir. Tu as le relevé du mois, et le tableur affiche une belle somme, sans aucune erreur. Elle est fausse de 39 000 €. Ce chapitre apprend à ne plus tomber dans ce piège : dire ce que représente chaque ligne, repérer les nombres que le tableur ne voit pas, remettre les dates à l'endroit, reconnaître un vrai doublon, puis prouver que le résultat est juste. C'est le travail des premiers jours dans une banque, un fonds ou un entrepôt, et c'est là que l'on gagne la confiance des autres.
:::

:::objectifs
- Dire ce que représente une ligne et choisir la clé qui l'identifie.
- Repérer un nombre lu comme du texte, une unité mêlée, un signe oublié.
- Lire une date sans confondre le jour et le mois.
- Séparer un vrai doublon d'une ressemblance.
- Prouver un nettoyage par un décompte et par deux chemins vers le même total.
:::

La lecture et les questions se font sur téléphone. Une carte de la quatrième partie demande un ordinateur et un tableur : Excel, LibreOffice ou Google Sheets. Cadrelune, ses clients et tous les montants sont des exemples fictifs.

:::finance faits="offres_finance_nb_lues,offres_finance_nb_tableur"
Le 23 décembre 2026, nous avons lu 12 offres d'alternance en finance : 9 citaient le tableur. C'est un petit échantillon, choisi et non tiré au hasard. Il ne dit pas ce que demande tout le marché, mais il dit par où commencer.
:::

:::definition id=def-ligne titre="Tableau propre"
Dans un tableau propre, **une ligne représente un seul fait** (une livraison, un paiement, une mesure) et **une colonne contient une seule information**, toujours dans la même unité. Les titres occupent la première ligne, et rien d'autre ne s'y mélange : ni total, ni ligne vide, ni commentaire. La **clé** est la colonne, ou le groupe de colonnes, qui désigne une ligne et une seule.
:::

Les totaux se calculent ailleurs, dans une autre feuille ou à côté du tableau. Un sous-total glissé entre deux ventes est compté comme une vente de plus, car une formule ne lit pas les titres. Une couleur ne vaut pas mieux : `SOMME` lit ce qui est écrit dans une case, pas sa couleur. Pour marquer les factures payées, on ajoute une colonne « payée », avec oui ou non.

:::exemple titre="Trouver la clé d'un tableau de salaires"
Un tableau contient les salaires versés : le nom, le mois, le montant. Quelle est sa clé ?

--- solution ---

1. Une ligne est un salaire versé à une personne, pour un mois.
2. Le nom revient chaque mois. Le mois revient pour chaque salarié. Le montant peut se répéter aussi.
3. Le nom et le mois, ensemble, ne se répètent jamais : c'est la clé.
4. Contrôle : autant de lignes que de paires différentes.
:::

:::exemple titre="Un fichier est-il complet ?"
Un entrepôt a 12 capteurs, qui écrivent chacun une mesure par heure. Le fichier d'une journée a 281 lignes. Que peut-on dire avant de lire une seule température ?

--- solution ---

1. Une ligne est une mesure : un capteur, une heure.
2. On attend $12 \times 24 = 288$ lignes.
3. Il en manque $288 - 281 = 7$ : un capteur s'est tu, ou l'envoi a été coupé.
:::

:::point id=P1 type=nombre reponse="3800" unite="€"
Une colonne contient six ventes, puis un sous-total de ces six ventes, puis quatre autres ventes. La somme de toute la colonne vaut 5 900 € ; le sous-total vaut 2 100 €. Quel est le vrai total des dix ventes ?
:::

## Des nombres qui n'en sont pas {#S2}

:::definition id=def-texte-nombre titre="Nombre lu comme du texte"
Un tableur range à droite ce qu'il lit comme un nombre, à gauche ce qu'il lit comme du **texte**. Réglé en français, il attend une virgule décimale : `12480.60`, `60 euros` ou `152O4,45` (avec une lettre O) restent du texte. `SOMME` (en anglais `SUM`) ignore le texte **sans message d'erreur**.
:::

Le résultat d'une somme est donc toujours : « la somme des cases que le tableur a su lire ». Deux formules disent combien de cases lui échappent. `NBVAL` (`COUNTA`) compte les cases remplies, `NB` (`COUNT`) celles qui contiennent un nombre. La différence est le nombre de textes à convertir.

:::exemple titre="Convertir, puis recompter"
Les cases B2 à B4 contiennent `98,40`, `12480.60` et `75,00`. Comment rendre cette colonne utilisable ?

--- solution ---

1. `=NBVAL(B2:B4)` rend 3 et `=NB(B2:B4)` rend 2 : il y a un intrus.
2. C'est `12480.60`. On remplace le point par une virgule, à la main avec « Rechercher et remplacer », ou avec `=CNUM(SUBSTITUE(B3; "."; ","))` (`VALUE`, `SUBSTITUTE`).
3. `NB` rend maintenant 3. La somme passe de $173{,}40$ à $12\,654$.
:::

Un bouton ne convertit rien. « Aligner à droite » ou « format € » changent l'apparence de la case, pas ce qu'elle contient. Au passage : les formules françaises séparent leurs arguments par des points-virgules, les formules anglaises par des virgules.

Restent l'unité et le signe. L'unité s'écrit une fois, dans le titre de la colonne : « montant (€) », « poids (kg) ». Pour le signe, une règle suffit : ce qui entre est positif, ce qui sort est négatif. Un signe oublié fait plus de dégâts qu'on ne le croit : le montant n'a pas été retiré, et il a été ajouté. L'erreur compte **double**. Un paiement de 350 € saisi sans son signe moins gonfle le solde de 700 €.

Enfin, deux formules attrapent les virgules perdues : `=MIN(…)` et `=MAX(…)`. Si un ticket de péage coûte entre 4 € et 40 €, un maximum de 2 350 est un 23,50 mal saisi.

:::attention
Une valeur impossible se corrige si l'on sait ce qu'elle devait être, et la correction se note. On ne l'efface pas en silence.
:::

:::point id=P2 type=nombre reponse="9130" unite="€"
Une colonne de montants en euros affiche une somme de 7 300 €. Trois cases sont lues comme du texte : `450.00`, `-120 euros` et `1,5 k€`. Quel est le vrai total ?
:::

## Dates et doublons {#S3}

:::definition id=def-date titre="Date sans ambiguïté"
Écrite dans l'ordre **année, mois, jour**, une date n'a qu'une lecture : `2026-01-05` est le 5 janvier 2026 partout dans le monde. Écrite `05/01/2026`, elle désigne le 5 janvier pour un logiciel français et le 1er mai pour un logiciel américain, qui place le mois en premier.
:::

Un tableur français qui reçoit `01/19/2026` ne trouve pas de dix-neuvième mois : la case reste du texte, et cela se voit. S'il reçoit `05/01/2026`, venu du même fichier, il lit le 5 janvier sans rien dire. Les erreurs de date les plus graves sont celles qui ont l'air normales. Deux contrôles suffisent : chercher un nombre plus grand que 12, qui trahit l'ordre choisi ; regarder la plus petite et la plus grande date, qui doivent tomber dans la période du fichier.

Pour un tableur, une date est un nombre de jours habillé en date. On peut donc soustraire deux dates : du 12 janvier au 3 mars 2026, `=C2-B2` rend 50.

:::definition id=def-doublon titre="Doublon"
Un **doublon** est une ligne dont la clé existe déjà dans le tableau. Deux lignes qui se ressemblent sans avoir la même clé ne sont pas des doublons.
:::

`=NB.SI(C:C; C2)` (`COUNTIF`) compte combien de fois la référence de la ligne 2 apparaît dans la colonne C. Recopiée vers le bas, elle marque chaque ligne : 1 pour une ligne unique, 2 ou plus pour une répétition.

:::exemple titre="Deux fois 1 860 €"
Le 6 janvier, un client fait deux virements de 1 860 €, l'un sous la référence A-17, l'autre A-18. Le 12 janvier, une ligne de 9 675,20 € apparaît deux fois sous la même référence. Que supprimer ?

--- solution ---

1. Une ligne est une opération ; sa clé est la référence.
2. A-17 et A-18 sont deux opérations : le client a payé deux factures. On garde les deux.
3. La ligne du 12 janvier répète la même référence, la même date et le même montant : une seule des deux reste.
4. Si la référence était la même mais les montants différents, on ne choisirait pas au hasard : on demanderait à la source.
:::

:::point id=P3 type=nombre reponse="18" unite="jours"
Un fichier écrit le mois en premier. Un virement y porte la date `03/02/2026`. Combien de jours séparent le 12 février 2026 de ce virement ?
:::

## Nettoyer, puis prouver {#S4}

Un nettoyage sans preuve ne vaut pas mieux que le désordre de départ. Avant de toucher quoi que ce soit : copier la feuille, compter les lignes, noter la somme affichée. L'original ne bouge plus. Chaque ligne retirée part dans une feuille « retirées », chaque correction est notée.

:::propriete id=prop-deux-chemins titre="Deux chemins vers le même solde"
Si chaque opération est écrite une seule fois, avec son signe, alors
$$\text{fin} = \text{départ} + \text{entrées} - \text{sorties}.$$
De plus, le nombre de lignes gardées est égal au nombre de lignes reçues moins le nombre de lignes retirées.
:::

:::demonstration de=prop-deux-chemins
Notons $d$ le solde de départ et $x_1, x_2, \ldots, x_n$ les opérations, positives ou négatives. En les appliquant l'une après l'autre, le solde de fin vaut $d + x_1 + x_2 + \cdots + x_n$. Changer l'ordre d'une addition ne change pas son résultat : on regroupe d'un côté les opérations positives, dont la somme est le total des entrées $E$, de l'autre les négatives, dont la somme est $-S$, où $S$ est le total des sorties. Le solde vaut donc $d + E - S$. Pour le décompte : chaque ligne reçue est soit gardée, soit retirée, jamais les deux.
:::

Les deux chemins n'utilisent pas les mêmes cases. S'ils divergent, une ligne ment. S'ils concordent, c'est un bon signe, pas une preuve complète : deux erreurs peuvent se compenser, et trier une seule colonne mélange les clients sans changer le total. On ajoute donc un troisième contrôle : relire quelques lignes au hasard contre l'original.

:::exemple titre="Un petit relevé, du début à la fin"
Quatre lignes : A1 : `900,00` ; A2 : `-250,00` ; A2 : `-250,00` ; A3 : `400.50`. Le compte partait de zéro.

--- solution ---

1. **Compter.** Quatre lignes ; `SOMME` affiche 400 €.
2. **Convertir.** A3 devient un nombre : la somme passe à 800,50 €.
3. **Retirer.** La seconde ligne A2 est un doublon. Retirer une dépense comptée en trop fait monter la somme : 1 050,50 €. Il reste trois lignes.
4. **Prouver.** Entrées : $900 + 400{,}50 = 1\,300{,}50$. Sorties : $250$. Solde : $1\,300{,}50 - 250 = 1\,050{,}50$ €. Les deux chemins se rejoignent.
:::

La même preuve s'écrit en quelques lignes de Python, sur les opérations déjà corrigées.

:::python
```python
depart = 0
operations = [('A1', 900.00), ('A2', -250.00), ('A3', 400.50)]

entrees = 0
sorties = 0
for reference, montant in operations:
    if montant > 0:
        entrees = entrees + montant
    else:
        sorties = sorties - montant

print('lignes', len(operations))
print('entrées', entrees, 'sorties', sorties)
print('solde', depart + entrees - sorties)
```

```sortie
lignes 3
entrées 1300.5 sorties 250.0
solde 1050.5
```
:::

:::attention
Un fichier nettoyé par une intelligence artificielle se contrôle comme un travail non signé. Première question : combien de lignes ai-je données, combien annonce-t-elle avoir retirées, combien en rend-elle ?
:::

Le modèle de carnet de marché fourni avec ce chapitre applique la même règle à ta culture économique : une ligne est une semaine, avec cinq prix, un fait daté, un avis et un risque. On ne réécrit jamais une ligne passée. Ce carnet sert à apprendre à suivre les marchés et à voir ses erreurs ; il ne sert pas à décider d'un achat.

:::point id=P4 type=nombre reponse="22250" unite="€"
Un compte commence le mois à 3 200 € et le finit à −450 €. Les entrées du mois font 18 600 €. Combien d'argent est sorti ?
:::

## Comme en entretien {#S5}

On ne te demandera pas de réciter une formule. On te montrera un écart et on regardera comment tu cherches.

:::exemple titre="L'écart qui parle"
Le total de tes mouvements dépasse celui de la banque de 640 €. Toutes les lignes y sont, et une seule erreur s'est glissée : un signe moins oublié. Que cherches-tu ?

--- solution ---

1. **Comment y penser.** Un montant ajouté au lieu d'être retiré crée un écart de deux fois ce montant.
2. On cherche donc une dépense de $640 \div 2 = 320$ €.
3. **À voix haute.** « Un signe oublié compte double. Je divise l'écart par deux et je cherche ce montant dans les dépenses. »
:::

:::exemple titre="Deux chiffres échangés"
Tu as tapé 5 400 au lieu de 4 500. Pourquoi l'écart, 900, est-il divisible par 9 ?

--- solution ---

1. **Comment y penser.** Échanger deux chiffres voisins $a$ et $b$ remplace $10a + b$ par $10b + a$, à un facteur 10, 100 ou 1 000 près.
2. L'écart vaut $(10b + a) - (10a + b) = 9(b - a)$ : c'est toujours un multiple de 9.
3. **À voix haute.** « Mon écart est divisible par neuf, je soupçonne donc une inversion de chiffres avant de chercher autre chose. »
:::

:::resume
- Une ligne, un fait ; une colonne, une information, une unité. La clé désigne une ligne et une seule. Aucun total au milieu des données.
- `SOMME` ignore le texte sans prévenir : comparer `NBVAL` et `NB`, regarder le minimum et le maximum.
- Ce qui entre est positif, ce qui sort est négatif. Un signe oublié compte double.
- Année, mois, jour : une seule lecture. Un tableur français lit `05/01` comme le 5 janvier, même si le fichier voulait dire le 1er mai.
- Un doublon répète une clé, pas seulement un montant. Dans le doute, on demande.
- Copier l'original, compter, corriger, retirer, prouver : solde de fin $=$ départ $+$ entrées $-$ sorties, et lignes gardées $=$ lignes reçues $-$ lignes retirées.
:::

:::references
- [icaew-modelling] couvre : garder les données d'origine, ne rien cacher, contrôler et documenter un classeur que quelqu'un d'autre reprendra ; en anglais.
:::
