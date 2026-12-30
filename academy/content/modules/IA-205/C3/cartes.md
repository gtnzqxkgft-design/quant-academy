## Quatre secondes en moyenne {#S1}

:::mission ref=K01 kp=IA-205.C3:centile retour=S2 titre="Dix clients"
Lis les dix nombres avant de répondre.
--- apres ---
**Une moyenne peut décrire quelqu'un qui n'existe pas.** Tu sauras lire une médiane et un 95e centile, trouver l'étape qui fait attendre, et la raccourcir sans abîmer les réponses.
:::

:::predire ref=K02 kp=IA-205.C3:client titre="Un bon chiffre"
Il est affiché en vert, en haut de l'écran.
--- apres ---
Un pourcentage paraît petit. **Transforme-le en personnes par jour** avant de décider s'il l'est.
:::

## Médiane et 95e centile {#S2}

:::estompe ref=K03 kp=IA-205.C3:centile montrer=0 titre="Le temps du milieu"
**L'idée** : on range, puis on regarde la place du milieu.
--- etape but="Le milieu" ---
Range les sept temps d'abord.
--- etape but="Un temps extrême" ---
Que change-t-il au milieu ?
:::

:::carte ref=K04 kp=IA-205.C3:centile figure=rangs titre="Le client sur vingt"
Rangés du plus court au plus long.
:::

:::exemple ref=K05/3 kp=IA-205.C3:centile pourquoi_apres=1 titre="Mille deux cents temps"
Rangés, du plus court au plus long.
--- etape but="Le rang" ---
$1200 \times 0.95 = 1140$.
--- etape but="Ce qu'il dit" ---
Le temps lu à ce rang : 60 demandes seulement ont attendu davantage.
:::

:::carte ref=K06 kp=IA-205.C3:centile titre="Régulier, ou rapide ?"
Deux colonnes, deux histoires.
:::

:::piege ref=K07 kp=IA-205.C3:centile confiance=oui titre="« 1,8 seconde »"
Le chiffre est exact, vérifié deux fois.
--- apres ---
Quels nombres donner à la place ? **La médiane, le 95e centile, et le nombre de demandes.** Trois nombres, une ligne.
:::

:::recap refs=P1,K05/1 kp=IA-205.C3:centile titre="Les rangs"
:::

## Du centile au client {#S3}

:::exemple ref=K08/3 kp=IA-205.C3:client pourquoi_apres=1 titre="Quatorze appels"
Chacun est rapide 95 fois sur 100.
--- etape but="Tous rapides" ---
$0.95^{14} \approx 0.49$.
--- etape but="Ce que vit la personne" ---
Une page sur deux est lente. Chaque appel, seul, semblait pourtant très bien.
:::

:::carte ref=K09 kp=IA-205.C3:client titre="Au-dessus de la limite"
Une part, pas une impression.
:::

:::carte ref=K10 kp=IA-205.C3:client titre="Ce qu'il reste de marge"
Nous sommes jeudi, la semaine n'est pas finie.
:::

:::carte ref=K11 kp=IA-205.C3:client titre="Le milieu ne bouge pas"
Deux courbes, une seule monte.
:::

:::piege ref=K12 kp=IA-205.C3:client confiance=oui titre="« 5 %, c'est normal »"
Le mot « normal » est confortable.
--- apres ---
Comment le voir dans le journal ? **Range les demandes lentes par type de client, puis par taille de dossier.** Le motif saute aux yeux.
:::

:::recap refs=P2,K08/1 kp=IA-205.C3:client titre="Les personnes"
:::

## L'étape qui fait attendre {#S4}

:::estompe ref=K13 kp=IA-205.C3:etape montrer=0 titre="Trois étapes"
**L'idée** : la plus grande part d'abord.
--- etape but="Le total" ---
Additionne, puis convertis.
--- etape but="Un petit gain" ---
Compare ce que tu enlèves au total.
--- etape but="Le bon choix" ---
Où part l'essentiel du temps ?
:::

:::estompe ref=K14 kp=IA-205.C3:etape montrer=2 titre="Trouver la plus longue"
**L'idée** : comparer des durées, rendre un nom.
--- etape but="Ce que l'on parcourt" ---
Les noms des étapes.
--- etape but="Ce que l'on compare" ---
La durée rangée sous chaque nom.
--- etape but="Écrire la ligne" ---
Comment dire à `max` de comparer les durées ?
:::

