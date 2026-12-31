## L'annonce de Paul {#S1}

:::presentation
Une prévision se trompe presque à chaque fois. Ce qui compte, c'est de savoir de combien, et de quel côté. Ce chapitre donne deux mesures, l'erreur absolue moyenne et le biais, une façon de corriger, et une façon d'en parler avec celui qui a prévu. Tous les exemples sont inventés. Sauf si l'énoncé le dit, le stock n'y a pas manqué : le vendu est égal à la demande.
:::

:::objectifs
- Calculer une erreur absolue moyenne et la rapporter aux ventes.
- Calculer un biais et dire de quel côté on penche.
- Repérer les mois de rupture, où le vendu ne montre pas la demande.
- Corriger une prévision et vérifier la correction sur d'autres mois.
- Montrer un écart à un collègue sans l'accuser.
:::

## La taille de l'erreur {#S2}

:::definition id=def-ecart titre="Écart de prévision"
Ici, écart = prévu − vendu. Positif : on a prévu trop. Négatif : on a prévu trop peu. Cette lecture suppose que le stock n'a pas manqué, donc que le vendu est égal à la demande, c'est-à-dire à ce que les clients voulaient acheter.
:::

:::attention
Pendant une rupture de stock, on ne vend que ce que l'on a. Le vendu est alors plus petit que la demande, et l'écart paraît trop haut. Baisser la prévision à cause de ce mois-là ferait manquer encore plus.
:::

:::exemple titre="Un mois de rupture"
On avait prévu 200 pièces. Le fournisseur n'en a livré que 150, toutes vendues, et la réserve était vide. On a noté 70 pièces demandées et refusées. La prévision était-elle trop haute ?

--- solution ---

Avec le vendu, l'écart serait de $200 - 150 = +50$ : on croirait avoir prévu trop. Avec la demande estimée, $150 + 70 = 220$, il vaut $200 - 220 = -20$ : on avait prévu trop peu. L'estimation reste imparfaite : un client peut partir sans rien dire, ou demander deux fois.
:::

:::attention
Certains livres font la soustraction dans l'autre sens. Avant de lire un signe, cherche comment l'écart est calculé, et écris ton choix en haut de ton tableau.
:::

:::definition id=def-eam titre="Erreur absolue moyenne"
La moyenne des écarts, une fois leurs signes enlevés. Elle dit de combien on se trompe d'habitude, sans dire de quel côté. Ce n'est pas une limite : certains mois la dépassent.
:::

:::exemple titre="Deux articles à comparer"
Le premier se vend à 500 pièces par mois, avec une erreur absolue moyenne de 25. Le second se vend à 80 pièces, avec une erreur de 12. Aucun n'a été en rupture. Lequel est le mieux prévu, en proportion ?

--- solution ---

$25 \div 500 = 5$ %, et $12 \div 80 = 15$ %. Le premier est mieux prévu, même si son erreur en pièces est plus grande.
:::

:::point id=P1 type=nombre reponse="11" unite="gourdes"
Trois écarts : $+12$, $-6$, $+15$. Quelle est l'erreur absolue moyenne ?
:::

## Le sens de l'erreur {#S3}

:::definition id=def-biais titre="Biais"
La moyenne des écarts, avec leurs signes. Avec prévu − vendu, et sans rupture de stock, un biais positif dit que l'on prévoit trop, en moyenne. Un biais nul dit seulement que les excès et les manques se compensent.
:::

:::propriete id=prop-deux titre="Lire les deux mesures ensemble"
Sans son signe, le biais ne dépasse pas l'erreur absolue moyenne. S'ils sont égaux, aucun mois ne va dans l'autre sens. Si le biais est proche de zéro et l'erreur grande, on se trompe beaucoup, des deux côtés.
:::

:::exemple titre="Hasard ou penchant ?"
Une prévision a été trop haute cinq mois sur cinq, sans aucune rupture de stock. Une prévision sans penchant est trop haute un mois sur deux, sans lien d'un mois à l'autre. Quelle chance aurait-elle de faire cinq sur cinq ?

--- solution ---

$0{,}5^5 = 1 \div 32$, soit environ 3 %. C'est rare, donc un penchant devient l'explication à examiner. Ce n'est pas une preuve : si l'on suit beaucoup de prévisions, quelques-unes le feront par hasard.
:::

:::point id=P2 type=nombre reponse="6" unite="gourdes"
Quatre écarts (prévu − vendu) : $+9$, $-5$, $+13$, $+7$. Quel est le biais ?
:::

## Corriger, puis vérifier {#S4}

