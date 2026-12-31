## Une seule pièce à installer {#S1}

:::mission ref=K01 kp=IA-601.C3:ensemble retour=S3 titre="Une semaine, une pièce"
Un article inventé améliore un moteur de recherche avec deux pièces. Ton équipe te donne une semaine.
--- apres ---
**Une perte par retrait n'est pas un gain par ajout.** Retirer A coûtait 19 points, l'ajouter seule en rapportait un. Avant d'emprunter une pièce, cherche la ligne où elle est seule.
:::

:::predire ref=K02 kp=IA-601.C3:ensemble titre="Deux lampes"
Il fait nuit. Tu lis.
--- apres ---
**Un retrait mesure une pièce au milieu des autres.** Si une autre fait le même travail, le retrait ne montre rien, et la pièce n'est pas inutile pour autant.
:::

## Retirer une pièce {#S2}

:::exemple ref=K03/3 kp=IA-601.C3:retirer pourquoi_apres=1 titre="Une perte, rapportée au gain"
Complet : 90. Sans rien : 70. Sans A : 78.
--- etape but="Le gain total" ---
$90 - 70 = 20$ points.
--- etape but="La perte sans A" ---
$90 - 78 = 12$ points.
--- etape but="La part qui disparaît" ---
$12 / 20 = 60\,\%$. On dit « 60 % du gain disparaît sans A », ce qui n'est pas encore « A fait 60 % du travail ».
:::

:::carte ref=K05 kp=IA-601.C3:retirer titre="Avant de couper"
L'article a cinq pièces. Tu as le code.
:::

:::carte ref=K06 kp=IA-601.C3:retirer lire=def-ablation titre="Le tableau des pertes"
Une note complète, puis une note par pièce retirée.
:::

:::carte ref=K04 kp=IA-601.C3:retirer titre="Mieux sans elle"
Tu t'attendais à une baisse.
:::

:::carte ref=K07 kp=IA-601.C3:retirer titre="Deux d'un coup"
Les auteurs manquaient de place dans le tableau.
:::

:::piege ref=K08 kp=IA-601.C3:retirer confiance=oui titre="« A porte 80 % du gain »"
La phrase est dans le résumé de l'article, inventé ici.
--- apres ---
Quel contrôle prend dix secondes ? **Additionner les pertes et comparer au gain total.** Un écart net signale une dépendance ou du bruit. Une égalité ne prouve l'absence d'interaction qu'avec deux pièces, et au bruit près : à plus de deux, des interactions peuvent se compenser.
:::

:::recap refs=P1,K03/1 kp=IA-601.C3:retirer titre="Le retrait"
:::

## Deux pièces ensemble {#S3}

:::carte ref=K09 kp=IA-601.C3:ensemble titre="Si tout s'ajoutait"
Tu as les notes de chaque pièce seule. Il manque la dernière ligne.
:::

:::exemple ref=K10/3 kp=IA-601.C3:ensemble pourquoi_apres=1 titre="Mesurer l'interaction"
Rien : 70. A seule : 78. B seule : 76. Les deux : 79.
--- etape but="Chacune seule" ---
A gagne 8 points, B en gagne 6.
--- etape but="Ensemble" ---
$79 - 70 = 9$ points, au lieu des 14 attendus.
--- etape but="L'interaction" ---
$9 - 8 - 6 = -5$. Même travail fait deux fois, gêne, ou note proche de son plafond ? Le signe ne le dit pas : il faut un autre essai.
:::

:::classer ref=K11 kp=IA-601.C3:ensemble titre="Trois histoires, une seule note"
Trois modèles finissent à égalité.
:::

:::carte ref=K12 kp=IA-601.C3:ensemble titre="L'interaction, en code"
Quatre notes entrent, un nombre sort.
:::

:::estompe ref=K13 kp=IA-601.C3:ensemble montrer=0 titre="Ajouter ou retirer ?"
**L'idée** : écrire les deux mesures, puis les soustraire.
--- etape but="L'ajout" ---
A arrive seule.
--- etape but="Le retrait" ---
A quitte le modèle complet.
--- etape but="La différence" ---
Attention à la parenthèse.
--- etape but="L'autre pièce" ---
On échange les rôles de A et de B.
:::

:::piege ref=K15 kp=IA-601.C3:ensemble confiance=oui titre="« On supprime les deux »"
Le programme serait plus court de cent lignes.
--- apres ---
Voici des notes inventées : complet 80, sans A 80, sans B 80, **sans les deux 62**. Quelle ligne manquait au tableau ? La dernière, celle qui coûte 18 points.
:::

:::recap refs=P2,K10/1 kp=IA-601.C3:ensemble titre="L'interaction"
:::

## Choisir les essais {#S4}

:::carte ref=K19 kp=IA-601.C3:plan titre="Tout essayer ?"
Une graine est le nombre qui fixe le hasard d'un essai. On en change pour voir si le résultat tient.
:::

