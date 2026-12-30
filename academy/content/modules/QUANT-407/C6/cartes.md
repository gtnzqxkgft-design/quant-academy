## Deux rapports {#S1}

:::mission ref=K01 kp=QUANT-407.C6:plan retour=S2 titre="Deux rapports"
Même papier, même couverture. Un seul des deux mérite ton argent.
--- apres ---
**La confiance se gagne avant le calcul.** On écrit la question et le seuil, on note tous ses essais, on déclare leur nombre, et l'on rend un rapport que quelqu'un d'autre peut vérifier.
:::

:::predire ref=K02 kp=QUANT-407.C6:journal titre="« Sharpe 1,4 !! »"
Deux points d'exclamation. Aucune autre information.
--- apres ---
**Une note utile permet de tout refaire.** Données, réglages, version : trois informations, dix secondes, et six mois de tranquillité.
:::

## Écrire avant {#S2}

:::exemple ref=K03/3 kp=QUANT-407.C6:plan pourquoi_apres=1 titre="Une étude perdue d'avance"
Tu espères un vrai Sharpe de 0,3, avec 16 ans de données.
--- etape but="Le calcul" ---
$0{,}3 \times \sqrt{16} = 1{,}2$ marge.
--- etape but="La décision" ---
Pour conclure, il en faut 2. Même si l'idée est bonne, tu ne le verras sans doute pas. Change la question, ou trouve plus de données.
:::

:::carte ref=K04 kp=QUANT-407.C6:plan titre="Une phrase que l'on peut perdre"
Une bonne phrase prend un risque.
:::

:::carte ref=K05 kp=QUANT-407.C6:plan titre="Dans quel ordre ?"
Cinq étapes. Une frontière au milieu.
:::

:::carte ref=K06 kp=QUANT-407.C6:plan titre="Juste à la hauteur du seuil"
L'idée est bonne. Est-ce assez ?
:::

:::carte ref=K08 kp=QUANT-407.C6:plan titre="Le plan doit changer"
La vie d'une étude n'est jamais droite.
:::

:::piege ref=K07 kp=QUANT-407.C6:plan confiance=oui titre="« J'écrirai le plan après »"
Il veut d'abord faire un petit tour dans les données.
--- apres ---
Que doit contenir un plan ? **Cinq lignes suffisent** : la question, les données, la mesure, le seuil, et ce que tu feras dans chaque cas. Une page de plus, et personne ne le relira.
:::

:::recap refs=P1,K03/1 kp=QUANT-407.C6:plan titre="Le plan"
:::

## Tout noter {#S3}

:::exemple ref=K09/3 kp=QUANT-407.C6:journal pourquoi_apres=1 titre="120 lignes, 80 essais"
30 relances de la même combinaison, 10 arrêts sans résultat.
--- etape but="Retirer les relances" ---
$120 - 30 = 90$.
--- etape but="Retirer les arrêts sans résultat" ---
$90 - 10 = 80$ essais. Les 120 lignes restent dans le journal : c'est ce qui rend ton compte vérifiable.
:::

:::classer ref=K10 kp=QUANT-407.C6:journal titre="Je note, ou pas ?"
Trois petits moments de la journée.
:::

:::carte ref=K12 kp=QUANT-407.C6:journal figure=journal titre="La page d'un collègue"
Elle est propre. Presque trop.
:::

:::estompe ref=K11 kp=QUANT-407.C6:journal montrer=2 titre="Une ligne de plus"
**L'idée** : un journal grandit, il ne change pas.
--- etape but="Le numéro" ---
Il suit le précédent.
--- etape but="La ligne" ---
Un numéro et un essai.
--- etape but="Le nouveau journal" ---
Que deviennent les anciennes lignes ?
:::

:::carte ref=K13 kp=QUANT-407.C6:journal titre="Chercher les trous"
Un petit programme, sans aucune politesse.
:::

:::piege ref=K14 kp=QUANT-407.C6:journal confiance=oui titre="« J'ai déjà Git »"
Trois cents versions, bien rangées.
--- apres ---
Comment relier les deux ? **Écris le numéro de version de Git sur chaque ligne du journal.** Tu sauras quel programme a produit quel résultat.
:::

:::recap refs=P2,K09/1 kp=QUANT-407.C6:journal titre="Le journal"
:::

## Déclarer ses essais {#S4}

:::exemple ref=K15/3 kp=QUANT-407.C6:nombre pourquoi_apres=1 titre="Une p-valeur de 0,05 %"
60 lignes au journal, dont 10 relances.
--- etape but="Le nombre d'essais" ---
$60 - 10 = 50$.
--- etape but="La p-valeur corrigée" ---
$0{,}05 \times 50 = 2{,}5$ %. Celle-ci tient encore. Sans le journal, personne ne pourrait le vérifier, pas même toi.
:::

