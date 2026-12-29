## Une prime pour deux ventes de plus {#S1}

:::mission ref=K01 kp=PROB-203.C1:deux retour=S5 titre="Une prime pour deux ventes de plus"
52 contre 50. La décision semble facile.
--- apres ---
Un test compare un écart au hasard. Il en existe un pour chaque situation, et le choix se fait avant de regarder.
:::

:::predire ref=K02 kp=PROB-203.C1:deux figure=deux-ecarts titre="Le même écart, deux histoires"
Regarde les nuages, pas seulement les moyennes.
--- apres ---
Un écart ne veut rien dire tout seul. On le compare à la dispersion.
:::

## Deux groupes différents {#S2}

:::estompe ref=K03 kp=PROB-203.C1:deux montrer=0 titre="Combien d'erreurs-types ?"
**L'idée** : l'écart, divisé par son propre hasard.
--- etape but="Le hasard de chaque moyenne" ---
Groupe 1 : $18 \div 6 = 3$. Groupe 2 : 4.
--- etape but="Le hasard de l'écart" ---
$\sqrt{3^2 + 4^2} = 5$.
--- etape but="Comparer" ---
$12 \div 5 = 2{,}4$ erreurs-types.
:::

:::carte ref=K04/1 kp=PROB-203.C1:deux lire=prop-ecart titre="Le triangle rectangle"
Deux hasards indépendants s'ajoutent comme deux côtés.
:::

:::piege ref=K06 kp=PROB-203.C1:deux confiance=oui titre="Moins, puis plus"
On soustrait les moyennes. Et les variances ?
--- apres ---
Une différence est toujours plus incertaine que chacune des deux mesures, si elles sont indépendantes.
:::

:::exemple ref=K05/1 kp=PROB-203.C1:deux pourquoi_apres=1 titre="La statistique du test"
Moyennes : 48 et 40. Erreur-type de l'écart : 5.
--- etape but="L'écart" ---
$48 - 40 = 8$.
--- etape but="Compté en erreurs-types" ---
$8 \div 5 = 1{,}6$.
:::

:::classer ref=K07 kp=PROB-203.C1:deux titre="Rejeter, ou pas ?"
Compare la distance à zéro avec le seuil.
:::

:::manipuler modele=fonction famille=affine m=0.2 p=0 x=0 x_min=0 x_max=20 x_pas=1 y_min=0 y_max=4 nom_x="écart observé" nom_y="statistique" niveau=2 sans=formule,racines masquer=antecedent ref=K08 kp=PROB-203.C1:deux titre="Assez grand ?"
Augmente l'écart, et surveille la statistique.
--- apres ---
Avec plus de mesures, l'erreur-type diminue, la droite devient plus raide, et un petit écart suffit.
:::

:::recap refs=P1,K05/2 kp=PROB-203.C1:deux titre="Compter en erreurs-types"
:::

## Les mêmes, avant et après {#S3}

:::predire ref=K09 kp=PROB-203.C1:apparie figure=avant-apres titre="Dix coureurs, deux chronos"
Le temps est en bas quand il est court.
--- apres ---
On calcule un gain par coureur, puis on teste la moyenne des gains. C'est le **test apparié**.
:::

:::estompe ref=K10 kp=PROB-203.C1:apparie montrer=0 titre="Un réglage qui change tout ?"
**L'idée** : une seule colonne, celle des gains.
--- etape but="L'erreur-type" ---
$4 \div \sqrt{16} = 1$.
--- etape but="La statistique" ---
$3 \div 1 = 3$.
--- etape but="Le seuil" ---
$2{,}13 \times 1 = 2{,}13$ : le gain de 3 le dépasse.
:::

:::carte ref=K11/1 kp=PROB-203.C1:apparie lire=prop-apparie titre="Une colonne de différences"
Ensuite, c'est un test que tu connais déjà.
:::

:::carte ref=K12/1 kp=PROB-203.C1:apparie titre="Lire la bonne ligne de la table"
Compte les différences, pas les mesures.
:::

:::piege ref=K13 kp=PROB-203.C1:apparie confiance=oui titre="Oublier qui est qui"
Mêmes chiffres, mauvais test.
--- apres ---
Garder les paires, c'est souvent ce qui rend visible un petit effet.
:::

