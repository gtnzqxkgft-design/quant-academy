## Une ligne, un fait {#S1}

:::mission ref=K01 kp=PRO-104.C1:controle retour=S5 titre="Peut-on payer 80 000 € ce soir ?"
La directrice attend ta réponse. Lis l'extrait ligne par ligne avant de choisir.
--- apres ---
Relevé nettoyé : le compte est à −25 324,35 €. Payer 80 000 € mènerait à −105 324,35 €, au-delà du découvert autorisé. La réponse est **non**, et tu peux le prouver : 47 opérations, 314 150,30 € entrés, 259 474,65 € sortis. La somme brute, elle, se trompait de près de 39 500 €.
:::

:::predire ref=K02 kp=PRO-104.C1:ligne-cle confiance=oui titre="Un sous-total au milieu des ventes"
Un tableau « pour faire propre », avec un sous-total sous le mardi.
--- apres ---
Une formule ne lit pas les titres. Un sous-total glissé parmi les données est compté comme une vente de plus.
:::

:::carte ref=K03 kp=PRO-104.C1:ligne-cle lire=def-ligne titre="Avant tout : que représente une ligne ?"
Un tableau propre tient en deux règles. **Une ligne, un fait** : une livraison, un paiement, une mesure. **Une colonne, une information**, toujours dans la même unité.

Dis la phrase à voix haute : « une ligne est… ». Si tu hésites, le tableau n'est pas prêt.
:::

:::exemple ref=K04 kp=PRO-104.C1:ligne-cle pourquoi_apres=2 titre="Trouver la clé"
La **clé** est ce qui désigne une ligne et une seule. Sans elle, impossible de reconnaître un doublon.
--- etape but="Dire ce qu'est une ligne" ---
Un salaire versé à une personne, pour un mois.
--- etape but="Chercher ce qui ne se répète jamais" ---
Le nom ? Le mois ? Le montant ? Essaie-les un par un.
--- etape but="Assembler s'il le faut" ---
Une clé peut réunir deux colonnes. « Morel, mars 2026 » ne désigne qu'une ligne.
:::

:::estompe ref=K05 kp=PRO-104.C1:ligne-cle montrer=1 titre="Un fichier est-il complet ?"
Savoir ce qu'est une ligne permet de prévoir combien il doit y en avoir.
--- etape but="Dire ce qu'est une ligne" ---
Une mesure : un capteur, une heure. La clé réunit les deux.
--- etape but="Compter les lignes attendues" ---
Douze capteurs, vingt-quatre heures : on multiplie.
--- etape but="Comparer au fichier reçu" ---
La différence dit combien de mesures manquent, avant même de les lire.
:::

:::classer ref=K06 kp=PRO-104.C1:ligne-cle titre="Garder, couper ou sortir"
Quatre éléments d'un tableau de livraisons. Un fait par ligne, une information par colonne.
--- apres ---
Dès qu'une case contient « et » ou une virgule entre deux idées, il manque une colonne.
:::

:::piege ref=K07 kp=PRO-104.C1:ligne-cle confiance=oui titre="Le code couleur du collègue"
--- apres ---
Une couleur aide l'œil. Une colonne « oui ou non » aide l'œil, le tri, les formules et la personne qui reprendra le fichier.
:::

:::carte ref=K08 kp=PRO-104.C1:ligne-cle titre="À toi : le total répété"
Un défaut fréquent des exportations de logiciels de vente.
:::

:::recap refs=K37,P1 kp=PRO-104.C1:ligne-cle titre="Sans regarder"
:::

## Des nombres qui n'en sont pas {#S2}

:::predire ref=K09 kp=PRO-104.C1:texte-nombre figure=lignes-sales titre="Cinq montants, une seule colonne"
Regarde de quel côté de la case chaque montant s'est rangé. Le tableur a déjà trié pour toi.
--- apres ---
À droite, un nombre. À gauche, du texte. Ce rangement automatique est ton premier contrôle : il ne coûte qu'un coup d'œil.
:::

:::carte ref=K10 kp=PRO-104.C1:texte-nombre lire=def-texte-nombre titre="Une somme ne proteste jamais"
Pour un tableur réglé en français, le point n'est pas une virgule, et « 60 euros » est une phrase. `SOMME` (`SUM`) saute ces cases en silence.
:::

:::exemple ref=K11 kp=PRO-104.C1:texte-nombre pourquoi_apres=1 titre="Compter les intrus, puis les convertir"
Une petite colonne, de B2 à B4 : `98,40`, `12480.60` et `75,00`.
--- etape but="Compter deux fois" ---
`=NBVAL(B2:B4)` (`COUNTA`) compte les cases remplies : 3. `=NB(B2:B4)` (`COUNT`) ne compte que les nombres : 2.
--- etape but="Convertir" ---
Remplace le point par une virgule, avec « Rechercher et remplacer » ou avec `=CNUM(SUBSTITUE(B3; "."; ","))` (`VALUE`, `SUBSTITUTE`).
--- etape but="Recompter" ---
`NB` rend 3, comme `NBVAL`. Plus aucun intrus.
:::

