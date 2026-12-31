## La machine ou le service {#S1}

:::mission ref=K01 kp=IA-504.C6:seuil retour=S4 titre="Deux devis sur la table"
Ton équipe ouvre un assistant pour ses clients. Deux devis arrivent, aux prix inventés : une machine à louer, ou un service que l'on appelle.
--- apres ---
**Un prix à l'heure et un prix au jeton ne se comparent pas directement.** Il faut le volume, puis le nombre d'heures payées. Avec peu de jetons, les heures vides coûtent bien plus que les jetons.
:::

:::predire ref=K02 kp=IA-504.C6:usage titre="Le taxi à l'arrêt"
Il est garé devant la gare depuis ce matin.
--- apres ---
**Une machine louée est un taxi.** Les jetons écrits paient aussi les heures où rien n'est écrit. Le coût du million dépend donc de la machine, et de son remplissage.
:::

## Du débit au coût {#S2}

:::exemple ref=K03/3 kp=IA-504.C6:cout pourquoi_apres=1 titre="De l'heure au million"
9 € l'heure, 1 000 jetons par seconde.
--- etape but="Les jetons d'une heure" ---
$1000 \times 3600$, soit 3,6 millions.
--- etape but="Le coût d'un million" ---
$9 / 3{,}6 = 2{,}5$ €. Prix et débit doivent parler de la même durée : ici, une heure.
:::

:::carte ref=K05 kp=IA-504.C6:cout lire=def-cout titre="Le million, en code"
Deux nombres entrent. Un prix sort.
:::

:::carte ref=K04 kp=IA-504.C6:cout titre="Sans calculatrice"
En réunion, on te demande un ordre de grandeur. Tu as dix secondes.
:::

:::estompe ref=K06 kp=IA-504.C6:cout montrer=0 titre="Jusqu'où descend le coût ?"
**L'idée** : une partie du pas se partage entre les demandes, l'autre non.
--- etape but="La durée du pas" ---
Une part fixe, une part qui grandit avec le lot.
--- etape but="Le débit" ---
Combien de pas par seconde, et combien de jetons par pas ?
--- etape but="Le coût" ---
Combien de secondes pour un million ?
--- etape but="La limite" ---
Que reste-t-il quand la part fixe est très partagée ?
:::

:::carte ref=K07 kp=IA-504.C6:cout titre="Le lot, en code"
Change la taille du lot, et regarde le coût.
:::

:::carte ref=K08 kp=IA-504.C6:cout titre="Le lecteur s'impatiente"
Un lot plus grand coûte moins cher. Mais chacun attend la fin du pas pour lire son jeton suivant.
:::

:::piege ref=K09 kp=IA-504.C6:cout confiance=oui titre="« Donc le coût aussi »"
L'article est sérieux. La conclusion, elle, est de l'expert.
--- apres ---
Quand la place gagnée baisse-t-elle le coût ? **Quand elle permet une machine moins chère, ou un lot plus grand.** Dans les deux cas, on mesure le débit avant d'annoncer un chiffre.
:::

:::recap refs=P1,K03/1 kp=IA-504.C6:cout titre="Le million"
:::

## Payer les heures vides {#S3}

:::exemple ref=K10/3 kp=IA-504.C6:usage pourquoi_apres=1 titre="Occupée une heure sur cinq"
1,50 € le million à plein. Usage : 20 %.
--- etape but="Ce que l'on écrit" ---
Un cinquième des jetons possibles, pour la même dépense.
--- etape but="Le coût réel" ---
$1{,}5 / 0{,}2 = 7{,}5$ €. Cinq fois moins de jetons, donc cinq fois plus cher par jeton.
:::

:::carte ref=K11 kp=IA-504.C6:usage titre="Heure par heure"
La nuit est vide. À midi, tout le monde arrive.
:::

:::estompe ref=K12 kp=IA-504.C6:usage montrer=0 titre="Lundi calme, mardi chargé"
**L'idée** : on additionne les euros, on additionne les jetons, puis on divise.
--- etape but="Lundi" ---
Peu de jetons pour la même dépense.
--- etape but="Mardi" ---
La machine est presque pleine.
--- etape but="Les deux jours" ---
Quel est l'usage sur l'ensemble ?
--- etape but="L'erreur courante" ---
Qui pèse le plus dans une moyenne par jeton ?
:::

:::carte ref=K13 kp=IA-504.C6:usage titre="Deux fois plus rapide"
L'équipe technique annonce la bonne nouvelle : le débit a doublé.
:::

:::carte ref=K14 kp=IA-504.C6:usage titre="La prise de courant"
Le compteur tourne pendant qu'elle écrit.
:::

:::piege ref=K15 kp=IA-504.C6:usage confiance=oui titre="« Visons 100 % »"
Le directeur financier a lu ton tableau.
--- apres ---
Comment remplir sans faire attendre ? **Avec des travaux qui ne pressent pas.** Des résumés à rendre demain occupent les heures creuses et laissent passer les demandes urgentes.
:::

:::recap refs=P2,K10/1 kp=IA-504.C6:usage titre="L'usage"
:::