:::exemple ref=K17/3 kp=IA-601.C3:plan pourquoi_apres=1 titre="Le prix d'un plan complet"
5 pièces, 4 graines, 3 heures par essai.
--- etape but="Les versions" ---
$2^5 = 32$, car chaque pièce est présente ou absente.
--- etape but="Les essais" ---
$32 \times 4 = 128$.
--- etape but="Les heures" ---
$128 \times 3 = 384$ heures, soit 16 jours sur une seule machine.
:::

:::manipuler ref=K16 kp=IA-601.C3:plan modele=fonction famille=exponentielle u0=3 taux=1 x=1 x_min=0 x_max=7 x_pas=1 y_min=0 y_max=400 niveau=192 nom_x="pièces" nom_y="essais" sans=formule masquer=antecedent titre="Jusqu'où aller ?"
Ajoute des pièces une à une. Où le budget est-il épuisé ?
--- apres ---
**Chaque pièce de plus double la facture.** Au-delà de quelques pièces, il faut choisir les versions à essayer au lieu de les lancer toutes.
:::

:::carte ref=K18 kp=IA-601.C3:plan titre="La liste des versions"
Avant de lancer, on écrit tout ce qui pourrait l'être.
:::

:::estompe ref=K20 kp=IA-601.C3:plan montrer=0 titre="Partager le mérite"
**L'idée** : faire entrer chaque pièce à toutes les places, puis prendre la moyenne.
--- etape but="A d'abord" ---
Le modèle est vide.
--- etape but="A ensuite" ---
B est déjà installée.
--- etape but="La part de A" ---
Deux ordres, deux apports.
--- etape but="La part de B" ---
Même chemin, puis compare la somme des parts au gain total.
:::

:::carte ref=K21 kp=IA-601.C3:plan lire=prop-partage titre="La part moyenne, en code"
Une pièce, deux moments d'arrivée.
:::

:::piege ref=K22 kp=IA-601.C3:plan confiance=oui titre="« C ne compte presque pas »"
Le tableau est clair, une ligne par ajout.
--- apres ---
Que faut-il demander aux auteurs ? **La raison de cet ordre, et un deuxième ordre.** Un seul chemin d'ajouts raconte une histoire parmi d'autres.
:::

:::recap refs=P3,K17/1 kp=IA-601.C3:plan titre="Le plan"
:::

## La pièce et son explication {#S5}

:::carte ref=K23 kp=IA-601.C3:expliquer titre="Les petites lignes du programme"
Certains de ces ajouts étaient présentés comme secondaires, ou visibles seulement dans le code.
:::

:::exemple ref=K14/3 kp=IA-601.C3:expliquer pourquoi_apres=1 titre="L'idée, une fois les ajouts en place"
Ancienne : 50. Ancienne avec ajouts : 62. Nouvelle avec ajouts : 65. Notes inventées.
--- etape but="L'écart annoncé" ---
$65 - 50 = 15$ points.
--- etape but="L'idée, en second" ---
$65 - 62 = 3$ points, soit $3 / 15 = 20\,\%$.
--- etape but="La version qui manque" ---
Nouvelle sans ajouts : 61. En premier, l'idée apporte 11 points, soit 73 %. L'interaction vaut $65 - 61 - 62 + 50 = -8$ : 20 % n'est pas « sa » part.
:::

:::carte ref=K24 kp=IA-601.C3:expliquer titre="Du bruit, exprès"
Une équipe abîme volontairement ce que la pièce est censée réparer.
:::

:::classer ref=K25 kp=IA-601.C3:expliquer titre="À chaque question son essai"
Un relecteur pose trois questions à la suite.
:::

:::piege ref=K26 kp=IA-601.C3:expliquer confiance=oui titre="« Essentielle »"
Dix-sept points, en gras dans le tableau.
--- apres ---
Dans ce cas inventé, la version réduite remonte à 75 après réglage. Que reste-t-il de l'effet ? **Trois points, au lieu de dix-sept.** Le reste venait de réglages faits pour un autre modèle.
:::

:::recap refs=P4,K14/1 kp=IA-601.C3:expliquer titre="L'explication"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-601.C3:retirer titre="« Combien apporte A ? »"
Elle montre une ligne de ton tableau.
--- apres ---
En deux phrases : **« Le retrait mesure A avec les autres pièces. L'ajout la mesure sans elles, et l'écart entre les deux est l'interaction. »**
:::

:::predire ref=K28 kp=IA-601.C3:ensemble titre="« Dix et dix font dix ? »"
Il a refait l'addition au tableau.
--- apres ---
En deux phrases : **« Le même gain est compté deux fois, une par pièce. Je montre la note de chacune seule pour le prouver. »**
:::

:::carte ref=K29 kp=IA-601.C3:plan titre="« Toutes les combinaisons ? »"
Le budget de calcul est sur la table.
:::

:::carte ref=K30 kp=IA-601.C3:expliquer titre="« Notre théorie est juste »"
L'auteur attend ton avis.
:::

:::recap refs=K10/2,K14/2 kp=IA-601.C3:ensemble titre="Avant de partir"
:::
