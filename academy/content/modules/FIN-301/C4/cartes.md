## Cinquante euros, tout de suite {#S1}

:::mission ref=K01 kp=FIN-301.C4:callam retour=S3 titre="Cinquante euros, tout de suite"
Le gain est là, sur ton écran. Une seule question : comment le prendre ?
--- apres ---
Sans dividende, exercer un call avant la fin jette de l'argent : il se vend toujours plus cher. Pour un put, c'est différent.
:::

:::predire ref=K02 kp=FIN-301.C4:bornes titre="Trop cher, même pour un trader ?"
Oublie les formules. Pense à ce que tu obtiens.
--- apres ---
On vient de trouver une **borne** : une limite que le prix ne peut pas franchir, sans aucune prévision.
:::

## Entre deux limites {#S2}

:::carte ref=K03/1 kp=FIN-301.C4:bornes lire=prop-call figure=zone-prix titre="Le plancher d'un call"
Le prix du call reste toujours dans la zone colorée.
:::

:::carte ref=K04/1 kp=FIN-301.C4:bornes lire=prop-put titre="Le plafond d'un put"
Imagine le meilleur jour possible pour celui qui l'a acheté.
:::

:::estompe ref=K05 kp=FIN-301.C4:bornes montrer=0 titre="Un call soldé"
**L'idée** : acheter ce qui est trop bon marché, vendre ce qui est cher, et vérifier la fin.
--- etape but="Aujourd'hui" ---
$110 - 12 - 95 = 3$ €, sans rien risquer.
--- etape but="Si l'action monte" ---
Le placement paie l'exercice, et tu rends l'action : 0 €.
--- etape but="Si l'action baisse" ---
$100 - 80 = 20$ € de plus.
:::

:::carte ref=K06/1 kp=FIN-301.C4:bornes titre="Le plancher d'un put"
Même raisonnement, dans l'autre sens.
:::

:::classer ref=K07 kp=FIN-301.C4:bornes titre="Possible, ou pas ?"
Européen : à la fin seulement. Américain : quand tu veux.
:::

:::recap refs=P1,K06/2 kp=FIN-301.C4:bornes titre="Deux planchers"
:::

## Ne pas exercer un call {#S3}

:::estompe ref=K08 kp=FIN-301.C4:callam montrer=0 titre="Le prix de l'impatience"
**L'idée** : comparer ce que donne l'exercice, et ce que donne la vente.
--- etape but="Exercer" ---
$150 - 100 = 50$ €.
--- etape but="Vendre" ---
Au moins $150 - 95 = 55$ €.
--- etape but="La différence" ---
5 € jetés, au minimum.
:::

:::carte ref=K12 kp=FIN-301.C4:callam lire=prop-callam titre="Deux raisons d'attendre"
Tu n'as pas encore payé. Et tu n'as encore rien promis.
:::

:::carte ref=K09/1 kp=FIN-301.C4:callam titre="La perte minimum"
Elle ne dépend même pas du cours de l'action.
:::

:::piege ref=K10 kp=FIN-301.C4:callam confiance=oui titre="Et si tout s'effondre demain ?"
La peur est une bonne raison d'agir. Mais quel geste ?
--- apres ---
Dans tous les cas, le même réflexe : pour sortir d'un call, on le **vend**.
:::

:::carte ref=K11 kp=FIN-301.C4:callam titre="Un droit en plus, combien en plus ?"
Tu peux maintenant comparer les deux contrats.
:::

:::recap refs=P2,K30/1 kp=FIN-301.C4:callam titre="Ce que l'on jette"
:::

## Exercer un put {#S4}

:::predire ref=K13 kp=FIN-301.C4:putam titre="Une action à 1 €"
L'entreprise va très mal. Ton put, lui, va très bien.
--- apres ---
Ici, tu **reçois** 100 € en exerçant. Plus tôt tu les reçois, plus ils travaillent.
:::

:::carte ref=K15/1 kp=FIN-301.C4:putam titre="La récompense"
Combien rapporte l'argent reçu un an plus tôt ?
:::

:::estompe ref=K14 kp=FIN-301.C4:putam montrer=0 titre="Même dans le meilleur des cas"
**L'idée** : comparer l'exercice au plus beau des futurs possibles.
--- etape but="Tout de suite" ---
$100 - 2 = 98$ €.
--- etape but="À la fin, au mieux" ---
$100 \times 0{,}95 = 95$ €.
--- etape but="L'écart" ---
3 €, quoi qu'il arrive.
:::

