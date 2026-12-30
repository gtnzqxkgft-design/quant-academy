## Un sac d'adaptateurs {#S1}

:::mission ref=K01 kp=IA-204.C3:role retour=S2 titre="Cinq appareils, huit pays"
Ta valise est ouverte, et il manque encore une prise.
--- apres ---
**MCP est une prise commune** entre les applications d'IA et les outils. Tu sauras lire ses messages, dire ce qu'il ne garantit pas, et choisir un serveur sans te mettre en danger.
:::

:::predire ref=K02 kp=IA-204.C3:confiance titre="Gratuit, et aux normes"
Il promet de ranger ta boîte de réception.
--- apres ---
Sépare toujours deux questions : **parle-t-il correctement ?** et **que fait-il vraiment ?** La norme répond à la première seulement.
:::

## Une prise commune {#S2}

:::classer ref=K03 kp=IA-204.C3:role figure=roles titre="Trois rôles"
Une application, un agenda, une norme entre les deux.
:::

:::exemple ref=K04/3 kp=IA-204.C3:role pourquoi_apres=1 titre="Trois applications, vingt services"
Combien de pièces en moins avec une norme ?
--- etape but="Sans norme" ---
Un raccord par paire : $3 \times 20 = 60$.
--- etape but="Avec norme" ---
Une pièce chacun : $3 + 20 = 23$. On en évite 37.
:::

:::carte ref=K05 kp=IA-204.C3:role titre="Lire, réutiliser, agir"
Un serveur peut offrir des ressources, des demandes toutes prêtes, des outils.
:::

:::carte ref=K06 kp=IA-204.C3:role titre="Un seul outil"
Ton agent des factures tient en trente lignes.
:::

:::piege ref=K07 kp=IA-204.C3:role confiance=oui titre="Plus intelligent ?"
La phrase est sur une grande affiche.
--- apres ---
Que gagne-t-on vraiment ? **Des raccords qu'on n'écrit plus.** C'est déjà beaucoup, et c'est une autre promesse.
:::

:::recap refs=P1,K04/1 kp=IA-204.C3:role titre="La norme"
:::

## Demander, appeler {#S3}

:::carte ref=K08 kp=IA-204.C3:echange titre="Une conversation en cinq temps"
Tu reconnais la boucle de l'agent.
:::

:::classer ref=K09 kp=IA-204.C3:echange titre="Un message, à la loupe"
Du JSON, comme dans tes réponses en format fixe.
:::

:::carte ref=K10 kp=IA-204.C3:echange titre="Ton petit serveur"
Sept lignes, deux messages.
:::

:::exemple ref=K11/3 kp=IA-204.C3:echange pourquoi_apres=1 titre="Six serveurs"
10 outils chacun, 150 jetons par outil.
--- etape but="Par serveur" ---
$10 \times 150 = 1500$ jetons.
--- etape but="En tout" ---
$1500 \times 6 = 9000$ jetons, à chaque tour, avant toute question.
:::

:::estompe ref=K12 kp=IA-204.C3:echange montrer=0 titre="Quatre-vingt-dix outils"
**L'idée** : un outil inutile n'est jamais gratuit.
--- etape but="Les inutiles" ---
Tous, moins ceux dont il se sert.
--- etape but="Leur prix" ---
En jetons, à chaque tour.
--- etape but="La décision" ---
Que laisses-tu branché ?
:::

:::piege ref=K13 kp=IA-204.C3:echange confiance=oui titre="Hier, il marchait"
Tu n'as pas touché une ligne depuis lundi.
--- apres ---
Comment t'en apercevoir ? **Garde une copie des descriptions**, et compare-la chaque jour. Un programme de cinq lignes suffit.
:::

:::recap refs=P2,K11/1 kp=IA-204.C3:echange titre="Les messages"
:::

## Ce qu'il ne vérifie pas {#S4}

:::classer ref=K14 kp=IA-204.C3:confiance titre="Garanti, ou non ?"
La norme promet moins qu'on ne croit.
:::

:::carte ref=K15 kp=IA-204.C3:confiance titre="L'étiquette « lecture seule »"
Une case cochée, bien visible.
:::

