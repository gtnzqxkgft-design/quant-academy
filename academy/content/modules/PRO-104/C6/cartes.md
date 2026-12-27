## Un classeur qui a l'air propre {#S1}

:::mission ref=K01 kp=PRO-104.C6:analyse retour=S5 titre="Le rapport part ce soir : tu signes ?"
Une société de café et de thé annonce 233 198 € de ventes au trimestre, avec « un mois de mars record ». On te demande de valider avant l'envoi.
--- apres ---
Une fois les huit erreurs corrigées, les ventes du trimestre sont de **17 832 €**, et le meilleur mois est **janvier**. Une seule ligne, saisie en grammes, faisait le « record ». Tu n'aurais rien dû signer.
:::

:::predire ref=K02 kp=PRO-104.C6:totaux confiance=oui titre="Deux totaux qui se contredisent"
Avant toute méthode : que vaut un total que rien ne confirme ?
--- apres ---
Le second calcul ne dit pas où est l'erreur. Il dit qu'il y en a une.
:::

:::carte ref=K03 kp=PRO-104.C6:totaux lire=def-controle figure=deux-chemins titre="Un contrôle a une réponse connue"
Un **contrôle** est un calcul dont tu connais la réponse si tout est juste. Ici : la somme de toute la colonne et la somme des trois mois doivent être égales. Un écart signale une erreur.
:::

:::estompe ref=K04 kp=PRO-104.C6:totaux montrer=1 parties=b,c titre="Démontrer : pourquoi l'écart accuse"
L'idée : partir de deux calculs justes, puis renverser la phrase.
--- etape but="Partir de deux calculs justes" ---
Chacun vaut alors le vrai total.
--- etape but="Renverser" ---
Cherche ce qui suit quand ils diffèrent.
--- etape but="Tester la réciproque" ---
Pense à une facture saisie deux fois.
:::

:::fichier nom=ventes-a-controler.xlsx ref=K05 kp=PRO-104.C6:totaux titre="Contrôle 1 : le total"
Sur ordinateur. Garde ce fichier pour tout le chapitre et travaille sur une copie. Additionne toi-même toute la colonne H de la feuille Ventes, puis compare avec la feuille Synthèse.
--- apres ---
La formule de la synthèse s'arrête avant la fin du tableau. Corrige sa plage.
:::

:::recap refs=K06,P1 kp=PRO-104.C6:totaux titre="Sans regarder"
:::

## Les erreurs de saisie {#S2}

:::predire ref=K07 kp=PRO-104.C6:saisie confiance=oui titre="La cellule qui ne bouge plus"
Une colonne entière de formules, sauf une case.
--- apres ---
À l'écran, un nombre collé et le résultat d'une formule se ressemblent. Seule la barre de formule les distingue.
:::

:::carte ref=K08 kp=PRO-104.C6:saisie lire=def-saisie titre="Trois saisies, trois fonctions"
**Valeur collée** : `ESTFORMULE`. **Unités mêlées** : `MIN` et `MAX`. **Date en texte** : `ESTNUM`, car une vraie date est un nombre. Chaque fonction balaie toute la colonne.
:::

:::fichier nom=ventes-a-controler.xlsx ref=K09 kp=PRO-104.C6:saisie titre="Contrôle 2 : formule ou nombre ?"
Ajoute une colonne `=ESTFORMULE(H2)`, copie-la jusqu'en bas, puis filtre les FAUX.
--- apres ---
Remets la formule de la ligne au-dessus : le montant redevient quantité × prix.
:::

:::piege ref=K10 kp=PRO-104.C6:saisie confiance=oui titre="Contrôle 3 : la plus grosse ligne"
Fais `=MAX` sur la colonne des quantités, puis raisonne.
--- apres ---
Devant un extrême, on ouvre la ligne avant de conclure : vraie grosse commande, ou autre unité ?
:::

:::carte ref=K11 kp=PRO-104.C6:saisie titre="Contrôle 4 : les dates"
Le mois par mois utilise `SOMME.SI.ENS` avec deux bornes de dates. Une date en texte n'entre dans aucune.
:::

:::classer ref=K12 kp=PRO-104.C6:saisie titre="Quel contrôle pour quelle erreur ?"
Associe avant de retourner au fichier.
--- apres ---
Un contrôle trouve une famille d'erreurs, pas toutes. C'est pour cela qu'on les enchaîne.
:::

:::recap refs=K13,P2 kp=PRO-104.C6:saisie titre="Sans regarder"
:::

## Les erreurs de logique {#S3}

:::predire ref=K14 kp=PRO-104.C6:logique confiance=oui titre="Un avoir en positif"
La société reprend des sacs abîmés et rembourse le client.
--- apres ---
L'erreur compte double : la somme ajoutée aurait dû être retirée.
:::

