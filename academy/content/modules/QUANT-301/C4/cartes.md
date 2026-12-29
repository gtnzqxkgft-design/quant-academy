## Une ligne contre un million de tirages {#S1}

:::mission ref=K01 kp=QUANT-301.C4:formule retour=S6 titre="Trois chemins, un seul prix"
Simulation, arbre, formule : 10,45 € à chaque fois.
--- apres ---
La formule de **Black et Scholes** est la moyenne actualisée des gains, calculée exactement avec la loi lognormale.
:::

:::predire ref=K02 kp=QUANT-301.C4:formule titre="Un call en deux morceaux"
Recevoir l'action, payer le prix d'exercice.
--- apres ---
Deux morceaux, donc deux termes : c'est toute la structure de la formule.
:::

## Calculer avec la formule {#S2}

:::exemple ref=K03/1 kp=QUANT-301.C4:formule pourquoi_apres=2 titre="La distance d2"
$\ln(S_0/K) = 0{,}04$, $r - \sigma^2/2 = 0{,}01$, $\sigma = 0{,}2$, un an.
--- etape but="Le milieu de la cloche" ---
Le logarithme monte en moyenne de $0{,}01$.
--- etape but="La distance au seuil" ---
$0{,}04 + 0{,}01 = 0{,}05$.
--- etape but="En écarts-types" ---
$d_2 = 0{,}05 \div 0{,}2 = 0{,}25$.
:::

:::estompe ref=K04 kp=QUANT-301.C4:formule montrer=0 titre="Le call à 10,45 €"
**L'idée** : deux distances, deux lectures de table, une soustraction.
--- etape but="d2" ---
Distance entre la cloche et le seuil.
--- etape but="d1" ---
Un écart-type de plus que $d_2$.
--- etape but="Le prix" ---
L'action reçue, moins le prix d'exercice actualisé.
:::

:::manipuler ref=K06 kp=QUANT-301.C4:formule modele=fonction famille=affine m=40 p=0 x=0.1 x_min=0 x_max=0.6 x_pas=0.05 niveau=12 y_min=0 y_max=26 nom_x="volatilité" nom_y="prix du call" unite_y=€ sans=formule,racines masquer=antecedent titre="Du prix à la volatilité"
Fais monter la volatilité, et regarde le prix suivre.
:::

:::recap refs=P1,K07/1 kp=QUANT-301.C4:formule titre="La formule, en nombres"
:::

## Lire chaque terme {#S3}

:::predire ref=K08 kp=QUANT-301.C4:termes figure=zone titre="Payer, peut-être"
Le prix d'exercice n'est payé que dans une partie des cas.
--- apres ---
$K e^{-rT} N(d_2)$ : un paiement, dans les cas d'exercice seulement, vu d'aujourd'hui.
:::

:::carte ref=K09/1 kp=QUANT-301.C4:termes lire=prop-termes titre="Un billet sur un seuil"
Une somme fixe, si l'action finit assez haut.
:::

:::classer ref=K10 kp=QUANT-301.C4:termes titre="Trois morceaux, trois sens"
La formule se lit comme une phrase.
:::

:::piege ref=K05 kp=QUANT-301.C4:termes confiance=oui titre="56 % de chances ?"
Un chiffre très tentant.
--- apres ---
$N(d_2)$ vit sous la probabilité **risque-neutre**. Pour un vrai pronostic, il manque le rendement attendu.
:::

:::piege ref=K11 kp=QUANT-301.C4:termes confiance=oui titre="Se couvrir, avec lequel ?"
Deux nombres proches, deux rôles différents.
--- apres ---
On se couvre avec $N(d_1)$ : c'est le $\Delta$ de l'arbre, quand les pas deviennent infiniment courts.
:::

:::recap refs=P2,K13/1 kp=QUANT-301.C4:termes titre="Les deux poids"
:::

## Put, parité, dividende {#S4}

:::predire ref=K14 kp=QUANT-301.C4:put titre="Le put sans refaire le calcul"
Tu connais déjà le call.
--- apres ---
La **parité** donne le put gratuitement : $P = C - S_0 + K e^{-rT}$.
:::

:::carte ref=K15/1 kp=QUANT-301.C4:put lire=prop-put titre="Ou bien directement"
La même idée, avec les cas où l'action finit bas.
:::

:::estompe ref=K16 kp=QUANT-301.C4:put montrer=0 titre="Avec un dividende continu"
**L'idée** : le détenteur du call ne touche pas les dividendes.
--- etape but="L'action corrigée" ---
On retire la valeur des dividendes à venir.
--- etape but="Le premier terme" ---
L'action corrigée, fois $N(d_1)$.
--- etape but="Le prix" ---
On retire le second terme, inchangé.
:::

:::piege ref=K17 kp=QUANT-301.C4:put confiance=oui titre="Une bonne nouvelle ?"
Plus de dividende pour les actionnaires.
--- apres ---
Un dividende quitte l'action **avant** l'échéance. Le call y perd, le put y gagne.
:::

:::recap refs=P3,K18/1 kp=QUANT-301.C4:put titre="D'un prix à l'autre"
:::

## Comment le prix réagit {#S5}

:::predire ref=K19 kp=QUANT-301.C4:reaction titre="Un exercice presque certain"
L'action est très au-dessus du prix d'exercice.
--- apres ---
Quand les deux poids valent 1, le call devient une **obligation** d'acheter.
:::

:::classer ref=K20 kp=QUANT-301.C4:reaction titre="Un seul nombre change"
Volatilité, prix d'exercice, taux.
:::

:::piege ref=K21 kp=QUANT-301.C4:reaction confiance=oui titre="Quatre fois plus de temps"
Le même call, une échéance bien plus lointaine.
--- apres ---
Le prix suit la **racine** du temps, comme l'incertitude.
:::

:::carte ref=K23/1 kp=QUANT-301.C4:reaction lire=prop-echelle titre="Changer d'échelle"
Une action trois fois plus chère, un prix d'exercice aussi.
:::

:::recap refs=P4,K22/1 kp=QUANT-301.C4:reaction titre="La règle des 0,4"
:::

## Comme un quant {#S6}

:::carte ref=K24 kp=QUANT-301.C4:formule titre="La démonstration, dans l'ordre"
Cinq lignes mélangées.
:::

:::carte ref=K25 kp=QUANT-301.C4:put titre="Un affichage suspect"
Le logiciel a parlé. Le crois-tu ?
:::

:::carte ref=K12/1 kp=QUANT-301.C4:termes titre="La dette de la copie"
Des actions, et de l'argent emprunté.
:::

:::carte ref=K27/1 kp=QUANT-301.C4:termes titre="Copier un put"
Tu connais $N(d_1)$ pour le call.
:::

:::recap refs=K29,K30 kp=QUANT-301.C4:termes titre="Avant de continuer"
:::
