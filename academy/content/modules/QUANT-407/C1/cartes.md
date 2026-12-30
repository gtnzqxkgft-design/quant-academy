## Un seul examen {#S1}

:::mission ref=K01 kp=QUANT-407.C1:plis retour=S2 titre="Un seul examen"
La note est belle. Le chef demande déjà quand on commence.
--- apres ---
**On teste sur plusieurs périodes, et on les sépare vraiment.** Des plis qui suivent le temps, un vide avant, un vide plus large après, et des notes que l'on lit une par une.
:::

:::predire ref=K02 kp=QUANT-407.C1:purge titre="Lundi et mardi"
Deux lignes voisines, dans le même tableau.
--- apres ---
**Deux jours voisins ont presque la même réponse.** Un tirage au hasard en met un de chaque côté, et la note devient un mensonge.
:::

## Tester plusieurs fois {#S2}

:::exemple ref=K03/3 kp=QUANT-407.C1:plis pourquoi_apres=1 titre="Avant le sixième test"
400 jours pour démarrer, puis des tests de 50 jours.
--- etape but="Les tests passés" ---
Avant le sixième, cinq sont finis : $5 \times 50 = 250$ jours.
--- etape but="L'apprentissage" ---
$400 + 250 = 650$ jours. Chaque test, une fois passé, devient de la matière pour le suivant.
:::

:::carte ref=K04 kp=QUANT-407.C1:plis figure=fenetres titre="Deux façons d'avancer"
Clair pour apprendre, foncé pour tester.
:::

:::estompe ref=K05 kp=QUANT-407.C1:plis montrer=2 titre="Découper le temps"
**L'idée** : on pose un test, on avance de sa longueur, on recommence.
--- etape but="Le départ" ---
Juste après le premier apprentissage.
--- etape but="L'avance" ---
De la longueur d'un test.
--- etape but="L'arrêt" ---
Quand n'y a-t-il plus la place ?
:::

:::carte ref=K07 kp=QUANT-407.C1:plis titre="Chacun son tour"
Même le premier bloc passe l'examen.
:::

:::classer ref=K06 kp=QUANT-407.C1:plis titre="Quelle découpe ?"
Elle dépend de ta question.
:::

:::piege ref=K08 kp=QUANT-407.C1:plis confiance=oui titre="« C'est de la triche ! »"
Il montre le calendrier, un peu triomphant.
--- apres ---
Comment faire les deux ? **Les blocs pour choisir le modèle, la fenêtre qui avance pour annoncer.** Et l'on dit toujours laquelle des deux a donné le chiffre.
:::

:::recap refs=P1,K03/1 kp=QUANT-407.C1:plis titre="Les plis"
:::

## Vider avant le test {#S3}

:::exemple ref=K09/3 kp=QUANT-407.C1:purge pourquoi_apres=1 titre="Huit jours d'écart"
Horizon de 10 jours. Deux jours séparés de 8 jours.
--- etape but="Le premier" ---
Sa réponse couvre les jours 1 à 10.
--- etape but="Le second" ---
La sienne couvre les jours 9 à 18. En commun : le 9 et le 10, soit $10 - 8 = 2$ jours. Peu, mais pas rien.
:::

:::carte ref=K10 kp=QUANT-407.C1:purge titre="Avant le 1er juin"
Trois dates, une seule gêne.
:::

:::estompe ref=K11 kp=QUANT-407.C1:purge montrer=2 titre="Des deux côtés"
**L'idée** : un jour est gardé si sa réponse et celles du test ne se touchent pas.
--- etape but="Le parcours" ---
On regarde chaque jour.
--- etape but="Le tri" ---
On ne garde que ceux qui passent la condition.
--- etape but="La condition" ---
À gauche, puis à droite du test.
:::

:::manipuler modele=fonction famille=affine ref=K13 kp=QUANT-407.C1:purge m=-2 p=1000 x=0 x_min=0 x_max=120 x_pas=10 y_min=700 y_max=1000 niveau=880 nom_x="horizon, en jours" nom_y="jours restants" sans=formule,racines masquer=antecedent titre="Le prix de l'horizon"
Allonge l'horizon. Quand ne reste-t-il que 880 jours ?
--- apres ---
**Chaque jour d'horizon en coûte deux.** Une prévision à long terme se paie deux fois : moins de jours pour apprendre, et moins de périodes pour juger.
:::

:::carte ref=K12 kp=QUANT-407.C1:purge titre="Compter les vides"
Attention aux deux bouts.
:::

