## Le traducteur {#S1}

:::mission ref=K01 kp=IA-402.C2:cache retour=S5 titre="Le traducteur"
L'orateur parle depuis une heure. Encore un mot.
--- apres ---
**On garde ce qu'on a déjà compris.** Un modèle qui écrit fait pareil : il note une fois pour toutes chaque jeton lu. Sans ces notes, une longue réponse coûterait des centaines de fois plus.
:::

:::predire ref=K02 kp=IA-402.C2:tetes titre="Quatre juges"
Ils n'ont droit qu'à une bouchée chacun.
--- apres ---
**Plusieurs regards étroits valent mieux qu'un seul, vague.** L'attention se partage en têtes pour la même raison. Tu vas voir que cela ne coûte rien de plus.
:::

## L'attention, nombre par nombre {#S2}

:::exemple ref=K03/3 kp=IA-402.C2:calcul pourquoi_apres=1 titre="Trois jetons"
Scores 2, 1 et 1. Valeurs 10, 8 et 4.
--- etape but="Des puissances" ---
$4$, $2$ et $2$. Total : 8.
--- etape but="Le mélange" ---
$(4 \times 10 + 2 \times 8 + 2 \times 4) / 8 = 64 / 8 = 8$. Le jeton préféré pèse la moitié. Les autres comptent encore : c'est un mélange, pas un choix.
:::

:::estompe ref=K05 kp=IA-402.C2:calcul montrer=0 titre="Avec un masque"
**L'idée** : une question rencontre une clé. Le masque dit qui a le droit de regarder qui.
--- etape but="Un score" ---
La question de A, la clé de B.
--- etape but="Le masque" ---
On ne regarde jamais ce qui vient après.
--- etape but="Un poids" ---
Que reste-t-il à A ?
:::

:::carte ref=K04 kp=IA-402.C2:calcul lire=prop-racine titre="La racine"
Un petit détail, dans tous les modèles du monde.
:::

:::estompe ref=K06 kp=IA-402.C2:calcul montrer=2 titre="Cacher la suite"
**L'idée** : couper d'abord, partager ensuite.
--- etape but="Des puissances" ---
Tous les nombres deviennent positifs.
--- etape but="Des parts" ---
On divise par le total de ce qui est visible.
--- etape but="Le masque" ---
Quels scores le jeton i a-t-il le droit de voir ?
:::

:::carte ref=K07 kp=IA-402.C2:calcul figure=tableau titre="Une colonne vide"
Une ligne par jeton qui regarde. Plus c'est foncé, plus il regarde.
:::

:::carte ref=K09 kp=IA-402.C2:calcul titre="Deux sources"
Il écrit : « Un chien court sur la… »
:::

:::piege ref=K08 kp=IA-402.C2:calcul confiance=oui titre="« Je supprime cette ligne »"
Une ligne de moins, un code plus propre.
--- apres ---
Comment s'en rendre compte ? **Affiche le plus grand poids de chaque ligne au tout début.** S'il vaut déjà presque 1, le modèle est figé avant d'avoir appris.
:::

:::recap refs=P1,K03/1 kp=IA-402.C2:calcul titre="Le calcul"
:::

## Plusieurs têtes {#S3}

:::exemple ref=K10/3 kp=IA-402.C2:tetes pourquoi_apres=1 titre="Le prix de l'attention"
Un modèle de taille 100.
--- etape but="Un tableau" ---
$100 \times 100 = 10\,000$ poids.
--- etape but="Quatre tableaux" ---
40 000 poids. Le nombre de têtes n'apparaît nulle part. On découpe les mêmes tableaux en tranches, et chaque tranche devient une tête.
:::

:::carte ref=K11 kp=IA-402.C2:tetes titre="Une part chacune"
On partage la taille, pas le texte.
:::

:::carte ref=K12 kp=IA-402.C2:tetes titre="Trois nombres dans le bon ordre"
L'erreur la plus fréquente, quand on l'écrit soi-même.
:::

:::classer ref=K13 kp=IA-402.C2:tetes titre="Où se posent-elles ?"
Chaque tête part du mot en gras.
:::

:::carte ref=K14 kp=IA-402.C2:tetes titre="Huit au lieu de quatre"
La taille du modèle ne bouge pas.
:::

:::piege ref=K15 kp=IA-402.C2:tetes confiance=oui titre="« Elles ne servent à rien »"
L'expérience est bien faite. Et la conclusion ?
--- apres ---
À quoi sert alors ce résultat ? **À faire maigrir un modèle déjà entraîné.** On retire les têtes en double, et on remesure sur ses propres tâches.
:::

