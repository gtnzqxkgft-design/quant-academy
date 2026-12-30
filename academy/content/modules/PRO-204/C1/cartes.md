## Une vis mal serrée {#S1}

:::mission ref=K01 kp=PRO-204.C1:etape retour=S2 titre="Un quart de tour"
Il manque un quart de tour à une vis. Dis un nombre, même au hasard.
--- apres ---
**La vis n'a pas changé. L'endroit où on la découvre, si.** Tu vas retrouver ces montants dans une vraie facture.
:::

:::predire ref=K02 kp=PRO-204.C1:filtre titre="La réunion du lundi"
Trois clients se sont plaints. Le chef a une solution.
--- apres ---
**Un contrôle trouve des défauts. Il n'en empêche aucun.** Tu vas compter ceux qui passent.
:::

## Où le défaut est vu {#S2}

:::estompe ref=K03 kp=PRO-204.C1:etape montrer=0 titre="La facture d'un mois"
**L'idée** : un prix par endroit, puis la somme.
--- etape but="Au poste" ---
Vingt fois un petit montant.
--- etape but="En fin de ligne" ---
Neuf fois un montant plus gros.
--- etape but="Le mois entier" ---
N'oublie pas celui qui est parti.
:::

:::exemple ref=K04/3 kp=PRO-204.C1:etape pourquoi_apres=1 titre="Un sur quarante"
40 défauts. Un seul arrive chez le client, à 1 500 €. Les autres coûtent 2 €.
--- etape but="Au poste" ---
$39 \times 2 = 78$ €.
--- etape but="Chez le client" ---
1 500 €. En tout : 1 578 €.
:::

:::carte ref=K05 kp=PRO-204.C1:etape figure=montants titre="Une étape plus tôt"
Regarde l'écart entre deux cases, pas le montant seul.
:::

:::carte ref=K06 kp=PRO-204.C1:etape titre="Un sur dix mille"
Cela paraît peu. Compte sur une année.
:::

:::piege ref=K07 kp=PRO-204.C1:etape confiance=oui titre="Un, dix, cent"
La phrase est sur une affiche, dans la salle de réunion.
--- apres ---
Combien coûte un défaut **ici** ? Demande le temps du tri, le prix du camion, l'heure d'arrêt. **Trois nombres vrais valent mieux qu'une belle règle.**
:::

:::recap refs=P1,K04/1 kp=PRO-204.C1:etape titre="Un défaut, plusieurs prix"
:::

## Réussir du premier coup {#S3}

:::estompe ref=K08 kp=PRO-204.C1:rendement montrer=0 titre="Cinq fois 98 %"
**L'idée** : chaque étape travaille sur ce qui reste.
--- etape but="Les deux premières" ---
Une perte, puis une perte sur le reste.
--- etape but="Les cinq" ---
Combien de fois multiplies-tu ?
:::

:::exemple ref=K09/3 kp=PRO-204.C1:rendement pourquoi_apres=1 titre="Deux étapes à 80 %"
Deux étapes. Chacune réussit 80 % des pièces.
--- etape but="La première" ---
Sur 100 pièces, 80 passent.
--- etape but="La deuxième" ---
80 % de 80 : 64 pièces. Donc 64 %.
:::

:::carte ref=K10 kp=PRO-204.C1:rendement titre="Tout le monde est content"
Sauf le directeur.
:::

:::carte ref=K11 kp=PRO-204.C1:rendement titre="Pour un million"
Pour cent devient trop gros quand les défauts sont rares.
:::

:::classer ref=K12 kp=PRO-204.C1:rendement titre="Du premier coup ?"
Deux pièces, deux histoires.
:::

:::piege ref=K13 kp=PRO-204.C1:rendement confiance=oui titre="Le tableau du hall"
Le chiffre est écrit en vert, en grand.
--- apres ---
Où sont les pièces en attente ? Qui les reprend, et quand ? **L'atelier caché, c'est celui qui refait.** Il n'apparaît sur aucun tableau tant que personne ne le compte.
:::

:::recap refs=P2,K09/1 kp=PRO-204.C1:rendement titre="Le reste du reste"
:::

## Où placer un contrôle {#S4}

:::estompe ref=K14 kp=PRO-204.C1:controle montrer=0 titre="Contrôler, ou pas ?"
**L'idée** : deux factures, puis l'égalité.
--- etape but="La facture du contrôle" ---
Toutes les pièces y passent.
--- etape but="La facture des défauts" ---
Seulement les mauvaises.
--- etape but="Le point d'équilibre" ---
Compare le prix d'un contrôle à celui d'un défaut.
:::

