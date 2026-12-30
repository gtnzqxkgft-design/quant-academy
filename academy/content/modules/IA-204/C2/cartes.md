## Deux outils sans étiquette {#S1}

:::mission ref=K01 kp=IA-204.C2:decrire retour=S2 titre="outil1, outil2"
Le collègue qui les a écrits est en vacances.
--- apres ---
**Un outil est un contrat.** Un nom clair, une description utile, des arguments vérifiés, des erreurs qui aident, et le moins de droits possible.
:::

:::predire ref=K02 kp=IA-204.C2:arguments titre="Moins cinquante euros"
Le client attend son remboursement.
--- apres ---
Un outil doit lire chaque demande **comme si elle venait d'un inconnu**. Le modèle peut se tromper, et quelqu'un peut le tromper.
:::

## Nommer et décrire {#S2}

:::classer ref=K03 kp=IA-204.C2:decrire titre="Le bon nom"
Lis-le à voix haute, sans rien d'autre.
:::

:::exemple ref=K04/3 kp=IA-204.C2:decrire pourquoi_apres=1 titre="Huit descriptions, quatre tours"
120 jetons par description.
--- etape but="Par tour" ---
$8 \times 120 = 960$ jetons.
--- etape but="En tout" ---
$960 \times 4 = 3840$ jetons, avant même la première réponse.
:::

:::carte ref=K05 kp=IA-204.C2:decrire titre="La bonne description"
Le modèle a trois secondes et vingt outils.
:::

:::carte ref=K06 kp=IA-204.C2:decrire titre="La fiche d'un outil"
Du plus général au plus précis.
:::

:::piege ref=K07 kp=IA-204.C2:decrire confiance=oui titre="Chercher, ou trouver ?"
L'un lit la base, l'autre le fichier du mois.
--- apres ---
Combien d'outils pour commencer ? **Trois à cinq.** Ajoute le sixième le jour où il manque vraiment.
:::

:::recap refs=P1,K04/1 kp=IA-204.C2:decrire titre="Les descriptions"
:::

## Vérifier les arguments {#S3}

:::classer ref=K08 kp=IA-204.C2:arguments figure=portes titre="Trois demandes"
Le type, puis les bornes.
:::

:::carte ref=K09 kp=IA-204.C2:arguments titre="Le gardien"
Une fonction courte, juste avant l'argent.
:::

:::exemple ref=K10/3 kp=IA-204.C2:arguments pourquoi_apres=1 titre="Quatre cents demandes"
20 de mauvais type, 12 hors des bornes.
--- etape but="Celles qui passent" ---
$400 - 20 - 12 = 368$.
--- etape but="La part" ---
$368 \div 400 = 0.92$ : 92 %.
:::

:::estompe ref=K11 kp=IA-204.C2:arguments montrer=0 titre="Une rue, ou un numéro ?"
**L'idée** : enlève au modèle les occasions de se tromper.
--- etape but="Avant" ---
La part de demandes ratées.
--- etape but="Le gain" ---
Avant moins après, en points.
--- etape but="La raison" ---
Que peut vérifier ton programme ?
:::

:::carte ref=K12 kp=IA-204.C2:arguments titre="Une commande entière"
Un seul outil, et il sait tout faire.
:::

:::piege ref=K13 kp=IA-204.C2:arguments confiance=oui titre="Toujours bien formé"
La documentation du fournisseur le promet.
--- apres ---
Que reste-t-il à vérifier ? **Le sens** : ce client existe-t-il, ce montant est-il possible, cette date est-elle à venir ?
:::

:::recap refs=P2,K10/1 kp=IA-204.C2:arguments titre="Les vérifications"
:::

## Des erreurs qui aident {#S4}

:::classer ref=K14 kp=IA-204.C2:erreurs titre="La phrase qui répare"
Mets-toi à la place de celui qui doit corriger.
:::

:::exemple ref=K15/3 kp=IA-204.C2:erreurs pourquoi_apres=1 titre="85 %, puis un second essai"
Le modèle rattrape 40 % des échecs.
--- etape but="Les échecs" ---
$100 - 85 = 15$ sur cent.
--- etape but="Les rattrapés" ---
$0.4 \times 15 = 6$. Au final, 91 %.
:::