:::methode titre="Corriger une prévision qui penche"
1. Avant tout calcul, repérer les mois où le stock a manqué. Y remplacer le vendu par une demande estimée, avec les commandes refusées ou en attente. Si l'on ne peut pas l'estimer, écarter ces mois et le signaler.
2. Noter prévu et vendu sur plusieurs mois, et calculer le biais.
3. Regarder l'écart : reste-t-il le même, ou grandit-il avec la prévision ?
4. S'il reste le même, retirer le biais. S'il grandit, multiplier par la part vendue : vendu ÷ prévu.
5. Comparer l'erreur avant et après, sur des mois gardés de côté, eux aussi vérifiés pour les ruptures.
6. Recalculer de temps en temps, car un penchant peut changer.
:::

:::attention
Écarter les mois de rupture n'est pas neutre. Le stock manque souvent quand la demande est forte : sans ces mois, on risque de croire la demande plus faible qu'elle n'est. Mieux vaut l'estimer quand on le peut.
:::

:::exemple titre="Vérifier avant de garder"
Une correction retire 30. Sur deux mois gardés de côté, sans rupture de stock, les écarts étaient de $+34$ et $+22$. Aide-t-elle ?

--- solution ---

Avant : $(34 + 22) \div 2 = 28$. Après, les écarts sont de $+4$ et $-8$, donc $(4 + 8) \div 2 = 6$. L'erreur baisse nettement. Deux mois restent peu : on garde la correction, et on continue à mesurer.
:::

:::attention
Retirer le biais des mois qui ont servi à le calculer donne un biais nul, quels que soient les nombres. Ce zéro ne dit rien du mois prochain.
:::

:::point id=P3 type=nombre reponse="270" unite="gourdes"
Sans rupture de stock, on vend d'habitude 90 % de ce qui est annoncé. L'annonce du mois est de 300. Combien en attends-tu ?
:::

## En parler sans accuser {#S5}

:::definition id=def-objectif titre="Objectif et prévision"
L'objectif dit ce que l'on veut vendre. La prévision dit ce que l'on s'attend à vendre. On commande à partir de la prévision, et on écrit les deux nombres.
:::

:::propriete id=prop-causes titre="Trois raisons fréquentes d'annoncer haut"
On a donné l'objectif à la place de la prévision. On a peur de manquer de stock. On a compté comme certaine une commande seulement possible. Chaque raison a sa réponse : deux nombres séparés, un stock de réserve décidé à part, une commande comptée selon sa chance.
:::

:::attention
Si un collègue dit avoir manqué de stock, vérifie ces mois avant de parler d'excès. Son annonce était peut-être juste : c'est le vendu qui était trop petit pour la juger.
:::

:::methode titre="Montrer un écart à quelqu'un"
1. Vérifier que les mois montrés n'ont pas connu de rupture, ou le signaler.
2. Dire un fait que chacun peut vérifier : « cinq mois sur six au-dessus ».
3. Poser une question ouverte : « comment lis-tu cet écart ? »
4. Chercher la cause ensemble, et la noter à côté du mois.
5. Choisir une correction connue de tous, et une date pour la vérifier.
:::

:::point id=P4 type=nombre reponse="290" unite="ventes"
Sans la grosse commande, on attend 250 ventes. Cette commande de 100 pièces a 40 % de chances d'être signée. Combien de ventes attends-tu en moyenne ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Vos commerciaux prévoient trop haut. Par quoi commencez-vous ? »"
On vérifie les ruptures, on mesure, on demande, on corrige, on vérifie.

--- solution ---

« Je regarde d'abord si le stock a manqué, car ces mois-là le vendu ne montre pas la demande. Je compare ensuite prévu et vendu sur un an, commercial par commercial, pour voir la taille et le sens des écarts. Je leur montre le tableau et je demande la cause : un objectif, une peur de manquer, une commande pas encore signée. Nous choisissons une correction ensemble, et je la juge sur les mois suivants. »

En deux phrases : « Je mesure le biais avant d'en parler, en traitant à part les mois de rupture. Puis je cherche la cause avec eux, et je vérifie que la correction réduit l'erreur. »
:::

## Récapitulatif {#S7}

:::resume
- L'erreur absolue moyenne donne la taille de l'erreur.
- Le biais donne son sens, avec les signes.
- Un mois de rupture, le vendu ne montre pas toute la demande.
- Un biais nul ne veut pas dire une prévision juste.
- Une correction se juge sur des mois qu'elle n'a pas vus.
- Un fait, une question, puis une règle connue de tous.
:::

:::references
- [hyndman-prevision] couvre : la prévision en général, dans un manuel libre dont les exemples sont en R. En anglais.
- [mit-esd-260j] couvre : la prévision et les stocks, vus par un responsable. En anglais.
:::
