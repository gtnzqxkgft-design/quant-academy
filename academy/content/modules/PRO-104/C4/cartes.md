## Une question, un tableau {#S1}

:::mission ref=K01 kp=PRO-104.C4:melange retour=S5 titre="La marge baisse : faut-il changer de fournisseur ?"
Cadrelune vend trois familles : des pièces, de l'outillage, des kits électriques pour vélo. Le responsable des achats a déjà préparé ses lettres. Tu as dix minutes et le fichier des ventes.
--- apres ---
Pièces : 44 % de marge, outillage : 40 %, kits : 20 %. **Aucun taux n'a bougé.** Les kits passent de 11,1 % à 18,2 % des ventes et tirent l'ensemble vers le bas. L'enjeu : 1,5 point sur 6 600 000 €, soit 99 000 €. La vraie question n'est plus « quel fournisseur ? » mais « à quel prix vendre les kits ? ».
:::

:::predire ref=K02 kp=PRO-104.C4:croise titre="Des milliers de lignes, quelques cases"
Personne ne lit un fichier de ventes. On le résume : ici, une ville par ligne, un mois par colonne.
--- apres ---
Un **tableau croisé dynamique** fait ce résumé en quelques clics, sans écrire une formule.
:::

:::carte ref=K03 kp=PRO-104.C4:croise lire=def-croise titre="La question dit où va chaque colonne"
Un tableau croisé a quatre places : **lignes, colonnes, valeurs, filtre**. Ce que l'on compare va en lignes et en colonnes, ce que l'on mesure va dans les valeurs, ce que l'on garde va dans le filtre.
:::

:::classer ref=K04 kp=PRO-104.C4:croise titre="Une place pour chaque colonne"
Relis la question avant de placer : elle nomme ce que l'on compare, ce que l'on mesure et ce que l'on garde.
--- apres ---
Une colonne qui ne sert pas à la question reste dehors. Un tableau croisé qui montre tout ne répond à rien.
:::

:::exemple ref=K07 kp=PRO-104.C4:croise pourquoi_apres=1 titre="Une part, mais de quoi ?"
Trois pourcentages différents se calculent avec les mêmes cases. Un seul répond à la question.
--- etape but="Souligner le groupe" ---
« Des pannes **du soir** » : le tout, c'est le soir, pas la semaine.
--- etape but="Prendre le total de ce groupe" ---
Il est au bas de la colonne.
--- etape but="Diviser" ---
La case de la machine B, sur ce total.
:::

:::piege ref=K05 kp=PRO-104.C4:croise confiance=oui titre="Le même nombre partout"
--- apres ---
Devant un tableau croisé, lis d'abord ce qui est écrit au-dessus des valeurs : « Somme de » ou « Nombre de ».
:::

:::carte ref=K06 kp=PRO-104.C4:croise titre="À toi : la correction invisible"
Un tableau croisé est une photo du fichier. La photo date du jour où tu l'as prise.
:::

:::recap refs=K35,P1 kp=PRO-104.C4:croise titre="Sans regarder"
:::

## Un taux ne s'additionne pas {#S2}

:::predire ref=K08 kp=PRO-104.C4:taux-agrege confiance=oui titre="50 % et 30 %, ensemble"
Une question de couloir, posée tous les jours dans une entreprise qui a deux magasins.
--- apres ---
Un taux ne dit rien de sa taille. Il faut revenir aux euros.
:::

:::carte ref=K09 kp=PRO-104.C4:taux-agrege lire=def-taux-agrege titre="Total sur total"
Le taux d'un ensemble, c'est **le total du haut, divisé par le total du bas**. Jamais la somme des taux, et leur moyenne seulement si les groupes ont la même taille.
:::

:::piege ref=K10 kp=PRO-104.C4:taux-agrege confiance=oui titre="La ligne « Total »"
--- apres ---
Dans la ligne « Total », les montants s'additionnent, les taux se **recalculent**.
:::

