## Décomposer une question {#S1}

:::mission ref=K01 kp=PHYS-101.C5:verifier-critiquer retour=S5 titre="La masse de l'atmosphère"
Tu ne sens pas le poids de l'air, et pourtant il presse sur chaque centimètre carré de ta peau. Choisis une réponse et indique ta confiance : à la fin du chapitre, tu sauras l'estimer, puis vérifier ton estimation.
--- apres ---
Au-dessus de chaque mètre carré : $\dfrac{101\,325}{9{,}81} \approx 1{,}03 \times 10^{4}$ kg. Surface de la Terre : $4\pi R^{2} \approx 5{,}11 \times 10^{14}$ m². Produit : environ $5{,}3 \times 10^{18}$ kg. Trenberth et Smith ont publié en 2005 $5{,}148 \times 10^{18}$ kg : facteur d'écart $1{,}03$. L'écart vient du relief : la pression moyenne au sol, $985{,}50$ hPa, est plus basse qu'au niveau de la mer.
:::

:::predire ref=K02 kp=PHYS-101.C5:decomposer confiance=oui titre="Combien de tours par jour ?"
La Station spatiale internationale file à $7{,}7$ km/s, à environ $400$ km au-dessus du sol.
--- apres ---
Environ $16$ tours : un toutes les heures et demie. Personne ne retient ce nombre, mais chacun peut le retrouver en décomposant la question : c'est l'objet de ce chapitre.
:::

:::carte kp=PHYS-101.C5:decomposer lire=def-fermi titre="Une estimation de Fermi"
Écris la grandeur inconnue comme un produit ou un quotient de facteurs plus simples, dont tu connais la valeur ou l'ordre de grandeur. Estime chaque facteur, calcule, et vise un résultat juste à un facteur dix près : ni dix fois trop grand, ni dix fois trop petit.
:::

:::piege ref=K03 kp=PHYS-101.C5:decomposer confiance=oui titre="Le rayon de l'orbite"
--- apres ---
Une orbite tourne autour du centre de la Terre : son rayon vaut $6\,378 + 400 = 6\,778$ km. Avec $400$ km, le tour serait environ $17$ fois trop court, et le nombre de tours $17$ fois trop grand.
:::

