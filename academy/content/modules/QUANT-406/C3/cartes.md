## 55 % de chances {#S1}

:::mission ref=K01 kp=QUANT-406.C3:seuil retour=S3 titre="55 % de chances"
L'écran clignote en vert. Il te reste trente secondes pour répondre.
--- apres ---
**Une chance ne suffit pas pour décider.** Il faut aussi ce que l'on gagne et ce que l'on perd. Et il faut vérifier que, quand le modèle dit 55 %, c'est bien 55 fois sur 100.
:::

:::predire ref=K02 kp=QUANT-406.C3:calage titre="Le modeste et le sûr de lui"
Même réussite, deux façons de parler.
--- apres ---
**Un modèle doit avoir raison sur ses propres doutes.** C'est ce qui permet de passer d'une prévision à une mise.
:::

## De la cote à la chance {#S2}

:::exemple ref=K03/3 kp=QUANT-406.C3:chance pourquoi_apres=1 titre="20 chances sur 100"
Une chute a 20 chances sur 100 d'arriver.
--- etape but="Pour et contre" ---
20 pour, 80 contre.
--- etape but="La cote" ---
$20 / 80 = 0{,}25$ : une chance pour, quatre contre. Une cote peut dépasser 1, une chance jamais.
:::

:::carte ref=K06 kp=QUANT-406.C3:chance titre="Zéro ou un"
Une règle, un nuage de zéros et de uns.
:::

:::carte ref=K04 kp=QUANT-406.C3:chance lire=prop-cote titre="Encore une unité"
La même poussée, plusieurs fois de suite.
:::

:::estompe ref=K05 kp=QUANT-406.C3:chance montrer=2 titre="Du score à la chance"
**L'idée** : on écrase n'importe quel score entre 0 et 1.
--- etape but="Le score" ---
Il peut être très négatif, ou très grand.
--- etape but="Le milieu" ---
Zéro doit donner une chance sur deux.
--- etape but="La formule" ---
Laquelle monte avec le score, sans jamais dépasser 1 ?
:::

:::carte ref=K08 kp=QUANT-406.C3:chance titre="Le tableau truqué"
Tu as jeté des bons clients, exprès. Maintenant, il faut s'en souvenir.
:::

:::piege ref=K07 kp=QUANT-406.C3:chance confiance=oui titre="« Rien à signaler »"
30 %. Le graphique reste en gris.
--- apres ---
Comment l'afficher pour que personne ne s'y trompe ? **Écris le multiple à côté de la chance** : « 30 %, soit quinze fois le niveau habituel ».
:::

:::recap refs=P1,K03/1 kp=QUANT-406.C3:chance titre="Cote et chance"
:::

## Décider avec de l'argent {#S3}

:::exemple ref=K09/3 kp=QUANT-406.C3:seuil pourquoi_apres=1 titre="Gagner 4, perdre 1"
On gagne 4 % si ça marche, on perd 1 % sinon.
--- etape but="L'équilibre" ---
$p \times 4 = (1 - p) \times 1$, donc $5p = 1$.
--- etape but="Le seuil" ---
$p = 0{,}2$. Une chance sur cinq suffit : quatre échecs paient à peine une réussite.
:::

:::carte ref=K10 kp=QUANT-406.C3:seuil titre="Le pari moyen"
Deux issues, deux chances, un seul nombre.
:::

:::estompe ref=K11 kp=QUANT-406.C3:seuil montrer=0 titre="Prêter, ou pas ?"
**L'idée** : on pèse un petit gain fréquent contre une grosse perte rare.
--- etape but="Le seuil" ---
Où le gain et la perte se compensent-ils ?
--- etape but="Un client" ---
Que rapporte-t-il en moyenne ?
--- etape but="La décision" ---
Et s'il dépasse le seuil ?
:::

:::carte ref=K13 kp=QUANT-406.C3:seuil titre="Vingt fois plus cher"
Deux erreurs, deux factures.
:::

:::carte ref=K12 kp=QUANT-406.C3:seuil titre="Ce que rapporte un seuil"
Des chances annoncées, puis la réalité.
:::

:::piege ref=K14 kp=QUANT-406.C3:seuil confiance=oui titre="« À 0,537 exactement »"
À 0,536, il gagnait 4 %. À 0,538, il perdait.
--- apres ---
Que montrer à la place ? **La courbe du gain pour tous les seuils.** Une bosse large rassure. Un pic étroit, entouré de pertes, ne se reproduira pas.
:::

:::recap refs=P2,K09/1 kp=QUANT-406.C3:seuil titre="Le seuil"
:::

## Chercher un événement rare {#S4}

:::exemple ref=K15/3 kp=QUANT-406.C3:tri pourquoi_apres=1 titre="Trente vraies alertes"
50 chutes, 900 jours calmes. Le modèle annonce 60 % des chutes, et sonne à tort 10 % des jours calmes.
--- etape but="Les vraies" ---
$50 \times 0{,}6 = 30$.
--- etape but="Les fausses" ---
$900 \times 0{,}1 = 90$.
--- etape but="La part juste" ---
$30 / 120 = 0{,}25$. Trois alertes sur quatre sont fausses, avec un modèle qui semblait correct.
:::

