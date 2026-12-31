## L'annonce de Paul {#S1}

:::mission ref=K01 kp=LOG-201.C2:corriger retour=S4 titre="Combien de gourdes ?"
Paul vend, toi tu passes la commande au fournisseur. Elle part ce soir. Le stock n'a manqué aucun mois : chaque client a été servi. L'histoire est inventée.
--- apres ---
**Une erreur qui penche d'un côté est une information.** On garde l'annonce, on retire son excès habituel, puis on vérifie sur d'autres mois.
:::

:::predire ref=K02 kp=LOG-201.C2:biais titre="Anna et Boris"
Deux prévisions, quatre mois chacune. Tu ne peux en réparer qu'une.
--- apres ---
**La taille et le sens sont deux choses.** Une erreur qui va du même côté se retire. Une erreur qui change de côté demande une meilleure méthode, ou une marge.
:::

## La taille de l'erreur {#S2}

:::estompe ref=K03 kp=LOG-201.C2:erreur montrer=0 titre="Trois mois à relire"
**L'idée** : on veut savoir de combien on se trompe d'habitude, dans un sens ou dans l'autre. Ici, le stock n'a pas manqué : le vendu montre bien la demande.
--- etape but="Un écart" ---
Prévu, moins vendu. Garde le signe.
--- etape but="La taille moyenne" ---
Enlève les signes, ajoute, partage.
--- etape but="Ce que le nombre raconte" ---
Relis les trois écarts avant de répondre.
:::

:::carte ref=K04 kp=LOG-201.C2:erreur titre="Le signe enlevé"
Un collègue trouve que c'est une étape de trop.
:::

:::exemple ref=K05/3 kp=LOG-201.C2:erreur pourquoi_apres=1 titre="Un mois à 23 d'écart"
Deux mois trop hauts, un mois trop bas.
--- etape but="Les tailles" ---
$4 + 9 + 23 = 36$.
--- etape but="Le partage" ---
$36 \div 3 = 12$. Un mois a pourtant dépassé 20 : une moyenne n'est pas une limite.
:::

:::piege ref=K06 kp=LOG-201.C2:erreur confiance=oui titre="20 contre 8"
Le tableau ne montre que les deux erreurs, côte à côte.
--- apres ---
**Avant de comparer deux articles, rapporte l'erreur aux ventes.** Pour deux méthodes sur le même article, les pièces suffisent.
:::

:::carte ref=K07 kp=LOG-201.C2:erreur titre="Un seul gros raté"
Les deux méthodes sont à égalité dans le tableau. Pas dans l'atelier.
:::

:::recap refs=P1,K05/1 kp=LOG-201.C2:erreur titre="Des tailles, puis un partage"
:::

## Le sens de l'erreur {#S3}

:::estompe ref=K08 kp=LOG-201.C2:biais montrer=0 titre="De quel côté penche-t-on ?"
**L'idée** : cette fois, on laisse les excès et les manques se compenser, et on regarde ce qui reste.
--- etape but="Avec les signes" ---
Ajoute les écarts tels quels, puis partage.
--- etape but="Lire le signe" ---
Prévu moins vendu : quand est-ce positif ?
--- etape but="Sans les signes" ---
L'autre mesure, sur les mêmes mois.
:::

:::manipuler ref=K09 kp=LOG-201.C2:biais modele=fonction famille=affine m=15 p=0 x=2 x_min=0 x_max=12 x_pas=1 y_min=0 y_max=180 niveau=90 nom_x="mois" nom_y="gourdes en trop" sans=formule masquer=antecedent titre="L'étagère se remplit"
Quinze gourdes, personne ne les remarque. Avance dans les mois.
:::

:::carte ref=K10 kp=LOG-201.C2:biais titre="Un zéro sur le rapport"
Le chef est soulagé en le lisant.
:::

:::exemple ref=K11/3 kp=LOG-201.C2:biais pourquoi_apres=1 titre="Huit mois en deux totaux"
Prévu 2 000 en tout, vendu 1 720, sans rupture de stock. Pas besoin du détail des mois.
--- etape but="L'écart total" ---
$2\,000 - 1\,720 = 280$.
--- etape but="Par mois" ---
$280 \div 8 = 35$ : positif, donc on prévoit trop.
:::

:::piege ref=K12 kp=LOG-201.C2:biais confiance=oui titre="« C'est sûr »"
Ton collègue a déjà fait son idée sur Paul.
--- apres ---
**Peu de mois, peu de certitude.** Vérifie aussi que le stock n'a pas manqué. Un mois de rupture, on ne vend que ce que l'on a : la prévision paraît trop haute, alors que les clients en voulaient peut-être davantage.
:::

:::carte ref=K13 kp=LOG-201.C2:biais titre="Six mois sur six"
Le carnet s'est rempli. Les six écarts sont du même côté.
:::

:::recap refs=P2,K11/1 kp=LOG-201.C2:biais titre="Avec les signes"
:::

## Corriger, puis vérifier {#S4}