:::pont ref=K11 kp=PRO-104.C4:taux-agrege domaine=physique titre="Deux sirops dans un verre"
Un taux de marge se comporte comme une concentration. Commence par compter le sucre.
--- apres ---
C'est une moyenne **pondérée**, comme une moyenne avec coefficients : chaque taux pèse le poids de son groupe.
:::

:::piege ref=K12 kp=PRO-104.C4:taux-agrege confiance=oui titre="Point ou pour cent ?"
--- apres ---
Confondre les deux dans un entretien se remarque tout de suite. « Point » pour une différence de taux, « pour cent » pour une variation.
:::

:::carte ref=K13 kp=PRO-104.C4:taux-agrege titre="À toi : que vaut un point ?"
Un dirigeant n'entend pas « un demi-point ». Il entend des euros. Traduis.
:::

:::recap refs=K09,P2 titre="Sans regarder"
:::

## Chaque morceau va bien, le total baisse {#S3}

:::predire ref=K14 kp=PRO-104.C4:melange confiance=oui titre="Aucune partie ne baisse. Et le tout ?"
Réponds avec ton intuition. C'est le cœur de la mission.
--- apres ---
C'est l'**effet de mélange**. Il explique des baisses de marge, des salaires moyens qui reculent, des hôpitaux mal classés à tort.
:::

:::carte ref=K15 kp=PRO-104.C4:melange lire=def-melange figure=melange titre="Le poids a changé de place"
Les deux barres montrent les mêmes familles de ventes, deux années de suite. Le taux de chaque famille est stable ; sa **part** ne l'est pas. Le taux d'ensemble suit la famille qui grossit.
:::

:::classer ref=K16 kp=PRO-104.C4:melange titre="Mélange, taux, ou rien"
Deux questions pour chaque cas : les parts ont-elles changé ? Un taux a-t-il changé ?
--- apres ---
On ne soigne pas un effet de mélange en renégociant. On décide ce que l'on veut vendre.
:::

:::fichier nom=lignes-de-ventes.csv ref=K17 kp=PRO-104.C4:melange titre="Le fichier de la mission" corrige=marge-corrige.xlsx
À faire sur ordinateur, en 30 à 45 minutes. Exemple fictif : deux ans de ventes, une ligne par mois, famille et canal.

1. Insère un tableau croisé : familles en lignes, années en colonnes, somme des ventes.
2. Ajoute la somme des coûts d'achat.
3. Calcule les taux à côté, à partir des totaux.
--- apres ---
Refais le second calcul pour 2024 : le taux sans les kits est le même. C'est la preuve : enlève les kits, et la baisse disparaît.
:::

:::pont ref=K18 kp=PRO-104.C4:melange domaine=ia titre="« À cause de », vraiment ?"
La phrase est bien tournée et la cause est plausible. Un seul tableau peut la confirmer ou la détruire.
--- apres ---
Une cause se teste : si elle était vraie, que verrait-on ? Puis on regarde.
:::

:::estompe ref=K19 kp=PRO-104.C4:volume-taux montrer=1 parties=b,c titre="Deux effets dans une hausse"
Vendre plus et gagner moins sur chaque vente : les deux se mélangent dans la marge. On les sépare en ne changeant **qu'une chose à la fois**.
--- etape but="D'abord le volume, à l'ancien taux" ---
$(650 - 500) \times 30\,\% = +45$ k€.
--- etape but="Puis le taux, sur le nouveau volume" ---
Le taux perd deux points ; applique-les aux ventes de cette année.
--- etape but="Contrôler" ---
Les deux effets additionnés doivent redonner toute la variation.
:::

:::pont ref=K20 kp=PRO-104.C4:volume-taux domaine=physique titre="La facture d'électricité"
Une dépense est un produit : quantité fois prix. La même méthode sépare les deux.
--- apres ---
Sans cette séparation, l'atelier croit que ses économies n'ont servi à rien.
:::

:::recap refs=K15,P3 titre="Sans regarder"
:::

## Un seul graphique, une seule phrase {#S4}

