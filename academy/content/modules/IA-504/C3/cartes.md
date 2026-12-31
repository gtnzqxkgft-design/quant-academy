## Un contrat relu cinq cents fois {#S1}

:::mission ref=K01 kp=IA-504.C3:relire retour=S2 titre="Le contrat"
Le client attend. La machine chauffe, et la réponse avance mot à mot.
--- apres ---
**Le passé ne change pas : on le calcule une fois, puis on le garde.** On échange des calculs contre de la mémoire. Reste à savoir combien de mémoire, et qui peut la partager.
:::

:::predire ref=K02 kp=IA-504.C3:taille titre="Arrêt net"
Dix minutes plus tôt, tout allait bien.
--- apres ---
**Ce que l'on garde prend de la place.** Avec des textes longs, cette place peut dépasser celle du modèle lui-même. Elle se calcule avant l'achat de la machine, avec une multiplication.
:::

## Ne plus relire le passé {#S2}

:::exemple ref=K03/3 kp=IA-504.C3:relire pourquoi_apres=1 titre="Tout relire, à chaque jeton"
Une question de 100 jetons, une réponse de 5 jetons.
--- etape but="Les passages" ---
100 jetons, puis 101, 102, 103 et 104.
--- etape but="Le total" ---
$5 \times 100 + (0 + 1 + 2 + 3 + 4) = 510$. Pour cinq jetons écrits, la question a été traitée cinq fois.
:::

:::carte ref=K04 kp=IA-504.C3:relire titre="Le troisième jeton"
À chaque couche, un jeton laisse une **clé**, qui dit sur quoi il renseigne, et une **valeur**, ce qu'il apporte. Les suivants viennent les lire.
:::

:::carte ref=K05 kp=IA-504.C3:relire lire=def-cache titre="Un jeton, cinq gestes"
Le nouveau jeton pose une **requête** : que dois-je regarder ? Le **cache** est la réserve des clés et des valeurs passées.
:::

:::carte ref=K06 kp=IA-504.C3:relire titre="Compter, avec et sans"
Un seul programme, deux façons d'écrire.
:::

:::estompe ref=K07 kp=IA-504.C3:relire montrer=0 titre="Du carré à la ligne droite"
**L'idée** : couper le travail en deux morceaux faciles à additionner.
--- etape but="La question" ---
Elle garde la même longueur à chaque passage.
--- etape but="Le début de la réponse" ---
Il s'allonge d'un jeton à chaque passage.
--- etape but="Avec le cache" ---
Une lecture complète, puis de petits pas.
--- etape but="Si tout double" ---
Regarde le nombre de passages, puis leur longueur.
:::

:::piege ref=K08 kp=IA-504.C3:relire confiance=oui titre="« Quelle que soit la longueur »"
La phrase est écrite en gras dans la présentation.
--- apres ---
**De combien se trompe-t-elle ?** Avec 100 clés gardées, une tête d'attention fait 100 comparaisons par jeton. Avec 10 000, elle en fait 10 000. Le calcul des clés a disparu, leur lecture est restée.
:::

:::recap refs=P1,K03/1 kp=IA-504.C3:relire titre="Le passé gardé"
:::

## La taille du cache {#S3}

:::predire ref=K09 kp=IA-504.C3:taille titre="Que ranger ?"
La réserve est vide. Le premier jeton arrive.
--- apres ---
**Deux listes de nombres par couche et par jeton.** Un modèle de quarante couches range donc quatre-vingts listes pour un seul morceau de mot.
:::

:::exemple ref=K10/3 kp=IA-504.C3:taille pourquoi_apres=1 titre="La place d'un jeton"
30 couches, 2 000 nombres par clé et par valeur, 1 octet par nombre.
--- etape but="Une couche" ---
$2 \times 2\,000 \times 1 = 4\,000$ octets, donc 4 ko.
--- etape but="Toutes les couches" ---
$30 \times 4 = 120$ ko. Mille jetons prennent déjà 120 Mo.
:::

:::manipuler modele=fonction famille=affine ref=K11 kp=IA-504.C3:taille titre="Remplir la machine" m=0.2 p=14 x=10 x_min=0 x_max=100 x_pas=5 y_min=0 y_max=40 nom_x="milliers de jetons" nom_y="Go occupés" niveau=24 sans=formule,racines masquer=antecedent
Ajoute des jetons. Quand la machine est-elle pleine ?
--- apres ---
**La droite ne part pas de zéro.** Les poids occupent la machine avant le premier jeton. Le cache se contente du reste, partagé entre toutes les conversations.
:::

:::estompe ref=K12 kp=IA-504.C3:taille montrer=0 titre="Du jeton à la machine"
**L'idée** : partir du plus petit objet, et remonter.
--- etape but="Un jeton" ---
Clé et valeur, à chaque couche.
--- etape but="Une conversation" ---
Attention aux unités : ko, Mo, Go.
--- etape but="Une machine" ---
Une conversation coupée en deux ne sert à rien.
:::

