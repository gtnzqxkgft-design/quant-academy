## Dans quel sens se lit un cours {#S1}

:::mission ref=K01 kp=PRO-104.C3:sens-du-cours retour=S5 titre="Le commercial a droit à sa prime, dit-il"
Cadrelune (exemple fictif) vend des pièces de vélo, un peu aux États-Unis. La prime attend ta signature. Compare les deux nombres avant de sortir une calculatrice.
--- apres ---
Chaque facture à son cours, et les jours sans cours au dernier cours connu : **619 757,67 €**. La prime tombait à 650 000 €. Pas de prime. Tu le savais presque dès la première minute : le nombre d'euros devait être plus petit que le nombre de dollars.
:::

:::predire ref=K02 kp=PRO-104.C3:sens-du-cours titre="Sans calculatrice"
Avant de convertir, il y a toujours une question gratuite : le résultat sera-t-il plus grand ou plus petit ?
--- apres ---
Ce contrôle prend une seconde. Il arrête une erreur qui, ici, aurait coûté une prime versée à tort.
:::

:::carte ref=K03 kp=PRO-104.C3:sens-du-cours lire=def-cours figure=sens titre="Combien de fois 1,10 ?"
Un cours « 1,10 dollar pour un euro » dit ce que **coûte un euro**. Convertir des dollars, c'est demander combien d'euros on peut acheter avec : on découpe la somme en morceaux d'un euro.
:::

:::pont ref=K07 kp=PRO-104.C3:sens-du-cours domaine=physique titre="Les unités décident"
Tu connais déjà cette méthode : on écrit les unités, on simplifie, et l'opération apparaît.
--- apres ---
Dollars divisés par « dollars par euro » : il reste des euros. Plus besoin d'apprendre une règle.
:::

:::classer ref=K04 kp=PRO-104.C3:sens-du-cours titre="Diviser, multiplier, ou rien"
Quatre opérations d'une même journée. Demande-toi à chaque fois quelle monnaie tu **as** et laquelle tu **veux**.
--- apres ---
Avant de lire un cours, lis son sens. Certains sites l'écrivent à l'envers : combien d'euros pour un dollar.
:::

:::piege ref=K05 kp=PRO-104.C3:sens-du-cours confiance=oui titre="Le cours monte, tant mieux ?"
--- apres ---
« L'euro monte » est une bonne nouvelle pour qui achète en dollars, une mauvaise pour qui vend en dollars. Demande toujours : pour qui ?
:::

:::estompe ref=K06 kp=PRO-104.C3:sens-du-cours montrer=1 parties=b,c titre="Encadrer avant de calculer"
On ne sait pas encore à quel jour appartient chaque facture. On peut déjà dire entre quelles valeurs tombera le total.
--- etape but="Le plus grand total possible" ---
Au cours le plus bas : $\dfrac{252\,000}{1{,}05} = 240\,000$ €.
--- etape but="Le plus petit total possible" ---
On refait le même calcul à l'autre bout.
--- etape but="Juger un résultat" ---
Tout ce qui sort de l'intervalle est faux, sans discussion.
:::

:::fichier nom=ventes-dollars.csv ref=K08 kp=PRO-104.C3:recherche titre="Les ventes de l'année, en dollars"
À faire sur ordinateur, en 10 minutes. Exemple fictif : une ligne par facture. Garde ce classeur ouvert, tu y ajouteras les cours plus tard.

Pour l'instant, additionne les achats de deux clients seulement : X1 et X2.
--- apres ---
Une condition « X1 et X2 » aurait rendu zéro. Deux clients, deux formules, une addition.
:::

:::recap refs=K03,P1 titre="Sans regarder"
:::

## Aller chercher dans l'autre tableau {#S2}

:::predire ref=K09 kp=PRO-104.C3:recherche titre="Une formule qui va chercher"
Un catalogue d'un côté, une commande de l'autre. La formule fait ce que ferait ton doigt sur une liste de prix.
--- apres ---
Descendre dans la liste jusqu'à la bonne référence, puis lire à côté. Tu viens de relier deux tableaux.
:::

:::carte ref=K10 kp=PRO-104.C3:recherche lire=def-recherche titre="Quoi, où, et que ramener"
`RECHERCHEX` (`XLOOKUP`) répond à trois questions : **quoi chercher, où chercher, quoi ramener**. La colonne commune aux deux tableaux s'appelle la **clé**.
:::

