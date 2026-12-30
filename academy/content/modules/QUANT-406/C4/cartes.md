## Douze lundis {#S1}

:::mission ref=K01 kp=QUANT-406.C4:coupe retour=S2 titre="Douze lundis"
La règle tient en une ligne. On l'imagine déjà sur une affiche.
--- apres ---
**Un arbre trouve toujours une belle règle.** Sur un marché, tout l'art est de l'en empêcher : de grandes feuilles, des arbres vraiment différents, des corrections à petits pas, et un arrêt au bon moment.
:::

:::predire ref=K02 kp=QUANT-406.C4:boosting titre="Cent correcteurs"
La copie passe de main en main.
--- apres ---
**Le boosting corrige ce qui reste, encore et encore.** Il faut donc savoir quand lui reprendre le stylo.
:::

## Une coupe, dans le bruit {#S2}

:::exemple ref=K03/3 kp=QUANT-406.C4:coupe pourquoi_apres=1 titre="Un écart de 0,6"
À gauche, 0,2 % en moyenne. À droite, −0,4 %. Deux moitiés égales.
--- etape but="La moyenne générale" ---
−0,1 %. Chaque côté en est à 0,3.
--- etape but="Le gain" ---
$0{,}3^2 = 0{,}09$. Un jour varie d'environ 2 %, soit une variance de 4 : la coupe explique 2 % du total. Ce serait déjà très beau.
:::

:::estompe ref=K05 kp=QUANT-406.C4:coupe montrer=2 titre="Ce qui reste après la coupe"
**L'idée** : une bonne coupe rend chaque côté homogène.
--- etape but="Les deux côtés" ---
Avant `k`, et après.
--- etape but="La réponse de chaque côté" ---
Sa moyenne.
--- etape but="L'erreur" ---
Comment mesurer l'éloignement de chaque jour ?
:::

:::carte ref=K04 kp=QUANT-406.C4:coupe titre="Une feuille sous la loupe"
Elle promet un beau rendement. Avec quelle précision ?
:::

:::carte ref=K07 kp=QUANT-406.C4:coupe titre="Le tournoi des illusions"
Des colonnes tirées à pile ou face. Et pourtant…
:::

:::carte ref=K06 kp=QUANT-406.C4:coupe titre="1,37 %, puis 1,92 %"
Un mois de moins, et la frontière déménage.
:::

:::piege ref=K08 kp=QUANT-406.C4:coupe confiance=oui titre="« Il s'arrêtera tout seul »"
Cela semble raisonnable. Presque automatique.
--- apres ---
Que règles-tu en premier ? **La taille minimale des feuilles.** Elle a un sens que tu peux expliquer : « au moins trente périodes séparées ». La profondeur suit d'elle-même.
:::

:::recap refs=P1,K03/1 kp=QUANT-406.C4:coupe titre="La coupe"
:::

## Des arbres vraiment différents {#S3}

:::exemple ref=K09/3 kp=QUANT-406.C4:foret pourquoi_apres=1 titre="1 200 jours, ou 20 ?"
1 200 jours, et des réponses à 60 jours.
--- etape but="Deux voisins" ---
Le jour 1 et le jour 2 partagent 59 jours sur 60. Leur réponse est presque la même.
--- etape but="La vraie taille" ---
$1\,200 / 60 = 20$ réponses séparées. Une feuille de 100 jours en contient à peine deux.
:::

:::carte ref=K10 kp=QUANT-406.C4:foret titre="Une note trop belle"
La méthode est dans tous les manuels. Elle suppose une chose.
:::

:::carte ref=K11 kp=QUANT-406.C4:foret titre="Des morceaux d'histoire"
On ne tire plus des jours, mais des semaines entières.
:::

:::carte ref=K12 kp=QUANT-406.C4:foret titre="Cacher la plus forte"
Quelques colonnes au tirage, à chaque question.
:::

:::estompe ref=K13 kp=QUANT-406.C4:foret montrer=0 titre="Mille jumeaux"
**L'idée** : ce que les arbres ont en commun ne disparaît jamais dans la moyenne.
--- etape but="Très ressemblants" ---
Ils copient presque les uns sur les autres.
--- etape but="Assez différents" ---
Chacun a son histoire.
--- etape but="Le levier" ---
Que changer, quand ils se ressemblent trop ?
:::

:::piege ref=K14 kp=QUANT-406.C4:foret confiance=oui titre="« 85 % ! »"
Le tableau de bord affiche la note apprise en grand.
--- apres ---
Comment s'en convaincre ? **Mélange les réponses au hasard et relance.** Si la forêt « explique » encore 80 %, tu sais ce que valait le premier chiffre.
:::

:::recap refs=P2,K09/1 kp=QUANT-406.C4:foret titre="La forêt"
:::

## Corriger pas à pas {#S4}

:::exemple ref=K15/3 kp=QUANT-406.C4:boosting pourquoi_apres=1 titre="Deux pas de 10 %"
Une erreur de 100, et un pas de 0,1.
--- etape but="Le premier arbre" ---
Il trouve 100, on applique 10. Il reste 90.
--- etape but="Le second" ---
Il trouve 90, on applique 9. Il reste 81, et non 80.
:::

