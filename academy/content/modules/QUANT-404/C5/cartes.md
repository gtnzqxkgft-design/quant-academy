## Ce que coûte le mouvement {#S1}

:::mission ref=K01/1 kp=QUANT-404.C5:rotation retour=S6 titre="10 % par an, avant coûts"
La stratégie bouge tous les jours. Que reste-t-il ?
--- apres ---
Une stratégie rapide paie ses coûts des centaines de fois par an. Un très petit coût, répété, mange un gain entier.
:::

:::predire ref=K02 kp=QUANT-404.C5:capacite titre="Mille fois plus d'argent"
Qui sera en face de tes ordres ?
--- apres ---
Une bonne stratégie n'accepte pas n'importe quel montant. Sa limite s'appelle la **capacité**.
:::

## La rotation {#S2}

:::predire ref=K03 kp=QUANT-404.C5:rotation titre="Deux jours, ou quarante ?"
Imagine les positions voulues, semaine après semaine.
--- apres ---
**Rotation** : la part du portefeuille échangée par jour ou par an. Plus le signal est rapide, plus elle monte.
:::

:::estompe ref=K04 kp=QUANT-404.C5:rotation montrer=0 titre="D'hier à aujourd'hui"
**L'idée** : on paie les changements, pas les positions.
--- etape but="L'action A" ---
Combien en ajouter ?
--- etape but="Les deux actions" ---
Racheter une vente compte aussi.
--- etape but="La facture" ---
Un petit pourcentage de tout ce qui bouge.
:::

:::carte ref=K05 kp=QUANT-404.C5:rotation titre="La taille des changements"
Une boucle sur deux listes à la fois.
:::

:::carte ref=K06 kp=QUANT-404.C5:rotation lire=def-rotation titre="Deux fois plus vite"
Compte les renouvellements d'une année.
:::

:::piege ref=K07 kp=QUANT-404.C5:rotation confiance=oui titre="0,05 %, une misère ?"
Multiplie avant de juger.
--- apres ---
Combien de fois paies-tu ? 500 fois le portefeuille en un an. À cette vitesse, une erreur de 0,01 % sur le coût décide de tout.
:::

:::recap refs=P1,K08/1 kp=QUANT-404.C5:rotation titre="Deux factures"
:::

## Bouger moins {#S3}

:::predire ref=K09 kp=QUANT-404.C5:bande titre="40 centimes d'écart"
Pèse le gain et le coût de cette correction.
--- apres ---
On laisse donc vivre un petit écart autour de la cible : c'est la **bande sans échange**.
:::

:::estompe ref=K10 kp=QUANT-404.C5:bande montrer=0 figure=bande titre="Dedans, ou dehors ?"
**L'idée** : dehors, on revient au bord, pas plus loin.
--- etape but="Petit changement" ---
Mesure l'écart à la cible.
--- etape but="La cible monte" ---
Cible moins 10.
--- etape but="La cible descend" ---
Cible plus 10.
:::

:::carte ref=K11 kp=QUANT-404.C5:bande lire=met-bande titre="Trois cas à écrire"
Trop bas, trop haut, ou dans la bande.
:::

:::exemple ref=K14/1 kp=QUANT-404.C5:bande pourquoi_apres=1 titre="Une partie du chemin"
Position 60, cible 100, on fait 10 % du chemin. Nouvelle position ?
--- etape but="Le chemin" ---
$100 - 60 = 40$.
--- etape but="Le pas du jour" ---
$40 \times 10\,\% = 4$, donc $60 + 4 = 64$.
:::

:::piege ref=K13 kp=QUANT-404.C5:bande confiance=oui titre="Toujours plus large ?"
Pousse l'idée à l'extrême.
--- apres ---
Que rapporte un portefeuille qui ne bouge jamais ? Il ne paie rien et ne suit rien. La bonne largeur compare les deux pertes.
:::

:::recap refs=P2,K14/2 kp=QUANT-404.C5:bande titre="Au bord, ou en chemin"
:::

## La capacité {#S4}

:::predire ref=K15 kp=QUANT-404.C5:capacite titre="Deux fois plus de capital"
Le coût de chaque euro change aussi.
--- apres ---
Le gain brut suit le capital. L'impact, lui, grandit plus vite.
:::

