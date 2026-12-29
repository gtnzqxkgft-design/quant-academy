## Cinq appartements, une droite {#S1}

:::mission ref=K01 kp=INFO-201.C1:droite retour=S2 figure=nuage titre="Cinq appartements, une droite"
Aucune droite ne touche les cinq points.
--- apres ---
On cherche la droite qui passe **au plus près** de tous les points. NumPy la trouve en une ligne.
:::

:::predire ref=K02 kp=INFO-201.C1:droite titre="Prévoir un loyer"
Une constante, plus un prix par m².
--- apres ---
**Écart** = valeur vraie − valeur prévue. Une bonne droite a de petits écarts.
:::

## L'écart à la droite {#S2}

:::predire ref=K04 kp=INFO-201.C1:droite titre="Laquelle est la meilleure ?"
Un gros écart, ou deux moyens ?
--- apres ---
**Moindres carrés** : la droite dont la somme des écarts au carré est la plus petite.
:::

:::estompe ref=K03 kp=INFO-201.C1:droite montrer=0 figure=ecarts titre="Trois loyers face à la droite"
**L'idée** : vrai moins prévu, puis au carré.
--- etape but="Le premier" ---
Prévision : 400 €.
--- etape but="Le deuxième" ---
Prévision : 550 €.
--- etape but="Le total des carrés" ---
Le troisième écart vaut 10 €.
:::

:::piege ref=K05 kp=INFO-201.C1:droite confiance=oui titre="Pourquoi des carrés ?"
Essaie avec +100 et −100.
--- apres ---
Que vaut la somme de deux écarts opposés ? Zéro. Leurs carrés, eux, s'ajoutent.
:::

:::carte ref=K06 kp=INFO-201.C1:droite titre="Mesurer une droite"
Une boucle sur les appartements.
:::

:::manipuler ref=K07 kp=INFO-201.C1:droite modele=fonction famille=trinome a=10 b=-30 c=25 x=0.5 x_min=0 x_max=3 x_pas=0.25 y_min=0 y_max=30 nom_x="pente" nom_y="somme des carrés" sans=racines,delta,sommet,formule titre="Descendre au creux"
Chaque pente donne un total.
:::

:::recap refs=P1,K08/1 kp=INFO-201.C1:droite titre="Vrai moins prévu"
:::

## Le tableau que NumPy attend {#S3}

:::predire ref=K09 kp=INFO-201.C1:matrice titre="Un 1 sur chaque ligne"
Une ligne par appartement.
--- apres ---
**Matrice de design** : une colonne de 1 pour la constante, puis une colonne par variable.
:::

:::estompe ref=K10 kp=INFO-201.C1:matrice montrer=0 figure=design titre="Une ligne fois les coefficients"
**L'idée** : $X c$ calcule toutes les prévisions.
--- etape but="La première ligne" ---
Case par case, puis la somme.
--- etape but="La colonne de 1" ---
Suis le 100.
--- etape but="Et sans elle ?" ---
Il ne reste que la pente.
:::

:::carte ref=K11 kp=INFO-201.C1:matrice titre="Coller deux colonnes"
La première est la même partout.
:::

:::carte ref=K12 kp=INFO-201.C1:matrice titre="Demander la meilleure droite"
NumPy descend au creux pour toi.
:::

:::piege ref=K13 kp=INFO-201.C1:matrice confiance=oui titre="La colonne oubliée"
Le programme tourne quand même.
--- apres ---
Comment savoir qu'il manque la constante ? Regarde la forme du tableau : il doit avoir deux colonnes.
:::

:::recap refs=P2,K15/1 kp=INFO-201.C1:matrice titre="Lire la réponse de NumPy"
:::

## La pente, à la main {#S4}

:::predire ref=K16 kp=INFO-201.C1:pente titre="L'appartement moyen"
Moyen en surface, donc…
--- apres ---
La droite passe par le **point moyen**. Il ne reste qu'à trouver sa pente.
:::