:::carte ref=K15 kp=PRO-104.C6:logique titre="Contrôle 5 : le signe"
Chaque type de ligne a son signe : une vente s'ajoute, un **avoir** se soustrait. `=NB.SI.ENS(E2:E62;"avoir";F2:F62;">0")` doit donner zéro.
:::

:::piege ref=K16 kp=PRO-104.C6:totaux confiance=oui titre="Contrôle 6 : le doublon"
Compte chaque numéro de facture avec `=NB.SI.ENS($A$2:$A$62;A2)`.
--- apres ---
Avant de supprimer, compare toutes les colonnes : même numéro et même contenu.
:::

:::carte ref=K17 kp=PRO-104.C6:logique titre="Contrôle 7 : la formule du voisin"
Une formule copiée lit sa propre ligne. Recalcule le coût dans une colonne à part, avec `RECHERCHEX` ou `INDEX` et `EQUIV`, puis soustrais : tout écart mérite un regard.
:::

:::carte ref=K18 kp=PRO-104.C6:logique lire=def-cle titre="Contrôle 8 : la clé fantôme"
Une clé **sans correspondance** n'existe pas dans la table de référence. `SIERREUR(…;0)` en fait un zéro discret. Compte-la : `=NB.SI(Tarifs!$A$2:$A$6;D2)` doit donner 1.
:::

:::fichier nom=ventes-a-controler.xlsx ref=K19 kp=PRO-104.C6:logique titre="Les huit corrections" corrige=ventes-corrige.xlsx
Applique les huit contrôles et corrige ta copie : plages, formules, unité, date, signe, doublon, code. Recalcule la synthèse, puis donne la marge du trimestre.
--- apres ---
Compare avec le corrigé ligne par ligne. Note le contrôle qui t'a échappé.
:::

:::carte ref=K20 kp=PRO-104.C6:logique titre="À toi : le zéro qui flatte"
Une clé inconnue vaut un coût nul.
:::

:::recap refs=K21,P3 kp=PRO-104.C6:logique titre="Sans regarder"
:::

## Vérifier une analyse {#S4}

:::predire ref=K22 kp=PRO-104.C6:analyse confiance=oui titre="« Grâce à la publicité »"
La feuille Analyse l'affirme. Le classeur contient les factures et les tarifs.
--- apres ---
Une cause n'est pas dans une liste de factures. Il faudrait au moins les dépenses et les dates de la campagne.
:::

:::carte ref=K23 kp=PRO-104.C6:analyse lire=def-affirmation titre="Trois étiquettes"
**Prouvée** : un calcul la redonne. **Contredite** : le calcul dit autre chose. **Sans source** : les données n'en parlent pas. Une phrase sans source n'est pas forcément fausse, mais tu ne la signes pas.
:::

:::classer ref=K24 kp=PRO-104.C6:analyse titre="Trie l'analyse"
Ventes corrigées : janvier 7 190 €, février 5 160 €, mars 5 482 €. Marge positive.
--- apres ---
Contredite se corrige, sans source se supprime ou se documente.
:::

:::carte ref=K25 kp=PRO-104.C6:analyse titre="« Il faut embaucher »"
Une recommandation demande plus qu'un trimestre.
:::

:::travail duree=30 titre="Ta note de contrôle" fichier=ventes-a-controler.xlsx
Écris la note qui accompagne le fichier corrigé : ce que tu as trouvé, ce que tu as corrigé, ce que tu peux affirmer, ce que tu ne peux pas.
--- grille ---
- Les huit erreurs sont listées avec leur ligne ou leur cellule.
- Chaque nombre de la note se recalcule dans le classeur corrigé.
- Une phrase sépare ce qui est prouvé de ce qui ne l'est pas.
- Ce qui n'a pas été vérifié est écrit, par exemple l'existence réelle des factures.
:::

:::recap refs=K26 kp=PRO-104.C6:analyse titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K27 kp=PRO-104.C6:totaux confiance=oui titre="À toi : les totaux s'accordent"
Deux chemins donnent le même nombre.
:::

:::carte ref=K28 kp=PRO-104.C6:saisie titre="À toi : ordre de grandeur"
De tête, avant tout contrôle détaillé.
:::

:::carte ref=K29 kp=PRO-104.C6:logique titre="À toi : des erreurs qui se compensent"
Le total final est juste. Le classeur l'est-il ?
:::

:::carte ref=K30 kp=PRO-104.C6:analyse titre="À toi : combien de fausses alertes ?"
Ton contrôle signale des lignes. Toutes ne sont pas fausses.
:::

:::carte ref=K31 kp=PRO-104.C6:analyse titre="À toi : la phrase à signer"
Une seule phrase pour la direction.
:::
