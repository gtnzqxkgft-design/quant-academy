## La meilleure de cent {#S1}

:::mission ref=K01 kp=QUANT-407.C3:maximum retour=S2 titre="La meilleure de cent"
La courbe monte joliment. Le vendeur aussi a une belle cravate.
--- apres ---
**La gagnante se compare à d'autres gagnants.** On calcule ce que ferait le meilleur hasard, on mesure ce qui le dépasse, on compte honnêtement ses essais, puis on décide.
:::

:::predire ref=K02 kp=QUANT-407.C3:compter titre="Trois petits réglages"
Tu lances le programme, et tu vas prendre un café.
--- apres ---
**Les essais se multiplient, ils ne s'additionnent pas.** Un réglage de plus, et le compte change d'échelle.
:::

## Le meilleur hasard {#S2}

:::exemple ref=K03/3 kp=QUANT-407.C3:maximum pourquoi_apres=1 titre="Mille essais, seize ans"
Le meilleur de 1 000 hasards se trouve à 3,2 marges de zéro.
--- etape but="La marge" ---
$1 / \sqrt{16} = 0{,}25$.
--- etape but="Le Sharpe du hasard" ---
$3{,}2 \times 0{,}25 = 0{,}8$. Une stratégie sans aucune valeur, bien choisie, affiche 0,8 pendant seize ans.
:::

:::carte ref=K04 kp=QUANT-407.C3:maximum figure=record titre="Une courbe qui ne s'arrête pas"
Lis bien l'axe du bas.
:::

:::estompe ref=K05 kp=QUANT-407.C3:maximum montrer=2 titre="Fabriquer du hasard"
**L'idée** : on refait la recherche mille fois, sans aucun signal, et l'on note le gagnant.
--- etape but="Les recherches" ---
Une liste par recherche.
--- etape but="L'arrondi" ---
Trois décimales suffisent.
--- etape but="La moyenne des gagnants" ---
Dans quel ordre prend-on le maximum et la moyenne ?
:::

:::carte ref=K06 kp=QUANT-407.C3:maximum titre="Le prix en années"
Le hasard s'affaiblit avec le temps. Lentement.
:::

:::carte ref=K08 kp=QUANT-407.C3:maximum titre="Qu'est-ce qui aide le hasard ?"
Deux leviers, et un faux.
:::

:::piege ref=K07 kp=QUANT-407.C3:maximum confiance=oui titre="« Chercher plus, ça paie ! »"
Neuf cents essais de plus, une semaine de calcul, et un beau chiffre.
--- apres ---
Alors, faut-il arrêter de chercher ? **Non : il faut chercher avec de meilleures idées.** Dix hypothèses réfléchies laissent moins de place au hasard que mille réglages.
:::

:::recap refs=P1,K03/1 kp=QUANT-407.C3:maximum titre="Le meilleur hasard"
:::

## Mesurer ce qui dépasse {#S3}

:::exemple ref=K09/3 kp=QUANT-407.C3:corriger pourquoi_apres=1 titre="1,2 contre 0,8"
Sharpe de 1,2 sur seize ans. Le meilleur hasard : 0,8.
--- etape but="L'écart" ---
$1{,}2 - 0{,}8 = 0{,}4$.
--- etape but="En marges" ---
La marge vaut 0,25, donc $0{,}4 / 0{,}25 = 1{,}6$. Intéressant, pas encore solide. Comparé à zéro, on aurait annoncé 4,8.
:::

:::carte ref=K10 kp=QUANT-407.C3:corriger titre="Comparée à quoi ?"
Elle est première. Sur deux cents.
:::

:::manipuler modele=fonction famille=affine ref=K12 kp=QUANT-407.C3:corriger m=2 p=-2.5 x=0 x_min=0 x_max=3 x_pas=0.25 y_min=-3 y_max=4 niveau=2 nom_x="ton Sharpe" nom_y="écart, en marges" sans=formule,racines masquer=antecedent titre="La barre est haute"
Augmente ton Sharpe. Quand l'écart atteint-il 2 marges ?
--- apres ---
**Cent essais ont plus que doublé la barre.** Elle monte à chaque nouvelle tentative, même quand tu ne la racontes à personne.
:::

:::estompe ref=K11 kp=QUANT-407.C3:corriger montrer=2 titre="L'écart, en Python"
**L'idée** : deux Sharpe, une différence, une unité.
--- etape but="La marge" ---
Elle dépend seulement du nombre d'années.
--- etape but="Le meilleur hasard" ---
Des marges, à traduire en Sharpe.
--- etape but="L'écart" ---
Que soustrais-tu, et par quoi divises-tu ?
:::

:::carte ref=K13 kp=QUANT-407.C3:corriger titre="Des mois tranquilles"
Trois ans sans une mauvaise surprise. Pour l'instant.
:::

:::piege ref=K14 kp=QUANT-407.C3:corriger confiance=oui titre="« Il me reste 0,75 »"
Une soustraction, et l'avenir est réglé.
--- apres ---
Pourquoi cela ne marche-t-il pas ? **Le meilleur hasard est une barre, pas une facture.** Passer la barre dit qu'il y a quelque chose. Combien, c'est une autre question.
:::

