## Bien choisi, ou bien porté ? {#S1}

:::mission ref=K01 kp=QUANT-404.C1:marche retour=S6 titre="Tout le monde a gagné 3 %"
Sépare ton choix de la marée.
--- apres ---
Un rendement est un empilement : le marché, le secteur, puis une petite part propre à l'entreprise. L'arbitrage statistique ne parie que sur cette dernière part.
:::

:::predire ref=K02 kp=QUANT-404.C1:neutre titre="Une banque contre une autre"
Compte les deux côtés.
--- apres ---
Acheter une action et en vendre une autre qui lui ressemble retire presque tout le marché.
:::

## Retirer le marché {#S2}

:::predire ref=K03 kp=QUANT-404.C1:marche figure=nuage titre="Prévu, puis observé"
La droite donne le mouvement attendu.
--- apres ---
**Résidu** = rendement observé − bêta × rendement du marché.
:::

:::carte ref=K04/1 kp=QUANT-404.C1:marche lire=def-residu titre="Ce que le marché n'explique pas"
Prévois d'abord, soustrais ensuite.
:::

:::carte ref=K05 kp=QUANT-404.C1:marche titre="Une liste de résidus"
Jour après jour, la même formule.
:::

:::estompe ref=K06 kp=QUANT-404.C1:marche montrer=0 titre="Du bêta au résidu"
**L'idée** : estimer, prévoir, soustraire.
--- etape but="Le bêta" ---
Covariance sur variance du marché.
--- etape but="Le rendement attendu" ---
Bêta fois marché.
--- etape but="Le résidu" ---
Observé moins attendu.
:::

:::piege ref=K07 kp=QUANT-404.C1:marche confiance=oui titre="Un bêta venu du futur"
Compare les dates.
--- apres ---
Qui connaissait ce bêta en 2018 ? Personne. On l'estime sur une fenêtre qui se termine **avant** chaque décision.
:::

:::recap refs=P1,K08/1 kp=QUANT-404.C1:marche titre="Résidu et volatilité"
:::

## Retirer le secteur {#S3}

:::predire ref=K09 kp=QUANT-404.C1:secteur titre="La banque qui traîne"
Regarde ses voisines.
--- apres ---
Le même chiffre peut être une bonne ou une mauvaise nouvelle : tout dépend du groupe de comparaison.
:::

:::exemple ref=K10/1 kp=QUANT-404.C1:secteur pourquoi_apres=1 titre="Trois actions, une moyenne"
Un secteur fait 9 %, 4 % et 2 %. Résidu de la première ?
--- etape but="La moyenne du secteur" ---
$(9 + 4 + 2) \div 3 = 5$ %.
--- etape but="L'écart" ---
$9 - 5 = 4$ %.
:::

:::carte ref=K11 kp=QUANT-404.C1:secteur titre="À chacun son secteur"
Une moyenne par groupe, pas une seule pour tous.
:::

:::estompe ref=K12 kp=QUANT-404.C1:secteur montrer=0 figure=couches titre="Une couche après l'autre"
**L'idée** : enlever ce qui est commun, du plus large au plus étroit.
--- etape but="Le marché" ---
Bêta fois marché.
--- etape but="Le secteur" ---
Ses 3 points de plus.
--- etape but="Le reste" ---
À qui appartient-il ?
:::

:::piege ref=K13 kp=QUANT-404.C1:secteur confiance=oui titre="Seule dans son secteur"
Fais le calcul avec un seul nombre.
--- apres ---
À qui la compares-tu ? À elle-même. Un résidu toujours nul n'est pas une bonne nouvelle, c'est une absence d'information.
:::

:::recap refs=P2,K14/1 kp=QUANT-404.C1:secteur titre="Écart et somme nulle"
:::

## Des mouvements communs sans nom {#S4}

