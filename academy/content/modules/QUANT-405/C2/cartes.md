## Un, ou deux et demi ? {#S1}

:::mission ref=K01 kp=QUANT-405.C2:sens retour=S3 titre="Un, ou deux et demi ?"
Mêmes données, deux réponses. L'une coûtera cher.
--- apres ---
Expliquer A par B, ou B par A : **deux droites**, deux ratios. Il faut savoir laquelle on veut.
:::

:::predire ref=K02 kp=QUANT-405.C2:ratio titre="Combien de B pour 100 A ?"
Lis l'écart comme une recette.
--- apres ---
**Ratio de couverture** : le nombre de titres de B vendus pour chaque titre de A acheté.
:::

## Du ratio aux titres {#S2}

:::estompe ref=K03 kp=QUANT-405.C2:ratio montrer=0 titre="Tout monte, rien ne change"
**L'idée** : ton gain suit l'écart, et lui seul.
--- etape but="Sur A" ---
Titres fois mouvement.
--- etape but="Sur B" ---
Attention, tu l'as vendu.
--- etape but="L'écart" ---
A, moins 1,5 fois B.
:::

:::carte ref=K04 kp=QUANT-405.C2:ratio titre="Écrire l'ordre"
Un achat positif, une vente négative.
:::

:::carte ref=K05 kp=QUANT-405.C2:ratio titre="Des titres aux euros"
Le prix de B entre en scène.
:::

:::piege ref=K06 kp=QUANT-405.C2:ratio confiance=oui titre="Le double, mais de quoi ?"
Des titres, ou des euros ?
--- apres ---
Que compte un ratio estimé sur les prix ? Des **titres**. Pour des euros, on multiplie par les prix.
:::

:::exemple ref=K07/2 kp=QUANT-405.C2:ratio pourquoi_apres=1 titre="Le gain d'une paire"
300 A achetés, ratio de 0,5. A monte de 2 €, B monte de 3 €.
--- etape but="L'écart" ---
$2 - 0{,}5 \times 3 = 0{,}5$ €.
--- etape but="Le gain" ---
$300 \times 0{,}5 = 150$ €.
:::

:::recap refs=P1,K07/1 kp=QUANT-405.C2:ratio titre="Titres, puis gain"
:::

## Deux droites pour un nuage {#S3}

:::predire ref=K08 kp=QUANT-405.C2:sens titre="Dans l'autre sens"
Une droite, lue par l'autre bout.
--- apres ---
Produit des deux pentes : la **corrélation au carré**. Il vaut 1 seulement si tout est aligné.
:::

:::estompe ref=K09 kp=QUANT-405.C2:sens montrer=0 figure=droites titre="D'où viennent 1 et 2,5"
**L'idée** : même covariance, deux variances différentes.
--- etape but="A par B" ---
La variance de B en bas.
--- etape but="B par A" ---
La variance de A en bas.
--- etape but="Le produit" ---
Loin de 1 ?
:::

:::manipuler ref=K11 kp=QUANT-405.C2:sens modele=fonction famille=affine m=2 p=0 x=0.2 x_min=0 x_max=1 x_pas=0.05 niveau=1.5 y_min=0 y_max=2.2 nom_x="corrélation" nom_y="pente de A sur B" sans=formule,racines masquer=antecedent titre="Le flou écrase la pente"
A bouge toujours deux fois plus que B.
:::

:::carte ref=K10 kp=QUANT-405.C2:sens titre="Les deux à la fois"
Un seul tableau de covariances.
:::

:::piege ref=K12 kp=QUANT-405.C2:sens confiance=oui titre="Des prix mal relevés"
Le hasard s'annule-t-il partout ?
--- apres ---
Que fait le bruit sur l'action qui explique ? Il **réduit** la pente, donc la couverture.
:::

:::recap refs=P2,K13/1 kp=QUANT-405.C2:sens titre="Retourner une pente"
:::

## À égalité {#S4}

:::predire ref=K14 kp=QUANT-405.C2:totaux figure=distances titre="Quel chemin vers la droite ?"
Trois façons de mesurer une erreur.
--- apres ---
**Moindres carrés totaux** : on réduit le plus court chemin. A et B se partagent l'erreur.
:::

:::estompe ref=K15 kp=QUANT-405.C2:totaux montrer=0 titre="Le ratio du milieu"
**L'idée** : trois petits calculs, dans l'ordre.
--- etape but="La différence" ---
A moins B.
--- etape but="La racine" ---
$3^2$, plus $4 \times 2^2$.
--- etape but="Le ratio" ---
Deux fois la covariance en bas.
:::

:::carte ref=K16 kp=QUANT-405.C2:totaux titre="La formule en Python"
Attention aux parenthèses.
:::

:::classer ref=K17 kp=QUANT-405.C2:totaux titre="Qui explique qui ?"
Que possèdes-tu déjà ?
:::

:::piege ref=K18 kp=QUANT-405.C2:totaux confiance=oui titre="Des euros aux centimes"
Étire un axe du dessin, dans ta tête.
--- apres ---
Le plus court chemin dépend-il de l'unité ? Oui : on met donc les deux prix à la même échelle.
:::

:::recap refs=P3,K19/1 kp=QUANT-405.C2:totaux titre="Le ratio à égalité"
:::

## Une promesse à vérifier {#S5}

:::predire ref=K20 kp=QUANT-405.C2:stable titre="1,2, puis 2,1"
De quel écart parle-t-on ?
--- apres ---
Un ratio qui change **déforme** l'écart. On le suit avec une fenêtre glissante.
:::

:::estompe ref=K21 kp=QUANT-405.C2:stable montrer=0 titre="Perdre sans que l'écart bouge"
**L'idée** : le vrai ratio décide de A, le tien décide de la couverture.
--- etape but="Le mouvement de A" ---
Avec le vrai ratio.
--- etape but="La couverture" ---
Avec le tien.
--- etape but="Le total" ---
Additionne, avec les signes.
:::

:::carte ref=K22 kp=QUANT-405.C2:stable titre="Suivre le ratio"
La même fenêtre pour les deux morceaux.
:::

:::piege ref=K23 kp=QUANT-405.C2:stable confiance=oui titre="Un ratio qui sait tout"
Que savait-on au premier jour ?
--- apres ---
Sur quels jours estimer le ratio ? Uniquement ceux d'**avant** la négociation.
:::

:::recap refs=P4,K24/1 kp=QUANT-405.C2:stable titre="Le coût d'un mauvais ratio"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=QUANT-405.C2:stable lire=def-ratio titre="Du nuage à la promesse"
Que regardes-tu en premier ?
:::

:::carte ref=K26 kp=QUANT-405.C2:stable titre="L'écart revient-il ?"
Le vrai juge d'un ratio.
:::

:::carte ref=K27 kp=QUANT-405.C2:ratio titre="Moins 0,6"
Que ferais-tu vraiment, dans ton compte ?
:::

:::piege ref=K29 kp=QUANT-405.C2:stable confiance=oui titre="Le jour et l'année"
Deux échelles de temps.
--- apres ---
Pourquoi le lien d'un jour paraît-il plus faible ? Un retard suffit à le brouiller.
:::

:::carte ref=K28 kp=QUANT-405.C2:totaux titre="« A sur B, ou B sur A ? »"
Une question piège, très courante.
:::

:::recap refs=K30/1,K30/2 kp=QUANT-405.C2:stable titre="Ajuster la vente"
:::