:::recap refs=P2,K09/1 kp=QUANT-407.C3:corriger titre="L'écart"
:::

## Compter ses essais {#S4}

:::exemple ref=K15/3 kp=QUANT-407.C3:compter pourquoi_apres=1 titre="201 essais très proches"
201 réglages, avec une corrélation moyenne de 0,9.
--- etape but="La part différente" ---
$(1 - 0{,}9) \times 201 = 20{,}1$.
--- etape but="Le total" ---
$0{,}9 + 20{,}1 = 21$ essais environ. On corrige avec 21 plutôt qu'avec 201. La formule est approximative : donne toujours les deux résultats.
:::

:::classer ref=K16 kp=QUANT-407.C3:compter titre="Cela compte-t-il ?"
Trois souvenirs de ta semaine.
:::

:::carte ref=K17 kp=QUANT-407.C3:compter titre="Compter la grille"
Le programme connaît le nombre exact. Demande-le-lui.
:::

:::carte ref=K18 kp=QUANT-407.C3:compter titre="Une équipe patiente"
Peu d'idées chaque semaine. Beaucoup de semaines.
:::

:::carte ref=K19 kp=QUANT-407.C3:compter titre="Le compte est perdu"
Tu fouilles tes fichiers. Il en manque.
:::

:::piege ref=K20 kp=QUANT-407.C3:compter confiance=oui titre="« Un seul essai »"
Un seul clic, c'est vrai.
--- apres ---
Et un réseau qui apprend tout seul ses poids ? **Ses poids ne comptent pas, tes choix oui** : nombre de couches, durée, graine de départ, colonnes. Tout ce que tu as comparé avant de garder.
:::

:::recap refs=P3,K15/1 kp=QUANT-407.C3:compter titre="Les essais"
:::

## Décider {#S5}

:::exemple ref=K21/3 kp=QUANT-407.C3:conclure pourquoi_apres=1 titre="Un Sharpe de 1, sur seize ans"
La part gardée vaut $T / (T + 4)$.
--- etape but="La part" ---
$16 / 20 = 0{,}8$.
--- etape but="L'attente" ---
$1 \times 0{,}8 = 0{,}8$. Sur deux ans seulement, il n'en serait resté qu'un tiers. Le 4 vient de l'histoire de l'équipe : il change d'une maison à l'autre.
:::

:::estompe ref=K22 kp=QUANT-407.C3:conclure montrer=0 titre="Le dossier complet"
**L'idée** : le hasard d'abord, l'écart ensuite, la conclusion en dernier.
--- etape but="Le meilleur hasard" ---
Des marges, à traduire en Sharpe.
--- etape but="L'écart" ---
En marges d'erreur.
--- etape but="La phrase" ---
Ce que l'on a le droit d'écrire.
:::

:::carte ref=K23 kp=QUANT-407.C3:conclure titre="Sous la barre"
Six mois de travail. Il manque 0,15.
:::

:::carte ref=K24 kp=QUANT-407.C3:conclure titre="Trois mots, pas un de plus"
Un programme qui n'a pas d'humeur.
:::

:::carte ref=K25 kp=QUANT-407.C3:conclure titre="Un peu au-dessus"
Ni bon, ni mauvais. Que faire ?
:::

:::piege ref=K26 kp=QUANT-407.C3:conclure confiance=oui titre="« Trois succès ! »"
Trois courbes sur la même page. Elles montent toutes.
--- apres ---
Comment le vérifier en une minute ? **Compte combien de hasards passeraient.** 300 essais, environ 2,3 % au-dessus de deux marges : on en attend sept. Trois, c'est même un peu décevant.
:::

:::recap refs=P4,K21/1 kp=QUANT-407.C3:conclure titre="La décision"
:::

## Comme un quant {#S6}

:::predire ref=K27 kp=QUANT-407.C3:maximum titre="« Vous achetez ? »"
Il fait glisser la feuille vers toi.
--- apres ---
Retiens trois repères : **1,5 marge pour 10 essais, 2,5 pour 100, 3,2 pour 1 000**. Ils suffisent pour répondre à cette question de tête.
:::

:::predire ref=K29 kp=QUANT-407.C3:compter titre="« Combien d'essais ? »"
La question la plus simple. La plus gênante, aussi.
--- apres ---
Entraîne-toi à répondre **avec un nombre, sans hésiter**. Pour cela, il faut l'avoir noté depuis le premier jour : c'est l'objet du dernier chapitre.
:::

:::carte ref=K28 kp=QUANT-407.C3:corriger titre="« Pourquoi pas zéro ? »"
Il connaît la réponse. Il veut la tienne.
:::

:::carte ref=K30 kp=QUANT-407.C3:conclure titre="« On la lance ? »"
Tout le monde attend un oui, ou un non.
:::

:::recap refs=K03/2,K09/2 kp=QUANT-407.C3:maximum titre="Avant de partir"
:::
