## Une fois par semaine {#S1}

:::mission ref=K01 kp=QUANT-302.C5:frequence retour=S6 titre="Vendu au juste prix"
Le modèle suppose que tu ajustes sans arrêt. Toi, tu dors.
--- apres ---
Une vraie couverture se trompe toujours un peu. On peut mesurer de combien, avant de vendre.
:::

:::predire ref=K02 kp=QUANT-302.C5:frequence titre="Quatre fois plus souvent"
L'erreur baisse. De combien ?
--- apres ---
Quatre fois plus d'ajustements, deux fois moins d'erreur : la règle de la **racine**.
:::

## L'erreur et la fréquence {#S2}

:::predire ref=K05 kp=QUANT-302.C5:frequence figure=erreurs titre="Mille chemins simulés"
Zéro au centre : ni gain, ni perte.
--- apres ---
Les deux sont centrées sur zéro. Seule la dispersion change.
:::

:::exemple ref=K03/1 kp=QUANT-302.C5:frequence pourquoi_apres=1 titre="Du mois à la semaine"
12 ajustements par an, erreur typique de 2 €. On passe à 48.
--- etape but="Le rapport" ---
$48 \div 12 = 4$ fois plus d'ajustements.
--- etape but="La racine" ---
$2 \div \sqrt{4} = 1$ €.
:::

:::carte ref=K04/1 kp=QUANT-302.C5:frequence lire=prop-erreur titre="Combien d'ajustements ?"
La question, dans l'autre sens.
:::

:::piege ref=K06 kp=QUANT-302.C5:frequence confiance=oui titre="Deux fois plus"
Le double d'efforts. Et le résultat ?
--- apres ---
Les premiers ajustements comptent beaucoup. Les suivants, de moins en moins.
:::

:::recap refs=P1,K07/1 kp=QUANT-302.C5:frequence titre="La règle de la racine"
:::

## Programmer une couverture {#S3}

:::predire ref=K08 kp=QUANT-302.C5:simulation titre="Un compte et deux achats"
Suis `compte` et `a`, tour par tour.
--- apres ---
On paie seulement les actions en plus : `b - a`.
:::

:::estompe ref=K10 kp=QUANT-302.C5:simulation montrer=0 titre="À la main, d'abord"
**L'idée** : un compte d'argent et un nombre d'actions.
--- etape but="Le premier jour" ---
La prime entre, les actions se paient.
--- etape but="L'ajustement" ---
Seulement les actions en plus.
--- etape but="Le dernier jour" ---
Vends tout, puis paie le client.
:::

:::carte ref=K09 kp=QUANT-302.C5:simulation titre="Le métier en un programme"
Une seule ligne manque.
:::

:::piege ref=K11 kp=QUANT-302.C5:simulation confiance=oui titre="Trop beau pour être vrai"
Une simulation qui gagne en moyenne.
--- apres ---
Vérifie d'abord un cas dont tu connais la réponse. Ici : une moyenne proche de zéro.
:::

:::recap refs=P2,K12/1 kp=QUANT-302.C5:simulation titre="Le dernier jour"
:::

## Ce que coûtent les échanges {#S4}

:::predire ref=K13 kp=QUANT-302.C5:couts titre="Chaque minute"
L'erreur voudrait qu'on échange sans arrêt.
--- apres ---
Deux forces contraires : l'erreur baisse avec la fréquence, les frais montent.
:::

:::carte ref=K14 kp=QUANT-302.C5:couts titre="Compter les frais"
Une vente se paie aussi.
:::

:::carte ref=K15/1 kp=QUANT-302.C5:couts lire=prop-frais titre="Encore une racine"
Plus d'échanges, mais plus petits.
:::

:::estompe ref=K16 kp=QUANT-302.C5:couts montrer=0 titre="Choisir sa fréquence"
**L'idée** : une même racine agit des deux côtés.
--- etape but="L'erreur" ---
Divise par la racine.
--- etape but="Les frais" ---
Multiplie par la racine.
--- etape but="Le choix" ---
Compare ce qui est sûr et ce qui est un hasard.
:::

:::piege ref=K17 kp=QUANT-302.C5:couts confiance=oui titre="Un vendeur trop nerveux"
Il échange à chaque frémissement.
--- apres ---
Une bande de tolérance évite les petits échanges inutiles.
:::

:::recap refs=P3,K18/1 kp=QUANT-302.C5:couts titre="La facture de l'année"
:::

## Un livre entier {#S5}

:::predire ref=K19 kp=QUANT-302.C5:livre titre="Deux lignes, un seul risque"
On ne couvre pas chaque option : on couvre leur total.
--- apres ---
Un **livre** est l'ensemble des positions d'un vendeur. Ses grecques s'additionnent.
:::

:::carte ref=K20/1 kp=QUANT-302.C5:livre lire=prop-livre titre="Options et actions mélangées"
Trois lignes, trois signes à surveiller.
:::

:::classer ref=K21 kp=QUANT-302.C5:livre titre="Trois lignes, trois risques"
Regarde l'échéance et la position du cours.
:::

:::carte ref=K22 kp=QUANT-302.C5:livre titre="La somme, en Python"
Une ligne pour toutes les grecques.
:::

:::piege ref=K23 kp=QUANT-302.C5:livre confiance=oui titre="Un zéro trompeur"
Le total est nul. Les lignes, non.
--- apres ---
Un livre se lit par échéance, pas seulement par total.
:::

:::recap refs=P4,K24/1 kp=QUANT-302.C5:livre titre="Le vega du livre"
:::

## Comme en entretien {#S6}

:::carte ref=K25 kp=QUANT-302.C5:frequence titre="Une ouverture à 80 €"
La nuit, le marché est fermé.
:::

:::carte ref=K26 kp=QUANT-302.C5:livre titre="Lire une grille en Python"
Deux boucles, quatre cases.
:::

:::carte ref=K27 kp=QUANT-302.C5:simulation titre="10 000 calls"
Une moyenne nulle rassure trop vite.
:::

:::carte ref=K30 kp=QUANT-302.C5:couts titre="Ton prix de vente"
Le modèle, plus ce qu'il oublie.
:::

:::carte ref=K28/1 kp=QUANT-302.C5:livre titre="Expliquer la veille"
Le premier travail du matin.
:::

:::recap refs=K29/1,K04/2 kp=QUANT-302.C5:frequence titre="La formule complète"
:::