:::estompe ref=K16 kp=QUANT-407.C6:nombre montrer=0 titre="Prévus, puis ajoutés"
**L'idée** : un essai annoncé d'avance ne paie pas pour ceux qui viennent ensuite.
--- etape but="L'essai prévu" ---
Combien étaient annoncés ?
--- etape but="L'essai ajouté" ---
Parmi combien a-t-il été repéré ?
--- etape but="La preuve" ---
Compare les deux nombres corrigés.
:::

:::manipuler modele=fonction famille=affine ref=K18 kp=QUANT-407.C6:nombre m=0.05 p=0 x=0 x_min=0 x_max=100 x_pas=5 y_min=0 y_max=5 niveau=2 nom_x="essais inutiles" nom_y="faux succès attendus" sans=formule,racines masquer=antecedent titre="La machine à faux succès"
Ajoute des essais. Quand attends-tu deux faux succès ?
--- apres ---
**Un seuil de 5 % n'est pas une protection : c'est un débit.** Plus tu essaies, plus il laisse passer de faux succès, régulièrement.
:::

:::carte ref=K17 kp=QUANT-407.C6:nombre titre="Le journal calcule tout seul"
Il connaît le nombre d'essais. Il n'a aucune raison de tricher.
:::

:::carte ref=K19 kp=QUANT-407.C6:nombre titre="« J'arrête dès que c'est bon »"
Une seule stratégie. Trente-six regards.
:::

:::piege ref=K20 kp=QUANT-407.C6:nombre confiance=oui titre="« Il y avait des erreurs de code »"
Huit essais retirés, avec une bonne raison pour chacun.
--- apres ---
Comment éviter ce tri ? **Relis le programme avant de lire le résultat.** Et si tu trouves une erreur, relance tous les essais, les bons comme les mauvais.
:::

:::recap refs=P3,K15/1 kp=QUANT-407.C6:nombre titre="Le nombre d'essais"
:::

## Rendre un rapport {#S5}

:::exemple ref=K21/3 kp=QUANT-407.C6:rapport pourquoi_apres=1 titre="40 succès sur 200"
200 essais au seuil de 5 %, 40 succès.
--- etape but="Les faux succès attendus" ---
$200 \times 0{,}05 = 10$.
--- etape but="Leur part" ---
$10 / 40 = 25$ %. Un succès sur quatre serait de la chance. Lesquels ? On ne le sait pas : il faut des données neuves pour le dire.
:::

:::carte ref=K23 kp=QUANT-407.C6:rapport titre="Le plan d'un rapport"
Cinq parties. Le résultat n'est pas la première.
:::

:::classer ref=K22 kp=QUANT-407.C6:rapport titre="Trois phrases à relire"
Honnête, incomplète, ou fausse.
:::

:::carte ref=K24 kp=QUANT-407.C6:rapport titre="Les promesses oubliées"
Le plan d'un côté, le rapport de l'autre.
:::

:::carte ref=K25 kp=QUANT-407.C6:rapport titre="Le jour du seuil"
La décision est déjà prise. Il reste à l'accepter.
:::

:::piege ref=K26 kp=QUANT-407.C6:rapport confiance=oui titre="« Ça n'intéresse personne »"
Trois mois de travail, un résultat nul, et une corbeille.
--- apres ---
Que faut-il écrire, en quelques lignes ? **L'idée, la mesure, le résultat, et ce qui te ferait la reprendre.** Une page d'échecs bien tenue vaut de l'or dans une équipe.
:::

:::recap refs=P4,K21/1 kp=QUANT-407.C6:rapport titre="Le rapport"
:::

## Comme un quant {#S6}

:::predire ref=K28 kp=QUANT-407.C6:journal titre="« Montrez-moi votre journal »"
Peu de candidats en ont un. Tu ouvres ton ordinateur.
--- apres ---
Commence **aujourd'hui**, même pour un petit projet d'école. Un vrai journal de deux mois rassure plus qu'un beau graphique : il montre comment tu travailles.
:::

:::predire ref=K30 kp=QUANT-407.C6:rapport titre="« Une idée qui n'a pas marché »"
Il sourit. La question est plus sérieuse qu'elle n'en a l'air.
--- apres ---
Prépare **une histoire courte** : ce que tu attendais, ce que tu as mesuré, ce que tu avais écrit d'avance, ce que tu as fait. Quatre phrases.
:::

:::carte ref=K27 kp=QUANT-407.C6:plan titre="« Pourquoi un plan ? »"
Il est pressé. Toi, tu as une réponse.
:::

:::carte ref=K29 kp=QUANT-407.C6:nombre titre="« C'est solide ? »"
0,3 %. Le chiffre brille.
:::

:::recap refs=K09/2,K15/2 kp=QUANT-407.C6:journal titre="Avant de partir"
:::
