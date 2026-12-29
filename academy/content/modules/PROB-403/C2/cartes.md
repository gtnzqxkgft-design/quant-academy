## Moins de hasard {#S1}

:::mission ref=K01 kp=PROB-403.C2:strates retour=S6 titre="62 citadins"
Tu connais déjà quelque chose. Sers-t'en.
--- apres ---
Le hasard ajoute du bruit. Tout ce que l'on sait d'avance peut remplacer un peu de hasard : c'est la **réduction de variance**.
:::

:::predire ref=K02 kp=PROB-403.C2:miroir titre="Le tirage et son miroir"
Que donne le second, quand le premier est chanceux ?
--- apres ---
Un gain trop haut, un gain trop bas : la moyenne des deux est plus calme.
:::

## Le miroir {#S2}

:::predire ref=K03 kp=PROB-403.C2:miroir titre="Une paire"
Compare trois erreurs.
--- apres ---
La paire se trompe moins que chacun de ses deux tirages.
:::

:::estompe ref=K04 kp=PROB-403.C2:miroir montrer=0 titre="Combien gagne-t-on ?"
**L'idée** : compare à deux tirages indépendants.
--- etape but="Sans miroir" ---
La variance d'une moyenne de deux.
--- etape but="Avec miroir" ---
La corrélation est négative.
--- etape but="Le gain" ---
Le rapport des deux.
:::

:::classer ref=K07 kp=PROB-403.C2:miroir titre="Le miroir aide, ou gêne ?"
Compare le gain en $z$ et le gain en $-z$.
:::

:::piege ref=K06 kp=PROB-403.C2:miroir figure=vallee confiance=oui titre="Un pari sur l'agitation"
Place deux tirages opposés sur la courbe.
--- apres ---
Le miroir aide-t-il toujours ? Non. Quand les deux gains sont égaux, on a payé deux calculs pour un.
:::

:::recap refs=P1,K05/1 kp=PROB-403.C2:miroir titre="Deux paires"
:::

## Le produit témoin {#S3}

:::predire ref=K09 kp=PROB-403.C2:controle titre="Une option simple, une compliquée"
Mêmes tirages, même météo.
--- apres ---
L'option simple sert de témoin : c'est une **variable de contrôle**. Son erreur, connue, renseigne sur l'autre.
:::

:::manipuler ref=K10 kp=PROB-403.C2:controle modele=fonction famille=trinome a=25 b=-80 c=100 x=0 x_min=0 x_max=3 x_pas=0.2 y_min=0 y_max=110 nom_x="coefficient" nom_y="variance" sans=racines,delta,sommet,formule titre="Corriger, mais pas trop"
Avance lentement.
:::

:::estompe ref=K11 kp=PROB-403.C2:controle montrer=0 titre="De la covariance au prix"
**L'idée** : une pente, une erreur, une correction.
--- etape but="La pente" ---
De combien bouge le gain, quand le témoin bouge de 1 ?
--- etape but="La correction" ---
La pente, fois l'erreur du témoin.
--- etape but="Le prix" ---
Le témoin était trop haut.
:::

:::carte ref=K08 kp=PROB-403.C2:controle lire=met-temoin titre="La méthode du témoin"
Quatre gestes, dans l'ordre.
:::

:::piege ref=K14 kp=PROB-403.C2:controle confiance=oui titre="Un témoin inconnu"
Écris la correction.
--- apres ---
Un témoin peut-il être lui-même simulé ? Non. C'est sa valeur exacte qui révèle l'erreur.
:::

:::carte ref=K15 kp=PROB-403.C2:controle titre="Le témoin, en Python"
Une seule ligne corrige.
:::

:::recap refs=P2,K13/1 kp=PROB-403.C2:controle titre="La correction, puis ce qui reste"
:::

## Les strates {#S4}

:::predire ref=K16 kp=PROB-403.C2:strates figure=strates titre="25 par quart"
Compare les deux lignes.
--- apres ---
On fixe le nombre de tirages par morceau, ou **strate**. Le hasard ne joue plus qu'à l'intérieur.
:::

:::estompe ref=K17 kp=PROB-403.C2:strates montrer=0 titre="Hausse et baisse"
**L'idée** : traite chaque cas, puis pondère.
--- etape but="Répartir" ---
Selon les probabilités.
--- etape but="Réunir" ---
Chaque moyenne, fois son poids.
--- etape but="Ce qui reste" ---
L'écart entre les cas a disparu.
:::

:::piege ref=K20 kp=PROB-403.C2:strates confiance=oui titre="Moitié krachs, moitié calme"
Quel poids donnes-tu aux krachs ?
--- apres ---
A-t-on le droit de tirer plus souvent un cas rare ? Oui, si on lui rend ensuite son vrai poids.
:::

:::carte ref=K21 kp=PROB-403.C2:strates titre="Un tirage par strate"
Décale chaque tirage vers sa strate.
:::

:::recap refs=P3,K18/1 kp=PROB-403.C2:strates titre="Deux moyennes pondérées"
:::

## Choisir, puis mesurer {#S5}

:::predire ref=K22 kp=PROB-403.C2:choix titre="La preuve"
Que veut-on réduire, au juste ?
--- apres ---
Une technique se juge sur ton problème, chronomètre en main.
:::

:::classer ref=K23 kp=PROB-403.C2:choix titre="Quelle technique ?"
Demande-toi ce que tu sais déjà.
:::

:::exemple ref=K24/1 kp=PROB-403.C2:choix pourquoi_apres=1 titre="De la variance à l'erreur"
Erreur standard : 0,80 €. Variance divisée par 16.
--- etape but="Variance, ou erreur ?" ---
L'erreur est une racine : elle est divisée par $\sqrt{16} = 4$.
--- etape but="La nouvelle erreur" ---
$0{,}80 \div 4 = 0{,}20$ €.
--- etape but="En tirages" ---
Il aurait fallu 16 fois plus de tirages pour faire aussi bien.
:::

:::piege ref=K25 kp=PROB-403.C2:choix confiance=oui titre="2 000 gains, vraiment ?"
Dans une paire, les gains sont-ils libres ?
--- apres ---
Combien d'informations indépendantes as-tu ? Une par paire. La formule de l'erreur standard en a besoin.
:::

:::recap refs=P4,K27/1 kp=PROB-403.C2:choix titre="Deux économies"
:::

## Comme un quant {#S6}

:::carte ref=K26 kp=PROB-403.C2:controle titre="Le témoin d'une option sur moyenne"
Cherche un produit presque identique.
:::

:::carte ref=K28 kp=PROB-403.C2:controle titre="Un témoin peu fidèle"
Prends le carré de la corrélation.
:::

:::carte ref=K29 kp=PROB-403.C2:controle titre="D'où vient le coefficient ?"
Pense au petit essai du chapitre précédent.
:::

:::carte ref=K30/1 kp=PROB-403.C2:miroir titre="Le gain du miroir"
Une division suffit.
:::

:::recap refs=K19/1,K19/2 kp=PROB-403.C2:strates titre="Le gain des strates"
:::