:::piege ref=K12 kp=PRO-104.C1:texte-nombre confiance=oui titre="Le bouton « aligner à droite »"
--- apres ---
L'alignement automatique est un indice. Forcé à la main, il ne dit plus rien. Le format habille un nombre, il n'en fabrique pas.
:::

:::carte ref=K15 kp=PRO-104.C1:signe-unite titre="Une seule règle de signe"
Règle simple : ce qui entre est positif, ce qui sort est négatif. Une seule colonne, une seule addition. Vérifie toujours ta formule sur une entrée et sur une sortie.

En anglais, les arguments d'une formule se séparent par des virgules ; en français, par des points-virgules.
:::

:::estompe ref=K13 kp=PRO-104.C1:signe-unite montrer=1 parties=b,c titre="Trois unités dans une colonne"
« k » veut dire mille, « M » un million. On ramène tout en euros avant d'additionner.
--- etape but="Convertir les milliers" ---
$3{,}2 \times 1\,000 = 3\,200$ €.
--- etape but="Convertir les millions" ---
On multiplie par un million.
--- etape but="Additionner trois montants en euros" ---
Le plus grand donne l'ordre de grandeur du total.
:::

:::predire ref=K14 kp=PRO-104.C1:signe-unite confiance=oui titre="Le signe moins oublié"
Une seule touche manque. Quel dégât sur le solde ?
--- apres ---
Un signe oublié compte **double** : le montant n'a pas été retiré, et il a été ajouté.
:::

:::pont ref=K16 kp=PRO-104.C1:signe-unite domaine=pro titre="Faut-il jeter la marchandise ?"
Un responsable d'entrepôt lit une moyenne au-dessus de la limite. Avant de tout jeter, regarde les mesures.
--- apres ---
Une valeur impossible entre deux voisines normales est d'abord une faute de frappe. On la corrige, on note la correction, et on le dit.
:::

:::carte ref=K17 kp=PRO-104.C1:texte-nombre titre="À toi : le plus petit, le plus grand"
Deux formules à écrire avant toute analyse : `=MIN(…)` et `=MAX(…)`.
:::

:::recap refs=K38,P2 kp=PRO-104.C1:texte-nombre titre="Sans regarder"
:::

## Dates et doublons {#S3}

:::predire ref=K18 kp=PRO-104.C1:dates confiance=oui titre="Quel jour est-on ?"
Deux dates du même fichier. L'une d'elles trahit l'ordre choisi par le logiciel.
--- apres ---
Le tableur n'a pas prévenu : pour lui, c'est une date valable. Les erreurs de date les plus graves sont celles qui ont l'air normales.
:::

:::carte ref=K19 kp=PRO-104.C1:dates lire=def-date titre="Une écriture sans ambiguïté"
Écris l'année, puis le mois, puis le jour : `2026-01-05`. Partout, c'est le 5 janvier 2026, et trier le texte range aussi les jours.

Pourquoi se donner ce mal ? Compte les dégâts sur un seul mois.
:::

:::exemple ref=K20 kp=PRO-104.C1:dates pourquoi_apres=2 titre="Remettre une colonne de dates à l'endroit"
Un relevé de janvier, dont certaines lignes viennent d'un logiciel américain.
--- etape but="Repérer l'ordre" ---
Une date comme `01/19/2026` suffit : 19 n'est pas un mois. Ces lignes écrivent le mois d'abord.
--- etape but="Reconstruire" ---
`=DATE(2026; 1; 5)` (`DATE`) fabrique une vraie date à partir de l'année, du mois et du jour.
--- etape but="Regarder les deux bouts" ---
`MIN` et `MAX` marchent aussi sur des dates. Tout doit tomber dans la période du relevé.
:::

:::carte ref=K21 kp=PRO-104.C1:dates titre="Une date est un nombre de jours"
Pour un tableur, une date est un nombre de jours, habillé en date. On peut donc soustraire deux dates : c'est ainsi que l'on mesure un retard de paiement.
:::

:::piege ref=K22 kp=PRO-104.C1:doublons confiance=oui titre="Deux fois 1 860 €"
--- apres ---
Supprimer une vraie opération est pire que garder un doublon : plus personne ne la cherchera. C'est la **clé** qui prouve un doublon, pas la ressemblance.
:::

:::carte ref=K23 kp=PRO-104.C1:doublons lire=def-doublon titre="Compter les apparitions"
Un **doublon** est une ligne dont la clé existe déjà. `NB.SI` (`COUNTIF`) compte combien de fois une référence apparaît dans la colonne.
:::

