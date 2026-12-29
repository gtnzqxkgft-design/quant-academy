## Avant d'écrire {#S1}

:::mission ref=K01 kp=REC-202.C5:temps retour=S8 titre="Le chronomètre part"
Une société à valoriser, quatre-vingt-dix minutes, une copie à rendre. Tu retournes la feuille.
--- apres ---
Une épreuve se gagne aux points, pas aux beaux calculs : on compte ses minutes avant de compter les millions.
:::

:::carte ref=K05 kp=REC-202.C5:temps titre="Le chemin de la copie"
Presque toutes les épreuves suivent le même ordre. Retrouve-le.
:::

## Des minutes contre des points {#S2}

:::carte ref=K02 kp=REC-202.C5:temps figure=minutes lire=def-cadence titre="Le prix d'un point"
Avant le premier calcul, un seul nombre à connaître.
:::

:::carte ref=K03/1 kp=REC-202.C5:temps titre="Ton budget pour une question"
Écris ce nombre dans la marge, à côté de chaque question.
:::

:::piege ref=K04 kp=REC-202.C5:temps confiance=oui titre="Encore deux minutes"
Tu as déjà donné beaucoup de temps à cette question. Abandonner fait mal.
--- apres ---
Le temps déjà perdu ne revient pas. Seule compte la question suivante : où sont les points les moins chers ?
:::

:::recap refs=P1,K03/2,K03/3 titre="Des minutes, vite"
:::

## Nettoyer les comptes {#S3}

:::carte ref=K06/1 kp=REC-202.C5:comptes lire=def-normalise titre="L'EBITDA de Halvorn"
Halvorn fabrique des composants de radar. Son année contient deux accidents, un bon et un mauvais.
:::

:::classer ref=K07 kp=REC-202.C5:comptes titre="Exceptionnel, vraiment ?"
Une seule question par ligne : la reverra-t-on l'an prochain ?
:::

:::carte ref=K08/1 kp=REC-202.C5:comptes lire=def-dette titre="Ce que l'acheteur devra payer"
Une dette ne porte pas toujours le nom de dette.
:::

:::recap refs=P2,K06/2,K08/2 titre="Nettoyer, encore"
:::

## Descendre jusqu'au flux {#S4}

:::estompe ref=K09 kp=REC-202.C5:flux montrer=0 titre="De l'EBITDA à la caisse"
**L'idée** : on calcule l'impôt, puis on corrige tout ce qui ne suit pas la caisse.
--- etape but="Après impôt" ---
$(60 - 20) \times 0{,}75 = 30$ M€.
--- etape but="Remettre l'amortissement" ---
$30 + 20 = 50$ M€.
--- etape but="Payer les machines et le BFR" ---
$50 - 24 - 6 = 20$ M€.
:::

:::predire ref=K11 kp=REC-202.C5:flux titre="Le stock qui fond"
Halvorn vend ses vieux stocks et se fait payer plus vite.
--- apres ---
Seule la **variation** du BFR touche la caisse. Il baisse : l'argent revient. Il monte : l'argent part.
:::

:::exemple ref=K10/1 kp=REC-202.C5:flux pourquoi_apres=1 titre="Quatre lignes, toujours les mêmes"
Exemple : EBITDA $100$, amortissements $20$, investissements $30$, hausse du BFR $8$. À toi ensuite.
--- etape but="Après impôt" ---
$(100 - 20) \times 0{,}75 = 60$.
--- etape but="Remettre l'amortissement" ---
$60 + 20 = 80$.
--- etape but="Payer les machines et le BFR" ---
$80 - 30 - 8 = 42$ M€.
:::

:::piege ref=K28 kp=REC-202.C5:flux confiance=oui titre="Quelle année ?"
Tu viens de calculer un flux. La formule de valeur t'attend.
--- apres ---
La formule prend le **prochain** flux. Oublier une année de croissance est l'erreur la plus discrète de l'épreuve.
:::

:::carte ref=K27/1 kp=REC-202.C5:flux lire=prop-valeur titre="Un an plus loin"
Une multiplication, et le flux est prêt.
:::

:::recap refs=P3,K10/2,K27/2 titre="Des flux, sans modèle"
:::

## Deux valeurs {#S5}

:::estompe ref=K12 kp=REC-202.C5:valeur montrer=0 titre="Halvorn, par ses flux"
**L'idée** : l'entreprise d'abord, puis la part des actionnaires, puis une seule action.
--- etape but="L'entreprise" ---
$\frac{21}{0{,}07} = 300$ M€.
--- etape but="Les actionnaires" ---
$300 - 80 = 220$ M€.
--- etape but="Une action" ---
$\frac{220}{20} = 11$ €.
:::