:::recap refs=P2,K11/2 kp=PROB-203.C1:apparie titre="Le gain et son hasard"
:::

## Oui ou non {#S4}

:::carte ref=K14/1 kp=PROB-203.C1:proportion lire=prop-proportion titre="Le hasard d'un pourcentage"
Chaque réponse est un oui ou un non.
:::

:::estompe ref=K15 kp=PROB-203.C1:proportion montrer=0 titre="Huit clients sur dix ?"
**L'idée** : imaginer que l'annonce est vraie, et regarder si tes données y sont surprenantes.
--- etape but="Le hasard, si c'est vrai" ---
$\sqrt{0{,}8 \times 0{,}2 \div 100} = 0{,}04$.
--- etape but="La distance" ---
$(0{,}72 - 0{,}80) \div 0{,}04 = -2$.
--- etape but="La surprise" ---
Plus loin que deux erreurs-types : environ 5 chances sur 100.
:::

:::carte ref=K16/1 kp=PROB-203.C1:proportion titre="À quelle distance de l'annonce ?"
Un sondage, et une promesse à vérifier.
:::

:::carte ref=K17 kp=PROB-203.C1:proportion titre="Pourquoi 0,80 ?"
On a pourtant observé 0,72.
:::

:::recap refs=P3,K14/2 kp=PROB-203.C1:proportion titre="Tester un pourcentage"
:::

## Choisir avant de regarder {#S5}

:::classer ref=K18 kp=PROB-203.C1:choisir titre="Trois questions, trois tests"
Qui a été mesuré, et combien de fois ?
:::

:::carte ref=K19 kp=PROB-203.C1:choisir lire=prop-sens titre="Un sens, ou les deux ?"
Cela dépend de ce que tu veux pouvoir découvrir.
:::

:::piege ref=K20 kp=PROB-203.C1:choisir confiance=oui titre="Le conseil d'un ami"
Il suffirait de changer un petit détail…
--- apres ---
Les chercheurs sérieux écrivent leur règle à l'avance, et la déposent quelque part.
:::

:::carte ref=K21 kp=PROB-203.C1:choisir titre="Une mesure étrange"
Regarde les nombres, avant de lancer le programme.
:::

:::recap refs=P4 kp=PROB-203.C1:choisir titre="Combien de données, vraiment ?"
:::

## Conclure honnêtement {#S6}

:::predire ref=K22 kp=PROB-203.C1:conclure titre="Rien trouvé"
Le test ne rejette pas. Que peux-tu écrire ?
--- apres ---
L'absence de preuve n'est pas une preuve d'absence. Avec plus de patients, l'écart apparaîtrait peut-être.
:::

:::carte ref=K23/1 kp=PROB-203.C1:conclure lire=prop-conclure titre="Donner une fourchette"
Un intervalle dit bien plus que « significatif ».
:::

:::carte ref=K24 kp=PROB-203.C1:conclure titre="Visible n'est pas important"
Un million de visiteurs, un centime.
:::

:::carte ref=K25 kp=PROB-203.C1:conclure titre="La méthode complète"
Cinq étapes, du début à la fin.
:::

:::recap refs=P5,K23/2 kp=PROB-203.C1:conclure titre="La plus petite valeur plausible"
:::

## Comme un quant {#S7}

:::carte ref=K26/1 kp=PROB-203.C1:apparie titre="Ce fonds bat-il son indice ?"
Le fonds et l'indice vivent les mêmes mois : ce sont des paires.
:::

:::carte ref=K27/1 kp=PROB-203.C1:apparie titre="La patience d'un investisseur"
Prépare-toi à une surprise.
:::

:::carte ref=K28/1 kp=PROB-203.C1:deux titre="Deux groupes jumeaux"
Une formule courte, que l'on retient facilement.
:::

:::carte ref=K30/1 kp=PROB-203.C1:proportion titre="Page A ou page B ?"
Les entreprises du web font ce calcul chaque jour.
:::

:::carte ref=K29 kp=PROB-203.C1:choisir titre="Deux cents fois la même information"
Beaucoup de lignes, peu de nouveautés.
:::

:::recap refs=K27/2,K28/2,K30/2 kp=PROB-203.C1:apparie titre="Trois calculs de quant"
:::