:::estompe ref=K16 kp=QUANT-406.C4:boosting montrer=2 titre="Le moteur du boosting"
**L'idée** : on prévoit ce qui reste, et l'on n'en applique qu'une part.
--- etape but="Le départ" ---
On part de zéro.
--- etape but="Ce qui reste" ---
La réalité, moins la prévision du moment.
--- etape but="Le petit pas" ---
Combien ajoute-t-on à la prévision ?
:::

:::carte ref=K17 kp=QUANT-406.C4:boosting titre="Des pas deux fois plus petits"
Même chemin, autre démarche.
:::

:::manipuler modele=fonction famille=trinome ref=K18 kp=QUANT-406.C4:boosting a=0.02 b=-0.2 c=1.4 x=0 x_min=0 x_max=10 x_pas=1 y_min=0 y_max=1.6 nom_x="arbres, en centaines" nom_y="erreur surveillée" sans=racines,delta,formule masquer=sommet titre="Encore un arbre ?"
Ajoute des arbres, centaine par centaine. Quand l'erreur est-elle la plus basse ?
--- apres ---
**Avant, il reste du signal. Après, il ne reste que du bruit.** Sur les jours appris, la courbe descendrait toujours : elle ne te préviendrait de rien.
:::

:::carte ref=K19 kp=QUANT-406.C4:boosting titre="Savoir s'arrêter"
Cinq gestes, trois périodes.
:::

:::carte ref=K20 kp=QUANT-406.C4:boosting titre="La patience"
La note baisse un peu. Arrêter tout de suite, ou attendre ?
:::

:::piege ref=K21 kp=QUANT-406.C4:boosting confiance=oui titre="« Je m'arrête au bon moment »"
Il a pensé au surapprentissage. Presque jusqu'au bout.
--- apres ---
Et si l'on manque de données pour trois périodes ? **On fixe le pas et le nombre d'arbres d'avance**, petits tous les deux, et on ne les touche plus.
:::

:::recap refs=P3,K15/1 kp=QUANT-406.C4:boosting titre="Le boosting"
:::

## Droite, ou arbres ? {#S5}

:::exemple ref=K24/3 kp=QUANT-406.C4:usage pourquoi_apres=1 titre="Deux avis valent mieux qu'un"
Deux modèles à 0,08, avec $\rho = 0{,}28$ entre eux.
--- etape but="La racine" ---
$2 / 1{,}28 = 1{,}5625$, dont la racine est 1,25.
--- etape but="La moyenne" ---
$0{,}08 \times 1{,}25 = 0{,}1$. Si les deux modèles disaient la même chose ($\rho = 1$), on resterait à 0,08.
:::

:::carte ref=K22 kp=QUANT-406.C4:usage figure=tableau titre="Quatre cases"
La tendance continue-t-elle le lendemain ?
:::

:::classer ref=K23 kp=QUANT-406.C4:usage titre="Par quoi commencer ?"
Trois demandes arrivent sur ton bureau.
:::

:::carte ref=K25 kp=QUANT-406.C4:usage titre="Le rang du jour"
En 2017, 2 % de volatilité, c'était une tempête. En mars 2020, un calme plat.
:::

:::piege ref=K26 kp=QUANT-406.C4:usage confiance=oui titre="« Il gagne tous les concours »"
La liste des victoires est longue, et vraie.
--- apres ---
Alors, à quoi sert un boosting en finance ? **Au crédit, à la fraude, aux coûts d'exécution** : beaucoup d'exemples, un signal net. Pour les rendements du lendemain, il doit d'abord battre une régression.
:::

:::recap refs=P4,K24/1 kp=QUANT-406.C4:usage titre="Le bon outil"
:::

## Comme un quant {#S6}

:::predire ref=K27 kp=QUANT-406.C4:coupe titre="« Quelle taille de feuille ? »"
Il veut un nombre. Il écoute surtout le raisonnement.
--- apres ---
Fais le calcul devant lui : **variation de 2 %, signal de 0,1 %, il faut $(2 / 0{,}1)^2 = 400$ périodes** rien que pour égaler l'erreur. Le silence qui suit est bon signe.
:::

:::predire ref=K29 kp=QUANT-406.C4:boosting titre="« De la même façon ? »"
Deux mots que tout le monde connaît. Une différence que peu savent dire.
--- apres ---
Une image à garder : **la forêt fait voter, le boosting fait corriger**. Un votant de plus ne gâte pas un vote. Un correcteur de trop abîme la copie.
:::

:::carte ref=K28 kp=QUANT-406.C4:foret titre="« Et le temps ? »"
Les jours se tiennent par la main.
:::

:::carte ref=K30 kp=QUANT-406.C4:usage titre="« De très peu »"
Deux courbes presque collées.
:::

:::recap refs=K03/2,K09/2 kp=QUANT-406.C4:coupe titre="Avant de partir"
:::