:::predire ref=K15 kp=QUANT-404.C1:composante titre="Sans indice ni secteurs"
Que voit-on dans 200 colonnes de rendements ?
--- apres ---
L'analyse en composantes principales trouve seule les mouvements communs. Elle ne leur donne pas de nom.
:::

:::carte ref=K16 kp=QUANT-404.C1:composante lire=met-composantes titre="Quatre étapes"
Du plus brut au résidu.
:::

:::carte ref=K17 kp=QUANT-404.C1:composante titre="Retirer une composante"
Une grille entière, d'un seul coup.
:::

:::manipuler ref=K32 kp=QUANT-404.C1:composante modele=fonction famille=exponentielle u0=40 taux=-0.5 x=0 x_min=0 x_max=6 x_pas=1 niveau=5 y_min=0 y_max=44 nom_x="composantes" nom_y="reste commun" unite_y=% lettre=t sans=formule masquer=antecedent titre="Combien en retirer ?"
Retire les composantes une par une.
:::

:::piege ref=K19 kp=QUANT-404.C1:composante confiance=oui titre="25 composantes sur 30"
Pousse l'idée jusqu'au bout.
--- apres ---
Que resterait-il avec 30 composantes retirées sur 30 ? Rien du tout. Ce que tu effaces contient aussi ton signal.
:::

:::recap refs=P3,K18/1 kp=QUANT-404.C1:composante titre="Charge et part expliquée"
:::

## Un portefeuille neutre {#S5}

:::predire ref=K21 kp=QUANT-404.C1:neutre titre="100 € contre 100 €"
Les deux actions n'ont pas la même sensibilité.
--- apres ---
**Neutre en euros** et **neutre en bêta** sont deux choses différentes.
:::

:::carte ref=K22/1 kp=QUANT-404.C1:neutre lire=prop-neutre titre="La bonne taille de vente"
Raisonne en « euros fois bêta ».
:::

:::estompe ref=K23 kp=QUANT-404.C1:neutre montrer=0 titre="Le marché s'annule"
**L'idée** : calculer chaque côté, puis additionner.
--- etape but="Le gain sur A" ---
Montant, bêta, marché.
--- etape but="La perte sur B" ---
Une vente perd quand le prix monte.
--- etape but="Ce qui reste" ---
Seule la part propre compte.
:::

:::carte ref=K25/1 kp=QUANT-404.C1:neutre titre="Trois positions"
Une vente a un signe moins.
:::

:::piege ref=K24 kp=QUANT-404.C1:neutre confiance=oui titre="Bêta nul, risque nul ?"
Imagine des achats dans un secteur, des ventes dans un autre.
--- apres ---
Quel risque as-tu retiré ? Un seul. Les autres sont toujours là, et le bêta lui-même peut changer demain.
:::

:::recap refs=P4,K22/2 kp=QUANT-404.C1:neutre titre="Deux couvertures"
:::

## Comme un quant {#S6}

:::carte ref=K26/1 kp=QUANT-404.C1:marche titre="Perdre, et avoir raison"
Sépare les deux parts, puis passe en euros.
:::

:::carte ref=K27 kp=QUANT-404.C1:neutre titre="Une couverture pour tout le portefeuille"
Une seule position sur l'indice.
:::

:::carte ref=K28 kp=QUANT-404.C1:composante titre="Un jour de panique"
Qu'arrive-t-il aux charges d'hier ?
:::

:::carte ref=K29/1 kp=QUANT-404.C1:secteur titre="Un pari caché dans un total nul"
Compte secteur par secteur.
:::

:::carte ref=K30 kp=QUANT-404.C1:marche titre="Quelle fenêtre ?"
Entre le hasard et le passé lointain.
:::

:::carte ref=K31/1 kp=QUANT-404.C1:neutre titre="Beaucoup de petits paris"
Des hasards séparés se compensent.
:::

:::recap refs=K25/2,K31/2 kp=QUANT-404.C1:neutre titre="Deux derniers contrôles"
:::