:::estompe ref=K16 kp=QUANT-404.C5:capacite montrer=0 titre="20, 60, puis 100 M€"
**L'idée** : le rendement en % d'abord, les euros ensuite.
--- etape but="Petit capital" ---
Bon rendement, peu d'euros.
--- etape but="Capital moyen" ---
Rendement plus faible, plus d'euros.
--- etape but="Gros capital" ---
Que reste-t-il du rendement ?
:::

:::manipuler ref=K32 kp=QUANT-404.C5:capacite modele=fonction famille=trinome a=-1 b=10 c=0 x=0 x_min=0 x_max=10 x_pas=1 y_min=0 y_max=30 nom_x="capital" nom_y="gain net" sans=racines,delta,sommet,formule titre="Trouve le sommet"
Avance d'un cran à la fois et surveille le gain.
:::

:::carte ref=K17 kp=QUANT-404.C5:capacite titre="Chercher le meilleur capital"
Qu'est-ce qu'on compare : des % ou des euros ?
:::

:::carte ref=K18 kp=QUANT-404.C5:capacite lire=def-capacite titre="La capacité, en une phrase"
Pense au sommet de la courbe.
:::

:::piege ref=K19 kp=QUANT-404.C5:capacite confiance=oui titre="Grossir, pour qui ?"
Cherche qui est payé sur quoi.
--- apres ---
Qui perd quand le fonds dépasse sa capacité ? Ses clients, pas toujours son gérant. La question se pose avant d'investir.
:::

:::recap refs=P3,K20/1 kp=QUANT-404.C5:capacite titre="Deux gains en euros"
:::

## Le temps qui passe {#S5}

:::predire ref=K21/1 kp=QUANT-404.C5:delai titre="Un signal qui fond"
Une moitié s'en va chaque jour.
--- apres ---
Un signal rapide ne se conserve pas. Le retard est un coût, comme la commission.
:::

:::estompe ref=K22 kp=QUANT-404.C5:delai montrer=0 titre="Le prix de 17 h 35"
**L'idée** : écrire l'heure de chaque événement.
--- etape but="Le prix du calcul" ---
Existe-t-il encore quand tu décides ?
--- etape but="La nuit" ---
Retire 20 %.
--- etape but="L'échange" ---
Le coût vient en dernier.
:::

:::carte ref=K23 kp=QUANT-404.C5:delai lire=prop-retard titre="Gain après un retard"
Une puissance, puis une soustraction.
:::

:::piege ref=K24 kp=QUANT-404.C5:delai confiance=oui titre="25 %, ou zéro"
Quel prix aurais-tu vraiment obtenu ?
--- apres ---
D'où venait le gain ? D'un prix connu trop tard. Ce test, agir un jour plus tard, se fait sur **chaque** stratégie.
:::

:::recap refs=P4,K25/1 kp=QUANT-404.C5:delai titre="Retard et emprunt"
:::

## Comme un quant {#S6}

:::carte ref=K26/1 kp=QUANT-404.C5:rotation titre="Le coût qui annule tout"
Compare-le ensuite au coût réel.
:::

:::carte ref=K27/1 kp=QUANT-404.C5:bande titre="La bande vaut-elle le coup ?"
Ce qu'elle économise, moins ce qu'elle perd.
:::

:::carte ref=K28 kp=QUANT-404.C5:capacite titre="Un jour, ou un mois ?"
Combien de temps pour découper un gros ordre ?
:::

:::carte ref=K30/1 kp=QUANT-404.C5:capacite titre="Le meilleur capital, par la formule"
La formule donne la racine, pas le capital.
:::

:::carte ref=K29/1 kp=QUANT-404.C5:delai titre="Moitié aujourd'hui, moitié demain"
Moins d'impact, plus d'attente.
:::

:::carte ref=K31 kp=QUANT-404.C5:delai titre="L'emprunt s'envole"
Que dit ce prix sur les autres ?
:::

:::recap refs=K25/2,K29/2 kp=QUANT-404.C5:delai titre="Deux derniers calculs"
:::