:::carte ref=K13/1 kp=REC-202.C5:valeur titre="Halvorn, par ses voisines"
Les sociétés du même secteur ont un prix. Emprunte-le.
:::

:::predire ref=K14 kp=REC-202.C5:valeur titre="Deux réponses, une copie"
Aucune des deux méthodes n'est fausse. Il faut pourtant écrire quelque chose.
--- apres ---
Une fourchette **commentée** vaut mieux qu'un nombre seul. L'écart parle : croissance, risque ou marge différents.
:::

:::recap refs=P4,K29/1,K13/2 titre="Valoriser, deux fois"
:::

## Dix secondes de contrôle {#S6}

:::carte ref=K16/1 kp=REC-202.C5:controle titre="Le multiple caché"
Chaque valeur trouvée par les flux contient un multiple. Sors-le.
:::

:::carte ref=K19/1 kp=REC-202.C5:controle titre="Une marge crédible ?"
Le contrôle le plus rapide de la copie.
:::

:::manipuler modele=secante f="2800/(x - 2)" a=6 a_min=5 a_max=12 a_pas=1 h=0.5 h_crans=0.5,1,2 x_min=4.5 x_max=14.5 y_min=0 y_max=1000 sans=derivee,formule masquer=taux nom_x="taux demandé, %" nom_y="valeur, M€" ref=K15 kp=REC-202.C5:controle titre="Un point de taux"
Glisse le taux de départ, puis l'écart. Regarde la hauteur tomber.
--- apres ---
Plus le taux est proche de la croissance, plus la valeur est fragile. Donne toujours un second taux.
:::

:::classer ref=K18 kp=REC-202.C5:controle titre="Trois filets de sécurité"
Chaque erreur de copie se fait prendre par un contrôle précis.
:::

:::piege ref=K17 kp=REC-202.C5:controle confiance=oui titre="Une action hors de prix"
Le calcul est posé, la calculatrice est formelle.
--- apres ---
Une calculatrice ne connaît pas les unités. Toi, si : écris « M€ », « millions d'actions », « € » à chaque ligne.
:::

:::recap refs=P5,K16/2,K30/1 titre="Contrôler, deux fois"
:::

## Cinq phrases {#S7}

:::predire ref=K20 kp=REC-202.C5:synthese titre="La première phrase"
Le correcteur est fatigué. Que veut-il lire tout de suite ?
--- apres ---
La **réponse** en premier. Le chemin intéresse seulement celui qui connaît déjà la destination.
:::

:::carte ref=K21 kp=REC-202.C5:synthese lire=def-synthese titre="Remettre la copie en ordre"
Cinq phrases, un seul bon ordre pour un lecteur pressé.
:::

:::carte ref=K22/1 kp=REC-202.C5:synthese titre="Le temps d'écrire"
Chronomètre-toi une fois, une minute, pour connaître ta vitesse.
:::

:::recap refs=P6,K22/2,K22/3 titre="Réserver la fin"
:::

## Comme en entretien {#S8}

:::estompe ref=K25 kp=REC-202.C5:valeur montrer=0 titre="Oxane, en trois minutes"
**L'idée** : nettoyer, multiplier, retirer la dette, partager. Rien d'autre.
--- etape but="Nettoyer" ---
$90 - 10 = 80$ M€.
--- etape but="Multiplier" ---
$7 \times 80 = 560$ M€.
--- etape but="Retirer, partager" ---
$\frac{560 - 110}{30} = 15$ €.
:::

:::carte ref=K26/1 kp=REC-202.C5:temps titre="La dernière demi-heure"
Le temps a filé. Refais ton budget avec ce qui reste.
:::

:::piege ref=K23 kp=REC-202.C5:synthese confiance=oui titre="Six minutes"
Un calcul inachevé t'appelle. La page de synthèse est blanche.
--- apres ---
Une page blanche ne rapporte rien. Écris « il manque la valeur par les multiples », et conclus avec le reste.
:::

:::carte ref=K24 kp=REC-202.C5:valeur titre="Défendre sa copie"
L'épreuve est souvent suivie d'un oral. La copie est sur la table.
:::

:::recap refs=K26/2,K13/3,K29/2 kp=REC-202.C5:valeur titre="Une dernière salve"
:::