:::carte ref=K13 kp=IA-504.C3:taille lire=prop-taille titre="Trop de places promises"
Le service a vendu ces places. La machine s'arrête à la septième conversation.
:::

:::carte ref=K14 kp=IA-504.C3:taille titre="Un livre entier, de tête"
Pas de calculatrice. Compte les zéros.
:::

:::piege ref=K15 kp=IA-504.C3:taille confiance=oui titre="« Un million de jetons »"
Le chiffre occupe toute la première page de la brochure, inventée elle aussi.
--- apres ---
**Que demander à l'expert ?** La place par jeton, puis le nombre de conversations qu'il fait tourner ensemble à cette longueur. La longueur acceptée ne dit rien de l'une ni de l'autre.
:::

:::recap refs=P2,K10/1 kp=IA-504.C3:taille titre="La place prise"
:::

## Lire, puis écrire {#S4}

:::predire ref=K16 kp=IA-504.C3:debit titre="Deux secondes, puis vingt millisecondes"
Une seule réponse, deux rythmes.
--- apres ---
**Deux étapes, deux limites.** La lecture traite beaucoup de jetons ensemble : elle demande surtout des opérations. L'écriture en traite un seul : elle attend surtout la mémoire.
:::

:::exemple ref=K17/3 kp=IA-504.C3:debit pourquoi_apres=1 titre="Le temps d'un jeton"
12 Go de poids, 6 Go de cache, 600 Go par seconde.
--- etape but="Ce qu'il faut lire" ---
$12 + 6 = 18$ Go, pour un seul jeton.
--- etape but="Le temps" ---
$18 / 600 = 0{,}03$ seconde, donc 30 ms. Sans le cache à relire, ce serait 20 ms.
:::

:::classer ref=K18 kp=IA-504.C3:debit titre="Où passe le temps ?"
Trois demandes, un chronomètre.
:::

:::carte ref=K19 kp=IA-504.C3:debit titre="Du premier au dernier mot"
Le client regarde sa montre.
:::

:::carte ref=K20 kp=IA-504.C3:debit titre="Le cache grossit en route"
Chaque jeton écrit alourdit le suivant.
:::

:::piege ref=K21 kp=IA-504.C3:debit confiance=oui titre="« Deux fois plus d'opérations »"
Le vendeur a déjà sorti le bon de commande.
--- apres ---
**Pour quelle étape a-t-il raison ?** Pour la lecture d'une longue question, limitée par les opérations. Demande donc ce que font tes clients : lire beaucoup, ou faire écrire beaucoup.
:::

:::recap refs=P3,K17/1 kp=IA-504.C3:debit titre="Le temps d'écrire"
:::

## Partager et réduire {#S5}

:::carte ref=K22 kp=IA-504.C3:partage titre="La même consigne, mille fois"
« Tu es l'assistant de la banque. Réponds poliment… »
:::

:::exemple ref=K23/3 kp=IA-504.C3:partage pourquoi_apres=1 titre="Un début pour vingt"
20 conversations, un début commun de 4 000 jetons, 300 jetons propres à chacune.
--- etape but="Les suites" ---
$20 \times 300 = 6\,000$ jetons.
--- etape but="Le tout" ---
$6\,000 + 4\,000 = 10\,000$ jetons. Avec une copie du début par conversation, il en faudrait 86 000.
:::

:::carte ref=K24 kp=IA-504.C3:partage lire=prop-debut titre="Jusqu'où sont-ils pareils ?"
Deux demandes se ressemblent beaucoup.
:::

:::piege ref=K25 kp=IA-504.C3:partage confiance=oui titre="L'heure exacte"
Une seule ligne ajoutée, un vendredi soir.
--- apres ---
**Où mettre l'heure, alors ?** Après la consigne. Les 3 000 jetons redeviennent communs, et le modèle connaît quand même l'heure.
:::

:::carte ref=K26 kp=IA-504.C3:partage titre="« C'est prouvé »"
Le collègue a surligné le pourcentage.
:::

:::recap refs=P4,K23/1 kp=IA-504.C3:partage titre="Le partage"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-504.C3:relire titre="« À quoi sert-il ? »"
Elle a dessiné un rectangle au tableau, et écrit « cache » dedans.
--- apres ---
Ajoute la condition : **« Cela marche parce qu'un jeton ne regarde que ceux d'avant. »** Sinon, chaque jeton ajouté changerait les clés du passé.
:::

:::carte ref=K28 kp=IA-504.C3:taille titre="« Donnez-moi la formule »"
Il te tend une feuille blanche.
:::

:::carte ref=K29 kp=IA-504.C3:debit titre="« Il ralentit »"
Un vrai problème de service, dit-elle, sans autre détail.
:::

:::carte ref=K30 kp=IA-504.C3:partage titre="« Ça déborde »"
Tu as deux phrases.
:::

:::recap refs=K10/2,K23/2 kp=IA-504.C3:taille titre="Avant de partir"
:::