:::exemple ref=K11 kp=PRO-104.C3:recherche pourquoi_apres=2 titre="La même chose en deux morceaux"
Certains tableurs n'ont pas `RECHERCHEX`. Deux fonctions plus anciennes la remplacent partout.
--- etape but="Trouver le rang" ---
`EQUIV` (`MATCH`) dit à quelle place de la liste se trouve la valeur cherchée.
--- etape but="Demander l'égalité" ---
Le `0` à la fin veut dire « exactement cette valeur ».
--- etape but="Ramener la case de ce rang" ---
`INDEX` (`INDEX`) prend une colonne et un rang, et rend la case.
:::

:::carte ref=K16 kp=PRO-104.C3:recherche titre="À toi : la formule de secours"
Excel 2016 et 2019 ne connaissent pas `RECHERCHEX`, certaines versions de LibreOffice non plus. Tu en croiseras peut-être une en stage. Assemble `INDEX` et `EQUIV`.
:::

:::piege ref=K12 kp=PRO-104.C3:recherche confiance=oui titre="Deux textes jumeaux"
--- apres ---
Une recherche qui échoue sur une valeur que tu **vois** : pense aux espaces, puis à un nombre enregistré comme du texte.
:::

:::carte ref=K13 kp=PRO-104.C3:exacte-approchee lire=def-approchee titre="Quand la valeur n'est pas dans la table"
Un barème donne des paliers, pas toutes les valeurs. La recherche **approchée** s'arrête au dernier palier atteint. La table doit être triée du plus petit au plus grand.
:::

:::piege ref=K14 kp=PRO-104.C3:exacte-approchee confiance=oui titre="La référence qui n'existe pas"
--- apres ---
Une erreur affichée te protège. Un prix faux bien présenté part chez le client.
:::

:::classer ref=K15 kp=PRO-104.C3:exacte-approchee titre="Exacte, approchée, ou autre chose ?"
Deux questions : est-ce que je veux **une** ligne ou **plusieurs** ? Et si la valeur manque, la ligne d'avant me convient-elle ?
--- apres ---
Dans `EQUIV`, `0` demande l'exacte et `1` l'approchée. Si tu n'écris rien, le tableur choisit l'approchée : écris toujours le `0`. `RECHERCHEX`, elle, cherche l'exacte si tu ne dis rien ; `-1`, en cinquième place, demande la ligne d'avant.
:::

:::recap refs=K35,P2 kp=PRO-104.C3:recherche titre="Sans regarder"
:::

## Les lignes sans correspondance {#S3}

:::predire ref=K17 kp=PRO-104.C3:orphelines confiance=oui titre="Une facture du samedi"
Les marchés sont fermés le samedi. Ta facture, elle, porte bien cette date.
--- apres ---
`#N/A` veut dire « non disponible ». Ce n'est pas une panne : c'est ta liste de choses à régler.
:::

:::carte ref=K18 kp=PRO-104.C3:orphelines lire=def-orpheline figure=deux-tables titre="Des fils entre deux listes"
Relie chaque ligne de gauche à sa jumelle de droite. Une ligne sans fil est **orpheline**. Il peut y en avoir des deux côtés.

`NB.SI` (`COUNTIF`) les trouve : une clé qui apparaît zéro fois dans l'autre liste.
:::

:::piege ref=K19 kp=PRO-104.C3:orphelines confiance=oui titre="Le zéro qui arrange tout"
--- apres ---
`SIERREUR` (`IFERROR`) est utile pour écrire un mot que l'on compte ensuite, jamais pour faire taire une alerte.
:::

:::exemple ref=K20 kp=PRO-104.C3:orphelines pourquoi_apres=1 titre="Choisir une règle, puis l'écrire"
Pas de cours le dimanche : il faut décider. N'importe quelle règle raisonnable convient, à condition d'être la même pour toutes les lignes.
--- etape but="Écrire la règle" ---
« Le dernier cours connu à la date de la facture. » Une phrase, dans le classeur.
--- etape but="Trouver ce cours" ---
Sur des dates triées, `=RECHERCHEX(B2; dates; cours; ; -1)` s'arrête à la dernière qui ne dépasse pas la tienne. Avec `EQUIV`, c'est le `1`.
--- etape but="Convertir" ---
On applique le sens du cours, comme d'habitude.
:::

