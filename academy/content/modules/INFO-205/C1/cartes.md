## Cent actions, puis dix mille {#S1}

:::mission ref=K01 kp=INFO-205.C1:compter retour=S6 titre="Une seconde devient trois heures"
Le même programme, une liste plus longue.
--- apres ---
Un programme ne se juge pas sur une petite liste. Ce qui compte, c'est comment son travail **grandit** avec la taille.
:::

:::predire ref=K02 kp=INFO-205.C1:compter titre="Compter les tours"
Une boucle seule, puis une boucle dans une autre.
--- apres ---
Des boucles qui se suivent s'ajoutent. Des boucles emboîtées se multiplient.
:::

## Compter les opérations {#S2}

:::classer ref=K03 kp=INFO-205.C1:compter titre="Une case, une ligne, un tableau"
Trois programmes, trois comptes.
:::

:::estompe ref=K04 kp=INFO-205.C1:compter montrer=2 titre="Compter les paires"
**L'idée** : le second titre vient toujours après le premier.
--- etape but="Le premier titre" ---
La boucle `i` les prend tous, l'un après l'autre.
--- etape but="Un compteur" ---
Une paire de plus à chaque tour.
--- etape but="Le second titre" ---
Il part de la case suivante.
:::

:::carte ref=K07/1 kp=INFO-205.C1:compter lire=def-complexite titre="Puis, et dans"
Trois boucles, deux façons de les ranger.
:::

:::piege ref=K06 kp=INFO-205.C1:compter confiance=oui titre="Le morceau qui compte"
Une somme de trois termes.
--- apres ---
Pour une grande taille, un seul terme décide. On écrit seulement celui-là, sans son facteur.
:::

:::recap refs=P1,K05/1 kp=INFO-205.C1:compter titre="Lignes, colonnes et paires"
:::

## Quand la taille double {#S3}

:::predire ref=K08 kp=INFO-205.C1:croissance figure=carres titre="Deux fois plus de lignes"
Un programme en $n$, un autre en $n^2$.
--- apres ---
Doubler $n$ multiplie $n^2$ par quatre.
:::

:::predire ref=K09 kp=INFO-205.C1:croissance titre="Dix fois plus grand"
Trois programmes, trois facteurs.
--- apres ---
Le facteur prend le même exposant que $n$ : 10, $10^2$, $10^3$.
:::

:::carte ref=K10 kp=INFO-205.C1:croissance lire=def-croissance titre="Diviser à chaque tour"
Une boucle qui avance à pas de géant.
:::

:::carte ref=K12 kp=INFO-205.C1:croissance titre="Du plus rapide au plus lent"
Pour un million de lignes.
:::

:::exemple ref=K11/1 kp=INFO-205.C1:croissance pourquoi_apres=1 titre="Prévoir un temps"
Un programme en $n^2$ met 3 s. La taille est multipliée par 6.
--- etape but="Le facteur" ---
$6^2 = 36$.
--- etape but="Le temps" ---
$3 \times 36 = 108$ s.
:::

:::piege ref=K14 kp=INFO-205.C1:croissance confiance=oui titre="Mille fois n, ou n au carré ?"
Une grande constante contre une grande croissance.
--- apres ---
La croissance décide pour les grandes tailles. Pour les petites, la constante peut l'emporter.
:::

:::recap refs=P2,K11/2 kp=INFO-205.C1:croissance titre="Facteur au carré"
:::

## Mesurer au lieu de deviner {#S4}

:::carte ref=K15 kp=INFO-205.C1:mesurer lire=def-mesure titre="Doubler pour savoir"
Un programme que tu n'as pas écrit.
:::

:::estompe ref=K16 kp=INFO-205.C1:mesurer montrer=2 titre="La liste des rapports"
**L'idée** : comparer chaque temps au précédent.
--- etape but="Le départ" ---
Une liste vide pour les rapports.
--- etape but="Chaque temps" ---
On commence au deuxième, pour avoir un précédent.
--- etape but="Le rapport" ---
Le nouveau divisé par l'ancien.
:::

:::classer ref=K17 kp=INFO-205.C1:mesurer titre="Trois séries de temps"
Calcule les rapports.
:::

:::carte ref=K20 kp=INFO-205.C1:mesurer titre="Compter sans horloge"
Le meilleur cas, et le pire.
:::

:::piege ref=K18 kp=INFO-205.C1:mesurer confiance=oui titre="Trois mesures en désaccord"
Le même calcul, trois temps.
--- apres ---
On ne mesure pas un éclair avec une horloge. On répète, ou l'on agrandit la taille.
:::

:::recap refs=P3,K19/1 kp=INFO-205.C1:mesurer titre="Du temps en plus"
:::

## Les coûts cachés {#S5}

:::carte ref=K21 kp=INFO-205.C1:cacher lire=def-cache titre="Une ligne innocente"
Deux lettres : `in`.
:::

:::classer ref=K22 kp=INFO-205.C1:cacher titre="Liste, ensemble, dictionnaire"
La même question, trois coûts.
:::

:::carte ref=K23 kp=INFO-205.C1:cacher titre="Les titres communs"
Un ensemble, préparé une seule fois.
:::

:::carte ref=K24/1 kp=INFO-205.C1:cacher titre="Combien de fois mieux ?"
Avec et sans ensemble.
:::

:::piege ref=K25 kp=INFO-205.C1:cacher confiance=oui titre="Ajouter au début"
Une seule valeur de plus.
--- apres ---
Une liste est une rangée de cases collées. Insérer au début pousse toutes les autres.
:::

:::recap refs=P4,K29/1 kp=INFO-205.C1:cacher titre="Combien de secondes ?"
:::

## Comme un quant {#S6}

:::carte ref=K26 kp=INFO-205.C1:cacher titre="Vingt jours, puis deux cent cinquante"
Une moyenne qui relit tout, chaque jour.
:::

:::carte ref=K27 kp=INFO-205.C1:cacher titre="Un prix entre, un prix sort"
La même moyenne, sans rien relire.
:::

:::carte ref=K28 kp=INFO-205.C1:cacher titre="Deux dixièmes de seconde"
Une journée de travail pour les gagner.
:::

:::carte ref=K13 kp=INFO-205.C1:croissance titre="Une machine cent fois plus rapide"
Que gagnes-tu vraiment ?
:::

:::recap refs=K30,K29/2 kp=INFO-205.C1:cacher titre="Avant de continuer"
:::