:::estompe ref=K17 kp=INFO-201.C1:pente montrer=0 titre="Trois points, une pente"
**L'idée** : covariance divisée par variance.
--- etape but="Les produits" ---
Moins par moins donne plus.
--- etape but="Les carrés" ---
Les écarts de $x$ : −1, 0, 1.
--- etape but="La pente" ---
La première somme en haut.
:::

:::carte ref=K18 kp=INFO-201.C1:pente titre="Sans lstsq"
Deux sommes et une division.
:::

:::exemple ref=K20/2 kp=INFO-201.C1:pente pourquoi_apres=1 titre="Retrouver la constante"
Moyennes : 60 m² et 900 €. Pente : 13.
--- etape but="La part de la surface" ---
$13 \times 60 = 780$ €.
--- etape but="Le reste" ---
$900 - 780 = 120$ € : la constante.
:::

:::piege ref=K19 kp=INFO-201.C1:pente confiance=oui titre="Dans l'autre sens"
Quels écarts met-on au carré ?
--- apres ---
Peut-on retourner une droite de régression ? Non : elle a été faite pour prévoir $y$.
:::

:::recap refs=P3,K20/1 kp=INFO-201.C1:pente titre="Pente, puis constante"
:::

## Vérifier avant de croire {#S5}

:::predire ref=K21 kp=INFO-201.C1:controle titre="Le quatrième écart"
Les trois autres suffisent.
--- apres ---
Avec une colonne de 1, la **somme des écarts** vaut zéro. C'est ton premier contrôle.
:::

:::estompe ref=K22 kp=INFO-201.C1:controle montrer=0 titre="NumPy a-t-il raison ?"
**L'idée** : deux sommes doivent être nulles.
--- etape but="Le dernier écart" ---
Prévision : 450 €.
--- etape but="La somme" ---
Deux plus, deux moins.
--- etape but="Surface × écart" ---
Ligne par ligne.
:::

:::carte ref=K23 kp=INFO-201.C1:controle titre="Tous les écarts d'un coup"
Le vrai, moins le tableau fois les coefficients.
:::

:::manipuler ref=K26 kp=INFO-201.C1:controle modele=fonction famille=affine m=15 p=100 x=10 x_min=0 x_max=60 x_pas=5 niveau=775 y_min=0 y_max=1000 nom_x="surface (m²)" nom_y="loyer prévu (€)" sans=formule,racines masquer=antecedent titre="Que permet ton budget ?"
Lis la droite dans l'autre sens.
:::

:::classer ref=K25 kp=INFO-201.C1:controle titre="Bug, arrondi, ou trop loin"
Demande-toi ce qui devrait être vrai.
:::

:::piege ref=K24 kp=INFO-201.C1:controle confiance=oui titre="Le loyer d'un château"
La droite, elle, continue.
--- apres ---
Jusqu'où croire une droite ? Jusqu'aux données qui l'ont faite, pas plus loin.
:::

:::recap refs=P4,K27/1 kp=INFO-201.C1:controle titre="Le total revient à zéro"
:::

## Comme un quant {#S6}

:::carte ref=K28 kp=INFO-201.C1:matrice lire=def-design titre="Une régression, cinq étapes"
Qu'est-ce qui doit être prêt avant l'appel ?
:::

:::carte ref=K14 kp=INFO-201.C1:matrice titre="La forme du tableau"
Un réflexe : l'afficher à chaque fois.
:::

:::carte ref=K29 kp=INFO-201.C1:controle titre="Le nuage et sa droite"
L'œil voit ce que les nombres cachent.
:::

:::carte ref=K31 kp=INFO-201.C1:matrice titre="Pourquoi lstsq ?"
Même creux, autre chemin.
:::

:::piege ref=K30 kp=INFO-201.C1:droite confiance=oui titre="La cloison abattue"
D'où viennent tes données ?
--- apres ---
Une pente dit-elle ce qui se passe si tu agis ? Non : elle compare ce que tu as observé.
:::

:::recap refs=K32/1,K32/2 kp=INFO-201.C1:pente titre="Prévoir à partir des moyennes"
:::
