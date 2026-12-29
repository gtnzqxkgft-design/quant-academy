## Jouer dix mille fois {#S1}

:::mission ref=K01 kp=INFO-203.C2:estimer retour=S6 titre="Un jeu sans formule"
Aucun calcul ne marche. Alors on joue.
--- apres ---
Simuler, faire la moyenne, puis dire de combien on peut se tromper : c'est la méthode de **Monte-Carlo**.
:::

:::predire ref=K02 kp=INFO-203.C2:estimer titre="Le droit d'acheter"
Un droit, jamais une obligation.
--- apres ---
Ce droit s'appelle une option d'achat. Des banques estiment ainsi des options trop compliquées pour une formule.
:::

## Une moyenne sur des scénarios {#S2}

:::classer ref=K06 kp=INFO-203.C2:estimer titre="Trois questions, trois moyennes"
La même simulation répond à tout.
:::

:::carte ref=K04 kp=INFO-203.C2:estimer lire=def-mc titre="Le gain, puis la moyenne"
Un scénario, un gain.
:::

:::piege ref=K05 kp=INFO-203.C2:estimer confiance=oui titre="En moyenne, rien ne bouge"
Autant de hausses que de baisses.
--- apres ---
On calcule le gain **avant** la moyenne. L'ordre des deux gestes change tout.
:::

:::carte ref=K07 kp=INFO-203.C2:estimer titre="Quatre gestes"
Les mêmes pour un jeu, une option ou une banque.
:::

:::recap refs=P1,K03/1 kp=INFO-203.C2:estimer titre="Des parts"
:::

## De combien se trompe-t-on ? {#S3}

:::predire ref=K08/1 kp=INFO-203.C2:erreur titre="Cent fois plus de tirages"
L'erreur baisse. De combien ?
--- apres ---
C'est la loi de la racine : cent fois plus de travail, dix fois plus de précision.
:::

:::estompe ref=K09 kp=INFO-203.C2:erreur montrer=2 titre="L'erreur de la moyenne"
**L'idée** : la dispersion des tirages dit de combien leur moyenne peut bouger.
--- etape but="Les tirages" ---
Un tableau, un nombre par scénario.
--- etape but="Leur dispersion" ---
L'écart-type d'un seul tirage.
--- etape but="Celle de la moyenne" ---
Elle rétrécit avec la racine du nombre de tirages.
:::

:::piege ref=K14 kp=INFO-203.C2:erreur confiance=oui titre="Quel écart-type ?"
Deux nombres que l'on confond sans arrêt.
--- apres ---
L'écart-type décrit **un scénario**. L'erreur standard décrit **ta réponse**.
:::

:::carte ref=K11/1 kp=INFO-203.C2:erreur figure=entonnoir lire=prop-erreur titre="Le prix de la précision"
La moyenne se rapproche de la vraie valeur, de plus en plus lentement.
:::

:::carte ref=K12 kp=INFO-203.C2:erreur titre="Une chance sur dix mille"
Les catastrophes sont ce qu'une simulation voit le moins bien.
:::

:::recap refs=P2,K10/1,K13/1 kp=INFO-203.C2:erreur titre="Trois erreurs"
:::

## Une fourchette {#S4}

:::exemple ref=K15/1 kp=INFO-203.C2:intervalle pourquoi_apres=1 titre="Encadrer la réponse"
Estimation 20, erreur standard 1.
--- etape but="La demi-largeur" ---
$1{,}96 \times 1 = 1{,}96$.
--- etape but="Les deux bornes" ---
De $18{,}04$ à $21{,}96$.
:::

:::estompe ref=K16 kp=INFO-203.C2:intervalle montrer=2 titre="La fourchette, en Python"
**L'idée** : des tirages entrent, deux bornes sortent.
--- etape but="Le centre" ---
La moyenne des tirages.
--- etape but="Les bornes" ---
Le centre, moins et plus la demi-largeur `d`.
--- etape but="La demi-largeur" ---
À partir de l'écart-type, en deux gestes.
:::

:::piege ref=K18 kp=INFO-203.C2:intervalle confiance=oui titre="À 95 %"
Trois phrases qui se ressemblent.
--- apres ---
95 % juge la **méthode**, pas ce résultat précis. Le tien fait peut-être partie des 5 % ratés.
:::

:::classer ref=K19 kp=INFO-203.C2:intervalle titre="Trois simulations malades"
Trois remèdes différents.
:::

:::recap refs=P3,K17/1 kp=INFO-203.C2:intervalle titre="Combien de tirages ?"
:::

## Mieux, avec le même hasard {#S5}

:::predire ref=K21 kp=INFO-203.C2:reduire titre="Chaque tirage et son miroir"
Le miroir du chapitre 1, pour une cloche.
--- apres ---
La moyenne des tirages est juste dès le premier essai. Celle des gains devient seulement plus calme.
:::

:::carte ref=K22 kp=INFO-203.C2:reduire titre="Des paires"
On ne garde qu'un nombre par paire.
:::

:::piege ref=K27 kp=INFO-203.C2:reduire confiance=oui titre="Deux mille, ou mille ?"
Le tableau contient bien 2 000 nombres.
--- apres ---
Compter des tirages liés comme s'ils étaient indépendants fausse la fourchette, dans un sens ou dans l'autre.
:::

:::carte ref=K24/1 kp=INFO-203.C2:reduire lire=def-controle titre="Corriger sa malchance"
Le hasard a donné des prix trop hauts, et tu le sais.
:::

:::classer ref=K26 kp=INFO-203.C2:reduire titre="Miroir, contrôle ou force"
Que sais-tu déjà ?
:::

:::recap refs=P4,K23/1 kp=INFO-203.C2:reduire titre="Des tirages plus calmes"
:::

## Comme un quant {#S6}

:::carte ref=K28 kp=INFO-203.C2:estimer titre="Une option en six lignes"
Le programme complet, en désordre.
:::

:::carte ref=K29 kp=INFO-203.C2:erreur titre="La valeur et son erreur"
Un nombre seul ne suffit pas.
:::

:::carte ref=K20 kp=INFO-203.C2:intervalle titre="Face à la formule"
Un cas où la bonne réponse est connue.
:::

:::carte ref=K25 kp=INFO-203.C2:reduire titre="La variable de contrôle"
La correction, pour tout un tableau.
:::

:::recap refs=K30/1,K13/2 kp=INFO-203.C2:erreur titre="Le temps et les cas rares"
:::