:::carte ref=K16 kp=IA-204.C3:confiance titre="Une phrase de trop"
Tu lis la description jusqu'au bout, pour une fois.
:::

:::exemple ref=K17/3 kp=IA-204.C3:confiance pourquoi_apres=1 titre="Seize outils"
Onze ne font que lire.
--- etape but="Ceux qui agissent" ---
$16 - 11 = 5$.
--- etape but="La règle" ---
Cinq outils passent par un accord humain. Les onze autres vont seuls.
:::

:::carte ref=K18 kp=IA-204.C3:confiance titre="Ta liste, pas la sienne"
Un nouvel outil est apparu ce matin.
:::

:::piege ref=K19 kp=IA-204.C3:confiance confiance=oui titre="Deux serveurs bien sages"
Séparément, tu les as vérifiés tous les deux.
--- apres ---
Quelle règle retenir ? **Jamais les trois ensemble** : des données privées, des textes venus d'inconnus, et un moyen d'envoyer dehors.
:::

:::recap refs=P3,K17/1 kp=IA-204.C3:confiance titre="La confiance"
:::

## Choisir un serveur {#S5}

:::carte ref=K20 kp=IA-204.C3:brancher titre="Avant de brancher"
Cinq gestes, dans le bon ordre.
:::

:::exemple ref=K21/3 kp=IA-204.C3:brancher pourquoi_apres=1 titre="Huit heures, ou quarante euros"
Huit heures à 60 €, ou 40 € par mois.
--- etape but="Ton travail" ---
$8 \times 60 = 480$ €.
--- etape but="En mois" ---
$480 \div 40 = 12$ mois. L'entretien rend ton raccord encore plus cher.
:::

:::estompe ref=K22 kp=IA-204.C3:brancher montrer=0 titre="L'éditeur, ou l'inconnu ?"
**L'idée** : chaque outil exposé est à surveiller.
--- etape but="La différence" ---
Combien d'outils de plus ?
--- etape but="Le temps" ---
Deux minutes par description.
--- etape but="Le choix" ---
Lequel, et avec quels outils ?
:::

:::manipuler ref=K23 kp=IA-204.C3:brancher modele=fonction famille=affine m=100 p=0 x=0 x_min=0 x_max=12 x_pas=1 y_min=0 y_max=1250 nom_x="outils activés" nom_y="jetons par tour" niveau=700 sans=formule,racines masquer=antecedent titre="Jusqu'à sept cents jetons"
Active un outil après l'autre.
:::

:::carte ref=K24 kp=IA-204.C3:brancher titre="Où ranger la clé ?"
Elle ouvre toute ta base de clients.
:::

:::carte ref=K25 kp=IA-204.C3:brancher titre="La norme a changé"
Ton cours aussi vieillira. C'est normal.
:::

:::piege ref=K26 kp=IA-204.C3:brancher confiance=oui titre="La liste complète"
Deux cents serveurs, un clic pour chacun.
--- apres ---
Que mesurer après chaque ajout ? **La réussite sur tes cent questions, et le prix d'une demande.** Si rien ne monte, enlève-le.
:::

:::recap refs=P4,K21/1 kp=IA-204.C3:brancher titre="Le branchement"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-204.C3:role titre="MCP, sans jargon"
La directrice commerciale t'écoute.
--- apres ---
Complète avec une limite : **« une prise ne dit pas si l'appareil est sûr »**. En deux phrases, tu as tout dit.
:::

:::predire ref=K28 kp=IA-204.C3:echange titre="Pourquoi si peu ?"
Le concurrent en annonce deux cents.
--- apres ---
Montre ta mesure : **la réussite avec six outils, puis avec trente**. Un nombre arrête la course au plus grand.
:::

:::carte ref=K29 kp=IA-204.C3:confiance titre="On peut l'installer ?"
Le projet démarre lundi, et on te presse.
:::

:::piege ref=K30 kp=IA-204.C3:brancher confiance=oui titre="Pas de MCP ?"
Un sourcil se lève, de l'autre côté de la table.
--- apres ---
Et ensuite ? **Dis quand tu l'utiliserais** : dès qu'une deuxième application aurait besoin des mêmes outils.
:::

:::recap refs=K11/2,K17/2 kp=IA-204.C3:brancher titre="Avant la mémoire"
:::