:::exemple kp=PHYS-101.C5:decomposer ref=K04 pourquoi_apres=2 titre="Les tours de la Station, résolu"
Combien de tours de la Terre la Station fait-elle en un jour, à $7{,}7$ km/s sur une orbite de rayon $6\,778$ km ?
--- etape but="Décomposer" ---
$\text{tours par jour} = \dfrac{\text{distance parcourue en un jour}}{\text{longueur d'un tour}}$.
--- etape but="Distance en un jour" ---
$7{,}7 \text{ km/s} \times 86\,400 \text{ s} \approx 6{,}65 \times 10^{5}$ km.
--- etape but="Longueur d'un tour" ---
$2\pi \times 6\,778 \approx 4{,}26 \times 10^{4}$ km.
--- etape but="Diviser" ---
$\dfrac{6{,}65 \times 10^{5}}{4{,}26 \times 10^{4}} \approx 15{,}6$ tours par jour : un tour dure environ $92$ minutes.
:::

:::carte kp=PHYS-101.C5:decomposer figure=arbre-station titre="Les unités guident"
Écris l'unité de chaque branche de ta décomposition. Ici, des kilomètres par jour divisés par des kilomètres par tour donnent des tours par jour. Si les unités ne se combinent pas en l'unité cherchée, un facteur manque ou est à l'envers.
:::

:::estompe ref=K05 kp=PHYS-101.C5:decomposer montrer=2 parties=b titre="La Terre autour du Soleil, avec de l'aide"
Même méthode pour la Terre sur son orbite. La décomposition et la longueur de l'orbite sont écrites ; termine.
--- etape but="Décomposer" ---
$\text{km par jour} = \dfrac{\text{longueur de l'orbite}}{\text{jours d'une année}}$.
--- etape but="Longueur de l'orbite" ---
$2\pi \times 1{,}496 \times 10^{8} \approx 9{,}40 \times 10^{8}$ km, soit $940$ millions de km.
--- etape but="Diviser par les jours" ---
$\dfrac{940}{365{,}25} \approx 2{,}57$ millions de km par jour, environ $30$ km/s.
:::

:::carte ref=K06 kp=PHYS-101.C5:decomposer titre="À toi, sans aide"
Décompose en distance par jour et longueur d'un tour, puis divise.
:::

:::memo ref=K07 kp=PHYS-101.C5:decomposer titre="À retenir : décomposer d'abord"
:::

:::recap refs=K06,P1 titre="Sans regarder"
:::

## Bornes basse et haute {#S2}

:::predire ref=K08 kp=PHYS-101.C5:fourchette confiance=oui titre="Trois facteurs incertains"
Une estimation multiplie trois facteurs incertains. Prédis l'incertitude du résultat, puis indique ta confiance.
--- apres ---
Ce pire cas est rare : le plus souvent, un facteur trop grand compense en partie un facteur trop petit. Mais c'est lui qui fixe ce que tu peux garantir.
:::

:::carte kp=PHYS-101.C5:fourchette lire=def-fourchette titre="Une fourchette"
Encadre chaque facteur incertain par une borne basse et une borne haute, choisies pour que tu sois presque sûr que la vraie valeur est entre les deux. Le facteur d'incertitude est leur rapport : de $10$ à $1\,000$, il vaut $100$. Connaître une grandeur « à un facteur $2$ près », c'est une fourchette de facteur $4$ : de la moitié au double.
:::

:::carte kp=PHYS-101.C5:fourchette lire=prop-fourchette-produit titre="Bornes d'un produit, d'un quotient"
Produit : basse fois basse, haute fois haute. Quotient : la borne basse divise le plus petit numérateur par le plus grand dénominateur, la borne haute fait l'inverse. Dans les deux cas, les facteurs d'incertitude se multiplient.
:::

:::exemple kp=PHYS-101.C5:fourchette ref=K09 pourquoi_apres=3 titre="Les ergols du Falcon 9, résolu"
Le Falcon 9 de SpaceX mesure $70$ m de haut et $3{,}7$ m de diamètre. Hypothèses : ses ergols occupent $0{,}5$ à $0{,}8$ du volume, à $800$ à $1\,200$ kg/m³. Quelle masse d'ergols ?
--- etape but="Décomposer" ---
Masse $=$ volume $\times$ fraction $\times$ masse volumique ; cylindre : $\pi \times 1{,}85^{2} \times 70 \approx 753$ m³.
--- etape but="Borne basse" ---
$753 \times 0{,}5 \times 800 \approx 3{,}0 \times 10^{5}$ kg, environ $300$ t.
--- etape but="Borne haute" ---
$753 \times 0{,}8 \times 1\,200 \approx 7{,}2 \times 10^{5}$ kg, environ $720$ t.
--- etape but="Facteur d'incertitude" ---
$1{,}6 \times 1{,}5 = 2{,}4$, et $\dfrac{720}{300} = 2{,}4$.
:::

:::estompe ref=K10 kp=PHYS-101.C5:fourchette montrer=2 parties=b titre="Un quotient, avec de l'aide"
Même méthode pour un quotient : la durée d'un voyage. La borne basse est calculée ; termine.
--- etape but="Décomposer" ---
$\text{durée} = \dfrac{\text{distance}}{\text{vitesse}}$ : la plus courte associe la plus petite distance à la plus grande vitesse.
--- etape but="Borne basse" ---
$\dfrac{1{,}5 \times 10^{8}}{50} = 3 \times 10^{6}$ s, soit environ $35$ jours.
--- etape but="Borne haute" ---
$\dfrac{3 \times 10^{8}}{25} = 1{,}2 \times 10^{7}$ s, soit environ $139$ jours.
:::

:::carte ref=K11 kp=PHYS-101.C5:fourchette titre="À toi, sans aide"
Écris le quotient, puis choisis quelle borne va où.
:::

:::piege ref=K12 kp=PHYS-101.C5:fourchette confiance=oui titre="L'incertitude d'un quotient"
--- apres ---
$3 \times 2 = 6$. Au pire, $A$ est trois fois trop grand et $B$ deux fois trop petit : $\dfrac{A}{B}$ est alors six fois trop grand. Diviser des grandeurs ne divise jamais leurs incertitudes.
:::

:::pont ref=K13 kp=PHYS-101.C5:fourchette domaine=ia titre="Des vies de lecture"
Un grand modèle de langue apprend sur d'immenses quantités de texte. Compare avec ce qu'un humain lit en une vie.
--- apres ---
Au moins $15\,000$ vies, et jusqu'à $150\,000$ si l'on lit $10^{8}$ mots par vie. Même avec des hypothèses généreuses, le modèle a lu des milliers de fois plus de texte qu'un humain n'en lira jamais.
:::

:::memo ref=K14 kp=PHYS-101.C5:fourchette titre="À retenir : bornes d'un quotient"
:::

:::recap refs=K11,P2 titre="Sans regarder"
:::

## La moyenne géométrique {#S3}

:::predire ref=K15 kp=PHYS-101.C5:moyenne-geometrique confiance=oui titre="Une seule valeur"
On te demande un seul nombre, et ta fourchette est large. Prédis, puis indique ta confiance.
--- apres ---
$505$ est à un facteur $50$ environ de la borne basse, mais à un facteur $2$ seulement de la borne haute : l'annoncer, c'est parier sur le haut de la fourchette.
:::

:::carte kp=PHYS-101.C5:moyenne-geometrique lire=def-moyenne-geometrique figure=moyenne-geometrique titre="La moyenne géométrique"
La moyenne géométrique de deux bornes est $\sqrt{x_{\text{bas}} \, x_{\text{haut}}}$. De $10$ à $1\,000$, elle vaut $100$ : sur l'échelle logarithmique de la figure, elle est au milieu, alors que la moyenne ordinaire, $505$, est tout près du haut.
:::

:::exemple kp=PHYS-101.C5:moyenne-geometrique ref=K16 pourquoi_apres=2 titre="Une valeur pour le Falcon 9, résolu"
La masse d'ergols du Falcon 9 est entre $300$ t et $720$ t. Quelle valeur unique annoncer ?
--- etape but="Multiplier les bornes" ---
$300 \times 720 = 216\,000$.
--- etape but="Prendre la racine" ---
$\sqrt{216\,000} \approx 465$ t.
--- etape but="Contrôler" ---
$\dfrac{465}{300} \approx 1{,}55$ et $\dfrac{720}{465} \approx 1{,}55$ : le même facteur vers chaque borne.
:::

:::estompe ref=K17 kp=PHYS-101.C5:moyenne-geometrique montrer=1 parties=b titre="Des puissances de dix, avec de l'aide"
Même méthode avec des puissances de dix. Le produit est calculé ; termine.
--- etape but="Multiplier les bornes" ---
$10^{3} \times 10^{9} = 10^{12}$.
--- etape but="Prendre la racine" ---
$\sqrt{10^{12}} = 10^{6}$, car $\left(10^{6}\right)^{2} = 10^{12}$.
:::

:::carte ref=K18 kp=PHYS-101.C5:moyenne-geometrique titre="À toi, sans aide"
Multiplie les bornes, prends la racine, puis contrôle les deux rapports.
:::

:::carte kp=PHYS-101.C5:moyenne-geometrique lire=prop-moyenne-geometrique titre="Une garantie"
La moyenne géométrique est à un facteur $\sqrt{f}$ de chaque borne, où $f$ est le facteur d'incertitude de la fourchette. Si la vraie valeur est dans la fourchette, ton estimation est donc juste à un facteur $\sqrt{f}$ près, pas plus.
:::

:::piege ref=K19 kp=PHYS-101.C5:moyenne-geometrique confiance=oui titre="De 3 à 30 ans"
--- apres ---
Deux repères à garder : une fourchette d'un facteur $10$ donne une estimation sûre à un facteur $3$ près environ ; une fourchette d'un facteur $100$, à un facteur $10$ près.
:::

:::python kp=PHYS-101.C5:moyenne-geometrique titre="Les deux moyennes en Python"
```python
import math
bas, haut = 3, 12
print(math.sqrt(bas * haut), (bas + haut) / 2)
```
```sortie
6.0 7.5
```
--- apres ---
`math.sqrt(36)` vaut $6$ ; Python écrit `6.0`, car une racine carrée donne un nombre à virgule. La moyenne ordinaire vaut $7{,}5$. Contrôle : $\dfrac{6}{3} = \dfrac{12}{6} = 2$, alors que $7{,}5$ est à un facteur $2{,}5$ de la borne basse et $1{,}6$ de la borne haute.
:::

:::pont ref=K20 kp=PHYS-101.C5:moyenne-geometrique domaine=finance titre="Le taux annuel moyen d'un indice"
Le S&P 500, indice de 500 grandes entreprises américaines, a fortement baissé en 2022, puis fortement monté en 2023. Le taux annuel moyen, vu dans le module d'algèbre, cache une moyenne géométrique.
--- apres ---
Le coefficient annuel moyen, $\sqrt{0{,}8056 \times 1{,}2423} \approx 1{,}0004$, est la moyenne géométrique des deux coefficients : environ $+0{,}04$ % par an. Sur les deux ans, l'indice a presque fait du surplace, $+0{,}08$ %. Ces chiffres décrivent le passé ; ils ne disent rien des années futures.
:::

:::memo ref=K21 kp=PHYS-101.C5:moyenne-geometrique titre="À retenir : une seule valeur"
:::

:::recap refs=K18,P3 titre="Sans regarder"
:::

## Vérifier et critiquer {#S4}

:::predire ref=K22 kp=PHYS-101.C5:facteur-dix confiance=oui titre="Une estimation réussie ?"
Ton estimation et la mesure ne sont pas égales. Est-ce un échec ? Prédis, puis indique ta confiance.
--- apres ---
Se tromper de $5\,000$ ne dit rien seul : l'erreur serait énorme pour une grandeur de $6\,000$, minuscule pour un milliard. C'est le rapport qui parle, et ici il reste sous $10$.
:::

:::carte kp=PHYS-101.C5:facteur-dix lire=def-facteur-pres titre="Le facteur d'écart"
Compare une estimation $E$ à une valeur $V$ par le plus grand des deux rapports, $\dfrac{E}{V}$ ou $\dfrac{V}{E}$ : c'est le facteur d'écart, toujours au moins égal à $1$. Une estimation de Fermi réussie a un facteur d'écart d'au plus $10$ : au plus une décade sur l'échelle logarithmique.
:::

:::exemple kp=PHYS-101.C5:facteur-dix ref=K23 pourquoi_apres=2 titre="Un facteur d'écart, résolu"
Exemple fictif. Une estimation vaut $4 \times 10^{5}$, la mesure $1{,}6 \times 10^{6}$. Quel est le facteur d'écart ?
--- etape but="Premier rapport" ---
$\dfrac{E}{V} = \dfrac{4 \times 10^{5}}{1{,}6 \times 10^{6}} = 0{,}25$, plus petit que $1$.
--- etape but="Garder le plus grand" ---
$\dfrac{V}{E} = 4$ : le facteur d'écart vaut $4$.
--- etape but="Conclure" ---
$4 \leq 10$ : l'estimation est juste à un facteur $4$ près, une estimation de Fermi réussie.
:::

:::carte ref=K24 kp=PHYS-101.C5:facteur-dix titre="À toi, sans aide"
Calcule les deux rapports et garde celui qui dépasse $1$.
:::

:::carte kp=PHYS-101.C5:verifier-critiquer titre="Un second chemin"
Sans mesure publiée, refais l'estimation par une autre décomposition, avec d'autres facteurs. Si les deux résultats sont à un facteur $2$ ou $3$ l'un de l'autre, ta confiance grandit. S'ils s'écartent bien plus, une hypothèse au moins est fausse : cherche laquelle avant d'annoncer un résultat.
:::

:::carte ref=K25 kp=PHYS-101.C5:verifier-critiquer titre="Deux chemins, deux résultats"
Deux décompositions de la même question ne donnent pas le même nombre.
:::

:::piege ref=K26 kp=PHYS-101.C5:verifier-critiquer confiance=oui titre="Le facteur dominant"
--- apres ---
Facteurs d'incertitude : $9$ pour $x$, $2$ pour $y$, $3$ pour $z$. La fourchette de $y$ est la plus large en différence, mais une incertitude se compte en rapport. Connaître $x$ exactement ferait passer le facteur d'incertitude de $N$ de $54$ à $6$.
:::

:::pont ref=K27 kp=PHYS-101.C5:verifier-critiquer domaine=physique titre="Combien de satellites en service ?"
Le nombre de satellites en service se décompose en un flux et une durée : les satellites lancés chaque année, multipliés par leurs années de service.
--- apres ---
Environ $22\,000$. L'Agence spatiale européenne comptait environ $11\,000$ satellites actifs fin 2024 : facteur d'écart $2$, une estimation réussie mais trop haute. La formule suppose un rythme de lancement stable depuis des années ; s'il a fortement augmenté, le nombre en service n'a pas encore rattrapé. Et les deux chiffres ne portent pas sur la même année.
:::

:::carte kp=PHYS-101.C5:decomposer titre="Le poids de l'air"
Retour à la mission. La pression de l'air au sol, c'est le poids de toute la colonne d'air posée sur chaque mètre carré. Connaître la masse d'une colonne, puis le nombre de mètres carrés de la Terre, suffit pour peser l'atmosphère.
:::

:::carte ref=K28 kp=PHYS-101.C5:decomposer titre="À toi : l'air au-dessus d'un mètre carré"
Garde un œil sur les unités : des newtons, des kilogrammes, des tonnes.
:::

:::memo ref=K29 kp=PHYS-101.C5:verifier-critiquer titre="À retenir : vérifier sans mesure"
:::

:::recap refs=K24,P4 titre="Sans regarder"
:::

## Ce qu'il faut retenir {#S5}

:::classer ref=K30 kp=PHYS-101.C5:verifier-critiquer titre="Quel outil ?"
Trois outils du chapitre, trois besoins différents.
:::

:::recap refs=K06,K11,K18,K24 titre="Tout le chapitre, sans regarder"
Quatre questions à nouvelles valeurs, une par grande idée du chapitre : décomposer, encadrer, annoncer une valeur, juger une estimation.
:::
