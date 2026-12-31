## Trois pièces de moins {#S1}

:::presentation
L'écran dit 40, l'étagère dit 37. Un vendeur promet ce que dit l'écran, un client attend ce qu'il y a sur l'étagère. Ce chapitre donne quatre outils : mesurer un écart, compter un peu chaque jour, remonter à la cause, puis bloquer et corriger. Tous les nombres sont inventés.
:::

:::objectifs
- Calculer l'exactitude d'un stock, et voir ce qu'un total cache.
- Construire un plan de comptage tournant : classer, choisir les passages, faire tenir le plan dans le temps disponible.
- Remonter à la cause de cinq écarts.
- Bloquer, recompter et corriger dans le bon ordre.
:::

## Mesurer un écart {#S2}

:::definition id=def-ecart titre="Écart de stock"
Ce que l'on compte, moins ce que dit l'écran. Un écart de −3 veut dire qu'il manque trois pièces sur l'étagère. Un écart de +3, qu'il y en a trois de plus que prévu.
:::

:::definition id=def-exactitude titre="Exactitude du stock"
La part des étagères comptées où l'écran et l'étagère disent la même chose. Certaines équipes acceptent un petit écart sur les articles sans valeur : il faut alors l'écrire à côté du chiffre.
:::

:::exemple titre="Un total juste, deux étagères fausses"
Trois étagères. Écran : 15, 22, 9. Compté : 11, 26, 9. Que dit le total, et que dit l'exactitude ?

--- solution ---

Le total est de 46 des deux côtés. Pourtant, une seule étagère sur trois est juste, soit environ 33 %. Sans les signes, il y a $4 + 4 = 8$ pièces d'écart.
:::

:::point id=P1 type=nombre reponse="80" unite="%"
On compte 30 étagères. 24 sont justes. Quelle est l'exactitude ?
:::

## Compter un peu chaque jour {#S3}

:::definition id=def-tournant titre="Comptage tournant"
Compter quelques étagères chaque jour, au lieu de tout compter une fois par an. Les articles qui bougent le plus ou qui coûtent le plus cher reviennent plus souvent.
:::

:::methode titre="Construire un plan de comptage"
1. Écrire une règle, avec des seuils de mouvements et de prix, et ranger chaque article en A, B ou C.
2. Pour chaque classe, décider combien de temps une erreur peut rester cachée. Un mois donne 12 passages par an, trois mois en donnent 4, un an en donne 1.
3. Multiplier les articles par les passages, puis additionner : on obtient les comptages de l'année.
4. Diviser par le nombre de jours de travail, et comparer au temps disponible.
5. Si le plan dépasse, réduire les passages d'une classe et refaire le calcul.
:::

:::exemple titre="De la liste au plan"
Six articles, avec leurs mouvements par mois et leur prix :

- filtre : 180 mouvements, 6 € ;
- pompe : 5 mouvements, 480 € ;
- courroie : 40 mouvements, 15 € ;
- batterie : 25 mouvements, 90 € ;
- joint : 4 mouvements, 1 € ;
- fusible : 7 mouvements, 2 €.

La règle : A au-dessus de 100 mouvements ou de 200 € ; C sous 10 mouvements et sous 20 € ; B sinon. Un comptage prend 10 minutes, et l'on dispose de 4 heures par an pour ces articles. Quel plan choisir ?

--- solution ---

**Les classes.** A : le filtre pour ses mouvements, la pompe pour son prix. B : la courroie et la batterie. C : le joint et le fusible.

**Les passages.** On voudrait voir une erreur en un mois en A, en trois mois en B, en un an en C : 12, 4 et 1 passages.

**La charge.** $2 \times 12 + 2 \times 4 + 2 \times 1 = 34$ comptages, soit 340 minutes. On n'en a que 240 : le plan ne tient pas.

**L'ajustement.** En 240 minutes, on fait 24 comptages. B et C en prennent 10. Il en reste 14 pour deux articles A : 7 passages chacun. Une erreur en A peut alors rester cachée un peu moins de deux mois. Si c'est trop, il faut trouver du temps, ou compter B moins souvent.
:::

:::exemple titre="La charge par jour d'un petit magasin"
30 articles A comptés 12 fois, 100 articles B comptés 3 fois, 340 articles C comptés une fois, sur 250 jours. L'équipe peut faire 5 comptages par jour. Le plan tient-il ?

--- solution ---

$30 \times 12 + 100 \times 3 + 340 = 360 + 300 + 340 = 1\,000$ comptages par an, donc 4 par jour. Le plan tient, avec un comptage de marge par jour pour les vérifications.
:::

:::point id=P2 type=nombre reponse="5" unite="comptages"
200 articles sont comptés 6 fois par an, sur 240 jours de travail. Combien de comptages par jour ?
:::

## Remonter à la cause {#S4}

:::propriete id=prop-fenetre titre="La période à fouiller"
Si le stock était juste à un comptage et faux au suivant, l'erreur s'est produite entre les deux. Plus les comptages sont rapprochés, plus il y a peu de mouvements à relire.
:::

