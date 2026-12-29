## Deux courbes qui montent {#S1}

:::mission ref=K01 kp=QUANT-404.C2:trompeuse retour=S6 figure=courbes titre="Une action et des cafés"
Une corrélation de 0,95 : que prouve-t-elle ?
--- apres ---
Deux séries qui errent se ressemblent très souvent par hasard. Un vrai lien se voit dans l'**écart** entre elles : il revient.
:::

:::predire ref=K02/1 kp=QUANT-404.C2:tri titre="Mille paires au hasard"
Aucune n'est liée. Combien vont te tromper ?
--- apres ---
Chercher des paires, c'est faire des milliers de tests. Le hasard en fournit toujours quelques-unes de très belles.
:::

## L'écart revient-il ? {#S2}

:::predire ref=K03 kp=QUANT-404.C2:racine titre="Un écart de 10"
Une marche au hasard n'a pas de mémoire de sa moyenne.
--- apres ---
Toute la question du chapitre : ce retour est-il réel, ou une illusion ?
:::

:::estompe ref=K04 kp=QUANT-404.C2:racine montrer=0 titre="Le test, sans boîte noire"
**L'idée** : si l'écart revient, un niveau élevé annonce une baisse.
--- etape but="Prévoir" ---
Coefficient fois niveau.
--- etape but="Mesurer la preuve" ---
Coefficient divisé par son erreur type.
--- etape but="Décider" ---
Compare au seuil spécial.
:::

:::carte ref=K05 kp=QUANT-404.C2:racine titre="Le coefficient de retour en Python"
Le changement du jour, contre le niveau de la veille.
:::

:::carte ref=K06 kp=QUANT-404.C2:racine lire=met-df titre="Un seuil à part"
Que donne une vraie marche au hasard ?
:::

:::piege ref=K07 kp=QUANT-404.C2:racine confiance=oui titre="Le test n'a rien trouvé"
Absence de preuve…
--- apres ---
Combien de retours complets as-tu observés ? Si l'écart met un an à revenir, trois ans de données ne suffisent pas pour le voir.
:::

:::recap refs=P1,K08/1 kp=QUANT-404.C2:racine titre="Deux statistiques"
:::

## La fausse ressemblance {#S3}

:::predire ref=K09 kp=QUANT-404.C2:trompeuse titre="Deux ordinateurs, deux hasards"
Aucun lien, par construction.
--- apres ---
C'est la **régression fallacieuse**. Le test habituel d'un coefficient n'est pas fait pour des séries qui errent.
:::

:::classer ref=K10 kp=QUANT-404.C2:trompeuse titre="Niveaux, variations, écart"
Trois façons de comparer deux séries errantes.
:::

:::carte ref=K11 kp=QUANT-404.C2:trompeuse titre="Comparer les variations"
Une ligne de NumPy pour effacer les tendances.
:::

:::carte ref=K12 kp=QUANT-404.C2:trompeuse lire=def-fallacieuse titre="Un R² de 0,9"
Quel est le contrôle qui compte ?
:::

:::piege ref=K13 kp=QUANT-404.C2:trompeuse confiance=oui titre="Mêmes jours, mêmes sens"
Imagine deux marcheurs au même rythme, l'un avec des pas un peu plus longs.
--- apres ---
La corrélation mesure-t-elle la distance ? Non : elle mesure si les pas vont ensemble. Deux marcheurs synchronisés peuvent s'éloigner pour toujours.
:::

:::exemple ref=K14/1 kp=QUANT-404.C2:trompeuse pourquoi_apres=1 titre="Deux marcheurs qui s'éloignent"
A prend 0,3 point de plus que B chaque jour. Écart de départ : 4. Dans 10 jours ?
--- etape but="Ce qui s'ajoute" ---
$10 \times 0{,}3 = 3$ points.
--- etape but="Le nouvel écart" ---
$4 + 3 = 7$. Rien ne le retient.
:::

:::recap refs=P2,K14/2 kp=QUANT-404.C2:trompeuse titre="Fausses alertes et dérive"
:::

## Tester une paire {#S4}

