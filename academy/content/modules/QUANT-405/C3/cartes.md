## Un score, trois réponses {#S1}

:::mission ref=K01 kp=QUANT-405.C3:etats retour=S3 titre="Un score, trois réponses"
1,4 : acheter, vendre, attendre ?
--- apres ---
Une règle a une **mémoire**. Le même score ne dit pas la même chose selon ta position.
:::

:::predire ref=K02 kp=QUANT-405.C3:score titre="6 € de trop"
Est-ce beaucoup, pour cette paire-là ?
--- apres ---
**Score** : distance à la moyenne, comptée en écarts types.
:::

## Noter sans tricher {#S2}

:::estompe ref=K03 kp=QUANT-405.C3:score montrer=0 titre="Juger aujourd'hui avec hier"
**L'idée** : la règle se fabrique avant de mesurer.
--- etape but="La moyenne" ---
Quatre jours, tous passés.
--- etape but="Le score" ---
109, comparé à cette moyenne.
--- etape but="Le piège" ---
Aujourd'hui dans sa propre fenêtre.
:::

:::carte ref=K04 kp=QUANT-405.C3:score titre="La fenêtre s'arrête hier"
Où finit la tranche ?
:::

:::exemple ref=K05/2 kp=QUANT-405.C3:score pourquoi_apres=1 titre="Un écart bon marché"
Écart 25 €, moyenne 40 €, écart type 6 €.
--- etape but="La distance" ---
$25 - 40 = -15$ €.
--- etape but="Le score" ---
$-15 \div 6 = -2{,}5$ : on achète A, on vend B.
:::

:::piege ref=K06 kp=QUANT-405.C3:score confiance=oui figure=derive titre="La dérive invisible"
Dix jours de mémoire, six mois de voyage.
--- apres ---
Un score calme prouve-t-il que tout va bien ? Pas si la moyenne s'est déplacée avec l'écart.
:::

:::recap refs=P1,K05/1 kp=QUANT-405.C3:score titre="Calculer un score"
:::

## Dedans ou dehors {#S3}

:::predire ref=K07 kp=QUANT-405.C3:etats figure=seuils titre="Quatre soirs"
Le score redescend. Que fais-tu à 1,5 ?
--- apres ---
Un seuil pour **entrer**, un autre pour **sortir**. Entre les deux, on ne touche à rien.
:::

:::estompe ref=K08 kp=QUANT-405.C3:etats montrer=0 titre="Six soirs, trois états"
**L'idée** : suivre la position, pas seulement le score.
--- etape but="Premier signal" ---
Cher ou bon marché ?
--- etape but="Le retour" ---
Le score change de signe.
--- etape but="L'autre sens" ---
Tu es entré la veille.
:::

:::carte ref=K09 kp=QUANT-405.C3:etats titre="La règle en dix lignes"
`p` se souvient de la veille.
:::

:::manipuler ref=K10 kp=QUANT-405.C3:etats modele=fonction famille=trinome a=-20 b=80 c=-35 x=1 x_min=0.5 x_max=3.5 x_pas=0.25 y_min=-5 y_max=55 nom_x="seuil d'entrée" nom_y="gain annuel" sans=racines,delta,sommet,formule titre="Ni trop tôt, ni trop tard"
Monte sur la colline.
:::

:::piege ref=K11 kp=QUANT-405.C3:etats confiance=oui titre="Le programme têtu"
Lis la règle comme une machine.
--- apres ---
Que manque-t-il après un arrêt ? Un temps d'attente, sinon la machine rejoue la même perte.
:::

:::recap refs=P2,K13/1 kp=QUANT-405.C3:etats titre="Du score aux euros"
:::

## Trois portes de sortie {#S4}

:::predire ref=K14 kp=QUANT-405.C3:arret titre="Et si l'écart s'ouvre encore ?"
Tu paries sur un retour. Il ne vient pas.
--- apres ---
**Arrêt de perte** : le score où tu admets t'être trompé, fixé avant d'entrer.
:::

:::estompe ref=K15 kp=QUANT-405.C3:arret montrer=0 titre="Gagner deux, perdre trois"
**L'idée** : combien de réussites faut-il ?
--- etape but="Une réussite" ---
De l'entrée à la sortie.
--- etape but="Dix opérations" ---
Gains, moins pertes.
--- etape but="Le minimum" ---
La perte, sur le total des deux.
:::

:::carte ref=K16 kp=QUANT-405.C3:arret titre="La première porte ouverte"
Trois `return`, dans l'ordre.
:::

:::classer ref=K17 kp=QUANT-405.C3:arret titre="Pourquoi es-tu sorti ?"
Regarde le jour, puis le score.
:::

:::piege ref=K19 kp=QUANT-405.C3:arret confiance=oui titre="Un jour trop tôt"
Que sais-tu des autres fois ?
--- apres ---
Une règle se juge-t-elle sur une opération ? Non : sur toutes, les sauvées comme les ratées.
:::

:::recap refs=P3,K18/1 kp=QUANT-405.C3:arret titre="Combien devrait-il rester ?"
:::

## La bonne taille {#S5}

:::predire ref=K20 kp=QUANT-405.C3:taille titre="La calme et l'agitée"
Même risque, pas même nombre.
--- apres ---
Plus l'écart est agité, plus la position est **petite**.
:::

:::estompe ref=K21 kp=QUANT-405.C3:taille montrer=0 titre="Partir de la perte"
**L'idée** : combien peux-tu perdre sans trembler ?
--- etape but="Par unité" ---
De l'entrée à l'arrêt.
--- etape but="Combien d'unités" ---
Perte acceptée, divisée.
--- etape but="En face" ---
De l'entrée à la sortie.
:::

:::carte ref=K22 kp=QUANT-405.C3:taille titre="La taille en Python"
Des écarts types aux euros.
:::

:::piege ref=K23 kp=QUANT-405.C3:taille confiance=oui titre="Un été très calme"
Que se passe-t-il en septembre ?
--- apres ---
Le calme autorise-t-il d'immenses positions ? Une limite de taille protège du réveil.
:::

:::recap refs=P4,K24/1 kp=QUANT-405.C3:taille titre="Combien d'unités ?"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=QUANT-405.C3:taille lire=def-regle titre="Chaque soir, dans l'ordre"
Que vérifies-tu avant de rêver à une nouvelle position ?
:::

:::carte ref=K26 kp=QUANT-405.C3:taille titre="Ne pas s'acharner"
Un interrupteur en plus.
:::

:::carte ref=K12 kp=QUANT-405.C3:etats titre="Le moins d'ordres possible"
Quel couple est le plus patient ?
:::

:::carte ref=K29 kp=QUANT-405.C3:arret titre="Combien de temps attendre ?"
Compte en demi-vies.
:::

:::piege ref=K28 kp=QUANT-405.C3:taille confiance=oui titre="Le meilleur de 2 000"
Qui choisit le gagnant ?
--- apres ---
Que vaut un réglage choisi après coup ? On garde des seuils ronds, et on vérifie leurs voisins.
:::

:::carte ref=K27 kp=QUANT-405.C3:taille titre="« Pourquoi 2 ? »"
Une question courte, une réponse courte.
:::

:::recap refs=K30/1,K30/2 kp=QUANT-405.C3:taille titre="Ce que rapporte une règle"
:::
