## Convaincre sans tricher {#S1}

:::mission ref=K01 kp=QUANT-403.C6:hypothese retour=S6 titre="Quatorze pour cent, et alors ?"
Que voudrais-tu savoir avant de prêter ton argent ?
--- apres ---
Un résultat se juge avec ce qui l'entoure : la **question** posée d'avance, le nombre d'essais, les frais, le risque et la règle d'arrêt.
:::

:::predire ref=K02 kp=QUANT-403.C6:mesures figure=etages titre="Descendre les étages"
Tout ce qui n'est pas à toi s'en va.
--- apres ---
Ce qui reste, l'**alpha net**, est souvent le tiers du chiffre annoncé.
:::

## La question d'abord {#S2}

:::classer ref=K03 kp=QUANT-403.C6:hypothese titre="Trois phrases"
Laquelle peut être fausse demain ?
:::

:::piege ref=K04 kp=QUANT-403.C6:hypothese confiance=oui titre="Le meilleur de quarante"
Combien de « découvertes » sans aucun effet ?
--- apres ---
Le seuil de 1,96 suffit-il encore ? Il vaut pour **un** essai, décidé d'avance.
:::

:::carte ref=K06 kp=QUANT-403.C6:hypothese titre="Un seuil plus sévère"
Divise par le nombre d'essais.
:::

:::carte ref=K07 kp=QUANT-403.C6:hypothese lire=def-protocole titre="Dans quel ordre ?"
Le jugement vient en dernier.
:::

:::recap refs=P1,K05/1 kp=QUANT-403.C6:hypothese titre="Fausses découvertes"
:::

## Les bons chiffres {#S3}

:::predire ref=K08 kp=QUANT-403.C6:mesures titre="Celui qui fait mal"
Imagine son relevé de compte.
--- apres ---
On montre toujours le gain **avec** la pire perte.
:::

:::estompe ref=K09 kp=QUANT-403.C6:mesures montrer=0 titre="Douze ans, une preuve ?"
**L'idée** : la moyenne, comparée à son erreur.
--- etape but="L'erreur type" ---
La racine de 144.
--- etape but="Le score" ---
Moyenne ÷ erreur type.
--- etape but="Le verdict" ---
Après quarante essais.
:::

:::manipuler ref=K11 kp=QUANT-403.C6:mesures modele=fonction famille=affine m=-12 p=6 x=0 x_min=0 x_max=1 x_pas=0.1 y_min=-7 y_max=7 nom_x="frais par échange" nom_y="gain net" unite_x=% unite_y=% sans=formule masquer=racines titre="Combien de frais supportes-tu ?"
Augmente les frais, cran par cran.
:::

:::carte ref=K13 kp=QUANT-403.C6:mesures titre="Couper en blocs"
Chaque bloc a sa propre moyenne.
:::

:::carte ref=K14 kp=QUANT-403.C6:mesures titre="Le dernier bloc"
Lequel ressemble à demain ?
:::

:::exemple ref=K10/2 kp=QUANT-403.C6:mesures pourquoi_apres=1 titre="Un score de bout en bout"
196 mois, gain net 0,8 %, écart type 5,6 %.
--- etape but="La racine" ---
$\sqrt{196} = 14$.
--- etape but="L'erreur type" ---
$5{,}6 \div 14 = 0{,}4$ %.
--- etape but="Le score" ---
$0{,}8 \div 0{,}4 = 2$.
:::

:::recap refs=P2,K12/1 kp=QUANT-403.C6:mesures titre="Frais supportables"
:::

## Par rapport à quoi ? {#S4}

:::predire ref=K15 kp=QUANT-403.C6:comparer titre="0,8 contre 0,5"
Que possèdes-tu déjà ?
--- apres ---
On ne juge pas une stratégie seule, mais ce qu'elle **ajoute**.
:::

:::estompe ref=K16 kp=QUANT-403.C6:comparer montrer=0 titre="Sept pour cent, dont quatre"
**L'idée** : le marché d'abord, toi ensuite.
--- etape but="Le marché" ---
Bêta × gain du marché.
--- etape but="Toi" ---
Ce qui reste.
--- etape but="Le rapport" ---
Alpha ÷ son risque.
:::

:::carte ref=K19 kp=QUANT-403.C6:comparer titre="L'alpha, en Python"
Le bêta est déjà calculé.
:::

:::carte ref=K18 kp=QUANT-403.C6:comparer titre="Deux risques sans lien"
Ils ne s'additionnent pas.
:::

:::recap refs=P3,K17/1 kp=QUANT-403.C6:comparer titre="Deux alphas"
:::

## Décider {#S5}

:::predire ref=K21 kp=QUANT-403.C6:decider titre="La règle d'arrêt"
Quand es-tu le plus lucide ?
--- apres ---
On décide de la sortie **à froid**, avant la première perte.
:::

:::estompe ref=K22 kp=QUANT-403.C6:decider montrer=0 titre="Annoncer sans rêver"
**L'idée** : couper le ratio, puis le traduire en %.
--- etape but="Le ratio prudent" ---
La moitié.
--- etape but="L'année attendue" ---
Ratio × volatilité.
--- etape but="La mauvaise année" ---
Un écart type en dessous.
:::

:::classer ref=K20 kp=QUANT-403.C6:decider titre="Trois dossiers"
Que reste-t-il ? Est-ce neuf ? Est-ce prouvé ?
:::

:::piege ref=K25 kp=QUANT-403.C6:decider confiance=oui titre="Huit mois, −6 %"
Relis ton dossier avant de répondre.
--- apres ---
Une perte veut-elle dire que tu t'es trompé ? Pas si elle était écrite, avec sa taille.
:::

:::recap refs=P4,K23/1 kp=QUANT-403.C6:decider titre="Deux gains attendus"
:::

## Comme en entretien {#S6}

:::carte ref=K24 kp=QUANT-403.C6:decider titre="Deux pages, quatre parties"
Que lit-on en premier ?
:::

:::carte ref=K26 kp=QUANT-403.C6:decider titre="La dernière phrase"
Que doit faire le comité lundi ?
:::

:::carte ref=K27 kp=QUANT-403.C6:decider titre="Deux calculs, deux réponses"
Qui a raison ?
:::

:::piege ref=K28 kp=QUANT-403.C6:hypothese confiance=oui titre="La ligne manquante"
Que change le nombre d'essais ?
--- apres ---
Un dossier complet à une ligne près est-il complet ? Pas si cette ligne décide du reste.
:::

:::carte ref=K29 kp=QUANT-403.C6:decider titre="La page qui dérange"
Qui prendra le risque ?
:::

:::recap refs=K30/1,K30/2 kp=QUANT-403.C6:mesures titre="Du mois à l'année"
:::