:::carte ref=K16 kp=IA-204.C2:erreurs titre="Attraper, puis raconter"
Le programme ne tombe plus.
:::

:::carte ref=K17 kp=IA-204.C2:erreurs titre="Une liste vide"
Deux crochets, et rien dedans.
:::

:::carte ref=K18 kp=IA-204.C2:erreurs titre="Trop de détails"
L'erreur fait quarante lignes. L'une d'elles est gênante.
:::

:::piege ref=K19 kp=IA-204.C2:erreurs confiance=oui titre="Opération réussie"
Le message s'affiche toujours, quoi qu'il arrive.
--- apres ---
Que rendre après une action ? **Ce qui a changé** : « remboursement de 30 € enregistré, numéro R-204 ». On peut le vérifier.
:::

:::recap refs=P3,K15/1 kp=IA-204.C2:erreurs titre="Les erreurs"
:::

## Donner le moins possible {#S5}

:::classer ref=K20 kp=IA-204.C2:droits titre="Oui, ou non ?"
Trois droits, une seule tâche.
:::

:::exemple ref=K21/3 kp=IA-204.C2:droits pourquoi_apres=1 titre="Le pire jour"
30 € par action, 40 actions au plus.
--- etape but="Le calcul" ---
$30 \times 40 = 1200$ €.
--- etape but="La question" ---
Peux-tu perdre 1 200 € en un jour ? Sinon, baisse l'une des deux limites.
:::

:::manipuler ref=K23 kp=IA-204.C2:droits modele=fonction famille=affine m=20 p=0 x=0 x_min=0 x_max=12 x_pas=1 y_min=0 y_max=250 nom_x="remboursements" nom_y="euros dépensés" niveau=160 sans=formule,racines masquer=antecedent titre="Le plafond du jour"
Avance, un remboursement après l'autre.
:::

:::carte ref=K22 kp=IA-204.C2:droits titre="Une phrase, ou un droit ?"
« Tu ne dois jamais rien effacer. »
:::

:::estompe ref=K24 kp=IA-204.C2:droits montrer=2 titre="La liste de ce qui est permis"
**L'idée** : tout ce qui n'est pas dans la liste est refusé.
--- etape but="Regarder la liste" ---
`permis` contient les noms autorisés.
--- etape but="Refuser d'abord" ---
Un `return` avant l'exécution, et rien ne se passe.
--- etape but="Écrire la condition" ---
Quels noms arrêtes-tu ?
:::

:::carte ref=K25 kp=IA-204.C2:droits titre="La liste des interdits"
Elle est longue, et tu penses n'avoir rien oublié.
:::

:::piege ref=K26 kp=IA-204.C2:droits confiance=oui titre="Tous les droits, on verra"
C'est plus rapide pour la démonstration de demain.
--- apres ---
Et pour la démonstration ? **Une copie des données.** Tu montres tout, et tu ne risques rien.
:::

:::recap refs=P4,K21/1 kp=IA-204.C2:droits titre="Les droits"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-204.C2:decrire titre="Le mauvais outil"
La démonstration vient d'échouer sous vos yeux.
--- apres ---
Essaie ceci : **donne les descriptions à un collègue**, avec dix demandes. S'il se trompe, le modèle se trompera aussi.
:::

:::predire ref=K28 kp=IA-204.C2:arguments titre="Il est très bon"
Le modèle vient de sortir, tout le monde l'admire.
--- apres ---
Une réponse avec un volume convainc : **combien d'appels par mois, et combien coûte une seule erreur ?**
:::

:::carte ref=K29 kp=IA-204.C2:erreurs titre="Une bonne erreur"
On te tend un stylo et une feuille.
:::

:::piege ref=K30 kp=IA-204.C2:droits confiance=oui titre="S'il devient fou"
La question fait rire la salle. Pas la directrice.
--- apres ---
Que retient-elle ? **Le pire cas, en une phrase.** Si tu peux le dire calmement, c'est que tu l'as préparé.
:::

:::recap refs=K10/2,K21/2 kp=IA-204.C2:droits titre="Avant de brancher"
:::
