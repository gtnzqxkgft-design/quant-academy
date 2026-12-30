## Cinq amis en ligne {#S1}

:::mission ref=K01 kp=IA-502.C1:chaine retour=S3 titre="Cinq amis en ligne"
Le premier se penche vers le deuxième.
--- apres ---
**Cinq pièces presque justes font un moteur souvent faux.** Un système d'IA est une chaîne : il lit, il découpe, il cherche, il rédige, il vérifie. On ne répare bien qu'en sachant quelle pièce casse.
:::

:::predire ref=K02 kp=IA-502.C1:faible titre="Elle cale"
Le capot est ouvert. La nuit tombe.
--- apres ---
**On change une chose à la fois.** Pour un moteur d'IA, la pièce neuve, c'est toi : tu donnes la bonne page à la main, et tu regardes si le score monte.
:::

## Des pièces qui se parlent {#S2}

:::carte ref=K04 kp=IA-502.C1:contrats figure=chaine titre="Le contrat"
Chaque flèche est une promesse.
:::

:::exemple ref=K03/3 kp=IA-502.C1:contrats pourquoi_apres=1 titre="Promis, reçu"
20 pages, 6 morceaux par page promis, 108 reçus.
--- etape but="Le compte" ---
$20 \times 6 = 120$ promis.
--- etape but="L'écart" ---
12 manquent : deux pages entières ont disparu. Personne n'aurait vu d'erreur à l'écran, seulement des réponses introuvables.
:::

:::carte ref=K05 kp=IA-502.C1:contrats titre="Rien trouvé"
Mille passages, aucun ne parle de cela.
:::

:::estompe ref=K06 kp=IA-502.C1:contrats montrer=2 titre="Vérifier la promesse"
**L'idée** : on laisse passer ce qui respecte le contrat.
--- etape but="Une liste vide" ---
Elle recevra les bonnes pages.
--- etape but="Chaque morceau" ---
Un texte, et un numéro de page.
--- etape but="La condition" ---
Le texte existe, et la page aussi.
:::

:::classer ref=K07 kp=IA-502.C1:contrats titre="À qui le travail ?"
Trois tâches, une seule pièce pour chacune.
:::

:::piege ref=K08 kp=IA-502.C1:contrats confiance=oui titre="« Une seule fonction »"
Elle tient sur un écran. Pour l'instant.
--- apres ---
Combien de pièces, alors ? **Une par question que tu te poseras en cas d'erreur.** « La page était-elle bonne ? » est une question, donc la recherche est une pièce.
:::

:::recap refs=P1,K03/1 kp=IA-502.C1:contrats titre="Les contrats"
:::

## Cinq fois presque juste {#S3}

:::exemple ref=K10/3 kp=IA-502.C1:chaine pourquoi_apres=1 titre="Trois pièces à la suite"
0,8, puis 0,8, puis 0,5.
--- etape but="Les deux premières" ---
$0{,}8 \times 0{,}8 = 0{,}64$.
--- etape but="Et la troisième" ---
$0{,}64 \times 0{,}5 = 0{,}32$. Une fois sur trois. Le tout est plus fragile que la plus fragile des pièces.
:::

:::carte ref=K15 kp=IA-502.C1:chaine titre="Le voyage d'une question"
Une étudiante vient d'ouvrir son cours.
:::

:::carte ref=K11 kp=IA-502.C1:chaine titre="Le bout, en code"
Une boucle, et une seule opération.
:::

:::estompe ref=K12 kp=IA-502.C1:chaine montrer=0 titre="Deux pièces, deux cents questions"
**L'idée** : la rédaction ne peut réussir que si la page est bonne.
--- etape but="La chance" ---
Les deux à la suite.
--- etape but="Le nombre" ---
Une part de deux cents.
--- etape but="Le gain" ---
Refais le calcul, puis compare.
:::

:::carte ref=K09 kp=IA-502.C1:chaine titre="Une pièce de plus"
Elle est presque sans défaut. Presque.
:::

:::carte ref=K13 kp=IA-502.C1:chaine titre="Quand tout tombe ensemble"
Certaines questions font mal à tout le monde.
:::

:::piege ref=K14 kp=IA-502.C1:chaine confiance=oui titre="« Donc 95 % »"
La diapositive est déjà prête.
--- apres ---
Que montrer à la place ? **Un seul chiffre, mesuré de bout en bout, sur de vraies questions.** Les scores des pièces servent à réparer, pas à convaincre.
:::

