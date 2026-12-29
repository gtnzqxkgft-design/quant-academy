## La pièce sans fenêtre {#S1}

:::mission ref=K01 kp=PROB-402.C5:cache retour=S6 titre="Quel temps fait-il ?"
Tu ne vois que ton collègue.
--- apres ---
Un marché aussi a son temps qu'on ne voit pas. On le devine à partir des rendements, sans jamais en être certain.
:::

:::predire ref=K02 kp=PROB-402.C5:cache titre="Un jour tranquille"
Compte aussi les jours tranquilles d'un marché agité.
--- apres ---
Un indice ne donne pas l'état : il change ses chances.
:::

## Ce qu'on voit, ce qu'on devine {#S2}

:::classer ref=K03 kp=PROB-402.C5:cache titre="Trois natures"
Est-ce affiché dans tes données ?
:::

:::carte ref=K04 kp=PROB-402.C5:cache figure=modele lire=def-hmm titre="Deux étages"
En haut, le régime. En bas, ce que tu vois.
:::

:::piege ref=K06 kp=PROB-402.C5:cache confiance=oui titre="Le lien invisible"
Passe par l'étage du haut.
--- apres ---
Par où passe la mémoire ? Par le régime. Il dure plusieurs jours, et groupe ainsi les grosses variations.
:::

:::recap refs=P1,K05/1 kp=PROB-402.C5:cache titre="Deux probabilités totales"
:::

## Quelle courbe explique ce jour ? {#S3}

:::predire ref=K07 kp=PROB-402.C5:emission figure=cloches titre="Un jour à −6 %"
Compare les hauteurs, très à gauche.
--- apres ---
La hauteur d'une courbe en ce point est la **vraisemblance** du régime.
:::

:::estompe ref=K09 kp=PROB-402.C5:emission montrer=0 titre="Énorme, ou banal ?"
**L'idée** : mesure le même jour avec deux règles.
--- etape but="Règle calme" ---
Divise par 1 %.
--- etape but="Règle agitée" ---
Divise par 3 %.
--- etape but="Comparer" ---
Lequel est courant ?
:::

:::carte ref=K19 kp=PROB-402.C5:emission figure=cloches titre="Hausse, ou baisse ?"
Regarde la symétrie des courbes.
:::

:::piege ref=K10 kp=PROB-402.C5:emission confiance=oui titre="Plus haut que 1"
Que mesure la surface sous la courbe ?
--- apres ---
Est-ce une probabilité ? Non, une densité. Sa hauteur sert à comparer deux régimes, rien de plus.
:::

:::recap refs=P2,K11/1 kp=PROB-402.C5:emission titre="Deux rapports de hauteurs"
:::

## Le filtre {#S4}

:::predire ref=K12 kp=PROB-402.C5:filtre titre="Un indice, une nouvelle opinion"
Imagine 100 cas.
--- apres ---
C'est la règle de Bayes : un poids par régime, puis une part du total.
:::

:::manipuler ref=K17 kp=PROB-402.C5:filtre modele=fonction famille=affine m=0.4 p=10 x=0 x_min=0 x_max=100 x_pas=10 niveau=30 y_min=0 y_max=60 nom_x="agité hier" nom_y="agité, prévu" unite_x=% unite_y=% sans=formule,racines masquer=antecedent titre="Ce que fait une nuit"
Avance de 10 en 10.
:::

:::estompe ref=K13 kp=PROB-402.C5:filtre montrer=0 titre="Une journée complète"
**L'idée** : la nuit d'abord, l'indice ensuite.
--- etape but="Prédire" ---
Rester agité, ou le devenir.
--- etape but="Peser" ---
La prévision fois la vraisemblance.
--- etape but="Partager" ---
Un poids sur le total des poids.
:::

:::carte ref=K14 kp=PROB-402.C5:filtre lire=met-filtre titre="Le filtre en cinq lignes"
Transforme deux poids en une probabilité.
:::

:::carte ref=K15 kp=PROB-402.C5:filtre titre="La journée, dans l'ordre"
Que se passe-t-il pendant la nuit ?
:::

:::piege ref=K18 kp=PROB-402.C5:filtre confiance=oui titre="Un seul indice"
D'où pars-tu ?
--- apres ---
Un indice efface-t-il tout le passé ? Non. Il déplace la probabilité à partir de là où elle était.
:::

:::recap refs=P3,K16/1 kp=PROB-402.C5:filtre titre="Deux corrections"
:::

## S'en servir honnêtement {#S5}

:::predire ref=K20 kp=PROB-402.C5:usage titre="Les données de demain"
Que sais-tu vraiment ce soir ?
--- apres ---
Un modèle honnête n'utilise que le passé.
:::

:::classer ref=K21 kp=PROB-402.C5:usage titre="Filtrer, lisser, prédire"
Compare la date cherchée et la dernière donnée.
:::

:::exemple ref=K23/1 kp=PROB-402.C5:usage pourquoi_apres=1 titre="Prédire demain"
Ce soir : 20 % d'être agité. Rester agité : 0,5. Le devenir : 0,2.
--- etape but="Rester agité" ---
$0{,}2 \times 0{,}5 = 0{,}1$.
--- etape but="Le devenir" ---
$0{,}8 \times 0{,}2 = 0{,}16$.
--- etape but="Additionner" ---
$0{,}26$ : la probabilité monte, même sans mauvaise nouvelle.
:::

:::piege ref=K22 kp=PROB-402.C5:usage confiance=oui titre="Un test trop beau"
Avec quelles données as-tu classé chaque jour ?
--- apres ---
Connaissais-tu avril en mars ? Non. Un régime lissé fait entrer le futur dans le test.
:::

:::carte ref=K27/1 kp=PROB-402.C5:usage titre="Combien de réglages ?"
Compte la matrice, puis les cloches.
:::

:::recap refs=P4,K24/1 kp=PROB-402.C5:usage titre="Prévoir, puis agir"
:::

## Comme un quant {#S6}

:::carte ref=K28 kp=PROB-402.C5:filtre titre="Le lendemain, plus rien ne bouge"
Une journée entière, sans aide.
:::

:::carte ref=K29/1 kp=PROB-402.C5:emission titre="Des indices qui s'accumulent"
Des jours indépendants, un même régime.
:::

:::carte ref=K25 kp=PROB-402.C5:usage titre="Deux régimes, ou cinq ?"
Plus de réglages, est-ce toujours mieux ?
:::

:::carte ref=K26 kp=PROB-402.C5:usage titre="Les noms qui s'échangent"
Compare les deux modèles, pas leurs numéros.
:::

:::carte ref=K30 kp=PROB-402.C5:filtre titre="Dix mille jours"
Pense à ce que l'ordinateur sait écrire.
:::

:::recap refs=K16/2,K16/3 kp=PROB-402.C5:filtre titre="Deux dernières corrections"
:::