:::classer ref=K24 kp=PRO-104.C1:doublons titre="Supprimer, garder ou demander"
Tu nettoies les paiements d'un client. Une suppression ne se rattrape pas : regarde d'abord la référence.
--- apres ---
« Je ne sais pas, je demande » est une vraie réponse, à condition de dire ce qui bloque.
:::

:::pont ref=K25 kp=PRO-104.C1:ligne-cle domaine=pro titre="Les doublons de l'entrepôt"
Le même numéro revient deux fois. Avant de supprimer, reviens à la première question du chapitre.
--- apres ---
On ne peut pas parler de doublon tant qu'on n'a pas dit ce que représente une ligne.
:::

:::recap refs=K23,P3 titre="Sans regarder"
:::

## Nettoyer, puis prouver {#S4}

:::predire ref=K26 kp=PRO-104.C1:controle titre="Le premier geste"
Le fichier arrive. Tu as déjà vu trois erreurs. Que fais-tu d'abord ?
--- apres ---
L'original ne bouge plus. Tout le travail se fait sur la copie, et chaque ligne retirée part dans une feuille « retirées ».
:::

:::carte ref=K28 kp=PRO-104.C1:controle lire=prop-deux-chemins figure=avant-apres titre="Deux chemins vers le même solde"
Le solde de fin se calcule de deux façons : ligne après ligne, ou d'un coup avec les entrées et les sorties. Si les deux chemins divergent, une ligne ment.
:::

:::piege ref=K27 kp=PRO-104.C1:controle confiance=oui titre="Quarante centimes"
--- apres ---
Un écart expliqué est une information. Un écart masqué est une erreur de plus, et celle-là porte ton nom.
:::

:::fichier nom=releve-bancaire.csv ref=K29 kp=PRO-104.C1:controle brut=oui titre="Le relevé de la directrice" corrige=releve-bancaire-propre.csv
À faire sur ordinateur, en 25 à 40 minutes. Exemple fictif, sale exprès.

1. Copie la feuille. Compte les lignes.
2. Trie par référence : sous-total et doublons apparaissent.
3. Convertis les textes, puis vérifie chaque signe avec le libellé.
4. Additionne les entrées, puis les sorties.

LibreOffice : à l'ouverture, coche « Détecter les nombres spéciaux », sinon les dates restent du texte.
--- apres ---
Le relevé cachait six montants en texte, trois signes oubliés, deux doublons, un sous-total et quatre dates à l'envers. La somme brute n'en signalait aucun. Compare ta feuille au fichier corrigé, référence par référence.
:::

:::pont ref=K30 kp=PRO-104.C1:controle domaine=ia titre="« Le tableau est propre »"
Une intelligence artificielle nettoie en dix secondes. Elle peut aussi perdre des lignes sans le dire. Ton contrôle prend trente secondes.
--- apres ---
Un travail non signé se vérifie : lignes reçues, lignes retirées, lignes rendues. Ensuite seulement, les sommes.
:::

:::travail duree=20 titre="Ouvre ton carnet de marché" fichier=carnet-de-marche.xlsx
Le carnet suit cinq prix : un indice d'actions, un taux, l'euro en dollars, le pétrole, et un cinquième que tu choisis. Remplis la première ligne : les prix, un fait avec sa source, un avis d'une phrase, un risque. Une ligne est une semaine : tu connais déjà la règle.
--- grille ---
- Les cinq prix ont une source et une heure de lecture.
- Le fait est daté, et ce n'est pas une opinion.
- L'avis pourrait se révéler faux : on saura le vérifier.
- Le risque dit ce qui te donnerait tort.
- Aucune ligne passée n'a été réécrite.
--- apres ---
Dix minutes par semaine, le même jour. En entretien, on peut te demander ce que tu suis ; ce carnet montre aussi tes erreurs. Il ne sert pas à décider d'un achat.
:::

:::carte ref=K31 kp=PRO-104.C1:controle titre="À toi : le journal des corrections"
Chaque correction change la somme d'un montant connu. À la fin, tout le changement doit être expliqué.
:::

:::recap refs=K28,P4 titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K32 kp=PRO-104.C1:controle titre="À toi : 5 000 lignes à nettoyer"
On te demande ta méthode, pas tes formules. Range les cinq gestes.
:::

:::carte ref=K33 kp=PRO-104.C1:controle titre="À toi : deux chiffres échangés"
Une question de contrôle, faisable de tête en moins d'une minute.
:::

:::carte ref=K34 kp=PRO-104.C1:doublons titre="À toi : que réponds-tu à ta responsable ?"
Le calcul est facile. La phrase qui l'accompagne fait la différence.
:::

:::carte ref=K35 kp=PRO-104.C1:signe-unite confiance=oui titre="À toi : l'écart qui parle"
Un seul nombre, l'écart, et tu dois retrouver l'erreur.
:::

:::carte ref=K36 kp=PRO-104.C1:signe-unite titre="À toi : l'erreur que personne n'a vue"
Deux questions en une : combien, et pourquoi on ne l'a pas vue.
:::