:::recap refs=P2,K10/1 kp=IA-502.C1:chaine titre="La chaîne"
:::

## Trouver la pièce faible {#S4}

:::exemple ref=K16/3 kp=IA-502.C1:faible pourquoi_apres=1 titre="À la main, pour savoir"
200 questions. 120 justes. Avec la bonne page à la main : 150.
--- etape but="L'écart" ---
30 questions de plus.
--- etape but="En points" ---
$30 / 200 = 15\,\%$. C'est le plus que la recherche puisse rapporter seule. Si la rédaction promettait 5 points, tu sais par où commencer.
:::

:::carte ref=K17 kp=IA-502.C1:faible titre="De 60 à 90"
Une seule chose a changé.
:::

:::classer ref=K18 kp=IA-502.C1:faible titre="Que réparer ?"
Trois moteurs, trois diagnostics.
:::

:::manipuler modele=fonction famille=affine ref=K19 kp=IA-502.C1:faible titre="Jusqu'où pousser la recherche ?" m=0.9 p=0 x=50 x_min=0 x_max=100 x_pas=1 y_min=0 y_max=100 nom_x="recherche, %" nom_y="score final, %" niveau=72 sans=formule,racines masquer=antecedent
Améliore la recherche. Quand atteins-tu 72 % à la fin ?
--- apres ---
**Une pièce ne peut pas dépasser le plafond des autres.** Pousse la recherche au maximum : le score s'arrête à 90 %. Au-delà, c'est la rédaction qui décide.
:::

:::carte ref=K20 kp=IA-502.C1:faible titre="2 et 1 font 4"
Le tableau est pourtant exact.
:::

:::piege ref=K21 kp=IA-502.C1:faible confiance=oui titre="« Un plus gros modèle »"
Le devis est déjà imprimé.
--- apres ---
Et si le score ne monte pas, même avec la bonne page ? **Alors seulement, on essaie un autre modèle, sur les mêmes vingt questions.** L'ordre des essais fait gagner des semaines.
:::

:::recap refs=P3,K16/1 kp=IA-502.C1:faible titre="Le diagnostic"
:::

## Essayer de bout en bout {#S5}

:::carte ref=K25 kp=IA-502.C1:essais titre="Le premier jour"
Un dossier vide, et un curseur qui clignote.
:::

:::exemple ref=K22/3 kp=IA-502.C1:essais pourquoi_apres=1 titre="Le temps d'un essai"
60 questions, 20 secondes chacune, 2 à la fois.
--- etape but="Le temps partagé" ---
$60 \times 20 / 2 = 600$ secondes.
--- etape but="En minutes" ---
10 minutes. Un essai de dix minutes se lance à chaque version. Un essai de deux heures finit par ne plus être lancé.
:::

:::carte ref=K23 kp=IA-502.C1:essais titre="Le faux modèle"
Il répond « bonjour » à tout, et c'est voulu.
:::

:::classer ref=K24 kp=IA-502.C1:essais titre="Trois contrôles"
Chaque question a son outil.
:::

:::piege ref=K26 kp=IA-502.C1:essais confiance=oui titre="« Tout est vert »"
Quarante lignes vertes, et un grand sourire.
--- apres ---
À quoi ressemble cet essai ? **Un vrai fichier, une vraie question, et l'on vérifie la page citée.** Trois lignes de code, et c'est souvent le test le plus utile du projet.
:::

:::recap refs=P4,K22/1 kp=IA-502.C1:essais titre="Les essais"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-502.C1:contrats titre="« Une phrase par pièce ? »"
Il compte sur ses doigts.
--- apres ---
Dessine en parlant : **cinq boîtes, quatre flèches.** Puis attends. Le recruteur choisira la boîte qui l'intéresse, et tu l'ouvriras.
:::

:::predire ref=K28 kp=IA-502.C1:chaine titre="« Où en êtes-vous ? »"
Elle a posé son stylo.
--- apres ---
Un calcul, puis une mesure, puis la raison de l'écart : **« Les questions dures font échouer plusieurs pièces à la fois. »** Peu de candidats vont jusque-là.
:::

:::carte ref=K29 kp=IA-502.C1:faible titre="« Comment le savez-vous ? »"
La question qui sépare une impression d'une preuve.
:::

:::carte ref=K30 kp=IA-502.C1:essais titre="« Et si vous changez une pièce ? »"
Il a connu des mises en ligne difficiles.
:::

:::recap refs=K10/2,K22/2 kp=IA-502.C1:chaine titre="Avant de partir"
:::
