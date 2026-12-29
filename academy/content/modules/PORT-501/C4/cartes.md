## Deux chemins, une arrivée {#S1}

:::mission ref=K01 kp=PORT-501.C4:attendu retour=S6 figure=chemins titre="Dix ans, deux voyages"
Suis les deux lignes jusqu'au bout.
--- apres ---
La baisse depuis le dernier plus haut s'appelle le **creux**, ou drawdown. C'est elle qui fait partir les clients.
:::

:::predire ref=K02 kp=PORT-501.C4:retour titre="Remonter la pente"
Pars d'une somme simple.
--- apres ---
Une perte se regagne sur une somme plus petite. La remontée est toujours plus raide que la chute.
:::

## Mesurer un creux {#S2}

:::predire ref=K03 kp=PORT-501.C4:creux titre="Quatre valeurs"
Cherche d'abord le sommet.
--- apres ---
Creux = (plus haut − valeur) ÷ plus haut. Le **pire creux** est le plus grand de tous.
:::

:::estompe ref=K04 kp=PORT-501.C4:creux montrer=0 titre="Suivre le record"
**L'idée** : garder le plus haut en mémoire.
--- etape but="Le record" ---
Le plus grand nombre vu jusque-là.
--- etape but="Au point le plus bas" ---
Écart, divisé par le record.
--- etape but="Un jour de hausse" ---
Compare encore au record.
:::

:::piege ref=K06 kp=PORT-501.C4:creux confiance=oui titre="Un fonds en gain"
En gain depuis quand, et pour qui ?
--- apres ---
Un fonds en gain peut-il faire perdre ses clients ? Oui : tous ceux qui sont entrés près du sommet.
:::

:::carte ref=K07 kp=PORT-501.C4:creux lire=def-creux titre="Le pire creux, en Python"
Deux mémoires : le record, et la pire baisse.
:::

:::recap refs=P1,K05/1 kp=PORT-501.C4:creux titre="Deux creux"
:::

## Revenir au sommet {#S3}

:::predire ref=K08 kp=PORT-501.C4:retour titre="Une perte de 20 %"
Combien vaut le fonds, au fond du creux ?
--- apres ---
Hausse nécessaire : creux ÷ (1 − creux).
:::

:::estompe ref=K09 kp=PORT-501.C4:retour montrer=0 titre="Une perte de 60 %"
**L'idée** : repartir de ce qui reste.
--- etape but="Ce qui reste" ---
Après la perte.
--- etape but="Ce qui manque" ---
Jusqu'au sommet.
--- etape but="La hausse" ---
Rapportée à ce qui reste.
:::

:::piege ref=K12 kp=PORT-501.C4:retour confiance=oui titre="Moins 30, plus 30"
Calcule les deux étapes.
--- apres ---
Un gain efface-t-il une perte du même pourcentage ? Jamais : il porte sur une somme plus petite.
:::

:::manipuler ref=K11 kp=PORT-501.C4:retour modele=fonction famille=exponentielle u0=64 taux=0.25 x=0 x_min=0 x_max=5 x_pas=1 niveau=100 y_min=0 y_max=210 nom_x="années" nom_y="valeur" lettre=t sans=formule masquer=antecedent titre="Le temps de la remontée"
Avance d'une année à la fois.
:::

:::carte ref=K13 kp=PORT-501.C4:retour figure=duree titre="Sous le sommet"
Du plus haut jusqu'au plus haut.
:::

:::recap refs=P2,K10/1 kp=PORT-501.C4:retour titre="Deux remontées"
:::

## À quoi s'attendre {#S4}

:::predire ref=K14 kp=PORT-501.C4:attendu titre="Combien de jours au sommet ?"
Un nouveau record, est-ce si fréquent ?
--- apres ---
Une bonne stratégie vit dans le creux. Reste à savoir lequel est normal.
:::