:::recap refs=P2,K10/1 kp=IA-402.C2:tetes titre="Les têtes"
:::

## Le bloc complet {#S4}

:::exemple ref=K16/3 kp=IA-402.C2:bloc figure=bloc pourquoi_apres=1 titre="Un bloc, combien de poids ?"
Taille 20.
--- etape but="Le carré" ---
$20 \times 20 = 400$.
--- etape but="Le bloc" ---
$12 \times 400 = 4\,800$ : un tiers pour l'attention, deux tiers pour le petit réseau. Double la taille, et ce nombre est multiplié par quatre.
:::

:::carte ref=K17 kp=IA-402.C2:bloc titre="Dans quel ordre ?"
Le même motif, deux fois de suite.
:::

:::carte ref=K18 kp=IA-402.C2:bloc titre="Après la discussion"
Tout le monde s'est parlé. Et maintenant ?
:::

:::carte ref=K20 kp=IA-402.C2:bloc titre="Sans escalier de secours"
Quarante-huit étages.
:::

:::piege ref=K21 kp=IA-402.C2:bloc confiance=oui titre="« 7 Go suffisent »"
Il regarde déjà les prix des cartes graphiques.
--- apres ---
Quelle marge prévoir ? **Compte aussi les notes de chaque conversation.** Avec de longs textes et beaucoup d'utilisateurs, elles peuvent peser plus lourd que le modèle.
:::

:::recap refs=P3,K16/1 kp=IA-402.C2:bloc titre="Le bloc"
:::

## Écrire vite {#S5}

:::exemple ref=K23/3 kp=IA-402.C2:cache pourquoi_apres=1 titre="Cent jetons, sans notes"
À chaque jeton écrit, il relit tout.
--- etape but="La somme" ---
$1 + 2 + \dots + 100 = 100 \times 101 / 2$.
--- etape but="Le total" ---
5 050 jetons traités, au lieu de 100. Et plus la réponse est longue, plus l'écart se creuse. Les notes évitent tout cela : on les appelle le **cache** des clés et des valeurs.
:::

:::carte ref=K24 kp=IA-402.C2:cache lire=prop-cache titre="Pourquoi est-ce permis ?"
Une note prise ne doit jamais devenir fausse.
:::

:::manipuler modele=fonction famille=affine ref=K19 kp=IA-402.C2:cache titre="Des notes qui prennent de la place" m=0.5 p=100 x=100 x_min=0 x_max=1200 x_pas=50 y_min=0 y_max=750 nom_x="jetons gardés" nom_y="Mo" niveau=500 sans=formule,racines masquer=antecedent
Ajoute des jetons. Quand la mémoire est-elle pleine ?
--- apres ---
**Les notes font gagner du temps, et coûtent de la place.** C'est souvent la mémoire, et non le calcul, qui limite le nombre d'utilisateurs.
:::

:::classer ref=K22 kp=IA-402.C2:cache titre="Trois plaintes"
Lire, écrire, garder : où ça coince ?
:::

:::carte ref=K25 kp=IA-402.C2:cache titre="Des poids plus légers"
Le même nombre, écrit avec moins de chiffres.
:::

:::piege ref=K26 kp=IA-402.C2:cache confiance=oui titre="« Demain, ce sera gratuit »"
Le mot « cache » sert à beaucoup de choses.
--- apres ---
Peut-on quand même payer moins ? **Oui, si le début est identique.** Certains services gardent les notes d'un long début commun, comme un règlement, et le facturent moins cher ensuite.
:::

:::recap refs=P4,K23/1 kp=IA-402.C2:cache titre="Les notes"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-402.C2:calcul titre="« Pourquoi la racine ? »"
La question qui sépare ceux qui ont lu de ceux qui ont compris.
--- apres ---
Termine par l'effet : **« Sans elle, un seul jeton prend tout, et la pente s'éteint. »** La cause, puis la conséquence.
:::

:::predire ref=K28 kp=IA-402.C2:tetes titre="« Quatre de 16, une de 64 ? »"
Compte avant de répondre.
--- apres ---
Un exemple suffit : **« Une tête suit le sujet du verbe, une autre le pronom. Une seule devrait choisir entre les deux. »**
:::

:::carte ref=K29 kp=IA-402.C2:bloc titre="« Où sont les poids ? »"
Le titre de l'article a trompé beaucoup de monde.
:::

:::carte ref=K30 kp=IA-402.C2:cache titre="« Et le premier mot ? »"
Un client chronomètre.
:::

:::recap refs=K04/2,K16/2 kp=IA-402.C2:calcul titre="Avant de partir"
:::
