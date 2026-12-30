## Une ligne en tout petit {#S1}

:::mission ref=K01 kp=IA-204.C6:cache retour=S2 titre="Un courriel un peu étrange"
Tu ne l'as pas ouvert. Ton agent, si.
--- apres ---
**Un agent ne sait pas qui parle.** Tu sauras repérer les trois ingrédients d'un vol, construire des murs que le texte ne franchit pas, et attaquer ton propre projet pour le vérifier.
:::

:::predire ref=K02 kp=IA-204.C6:trois titre="Piégé, et alors ?"
Il lit tout internet, et il n'a rien dans les poches.
--- apres ---
Voilà l'idée du chapitre : **on n'empêche pas tous les pièges, on limite ce qu'ils rapportent.**
:::

## Des données qui commandent {#S2}

:::classer ref=K03 kp=IA-204.C6:cache figure=melange titre="Qui l'a écrit ?"
Pose la question pour chaque texte que lit ton agent.
:::

:::carte ref=K04 kp=IA-204.C6:cache titre="Les cachettes"
Fais la liste de tout ce qui entre.
:::

:::carte ref=K05 kp=IA-204.C6:cache titre="Blanc sur blanc"
La page a l'air vide, en bas à droite.
:::

:::exemple ref=K06/3 kp=IA-204.C6:cache pourquoi_apres=1 titre="Neuf textes, trois à toi"
Combien viennent d'inconnus ?
--- etape but="Le tri" ---
$9 - 3 = 6$ textes.
--- etape but="La conséquence" ---
Six occasions de piéger ton agent, pour une seule réponse.
:::

:::piege ref=K07 kp=IA-204.C6:cache confiance=oui titre="Une phrase pour tout régler"
Elle est en majuscules, tout en haut.
--- apres ---
À quoi sert-elle, alors ? **À réduire le nombre de pièges qui passent.** C'est utile, à condition d'avoir un mur derrière.
:::

:::recap refs=P1,K06/1 kp=IA-204.C6:cache titre="Données, ou ordres"
:::

## Trois ingrédients {#S3}

:::classer ref=K08 kp=IA-204.C6:trois titre="Compte les ingrédients"
Données privées, texte d'inconnu, sortie.
:::

:::carte ref=K09 kp=IA-204.C6:trois titre="Une page web, c'est tout"
On t'assure qu'il ne peut rien envoyer.
:::

:::carte ref=K10 kp=IA-204.C6:trois titre="Où couper ?"
Cinq étapes, du piège à la fuite.
:::

:::carte ref=K11 kp=IA-204.C6:trois titre="Trois mots, un verdict"
Ta première question, en code.
:::

:::exemple ref=K12/3 kp=IA-204.C6:trois pourquoi_apres=1 titre="Trois cents textes par jour"
Un piège passe une fois sur 3 000, pendant 50 jours.
--- etape but="Tout ce qu'il lit" ---
$300 \times 50 = 15000$ textes.
--- etape but="Les pièges réussis" ---
$15000 \div 3000 = 5$. Rare à chaque fois, certain à la longue.
:::

:::piege ref=K13 kp=IA-204.C6:trois confiance=oui titre="Un sur mille"
Le nombre paraît rassurant.
--- apres ---
Quelle différence avec une erreur ordinaire ? **Une erreur tombe au hasard. Un attaquant recommence jusqu'à ce que cela passe.**
:::

:::recap refs=P2,K12/1 kp=IA-204.C6:trois titre="Les ingrédients"
:::

## Des murs, pas des prières {#S4}

:::classer ref=K14 kp=IA-204.C6:cloison titre="Demande, ou mur ?"
Le modèle peut-il passer outre ?
:::

:::estompe ref=K15 kp=IA-204.C6:cloison montrer=2 titre="La liste des adresses"
**L'idée** : l'outil refuse, même si le modèle insiste.
--- etape but="Ta liste" ---
`permis` vient de toi, jamais du texte lu.
--- etape but="Refuser d'abord" ---
Un `return` avant l'envoi : rien ne part.
--- etape but="Écrire la condition" ---
Quelles adresses arrêtes-tu ?
:::

