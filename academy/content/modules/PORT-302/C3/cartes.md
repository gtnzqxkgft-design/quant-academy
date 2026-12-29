## Zéro faute, est-ce bon signe ? {#S1}

:::mission ref=K01 kp=PORT-302.C3:compter retour=S6 titre="Trois ans sans un accroc"
La direction est ravie.
--- apres ---
Une VaR à 99 % **promet** d'être dépassée un jour sur cent. Ni moins, ni plus.
:::

:::predire ref=K02/1 kp=PORT-302.C3:compter titre="Repérer les dépassements"
Huit jours, une seule VaR.
--- apres ---
Contrôler une VaR commence par ce geste : comparer, puis compter.
:::

## Compter sans tricher {#S2}

:::exemple ref=K03/1 kp=PORT-302.C3:compter pourquoi_apres=1 titre="Combien en attend-on ?"
Une VaR à 95 %, suivie 40 jours.
--- etape but="La probabilité d'un jour" ---
$100 - 95 = 5$ %.
--- etape but="Le nombre attendu" ---
$40 \times 0{,}05 = 2$ dépassements.
:::

:::classer ref=K06 kp=PORT-302.C3:compter titre="Dépassement, ou pas ?"
Le signe, puis la taille, puis l'unité.
:::

:::carte ref=K04 kp=PORT-302.C3:compter lire=def-controle titre="Hier soir, ou ce soir ?"
Deux VaR pour une seule perte.
:::

:::piege ref=K05 kp=PORT-302.C3:compter confiance=oui titre="Le deuxième essai"
Même examen, mêmes questions.
--- apres ---
On règle un modèle sur le passé, et on le juge sur des jours nouveaux.
:::

:::recap refs=P1,K07/1 kp=PORT-302.C3:compter titre="Des jours et des taux"
:::

## La part du hasard {#S3}

:::predire ref=K08 kp=PORT-302.C3:binomiale titre="Le double, par malchance"
Le modèle n'a aucun défaut.
--- apres ---
Le nombre de dépassements suit une **loi binomiale** : autant d'essais que de jours, un succès sur cent.
:::

:::estompe ref=K09 kp=PORT-302.C3:binomiale montrer=0 titre="Trois jours, tous les cas"
**L'idée** : calculer les cas simples, et trouver le dernier par différence.
--- etape but="Aucun" ---
Trois jours sans dépassement.
--- etape but="Un seul" ---
Le jour concerné peut changer.
--- etape but="Le reste" ---
Tout ce qui n'est ni zéro, ni un.
:::

:::manipuler ref=K10 kp=PORT-302.C3:binomiale modele=loi famille=binomiale n=100 p=0.01 seuil=0 seuil_min=0 seuil_max=8 seuil_pas=1 nom_x="dépassements" titre="Où commence la surprise ?"
Cent jours, une VaR à 99 %.
:::

:::piege ref=K11 kp=PORT-302.C3:binomiale confiance=oui titre="Exactement, ou au moins ?"
Six dépassements, une seule bonne question.
--- apres ---
Cette probabilité s'appelle une **valeur p**. Plus elle est petite, moins le hasard suffit à expliquer.
:::

:::recap refs=P2,K12/1 kp=PORT-302.C3:binomiale titre="Aucun dépassement"
:::

## Le feu tricolore {#S4}

:::carte ref=K14 kp=PORT-302.C3:feu figure=zones lire=def-feu titre="Trois couleurs"
Une règle commune pour toutes les banques.
:::

:::classer ref=K13 kp=PORT-302.C3:feu titre="Quelle couleur ?"
Trois banques, trois résultats.
:::

:::predire ref=K16/1 kp=PORT-302.C3:feu titre="Cent bons élèves"
Toutes les banques ont un bon modèle.
--- apres ---
Même avec des modèles justes, quelques banques passent à l'orange chaque année. C'est le prix d'un test.
:::

:::piege ref=K15 kp=PORT-302.C3:feu confiance=oui titre="Orange, donc coupable ?"
Ton chef a déjà la réponse.
--- apres ---
Orange veut dire « cherche », pas « condamne ».
:::

:::recap refs=P3,K17/1 kp=PORT-302.C3:feu titre="Les frontières"
:::

## Juger un modèle {#S5}

:::predire ref=K18 kp=PORT-302.C3:juger titre="Un mauvais modèle bien caché"
Deux fois trop de dépassements.
--- apres ---
Un test se trompe de deux façons : accuser un bon modèle, ou laisser passer un mauvais.
:::

:::estompe ref=K19 kp=PORT-302.C3:juger montrer=0 titre="Le score de Kupiec"
**L'idée** : un seul nombre pour dire si l'écart est trop grand.
--- etape but="Mesurer" ---
Le taux observé, face au taux annoncé.
--- etape but="Comparer" ---
Le score, face au seuil de 3,84.
--- etape but="Recommencer" ---
Un jour de plus peut tout changer.
:::

:::piege ref=K20 kp=PORT-302.C3:juger confiance=oui titre="Trois en une semaine"
Le même total, un autre calendrier.
--- apres ---
On vérifie deux choses : le bon **nombre** de dépassements, et des dépassements **indépendants**.
:::

:::carte ref=K21 kp=PORT-302.C3:juger lire=def-kupiec titre="Trop prudent"
L'erreur dont personne ne se plaint.
:::

:::recap refs=P4,K22/1 kp=PORT-302.C3:juger titre="Le taux d'un modèle faux"
:::

## Comme un quant {#S6}

:::carte ref=K23 kp=PORT-302.C3:juger titre="Le contrôle de l'année"
Cinq gestes, du premier soir au rapport.
:::

:::carte ref=K28 kp=PORT-302.C3:compter titre="Vendu à midi"
Le portefeuille a changé en cours de route.
:::

:::carte ref=K26 kp=PORT-302.C3:juger titre="Et l'ES ?"
Les règles l'ont adoptée, mais elle se contrôle mal.
:::

:::carte ref=K24 kp=PORT-302.C3:juger titre="Onze dépassements, une cause"
Le rapport est attendu ce soir.
:::

:::carte ref=K30 kp=PORT-302.C3:feu titre="Le prix du rouge"
À quoi servent les couleurs ?
:::

:::recap refs=K27/1,K31/1,K29/1 kp=PORT-302.C3:juger titre="Le hasard et le temps"
:::