:::exemple ref=K15/3 kp=PRO-204.C1:controle pourquoi_apres=1 titre="Un euro contre vingt-cinq"
Un contrôle coûte 1 €. Un défaut manqué, 25 €.
--- etape but="Combien de contrôles ?" ---
Un défaut évité en paie 25.
--- etape but="Le taux" ---
Il faut un défaut pour 25 pièces : $1 \div 25 = 4$ %.
:::

:::manipuler ref=K16 kp=PRO-204.C1:controle modele=fonction famille=affine m=400 p=0 niveau=600 x=3 x_min=0 x_max=4 x_pas=0.25 y_min=0 y_max=1600 nom_x="défauts (%)" nom_y="coût sans contrôle (€)" sans=formule,racines masquer=antecedent titre="Le contrôle a augmenté"
La droite monte avec les défauts. Le trait, lui, ne bouge pas.
:::

:::carte ref=K17 kp=PRO-204.C1:controle titre="Un seul contrôle"
La colle sèche en dix secondes.
:::

:::carte ref=K18 kp=PRO-204.C1:controle titre="Le voyage inutile"
La pièce avance. Le travail aussi.
:::

:::piege ref=K19 kp=PRO-204.C1:controle confiance=oui titre="Le meilleur pour le client"
Personne n'ose dire non à une phrase pareille.
--- apres ---
Et si le défaut pouvait **blesser** quelqu'un : un frein, un médicament, un aliment ? **Là, on ne fait pas ce calcul. On contrôle.** L'euro ne décide que pour le reste.
:::

:::recap refs=P3,K15/1 kp=PRO-204.C1:controle titre="Un contrôle a un prix"
:::

## Ce qui passe quand même {#S5}

:::estompe ref=K20 kp=PRO-204.C1:filtre montrer=0 titre="Le bac des rejets"
**L'idée** : suivre séparément les mauvaises et les bonnes.
--- etape but="Les mauvaises" ---
Neuf sur dix sont arrêtées.
--- etape but="Les bonnes" ---
Deux sur cent sont rejetées par erreur.
--- etape but="Le bac" ---
Mélange les deux groupes, puis compare.
:::

:::exemple ref=K21/3 kp=PRO-204.C1:filtre pourquoi_apres=1 titre="Deux filtres à 70 %"
400 défauts, deux contrôles à 70 %.
--- etape but="Après le premier" ---
$400 \times 0{,}3 = 120$ passent.
--- etape but="Après le second" ---
$120 \times 0{,}3 = 36$ passent encore.
:::

:::carte ref=K22 kp=PRO-204.C1:filtre titre="Quelqu'un vérifiera"
Il est 16 h 50. Encore deux cents pièces.
:::

:::carte ref=K23 kp=PRO-204.C1:filtre titre="Le tri du mois"
Même table, même défaut, mêmes mains.
:::

:::carte ref=K24 kp=PRO-204.C1:filtre titre="Le câble à l'envers"
Personne ne le fait exprès.
:::

:::carte ref=K25 kp=PRO-204.C1:filtre titre="Sans rien dire"
Elle a gagné une minute. Peut-être.
:::

:::piege ref=K26 kp=PRO-204.C1:filtre confiance=oui titre="Aucune plainte"
Le graphique des réclamations touche zéro. On applaudit.
--- apres ---
Que fait un client déçu ? Parfois, il écrit. **Parfois, il part, et il ne dit rien.** Compte aussi les retours, les commandes qui baissent, les appels au service.
:::

:::recap refs=P4,K21/2 kp=PRO-204.C1:filtre titre="Trouver n'est pas empêcher"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=PRO-204.C1:etape titre="« Combien coûte un défaut ? »"
On attend une question, avant un nombre.
--- apres ---
Ajoute un exemple : **le même défaut, à deux endroits, à deux prix.**
:::

:::predire ref=K28 kp=PRO-204.C1:controle titre="« On ajoute un contrôle ? »"
Dire oui paraît prudent. Dire non aussi, parfois.
--- apres ---
Donne le seuil : **le prix d'un contrôle, divisé par le prix d'un défaut manqué.**
:::

:::carte ref=K29 kp=PRO-204.C1:rendement titre="« Cinq étapes à 95 % »"
De tête, à peu près.
:::

:::carte ref=K30 kp=PRO-204.C1:filtre titre="« Ils laissent tout passer »"
On te demande un plan, pas un coupable.
:::

:::recap refs=K18/2,K23/2 kp=PRO-204.C1:filtre titre="Avant de partir"
:::