## Louer, acheter, appeler {#S4}

:::exemple ref=K16/3 kp=IA-504.C6:seuil pourquoi_apres=1 titre="Le volume qui décide"
Loyer de 3 600 €, énergie à 0,20 €, service à 2 €.
--- etape but="L'économie par million" ---
$2 - 0{,}2 = 1{,}8$ €.
--- etape but="Le seuil" ---
$3600 / 1{,}8 = 2000$ millions par mois. En dessous, le loyer n'est pas couvert. Il faut encore vérifier que la machine peut écrire autant.
:::

:::manipuler ref=K17 kp=IA-504.C6:seuil modele=fonction famille=affine m=2.5 p=0 x=200 x_min=0 x_max=1000 x_pas=50 y_min=0 y_max=2500 niveau=2000 nom_x="millions par mois" nom_y="euros par mois" sans=formule,racines masquer=antecedent titre="La facture du service monte"
Augmente le volume. Quand la facture rejoint-elle le loyer ?
--- apres ---
**Un loyer est plat, un service est une pente.** Leur croisement donne le seuil, tant qu'une seule machine suffit.
:::

:::estompe ref=K18 kp=IA-504.C6:seuil montrer=0 titre="Au-delà du seuil"
**L'idée** : teste la règle « après le seuil, louer gagne » sur de vrais volumes.
--- etape but="Juste après le seuil" ---
Compare les deux factures.
--- etape but="La machine déborde" ---
Combien en faut-il ?
--- etape but="Le service, au même volume" ---
Laquelle des deux factures est la plus basse ?
--- etape but="Le deuxième seuil" ---
La pente est la même. Et le loyer ?
:::

:::carte ref=K19 kp=IA-504.C6:seuil titre="Le choix, en code"
Le programme compare deux factures. Il lui manque un calcul.
:::

:::carte ref=K20 kp=IA-504.C6:seuil titre="Et si on l'achetait ?"
Un vendeur propose la même machine, à garder.
:::

:::piege ref=K21 kp=IA-504.C6:seuil confiance=oui titre="« Remboursé en 20 mois »"
Le tableau est juste, au centime près.
--- apres ---
Que demander avant de signer ? **Le seuil si le volume baisse de moitié.** Un achat fixe la dépense pour longtemps. Un loyer court coûte plus cher, et laisse le droit de changer d'avis.
:::

:::recap refs=P3,K16/1 kp=IA-504.C6:seuil titre="Les seuils"
:::

## Le coût d'une réponse juste {#S5}

:::exemple ref=K22/3 kp=IA-504.C6:complet pourquoi_apres=1 titre="Lire et écrire"
0,50 € le million lu, 3 € le million écrit. Une demande lit 4 000 jetons, en écrit 200.
--- etape but="Mille demandes, en lecture" ---
4 millions lus : 2 €.
--- etape but="Mille demandes, en écriture" ---
0,2 million écrit : 0,60 €. Total : 2,60 €. Ici, raccourcir le texte à lire rapporte plus que raccourcir la réponse.
:::

:::carte ref=K23 kp=IA-504.C6:complet titre="Une réponse que l'on garde"
Les jetons coûtent des centimes. La personne qui relit, non.
:::

:::carte ref=K25 kp=IA-504.C6:complet lire=prop-essais titre="Essayer encore"
La vérification est automatique. En cas d'échec, on relance.
:::

:::carte ref=K24 kp=IA-504.C6:complet titre="Le devis, dans l'ordre"
On te demande un chiffre pour jeudi.
:::

:::piege ref=K26 kp=IA-504.C6:complet confiance=oui titre="« Trois fois moins cher »"
Le tarif de B est affiché en grand.
--- apres ---
Un cas inventé : A écrit 500 jetons à 6 € le million, soit 0,003 €. B en écrit 2 000 à 2 €, soit 0,004 €. **Le moins cher au million est le plus cher à la réponse.**
:::

:::recap refs=P4,K22/1 kp=IA-504.C6:complet titre="La réponse juste"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-504.C6:cout titre="« Un ordre de grandeur ? »"
Elle a caché la calculatrice.
--- apres ---
Donne l'hypothèse avec le chiffre : **« machine pleine »**. Puis ajoute ce que devient le coût à 25 % d'usage. On voit alors que tu sais d'où vient le nombre.
:::

:::predire ref=K28 kp=IA-504.C6:usage titre="« Vend-il à perte ? »"
Il fait glisser la feuille de tarifs vers toi.
--- apres ---
Cite aussi les autres causes possibles : **des lots plus grands, des machines payées moins cher, ou un vrai prix de lancement.** Un tarif seul ne permet pas de choisir entre elles.
:::

:::carte ref=K29 kp=IA-504.C6:seuil titre="« Louer, acheter, appeler ? »"
La question tient en quatre mots. Les données manquent.
:::

:::carte ref=K30 kp=IA-504.C6:complet titre="« Un seul chiffre »"
Le tableau de bord n'a qu'une case.
:::

:::recap refs=K10/2,K16/2 kp=IA-504.C6:seuil titre="Avant de partir"
:::