:::exemple ref=K15/3 kp=IA-205.C3:etape pourquoi_apres=1 titre="Deux fois plus rapide"
5 000 ms, dont 4 000 pour le modèle.
--- etape but="Le modèle" ---
$4000 \div 2 = 2000$ ms.
--- etape but="Le total" ---
$1000 + 2000 = 3000$ ms. Deux fois plus rapide sur une étape, 40 % seulement en tout.
:::

:::carte ref=K16 kp=IA-205.C3:etape titre="Longue réponse, longue attente"
Même question, même modèle.
:::

:::carte ref=K17 kp=IA-205.C3:etape titre="Le premier de la journée"
À 7 h 02, douze secondes. À 7 h 03, une seule.
:::

:::piege ref=K18 kp=IA-205.C3:etape confiance=oui titre="« C'est le modèle »"
Tout le monde est d'accord dans la salle.
--- apres ---
Que faire contre une file ? **Plus de demandes traitées à la fois, ou moins de demandes à traiter.** Le modèle, lui, ne change pas.
:::

:::recap refs=P3,K15/1 kp=IA-205.C3:etape titre="La plus longue"
:::

## Faire attendre moins {#S5}

:::exemple ref=K19/3 kp=IA-205.C3:mieux pourquoi_apres=1 titre="Trois recherches ensemble"
1 200, 700 et 100 ms.
--- etape but="L'une après l'autre" ---
$1200 + 700 + 100 = 2000$ ms.
--- etape but="En même temps" ---
La plus longue commande : 1 200 ms. Tu gagnes 800 ms sans rien accélérer.
:::

:::classer ref=K20 kp=IA-205.C3:mieux titre="Un remède par cause"
Que vit la personne pendant ce temps ?
:::

:::carte ref=K21 kp=IA-205.C3:mieux titre="Du premier au dernier jeton"
Un départ, puis un rythme.
:::

:::manipuler ref=K22 kp=IA-205.C3:mieux modele=fonction famille=affine m=30 p=0 x=0 x_min=0 x_max=12 x_pas=1 y_min=0 y_max=380 nom_x="secondes" nom_y="mots affichés" niveau=240 sans=formule,racines masquer=antecedent titre="La réponse s'écrit"
Avance seconde par seconde.
:::

:::carte ref=K23 kp=IA-205.C3:mieux titre="Même durée, autre effet"
Huit secondes devant une roue, ou huit secondes de lecture.
:::

:::carte ref=K24 kp=IA-205.C3:mieux titre="Ne pas recalculer"
La même question, quarante fois ce matin.
:::

:::carte ref=K25 kp=IA-205.C3:mieux titre="Midi, nouveau tarif"
Tout est très rapide, ce jour-là.
:::

:::piege ref=K26 kp=IA-205.C3:mieux confiance=oui titre="Trois fois plus rapide"
Pendant la démonstration, tout le monde sourit.
--- apres ---
Comment trier les questions simples ? **Avec ton jeu de test** : note la justesse du petit modèle, question par question, avant de lui en confier.
:::

:::recap refs=P4,K19/1 kp=IA-205.C3:mieux titre="Les remèdes"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-205.C3:centile titre="« Est-il rapide ? »"
Un oui ne vaut rien ici.
--- apres ---
Ajoute la limite que tu t'es fixée : **« et nous promettons moins de 4 secondes, 95 fois sur 100 »**.
:::

:::predire ref=K28 kp=IA-205.C3:client titre="Un mot savant"
Il fronce les sourcils au mot « centile ».
--- apres ---
Garde cette habitude partout : **une mesure, puis des personnes**.
:::

:::carte ref=K29 kp=IA-205.C3:etape titre="Par où commencer ?"
On te propose déjà d'acheter un serveur.
:::

:::piege ref=K30 kp=IA-205.C3:mieux confiance=oui titre="Une attente divisée"
Un avant, un après.
--- apres ---
Pourquoi parler de justesse ici ? **Parce qu'un gain de temps payé en erreurs n'est pas un gain.** Dis-le avant qu'on te le demande.
:::

:::recap refs=K05/2,K19/2 kp=IA-205.C3:mieux titre="Avant les alertes"
:::
