## Des scores, et après ? {#S1}

:::mission ref=K01 kp=QUANT-404.C4:poids retour=S6 figure=scores titre="Cinq scores, un portefeuille"
Un score n'est pas encore une position.
--- apres ---
Entre un bon signal et un bon portefeuille, il y a quatre étapes : comparer les scores, retirer les facteurs, égaliser les risques, régler la taille.
:::

:::predire ref=K02 kp=QUANT-404.C4:risque titre="100 € ici, 100 € là"
L'une bouge quatre fois plus que l'autre.
--- apres ---
On répartit le **risque**, pas seulement les euros.
:::

## Du score à la position {#S2}

:::predire ref=K03 kp=QUANT-404.C4:poids titre="Tout paraît cher"
Tu ne veux aucun pari sur le marché.
--- apres ---
Un score se lit **par rapport aux autres**. On retire donc la moyenne du jour.
:::

:::estompe ref=K04 kp=QUANT-404.C4:poids montrer=0 titre="Centrer les scores"
**L'idée** : la moyenne devient le nouveau zéro.
--- etape but="La moyenne" ---
Somme divisée par trois.
--- etape but="Une position" ---
Moyenne moins score.
--- etape but="La somme" ---
Achats et ventes s'annulent.
:::

:::carte ref=K05 kp=QUANT-404.C4:poids titre="Centrer et réduire, en Python"
Une seule ligne décide qui est acheté.
:::

:::carte ref=K06 kp=QUANT-404.C4:poids lire=met-poids titre="Pourquoi diviser ?"
Que fait la division aux proportions ?
:::

:::piege ref=K07 kp=QUANT-404.C4:poids confiance=oui titre="Un score de 40"
Suis la formule à la lettre.
--- apres ---
Un prix mal saisi, une division d'action oubliée… qui l'arrêtera ? Personne, sauf une limite écrite dans le programme.
:::

:::recap refs=P1,K08/1 kp=QUANT-404.C4:poids titre="Score et rang"
:::

## Brute et nette {#S3}

:::predire ref=K09 kp=QUANT-404.C4:brute titre="100 € achetés, 100 € vendus"
Imagine la pire journée possible.
--- apres ---
**Exposition brute** : achats plus ventes. **Exposition nette** : achats moins ventes.
:::

:::estompe ref=K10 kp=QUANT-404.C4:brute montrer=0 titre="Trois mesures d'un portefeuille"
**L'idée** : le pari sur le marché, puis la taille.
--- etape but="La nette" ---
Achats moins ventes.
--- etape but="La brute" ---
Achats plus ventes.
--- etape but="Le levier" ---
Combien d'euros en jeu pour 1 € de capital ?
:::

:::carte ref=K11 kp=QUANT-404.C4:brute titre="Les deux en deux lignes"
Où placer la valeur absolue ?
:::

:::manipuler ref=K32 kp=QUANT-404.C4:brute modele=fonction famille=affine m=1.5 p=1 x=0 x_min=0 x_max=8 x_pas=1 niveau=10 y_min=0 y_max=14 nom_x="levier brut" nom_y="perte" unite_y=% sans=formule,racines masquer=antecedent titre="Jusqu'où monter ?"
Augmente le levier, un cran à la fois.
:::

:::piege ref=K13 kp=QUANT-404.C4:brute confiance=oui titre="Net zéro, tout va bien ?"
Les deux côtés peuvent mal tourner le même jour.
--- apres ---
D'où viennent ces 30 % ? D'un mouvement de 5 % seulement, multiplié par un levier de 6. La nette ne montrait rien.
:::

:::recap refs=P2,K14/1 kp=QUANT-404.C4:brute titre="Taille et levier"
:::

## Retirer un facteur {#S4}

:::predire ref=K15 kp=QUANT-404.C4:neutraliser titre="Neutre en euros, un jour de chute"
Fais réagir chaque côté.
--- apres ---
Un facteur, c'est une liste de sensibilités. Être neutre, c'est avoir un produit scalaire nul avec cette liste.
:::