:::fichier nom=cours-dollar.csv ref=K21 kp=PRO-104.C3:orphelines titre="La prime, pour de bon" corrige=ventes-en-euros-corrige.xlsx
À faire sur ordinateur, en 30 à 45 minutes. Les cours sont **fictifs** ; les vrais cours de référence sont publiés par la Banque centrale européenne.

1. Copie les cours dans une feuille du classeur des ventes.
2. Ramène le cours exact de chaque facture ; compte les erreurs.
3. Traite-les avec la règle, convertis chaque facture, puis additionne.
--- apres ---
Compare facture par facture avec le corrigé. Il garde les deux colonnes, cours exact et dernier cours connu : on voit où la règle a servi.
:::

:::carte ref=K23 kp=PRO-104.C3:sens-du-cours titre="À toi : un cours par vente"
Une moyenne traite toutes les ventes de la même façon. Tes ventes ont-elles la même taille ?
:::

:::pont ref=K22 kp=PRO-104.C3:orphelines domaine=ia titre="Aucune erreur, vraiment ?"
Tu sais maintenant qu'il y a des jours sans cours. La réponse que tu reçois n'en parle pas.
--- apres ---
Un résultat sans réserve sur des données réelles est un mauvais signe. Demande ce qui a été écarté, et combien.
:::

:::recap refs=K36,P3 kp=PRO-104.C3:orphelines titre="Sans regarder"
:::

## Contrôler le rapprochement {#S4}

:::predire ref=K24 kp=PRO-104.C3:cle-double confiance=oui titre="Le client enregistré deux fois"
Deux commerciaux ont créé la même fiche. Ta formule doit en choisir une.
--- apres ---
Elle prend la première, et change d'avis si quelqu'un trie le fichier.
:::

:::carte ref=K25 kp=PRO-104.C3:cle-double lire=def-cle-double titre="Une clé, une ligne"
Avant de relier deux tableaux, vérifie que la clé ne se répète pas dans celui où tu **cherches**. `NB.SI` compte les apparitions : tout ce qui dépasse 1 est à régler.
:::

:::carte ref=K26 kp=PRO-104.C3:cle-double titre="À toi : les cinq gestes"
Un rapprochement se fait dans un ordre précis. Chaque geste protège le suivant.
:::

:::piege ref=K28 kp=PRO-104.C3:cle-double confiance=oui titre="Le total a grossi"
--- apres ---
Un total qui baisse : des lignes perdues. Un total qui monte : des lignes répétées. Le sens de l'écart dit où chercher.
:::

:::pont ref=K27 kp=PRO-104.C3:cle-double domaine=pro titre="Que paies-tu au fournisseur ?"
Trois documents, trois nombres différents : la commande, la réception, la facture. Une clé commune les relie, le numéro de commande.
--- apres ---
On appelle cela le rapprochement à trois documents. Il protège l'entreprise contre l'erreur, et parfois contre la fraude.
:::

:::pont ref=K29 kp=PRO-104.C3:cle-double domaine=info titre="La même chose dans une base de données"
Un tableur ramène une seule valeur. Une base de données, elle, écrit **toutes** les correspondances. Le nombre de lignes change.
--- apres ---
Compter les lignes avant et après : le même réflexe, quel que soit l'outil.
:::

:::recap refs=K25,P4 titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K30 kp=PRO-104.C3:sens-du-cours titre="À toi : l'euro monte, que perds-tu ?"
La première réponse qui vient est fausse. Essaie sur une facture simple.
:::

:::carte ref=K31 kp=PRO-104.C3:sens-du-cours titre="À toi : trois monnaies"
Aucun cours direct entre l'euro et la livre. Écris les unités.
:::

:::carte ref=K34 kp=PRO-104.C3:exacte-approchee titre="À toi : la bonne remise"
Un barème, une commande. Choisis d'abord la recherche.
:::

:::carte ref=K32 kp=PRO-104.C3:cle-double titre="À toi : trop de lignes"
Un nombre de l'énoncé ne sert à rien. Lequel ?
:::

:::carte ref=K33 kp=PRO-104.C3:sens-du-cours confiance=oui titre="À toi : l'aller-retour au guichet"
Deux cours affichés, un seul voyage. Demande-toi à chaque étape ce que le guichet achète.
:::