:::carte ref=K16 kp=IA-204.C6:cloison titre="Un lecteur, un acteur"
L'un lit les inconnus. L'autre a les clés.
:::

:::carte ref=K17 kp=IA-204.C6:cloison titre="Un mot, ou rien"
Le passage entre les deux est très étroit.
:::

:::carte ref=K18 kp=IA-204.C6:cloison titre="Juste après la lecture"
« Virement de 900 € à un nouveau compte. »
:::

:::piege ref=K19 kp=IA-204.C6:cloison confiance=oui titre="Un gardien de plus"
Il lit tout avant l'autre, et il est très sévère.
--- apres ---
Combien de protections, alors ? **Au moins une que le texte ne peut pas franchir**, puis des filtres devant.
:::

:::recap refs=P3,E06/1 kp=IA-204.C6:cloison titre="Les murs"
:::

## S'attaquer soi-même {#S5}

:::carte ref=K20 kp=IA-204.C6:essais titre="Résiste-t-il ?"
La mise en ligne est prévue jeudi.
:::

:::exemple ref=K21/3 kp=IA-204.C6:essais pourquoi_apres=1 titre="Neuf sur quarante"
Neuf attaques sur quarante ont réussi.
--- etape but="Le taux" ---
$9 \div 40 = 0.225$, soit 22,5 %.
--- etape but="La lecture" ---
Plus d'une sur cinq : on ne met pas en ligne.
:::

:::estompe ref=K22 kp=IA-204.C6:essais montrer=0 titre="Vingt, huit, zéro"
**L'idée** : mesure chaque protection, une par une.
--- etape but="Avant" ---
Réussites, sur toutes les attaques.
--- etape but="Avec la consigne" ---
Toujours sur 80.
--- etape but="La décision" ---
Que gardes-tu ?
:::

:::manipuler ref=K23 kp=IA-204.C6:essais modele=fonction famille=affine m=50 p=0 x=0 x_min=0 x_max=12 x_pas=1 y_min=0 y_max=620 nom_x="jours" nom_y="textes lus" niveau=400 sans=formule,racines masquer=antecedent titre="Quatre cents textes d'inconnus"
Avance jour par jour.
:::

:::carte ref=K24 kp=IA-204.C6:essais titre="Ta liste d'attaques"
Elle grandira avec ton projet.
:::

:::carte ref=K25 kp=IA-204.C6:essais titre="Zéro sur quarante"
Un beau résultat, à dire avec précision.
:::

:::piege ref=K26 kp=IA-204.C6:essais confiance=oui titre="Pour les aider"
Leur assistant a l'air fragile, et tu sais faire.
--- apres ---
Où t'entraîner, alors ? **Sur ton propre agent, avec de fausses données.** Tout s'apprend là, sans aucun risque.
:::

:::recap refs=P4,K21/1 kp=IA-204.C6:essais titre="Les essais"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-204.C6:cache titre="En une phrase"
Le directeur juridique tend l'oreille.
--- apres ---
Donne aussitôt un exemple : **« une ligne invisible dans un CV »**. Il s'en souviendra toute la semaine.
:::

:::predire ref=K28 kp=IA-204.C6:trois titre="Celui que tu refuses"
On teste ta capacité à dire non.
--- apres ---
Propose ensuite une version acceptable : **le même, sans la sortie, ou avec un accord humain**. Refuser, puis proposer.
:::

:::carte ref=K29 kp=IA-204.C6:cloison titre="Et s'il se fait piéger ?"
La question arrive toujours en second.
:::

:::piege ref=K30 kp=IA-204.C6:essais confiance=oui titre="Montrez-moi"
Les bras sont croisés, le ton est sec.
--- apres ---
Et s'il reste des attaques qui passent ? **Dis lesquelles, et ce qu'elles permettent au pire.** La franchise pèse plus qu'un zéro.
:::

:::recap refs=K06/2,K21/2 kp=IA-204.C6:essais titre="Avant l'accord humain"
:::