:::estompe ref=K16 kp=QUANT-404.C4:neutraliser montrer=0 figure=projection titre="Enlever l'ombre"
**L'idée** : retirer à $w$ son ombre sur la direction $b$.
--- etape but="Le produit scalaire" ---
Terme à terme, puis somme.
--- etape but="Le coefficient" ---
Combien de fois $b$ dans l'ombre ?
--- etape but="Ce qui reste" ---
Position moins coefficient fois bêta.
:::

:::carte ref=K17 kp=QUANT-404.C4:neutraliser titre="Une fonction pour tous les facteurs"
Marché, secteur, taille : le même calcul.
:::

:::carte ref=K18 kp=QUANT-404.C4:neutraliser lire=prop-projection titre="L'ordre de fabrication"
Pourquoi la taille vient-elle en dernier ?
:::

:::piege ref=K19 kp=QUANT-404.C4:neutraliser confiance=oui titre="Une position coupée en deux"
Refais le produit scalaire.
--- apres ---
Que manque-t-il maintenant ? La moitié d'un côté de la balance. Toute retouche oblige à recontrôler la neutralité.
:::

:::recap refs=P3,K20/1 kp=QUANT-404.C4:neutraliser titre="Coefficient et position"
:::

## La bonne taille {#S5}

:::exemple ref=K21/1 kp=QUANT-404.C4:risque pourquoi_apres=1 titre="Même risque, autre montant"
80 € sur une action de volatilité 25 %. Combien sur une action de volatilité 10 % ?
--- etape but="Le risque en euros" ---
$80 \times 0{,}25 = 20$ €.
--- etape but="Le montant équivalent" ---
$20 \div 0{,}10 = 200$ €.
:::

:::estompe ref=K22 kp=QUANT-404.C4:risque montrer=0 titre="10 € de risque chacune"
**L'idée** : fixer le risque, en déduire le montant.
--- etape but="L'action A" ---
Risque divisé par volatilité.
--- etape but="L'action B" ---
Même calcul, autre volatilité.
--- etape but="Le bilan en euros" ---
Achat moins vente.
:::

:::carte ref=K23 kp=QUANT-404.C4:risque lire=met-risque titre="Des tailles à la chaîne"
Le sens, le risque, la volatilité.
:::

:::piege ref=K24 kp=QUANT-404.C4:risque confiance=oui titre="Cent positions, combien de paris ?"
Cherche ce qu'elles ont en commun.
--- apres ---
Qu'est-ce qui les relie ? La taille des entreprises. Un facteur non surveillé transforme cent petites positions en une très grosse.
:::

:::recap refs=P4,K25/1 kp=QUANT-404.C4:risque titre="Montant et plafond"
:::

## Comme un quant {#S6}

:::carte ref=K26 kp=QUANT-404.C4:poids titre="Un jour sans signal"
Que devient 0,1 divisé par presque rien ?
:::

:::carte ref=K27/1 kp=QUANT-404.C4:brute titre="Remplir la limite"
La brute contient les deux côtés.
:::

:::carte ref=K28/1 kp=QUANT-404.C4:neutraliser titre="Trop de contraintes"
Compte ce qui reste à décider.
:::

:::carte ref=K29/1 kp=QUANT-404.C4:risque titre="Vingt-cinq petits risques"
Ils ne tombent pas tous le même jour.
:::

:::carte ref=K30/1 kp=QUANT-404.C4:risque titre="Un signal faible, répété"
C'est toute l'idée de l'arbitrage statistique.
:::

:::carte ref=K31 kp=QUANT-404.C4:risque titre="Personne ne prête l'action"
Que devient la neutralité ?
:::

:::recap refs=K25/2,K29/2 kp=QUANT-404.C4:risque titre="Deux derniers contrôles"
:::