:::estompe ref=K15 kp=PORT-501.C4:attendu montrer=0 titre="Le creux moyen"
**L'idée** : l'agitation, divisée par la qualité.
--- etape but="Un bon fonds" ---
N'oublie pas le facteur 2.
--- etape but="Un fonds moyen" ---
Le Sharpe change.
--- etape but="Plus agité" ---
La volatilité change aussi.
:::

:::piege ref=K17 kp=PORT-501.C4:attendu confiance=oui titre="Le pire est-il derrière nous ?"
Compare les deux durées.
--- apres ---
Le pire creux du passé est-il une limite ? Non : c'est un record, fait pour être battu.
:::

:::carte ref=K18 kp=PORT-501.C4:attendu lire=prop-moyen titre="Un creux rare"
Mesure-le en nombre de creux moyens.
:::

:::carte ref=K19 kp=PORT-501.C4:attendu titre="Stratégie morte, ou malchance ?"
Quelle part du temps passe-t-elle si bas, en bonne santé ?
:::

:::recap refs=P3,K16/1 kp=PORT-501.C4:attendu titre="Deux creux moyens"
:::

## Réduire après une perte {#S5}

:::predire ref=K20 kp=PORT-501.C4:regle titre="Se refaire"
Imagine la prochaine baisse.
--- apres ---
Une **règle de réduction** fait l'inverse : elle diminue les positions quand le creux grandit.
:::

:::estompe ref=K21 kp=PORT-501.C4:regle montrer=0 titre="Une position qui fond"
**L'idée** : investir ce qu'il reste de la limite.
--- etape but="Petit creux" ---
Quelle part de la limite reste-t-il ?
--- etape but="À mi-chemin" ---
Même calcul.
--- etape but="Le risque qui reste" ---
La volatilité suit les positions.
:::

:::manipuler ref=K22 kp=PORT-501.C4:regle modele=fonction famille=affine m=-4 p=100 x=0 x_min=0 x_max=30 x_pas=1 y_min=-25 y_max=110 nom_x="creux" nom_y="part investie" unite_x=% unite_y=% sans=formule masquer=racines titre="Jusqu'à zéro"
Fais grandir le creux.
:::

:::carte ref=K25 kp=PORT-501.C4:regle lire=def-regle titre="La règle, en Python"
Elle ne doit jamais passer sous zéro.
:::

:::piege ref=K24 kp=PORT-501.C4:regle confiance=oui titre="Le prix de la prudence"
Où sont les positions quand le marché repart ?
--- apres ---
Une règle de réduction est-elle gratuite ? Non : c'est une assurance, payée lors des rebonds rapides.
:::

:::exemple ref=K31/2 kp=PORT-501.C4:regle pourquoi_apres=1 titre="Une deuxième vague"
Le fonds vaut 100. Il perd 20 %. La règle garde la moitié des positions. Le marché perd encore 25 %.
--- etape but="Après la première baisse" ---
$100 - 20 = 80$.
--- etape but="La part encore exposée" ---
La moitié : le fonds perd 12,5 %, pas 25 %.
--- etape but="Après la deuxième" ---
$80 \times 0{,}875 = 70$. Sans la règle : 60.
:::

:::recap refs=P4,K23/1 kp=PORT-501.C4:regle titre="Deux parts investies"
:::

## Comme un quant {#S6}

:::classer ref=K26 kp=PORT-501.C4:regle titre="Trois creux, trois réponses"
Regarde la taille, puis la cause.
:::

:::carte ref=K27 kp=PORT-501.C4:regle titre="Éprouver une règle"
De l'écriture à la vérification.
:::

:::carte ref=K31/1 kp=PORT-501.C4:regle titre="La deuxième baisse"
Une moitié seulement est exposée.
:::

:::carte ref=K28/1 kp=PORT-501.C4:creux titre="Payer au-dessus du sommet"
Qui a déjà payé pour ce niveau ?
:::

:::carte ref=K30 kp=PORT-501.C4:retour titre="Un fonds tout neuf"
Mets-toi à la place du gérant.
:::

:::recap refs=K29/1,K29/2 kp=PORT-501.C4:attendu titre="Deux ratios de Calmar"
:::