:::predire ref=K15 kp=QUANT-404.C2:paire figure=ecart titre="Une raison d'être attachées"
En haut, deux prix. En bas, leur écart.
--- apres ---
Deux séries errantes dont un écart revient sont dites **cointégrées**.
:::

:::carte ref=K16 kp=QUANT-404.C2:paire lire=met-eg titre="La méthode en quatre temps"
Du plus simple au plus sévère.
:::

:::estompe ref=K17 kp=QUANT-404.C2:paire montrer=0 titre="B est-il cher ?"
**L'idée** : comparer B à ce que A annonce.
--- etape but="Le prix attendu" ---
Constante plus pente fois prix de A.
--- etape but="L'écart" ---
Observé moins attendu.
--- etape but="Le pari" ---
On vend ce qui paraît trop cher.
:::

:::manipuler ref=K32 kp=QUANT-404.C2:paire modele=fonction famille=affine m=1.5 p=5 x=0 x_min=0 x_max=16 x_pas=1 niveau=20 y_min=0 y_max=32 nom_x="prix de A" nom_y="prix de B" unite_x=€ unite_y=€ sans=formule,racines masquer=antecedent titre="Le prix qui annule l'écart"
Fais glisser le prix de A, euro par euro.
:::

:::carte ref=K18 kp=QUANT-404.C2:paire titre="Tous les écarts, d'un coup"
Une droite ajustée, puis une soustraction.
:::

:::piege ref=K19 kp=QUANT-404.C2:paire confiance=oui titre="Quel seuil ?"
Qui a choisi la pente de la droite ?
--- apres ---
D'où vient l'écart que tu testes ? D'une droite réglée pour le rendre calme. Il faut donc une preuve plus forte.
:::

:::recap refs=P3,K20/1 kp=QUANT-404.C2:paire titre="Calculer un écart"
:::

## Des milliers de paires {#S5}

:::predire ref=K21/1 kp=QUANT-404.C2:tri titre="Combien de couples ?"
Chaque action rencontre toutes les autres.
--- apres ---
Le nombre de paires grandit comme le **carré** du nombre d'actions. Les fausses alertes aussi.
:::

:::estompe ref=K22 kp=QUANT-404.C2:tri montrer=0 titre="Vraies et fausses découvertes"
**L'idée** : compter les deux sortes de paires qui passent.
--- etape but="Les vraies" ---
Le test en voit 80 %.
--- etape but="Les fausses" ---
5 % de toutes les autres.
--- etape but="La part de vraies" ---
Vraies divisées par toutes celles qui passent.
:::

:::carte ref=K23 kp=QUANT-404.C2:tri titre="Trier avant de tester"
Moins de tests, mieux choisis.
:::

:::carte ref=K26 kp=QUANT-404.C2:tri lire=met-distance titre="La méthode des distances"
Deux courbes qui partent de 1.
:::

:::piege ref=K25 kp=QUANT-404.C2:tri confiance=oui titre="Les vingt meilleures"
Regarde les dates du choix et de la mesure.
--- apres ---
Le choix a-t-il vu le résultat ? Oui. Choisis sur une période, mesure sur la suivante, et avance.
:::

:::recap refs=P4,K24/1 kp=QUANT-404.C2:tri titre="Compter, puis corriger"
:::

## Comme un quant {#S6}

:::carte ref=K27 kp=QUANT-404.C2:racine titre="Un écart qui change de maison"
Une moyenne avant, une autre après.
:::

:::carte ref=K28/1 kp=QUANT-404.C2:paire titre="Une paire, et ses euros"
Compare ce que tu achètes et ce que tu vends.
:::

:::carte ref=K29 kp=QUANT-404.C2:tri titre="L'entreprise a changé"
Pourquoi étaient-elles attachées ?
:::

:::carte ref=K30/1 kp=QUANT-404.C2:tri titre="Plus que le hasard ?"
Combien en attendais-tu sans aucun lien ?
:::

:::carte ref=K31 kp=QUANT-404.C2:tri titre="B sur A, ou A sur B"
Une paire solide passe dans les deux sens.
:::

:::recap refs=K20/2,K28/2 kp=QUANT-404.C2:paire titre="Deux derniers contrôles"
:::