:::carte ref=K17 kp=QUANT-406.C3:tri figure=roc titre="Un modèle, deux réglages"
Chaque point de la courbe est un seuil possible.
:::

:::estompe ref=K16 kp=QUANT-406.C3:tri montrer=2 titre="L'aire, par les paires"
**L'idée** : on oppose chaque chute à chaque jour calme, comme dans un tournoi.
--- etape but="Le tournoi" ---
Toutes les paires possibles.
--- etape but="Le total" ---
Les points gagnés, divisés par le nombre de matchs.
--- etape but="Le point" ---
Que vaut une victoire ? Et une égalité ?
:::

:::carte ref=K19 kp=QUANT-406.C3:tri titre="Cent appels, pas un de plus"
Mille clients, une petite équipe, une liste triée.
:::

:::carte ref=K18 kp=QUANT-406.C3:tri titre="0,80 et 0,53"
Deux modèles, deux questions très différentes.
:::

:::piege ref=K20 kp=QUANT-406.C3:tri confiance=oui titre="« On vend tout »"
0,93 ! Le mot « alerte » s'affiche déjà en rouge.
--- apres ---
Que faire d'un modèle qui range bien, mais sonne trop ? **S'en servir en douceur.** Réduire un peu les positions à chaque alerte coûte peu, et protège souvent le jour où elle est vraie.
:::

:::recap refs=P3,K15/1 kp=QUANT-406.C3:tri titre="Le rare"
:::

## Dire 60 % et avoir raison 60 fois {#S5}

:::exemple ref=K21/3 kp=QUANT-406.C3:calage pourquoi_apres=1 titre="Cinquante jours à 80 %"
Le modèle a dit 80 % pendant 50 jours. Il y a eu 31 hausses.
--- etape but="La réalité" ---
$31 / 50 = 62$ %.
--- etape but="L'écart" ---
18 points de trop. Avec 50 jours, le hasard en explique environ 6 dans un sens ou dans l'autre : il est vraiment trop sûr de lui.
:::

:::classer ref=K22 kp=QUANT-406.C3:calage titre="Ce qu'il dit, ce qui arrive"
Trois modèles passent la visite de contrôle.
:::

:::carte ref=K24 kp=QUANT-406.C3:calage titre="Payer pour ses certitudes"
Plus on affirme, plus l'erreur coûte.
:::

:::carte ref=K25 kp=QUANT-406.C3:calage titre="Combien miser ?"
Une pièce un peu truquée, en ta faveur.
:::

:::manipuler modele=fonction famille=trinome ref=K23 kp=QUANT-406.C3:calage a=-0.005 b=0.1 c=0 x=0 x_min=0 x_max=20 x_pas=1 y_min=0 y_max=0.6 nom_x="part misée, en %" nom_y="croissance, en %" sans=racines,delta,formule masquer=sommet titre="Trop, c'est moins"
Augmente la mise. Quand la croissance est-elle la plus forte ?
--- apres ---
**À droite du sommet, on risque plus pour gagner moins.** Un modèle trop sûr de lui t'envoie exactement là. À la moitié de la mise idéale, tu gardes les trois quarts de la croissance.
:::

:::piege ref=K26 kp=QUANT-406.C3:calage confiance=oui titre="« Il annonce 90 % »"
Jamais il n'avait été aussi affirmatif.
--- apres ---
Et si son passé ne compte que vingt annonces à 90 % ? **Reste plus prudent encore.** Vingt jours laissent une incertitude de dix points : prends le bas de la fourchette.
:::

:::recap refs=P4,K21/1 kp=QUANT-406.C3:calage titre="Le réglage"
:::

## Comme un quant {#S6}

:::predire ref=K27 kp=QUANT-406.C3:chance titre="« Un poids de 0,7 ? »"
Il pointe une ligne du tableau, au hasard.
--- apres ---
Trois repères à garder : **0,1 fait environ +10 % sur la cote, 0,7 la double, 2,3 la multiplie par dix**. Avec eux, tu lis n'importe quel tableau de régression logistique.
:::

:::predire ref=K29 kp=QUANT-406.C3:tri titre="« 98 % ! Alors ? »"
Le vendeur a gardé ce chiffre pour la fin.
--- apres ---
Garde la phrase : **« Et que donne la règle la plus bête ? »** Elle marche pour tous les modèles, tous les métiers, tous les vendeurs.
:::

:::carte ref=K28 kp=QUANT-406.C3:seuil titre="« Pourquoi pas 0,5 ? »"
Une question douce, qui trie les candidats.
:::

:::carte ref=K30 kp=QUANT-406.C3:calage titre="« Trop extrêmes »"
Il range bien. Il parle trop fort.
:::

:::recap refs=K09/2,K15/2 kp=QUANT-406.C3:seuil titre="Avant de partir"
:::