:::predire ref=K21 kp=PRO-104.C4:graphique figure=axe-coupe titre="Mêmes nombres, deux histoires"
Compare les deux dessins avant de répondre.
--- apres ---
Personne n'a menti sur les nombres. Le dessin, lui, a menti.
:::

:::classer ref=K22 kp=PRO-104.C4:graphique figure=question-graphique titre="Une question, une forme"
On ne choisit pas un graphique parce qu'il est beau, mais parce qu'il répond. Lis la demande, puis cherche ce que l'œil doit comparer.
--- apres ---
Une seule idée par graphique. Le disque, lui, ne convient qu'à deux ou trois parts d'un même tout : au-delà, l'œil compare mal les angles.
:::

:::piege ref=K23 kp=PRO-104.C4:graphique confiance=oui titre="Deux axes, un croisement"
--- apres ---
Quand un graphique a deux axes, cache l'un des deux et relis le commentaire. Tient-il encore ?
:::

:::carte ref=K24 kp=PRO-104.C4:graphique titre="À toi : le contrôle de trente secondes"
Avant d'envoyer un graphique, on additionne ce qui doit faire un tout.
:::

:::carte ref=K25 kp=PRO-104.C4:phrase lire=def-phrase titre="Le titre est la réponse"
On lit d'abord le titre, et parfois seulement lui. Il doit dire **ce que l'on a trouvé**, avec un nombre, et rien que le graphique ne montre pas.
:::

:::piege ref=K26 kp=PRO-104.C4:phrase confiance=oui titre="Avant, après"
--- apres ---
« Après » n'est pas « à cause de ». Écris ce que tu as mesuré ; propose une cause à part, avec le mot « peut-être ».
:::

:::carte ref=K34 kp=PRO-104.C4:phrase titre="À toi : « ont doublé ! »"
Un titre peut être exact et tromper. Cherche ce qu'il ne dit pas.
:::

:::carte ref=K27 kp=PRO-104.C4:phrase titre="À toi : du fichier à la page"
Cinq gestes, toujours les mêmes, que l'on ait dix minutes ou deux jours.
:::

:::travail duree=30 titre="Une page : d'où vient la baisse de marge ?" fichier=lignes-de-ventes.csv
Fais la page que lira la direction de Cadrelune : un titre, un graphique, deux phrases. Elle doit se comprendre en trente secondes, sans toi.
--- grille ---
- Le titre est une phrase avec un nombre.
- Il y a un seul graphique.
- L'axe des barres part de zéro.
- La source et les années sont écrites sur la page.
- Une autre personne a redit la conclusion après trente secondes de lecture.
--- apres ---
Garde cette page. C'est un exemple concret à raconter en entretien, en disant que les données sont fictives : une question, un fichier, une conclusion prouvée.
:::

:::pont ref=K28 kp=PRO-104.C4:phrase domaine=ia titre="Le mot de trop"
Les textes écrits par une machine aiment les grands mots. À toi de rendre la phrase vérifiable.
--- apres ---
Relis en cherchant chaque mot que personne ne pourrait mesurer. Retire-le.
:::

:::recap refs=K36,P4 kp=PRO-104.C4:phrase titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K29 kp=PRO-104.C4:melange confiance=oui titre="À toi : deux agences qui progressent"
Chaque agence accepte plus souvent qu'avant. Et la banque ?
:::

:::carte ref=K30 kp=PRO-104.C4:taux-agrege titre="À toi : un taux d'ensemble, de tête"
Moins de trente secondes, sans papier. Pars du plus gros.
:::

:::carte ref=K31 kp=PRO-104.C4:volume-taux titre="À toi : d'où vient la hausse ?"
La marge monte. On te demande si c'est une bonne nouvelle.
:::

:::carte ref=K32 kp=PRO-104.C4:graphique titre="À toi : le graphique de la réunion"
Mesure ce que l'œil voit, puis ce que disent les nombres.
:::

:::carte ref=K33 kp=PRO-104.C4:melange titre="À toi : jusqu'où peut-on en vendre ?"
La direction veut une limite, pas un avis.
:::