:::manipuler modele=fonction famille=affine m=-1 p=100 x=15 x_min=0 x_max=20 x_pas=1 y_min=80 y_max=110 niveau=95 nom_x="cours de l'action (€)" nom_y="gain immédiat (€)" sans=formule,racines masquer=antecedent ref=K16 kp=FIN-301.C4:putam titre="Le cours où l'on n'attend plus"
Fais descendre l'action, euro par euro.
--- apres ---
Tu viens de trouver une zone où l'exercice est sûr. La vraie frontière est un peu plus haut : l'arbre du dernier chapitre la calculera.
:::

:::piege ref=K17 kp=FIN-301.C4:putam confiance=oui titre="La même règle pour les puts ?"
Tu sais déjà la réponse pour les calls.
--- apres ---
Retiens le sens de l'argent. Avec un call, on paie : on attend. Avec un put, on reçoit : on peut se presser.
:::

:::classer ref=K18 kp=FIN-301.C4:putam titre="Se presser ou attendre ?"
Trois nouvelles, un put très gagnant.
:::

:::recap refs=P3,K15/2 kp=FIN-301.C4:putam titre="Ce que rapporte la hâte"
:::

## La veille d'un dividende {#S5}

:::predire ref=K19 kp=FIN-301.C4:dividende titre="Demain, 6 € par action"
L'entreprise vide une partie de sa caisse.
--- apres ---
Un call subit cette baisse, sans recevoir l'argent. C'est la seule raison de l'exercer plus tôt.
:::

:::carte ref=K21 kp=FIN-301.C4:dividende lire=prop-div titre="Le bon jour"
Un seul moment mérite réflexion.
:::

:::exemple ref=K20/1 kp=FIN-301.C4:dividende pourquoi_apres=2 titre="Le pour et le contre"
Exemple fictif : dividende de 9 €, call à 200 €, facteur 0,97.
--- etape but="Ce que l'on touche" ---
9 € de dividende.
--- etape but="Ce que l'on perd" ---
$200 - 194 = 6$ € d'intérêts.
--- etape but="La balance" ---
$9 - 6 = 3$ €. Il faut encore que la protection abandonnée vaille moins de 3 €.
:::

:::piege ref=K22 kp=FIN-301.C4:dividende confiance=oui titre="Un euro sûr"
Un petit dividende, versé demain matin.
--- apres ---
Le calcul prend dix secondes, et il ne demande aucune prévision sur l'action.
:::

:::recap refs=P4,K20/2 kp=FIN-301.C4:dividende titre="Dividende contre intérêts"
:::

## Plusieurs prix d'exercice {#S6}

:::predire ref=K23 kp=FIN-301.C4:strikes titre="100 ou 110 ?"
Deux droits presque pareils.
--- apres ---
Les prix des calls descendent donc toujours, quand le prix d'exercice monte.
:::

:::carte ref=K24/1 kp=FIN-301.C4:strikes lire=prop-ecart titre="Pas trop différents"
Un prix d'exercice plus haut coûte moins cher. Mais pas n'importe comment.
:::

:::carte ref=K25/1 kp=FIN-301.C4:strikes titre="Celui du milieu"
Trois calls, trois prix : le deuxième n'est pas libre.
:::

:::exemple ref=K26 kp=FIN-301.C4:strikes pourquoi_apres=1 titre="Le papillon gratuit"
Exemple fictif : calls à 40, 50 et 60 €, vendus 13, 9 et 2 €.
--- etape but="La limite" ---
La moyenne des bords vaut 7,50 €. Le milieu est trop cher.
--- etape but="Le montage" ---
On vend deux calls à 9 €, et l'on achète les deux autres : $18 - 13 - 2 = 3$ € encaissés.
--- etape but="La fin" ---
À 55 €, par exemple : $15 - 2 \times 5 + 0 = 5$ €. Jamais moins de 0 €.
:::

:::recap refs=P5,K25/2 kp=FIN-301.C4:strikes titre="Écart et moyenne"
:::

## Comme un quant {#S7}

:::carte ref=K27/1 kp=FIN-301.C4:bornes titre="Une minute, trois ordres"
Un prix étrange s'affiche. Vérifie-le avant les autres.
:::

:::carte ref=K28 kp=FIN-301.C4:putam titre="Et à zéro pour cent ?"
Change une hypothèse, et regarde ce qui tombe.
:::

:::carte ref=K30/2 kp=FIN-301.C4:callam titre="Le temps qui reste"
Un prix, un cours, un prix d'exercice.
:::

:::carte ref=K29/1 kp=FIN-301.C4:putam titre="La parité, version américaine"
L'égalité disparaît. Il reste deux bornes.
:::

:::recap refs=K29/2,K27/2,K24/2 kp=FIN-301.C4:putam titre="Trois réflexes d'entretien"
:::
