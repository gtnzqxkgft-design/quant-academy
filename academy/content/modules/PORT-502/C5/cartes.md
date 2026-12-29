## Vingt équipes, une règle {#S1}

:::mission ref=K01 kp=PORT-502.C5:limite retour=S4 titre="Vingt équipes, une règle"
Une équipe vient de perdre 5 %.
--- apres ---
Un fonds à plusieurs équipes survit grâce à une règle de **retrait** écrite d'avance.
:::

:::predire ref=K02 kp=PORT-502.C5:sharpe titre="Quatre moyennes en font une bonne"
Elles perdent à des jours différents.
--- apres ---
Sans lien entre elles, $N$ stratégies multiplient le ratio de Sharpe par $\sqrt{N}$.
:::

## Combiner des stratégies {#S2}

:::estompe ref=K03 kp=PORT-502.C5:sharpe montrer=0 titre="D'où vient le progrès"
**L'idée** : le gain reste, les secousses fondent.
--- etape but="Le gain" ---
Une simple moyenne.
--- etape but="Les secousses" ---
Divisées par la racine de 4.
--- etape but="Le ratio" ---
L'un divisé par l'autre.
:::

:::piege ref=K05 kp=PORT-502.C5:sharpe confiance=oui titre="Vingt de plus"
Elles se ressemblent toutes.
--- apres ---
Plus de lignes, toujours mieux ? Non : le lien entre elles fixe un plafond.
:::

:::carte ref=K07 kp=PORT-502.C5:sharpe figure=plafond titre="Combien de vraies stratégies ?"
Le lien en efface une partie.
:::

:::recap refs=P1,K06/1 kp=PORT-502.C5:sharpe titre="Le ratio d'un mélange"
:::

## Donner un budget de risque {#S3}

:::predire ref=K04 kp=PORT-502.C5:budget titre="Même capital, même poids ?"
Compare ce que chacune fait bouger.
--- apres ---
Risque apporté = capital **fois** écart type. C'est lui que l'on répartit.
:::

:::estompe ref=K08 kp=PORT-502.C5:budget montrer=0 titre="Deux millions de risque chacune"
**L'idée** : partir du risque, remonter au capital.
--- etape but="La plus calme" ---
Beaucoup de capital.
--- etape but="La plus nerveuse" ---
Peu de capital.
--- etape but="Le total" ---
Compare-le au capital du fonds.
:::

:::manipuler ref=K10 kp=PORT-502.C5:budget modele=fonction famille=affine m=0.08 p=0 x=5 x_min=0 x_max=50 x_pas=5 niveau=2 y_min=0 y_max=4 nom_x="capital (M€)" nom_y="risque (M€)" sans=formule,racines masquer=antecedent titre="Régler le capital"
Atteins juste son budget.
:::

:::carte ref=K09 kp=PORT-502.C5:budget titre="Compter autant"
Laquelle a besoin de plus d'argent ?
:::

:::exemple ref=K12/2 kp=PORT-502.C5:budget pourquoi_apres=1 titre="Un budget de 1 M€"
Écart type de l'équipe : 4 %.
--- etape but="La question" ---
Quel capital, fois 4 %, donne 1 ?
--- etape but="Le calcul" ---
$1 \div 0{,}04 = 25$ M€.
:::

:::piege ref=K11 kp=PORT-502.C5:budget confiance=oui titre="L'équipe de l'année"
Sur vingt équipes, il y a une première.
--- apres ---
La première de l'année est-elle la meilleure ? On ne le sait pas après une seule année.
:::

:::recap refs=P2,K12/1 kp=PORT-502.C5:budget titre="Du risque au capital"
:::

## Écrire les limites {#S4}

:::predire ref=K14 kp=PORT-502.C5:limite titre="Un seuil en euros"
La règle est en pourcentage.
--- apres ---
Une **limite de perte** déclenche une action décidée d'avance : réduire, puis fermer.
:::

:::estompe ref=K15 kp=PORT-502.C5:limite montrer=0 figure=seuils titre="Ralentir, puis arrêter"
**L'idée** : deux seuils, deux gestes.
--- etape but="Le premier seuil" ---
Un pourcentage du départ.
--- etape but="La réduction" ---
La moitié de ce qui reste.
--- etape but="La fermeture" ---
Toujours compté sur le départ.
:::

:::piege ref=K16 kp=PORT-502.C5:limite confiance=oui titre="Une limite très stricte"
Compare-la aux secousses normales.
--- apres ---
Plus serré, plus sûr ? Non : on finit par arrêter de bonnes équipes au hasard.
:::

:::classer ref=K17 kp=PORT-502.C5:limite titre="Garder, réduire ou retirer"
La perte, puis la méthode.
:::

:::carte ref=K19 kp=PORT-502.C5:limite titre="Depuis le sommet"
Le point de départ a changé.
:::

:::recap refs=P3,K18/1 kp=PORT-502.C5:limite titre="Une perte, combien d'écarts types ?"
:::

## Quand tout se lie {#S5}

:::carte ref=K13 kp=PORT-502.C5:crise titre="Par temps calme"
Les mauvais jours ne tombent pas ensemble.
:::

:::predire ref=K20 kp=PORT-502.C5:crise titre="Le jour où tout le monde vend"
Rien ne se compense plus.
--- apres ---
En crise, les liens montent. Le risque **total** grandit sans que personne ne change de taille.
:::

:::estompe ref=K21 kp=PORT-502.C5:crise montrer=0 titre="De 5 à 8 %"
**L'idée** : le lien gonfle la variance.
--- etape but="Le facteur" ---
La multiplication d'abord.
--- etape but="La variance" ---
Un quart de 100, fois ce facteur.
--- etape but="L'écart type" ---
La racine.
:::

:::piege ref=K23 kp=PORT-502.C5:crise confiance=oui titre="Sept fois la même action"
Personne n'a dépassé sa limite.
--- apres ---
Dix limites respectées suffisent-elles ? Non : quelqu'un doit additionner le tout.
:::

:::recap refs=P4,K24/1 kp=PORT-502.C5:crise titre="Du calme à la crise"
:::

## Comme en entretien {#S6}

:::carte ref=K25 kp=PORT-502.C5:limite lire=def-regle titre="La règle du fonds"
Tout se décide avant la perte.
:::

:::piege ref=K26 kp=PORT-502.C5:limite confiance=oui titre="« Je vais me refaire »"
Que ferais-tu à sa place ?
--- apres ---
Faut-il négocier une limite ? Non : elle a été écrite pour ce jour-là.
:::

:::carte ref=K22 kp=PORT-502.C5:crise titre="Une prime sans gain"
Chaque équipe a son compte.
:::

:::carte ref=K27 kp=PORT-502.C5:sharpe titre="0,6 et 0,8"
Pense à un triangle rectangle.
:::

:::carte ref=K28 kp=PORT-502.C5:budget titre="Régler la taille du fonds"
Garde les proportions.
:::

:::carte ref=K29 kp=PORT-502.C5:crise titre="Meilleure, ou différente ?"
Pense aux jours où les autres perdent.
:::

:::recap refs=K30/1,K30/2 kp=PORT-502.C5:sharpe titre="Un mélange avec des liens"
:::