:::carte ref=K14 kp=LOG-201.C2:corriger titre="Redresser une annonce"
Tu connais son penchant, calculé sur des mois sans rupture de stock. L'annonce vient d'arriver.
:::

:::classer ref=K15 kp=LOG-201.C2:corriger titre="Un nombre, une part, ou rien"
Regarde comment l'écart se comporte quand la prévision grandit.
:::

:::exemple ref=K16/3 kp=LOG-201.C2:corriger pourquoi_apres=1 titre="2 400 annoncées, 1 800 vendues"
Le stock n'a pas manqué de l'année : les 1 800 ventes montrent bien la demande. Paul annonce maintenant 180.
--- etape but="La part vendue" ---
$1\,800 \div 2\,400 = 75$ %.
--- etape but="L'annonce corrigée" ---
$180 \times 0{,}75 = 135$. Avec des mois de rupture, cette part serait trop basse, et la correction ferait manquer encore plus.
:::

:::piege ref=K17 kp=LOG-201.C2:corriger confiance=oui titre="Un biais tout neuf : zéro"
Tu as envie d'envoyer le tableau à tout le monde.
--- apres ---
**Une correction se juge sur des mois qu'elle n'a pas vus.** Sur les siens, elle connaît déjà les réponses.
:::

:::estompe ref=K18 kp=LOG-201.C2:corriger montrer=0 titre="Trois mois gardés de côté"
**L'idée** : la même mesure, avant et après, sur des mois neufs.
--- etape but="Avant" ---
Les trois écarts, puis leur taille moyenne.
--- etape but="Après" ---
Refais les écarts avec les prévisions corrigées.
--- etape but="La décision" ---
Compare les deux erreurs entre elles.
:::

:::carte ref=K19 kp=LOG-201.C2:corriger titre="Un nombre et sa marge"
L'acheteuse attend ta réponse au téléphone.
:::

:::recap refs=P3,K16/1 kp=LOG-201.C2:corriger titre="La part qui se vend"
:::

## En parler sans accuser {#S5}

:::carte ref=K20 kp=LOG-201.C2:parler titre="En face de Paul"
Il a vu le tableau dépasser de ton dossier.
:::

:::classer ref=K21 kp=LOG-201.C2:parler titre="Trois raisons d'annoncer haut"
Il parle, tu écoutes. Chaque raison appelle une réponse différente. S'il cite un mois où le stock a manqué, note-le : le vendu de ce mois-là ne montre pas toute la demande, et il fausse le biais.
:::

:::exemple ref=K22/3 kp=LOG-201.C2:parler pourquoi_apres=1 titre="Une commande de 500, à 60 %"
Sans elle, on attend 800 ventes.
--- etape but="La part à compter" ---
$500 \times 0{,}6 = 300$.
--- etape but="La moyenne attendue" ---
$800 + 300 = 1\,100$. Dans les faits, ce sera plutôt autour de 800 ou de 1 300 : donne aussi ces deux cas.
:::

:::piege ref=K23 kp=LOG-201.C2:parler confiance=oui titre="La correction secrète"
Tu veux éviter une réunion pénible.
--- apres ---
**Une correction cachée invite l'autre à la contourner.** Dis ce que tu changes, de combien, et comment vous saurez si cela marche.
:::

:::carte ref=K24 kp=LOG-201.C2:parler titre="Trois phrases dans un rapport"
Une seule tiendra si Paul ouvre le tableau.
:::

:::carte ref=K25 kp=LOG-201.C2:parler titre="La prime"
L'idée plaît à tout le monde autour de la table.
:::

:::carte ref=K26 kp=LOG-201.C2:parler titre="Le mois de mars"
Il a raison sur les faits. Tu tiens la gomme.
:::

:::recap refs=P4,K22/1 kp=LOG-201.C2:parler titre="Ce qui n'est pas encore signé"
:::

## Comme en entretien {#S6}

:::predire ref=K28 kp=LOG-201.C2:corriger titre="« Que retenez-vous ? »"
On te donne deux nombres et dix secondes. Le stock n'a pas manqué dans l'année.
--- apres ---
**Un calcul, un doute, une marge.** On regarde si tu te sers du passé sans croire qu'il se répète à l'identique. Si l'on ne te dit rien des ruptures, pose la question.
:::

:::carte ref=K27 kp=LOG-201.C2:erreur titre="« Est-ce une bonne prévision ? »"
La question a l'air d'attendre un oui ou un non.
:::

:::predire ref=K29 kp=LOG-201.C2:parler titre="« Un collègue prévoit trop haut »"
On ne teste plus ton calcul.
--- apres ---
**Un fait, une question, une règle commune.** Prépare une histoire vraie où tu as montré un écart à quelqu'un sans le mettre en cause.
:::

:::carte ref=K30 kp=LOG-201.C2:biais titre="Deux nombres égaux"
Le recruteur montre deux cases du tableau, et se tait.
:::

:::recap refs=K16/2 kp=LOG-201.C2:corriger titre="Avant de partir"
:::