:::piege ref=K14 kp=QUANT-407.C1:purge confiance=oui titre="« 20 jours sur 1 000 »"
Le calcul est juste. Deux pour cent.
--- apres ---
Quels modèles en profitent le plus ? **Les plus souples** : voisins les plus proches, arbres profonds, grands réseaux. Une droite, elle, ne peut presque rien recopier.
:::

:::recap refs=P2,K09/1 kp=QUANT-407.C1:purge titre="La purge"
:::

## Vider après le test {#S4}

:::exemple ref=K15/3 kp=QUANT-407.C1:apres pourquoi_apres=1 titre="Reprendre au bon moment"
Test fini au jour 300, horizon de 60 jours, embargo de 20 jours.
--- etape but="Les réponses du test" ---
Elles se lisent jusqu'au jour $300 + 60 = 360$.
--- etape but="L'attente" ---
Vingt jours de plus : 380. On recommence à apprendre au jour 381.
:::

:::carte ref=K16 kp=QUANT-407.C1:apres titre="Encore un peu"
Les réponses du test sont toutes lues. On attend quand même.
:::

:::carte ref=K18 kp=QUANT-407.C1:apres figure=vides titre="Deux vides inégaux"
Mesure-les du regard.
:::

:::carte ref=K17 kp=QUANT-407.C1:apres titre="Que reste-t-il ?"
Deux morceaux de temps, à mettre bout à bout.
:::

:::carte ref=K19 kp=QUANT-407.C1:apres titre="Le prix de l'honnêteté"
Des jours payés, téléchargés, nettoyés. Et jetés.
:::

:::piege ref=K20 kp=QUANT-407.C1:apres confiance=oui titre="« Tout est propre »"
Vingt jours, comme l'horizon. La logique semble bonne.
--- apres ---
Et si une colonne se souvient d'une année entière ? **On la raccourcit, ou l'on garde seulement l'apprentissage d'avant.** Une fenêtre qui avance n'a jamais besoin d'embargo : elle n'apprend pas après le test.
:::

:::recap refs=P3,K15/1 kp=QUANT-407.C1:apres titre="L'embargo"
:::

## Lire les notes {#S5}

:::exemple ref=K21/3 kp=QUANT-407.C1:lire pourquoi_apres=1 titre="0,02, avec seize plis"
Moyenne de 0,02. D'un pli à l'autre, l'écart type est de 0,08.
--- etape but="La marge" ---
$0{,}08 / \sqrt{16} = 0{,}02$.
--- etape but="La comparaison" ---
$0{,}02 / 0{,}02 = 1$ marge. C'est ce que donnerait souvent le hasard. Et la marge est optimiste : deux plis voisins se ressemblent un peu.
:::

:::carte ref=K22 kp=QUANT-407.C1:lire titre="Même moyenne"
Deux modèles, dix notes.
:::

:::classer ref=K23 kp=QUANT-407.C1:lire titre="Trois histoires"
Lis de gauche à droite, comme le temps.
:::

:::carte ref=K24 kp=QUANT-407.C1:lire titre="Presque aussi bon"
Le meilleur est aussi le plus compliqué. Vaut-il le prix ?
:::

:::carte ref=K25 kp=QUANT-407.C1:lire titre="Le meilleur des quarante"
Il est premier. Il fallait bien qu'il y en ait un.
:::

:::piege ref=K26 kp=QUANT-407.C1:lire confiance=oui titre="« Dix fois plus de preuves »"
Un seul nombre à changer dans le programme.
--- apres ---
Alors, combien de plis ? **Assez pour voir plusieurs climats de marché, et assez longs pour que chaque note ait un sens.** Cinq à dix suffisent presque toujours.
:::

:::recap refs=P4,K21/1 kp=QUANT-407.C1:lire titre="Les notes"
:::

## Comme un quant {#S6}

:::predire ref=K27 kp=QUANT-407.C1:plis titre="« Au hasard, comme dans les cours ? »"
La question a l'air naïve. Elle ne l'est pas.
--- apres ---
Donne l'exemple de **lundi et mardi** : tout le monde comprend en dix secondes, même un recruteur qui n'a jamais programmé.
:::

:::predire ref=K30 kp=QUANT-407.C1:lire titre="« Et alors ? »"
Il a vu passer beaucoup de moyennes.
--- apres ---
Prépare **un graphique avec une barre par pli**, dans l'ordre du temps. C'est la première chose qu'un professionnel te demandera.
:::

:::carte ref=K28 kp=QUANT-407.C1:purge titre="« Trois mois »"
Un horizon confortable. En apparence.
:::

:::carte ref=K29 kp=QUANT-407.C1:apres titre="« Et l'embargo ? »"
Un mot que peu de candidats connaissent.
:::

:::recap refs=K03/2,K15/2 kp=QUANT-407.C1:plis titre="Avant de partir"
:::