:::methode titre="Mener l'enquête"
1. Recompter pour confirmer l'écart.
2. Retrouver le dernier comptage juste.
3. Lire les mouvements depuis cette date : entrées, sorties, déplacements.
4. Noter la cause, même si c'est « cause inconnue ».
:::

:::exemple titre="Cinq écarts, cinq causes probables"
Que penser de ces cinq écarts ?

1. −24, pour un article livré par cartons de 24.
2. −6 sur une étagère, +6 sur la voisine.
3. +10, avec une livraison posée il y a une heure.
4. −1 ou −2 à chaque comptage, sur des objets fragiles.
5. −15, avec une commande de 15 partie hier et absente de l'écran.

--- solution ---

1. Un carton noté mais pas reçu.
2. Deux articles confondus, ou une pièce rangée à côté.
3. Un retard de saisie.
4. De la casse non notée.
5. Une sortie non notée.

Ce sont des pistes, à vérifier en premier. La preuve est dans les mouvements.
:::

:::attention
Celui qui trouve un écart n'est pas celui qui l'a fait. Un vol est une cause possible parmi d'autres : on n'accuse personne sans trace.
:::

:::point id=P3 type=nombre reponse="45" unite="pièces"
Dernier comptage juste : 60 pièces. Depuis, 20 sont entrées et 35 sont sorties. Combien devrait-il y en avoir ?
:::

## Bloquer, recompter, corriger {#S5}

:::definition id=def-bloquer titre="Bloquer un article"
Empêcher qu'on le vende ou qu'on le prenne, le temps de vérifier. On le réserve aux écarts qui peuvent faire du mal, coûter cher ou tromper un client.
:::

:::definition id=def-aveugle titre="Compter à l'aveugle"
Compter sans connaître le chiffre de l'écran. La fiche donne l'étagère, l'article et l'unité, pas le nombre attendu.
:::

:::methode titre="Traiter un écart important"
1. Bloquer l'article.
2. Arrêter les mouvements sur l'étagère, puis faire recompter à l'aveugle.
3. Chercher la cause dans les mouvements.
4. Corriger l'écran avec un motif écrit : la cause trouvée, ou « cause inconnue » si l'enquête n'aboutit pas.
5. Débloquer l'article.
6. Changer le geste qui a créé l'erreur, quand on le connaît.
:::

:::exemple titre="Ce que l'on peut promettre"
L'écran dit 75. Deux comptages donnent 70. 25 pièces sont réservées. Combien peut-on en promettre ?

--- solution ---

On part du chiffre vérifié : $70 - 25 = 45$ pièces. En partant de l'écran, on en promettrait 50, dont cinq qui n'existent pas.
:::

:::attention
Un comptage en hauteur ne vaut pas une chute. Conduire un chariot demande une formation et une autorisation de l'employeur. Si personne d'autorisé n'est là, l'étagère attend.
:::

:::point id=P4 type=nombre reponse="38" unite="pièces"
L'écran dit 65. Deux comptages donnent 58. 20 pièces sont réservées. Combien peut-on encore en promettre ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Le stock est souvent faux. Par où commencez-vous ? »"
On donne une mesure, une méthode, puis une première action.

--- solution ---

« Je compte vingt étagères par jour : dix parmi celles qui bougent le plus, pour trouver vite des erreurs, et dix tirées au hasard dans tout l'entrepôt. Je note la cause de chaque écart. Au bout d'un mois, les étagères tirées au hasard me donnent une estimation de la part du stock qui est juste, et ma liste montre l'erreur qui revient le plus. Je règle celle-là, puis je mesure de nouveau. » L'exemple est fictif.

Pourquoi deux groupes ? Les étagères qui bougent beaucoup ont plus d'occasions d'être fausses. Leur exactitude ne vaut pas pour tout l'entrepôt.
:::

:::methode titre="Répondre à une question sur un écart"
1. Dire ce que l'on vérifie avant de conclure.
2. Citer deux ou trois causes possibles, sans accuser.
3. Dire ce que l'on fait pour le client pendant ce temps.
4. Finir par le geste qui évite le prochain écart.
:::

## Récapitulatif {#S7}

:::resume
- Écart : compté moins écran. Un total juste peut cacher des étagères fausses.
- L'exactitude est la part des étagères justes, parmi les comptées.
- Un plan : classer, choisir les passages, calculer la charge.
- La cause se cherche depuis le dernier comptage juste.
- On bloque, on recompte à l'aveugle, on corrige avec un motif, puis on change le geste.
:::

:::references
- [warehouse-science] couvre : un manuel libre sur l'entrepôt, version de travail de 2019. En anglais.
- [odoo-documentation] couvre : la gestion du stock dans un logiciel. En français, en partie en anglais.
- [openclassrooms-supply-chain] couvre : un cours libre sur les stocks, la demande et l'approvisionnement. En français.
- [inrs-logistique] couvre : les risques du secteur et les mesures de prévention. En français.
:::
