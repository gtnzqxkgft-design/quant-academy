## Préparer la moyenne ? {#S1}

:::mission ref=K01 kp=PROB-201.C2:coupee retour=S6 titre="Combien de kilos ce soir ?"
« La demande moyenne est de $100$ kg, donc j'en prépare $100$ », dit l'apprenti. La gérante hésite. Exemple fictif.
--- apres ---
La moyenne dit où est le centre de la demande. Elle ne dit pas ce que coûte chaque erreur. C'est le **dernier kilo** qui décide.
:::

:::manipuler modele=frequence famille=pari valeurs=-50,50,150,250,350,400 probas=0.1,0.1,0.1,0.1,0.1,0.5 graine=2 n=0 n_min=0 n_max=1000 n_pas=50 unite_x=€ experience="nuits avec 100 kg préparés" masquer=esperance ref=K02 kp=PROB-201.C2:coupee confiance=oui titre="Mille nuits à 100 kg"
Demande ramenée à dix tranches de $20$ kg. Parie d'abord, puis lance : la courbe suit le gain moyen par nuit.
--- apres ---
Bien moins que $400$ € : les soirs faibles coûtent, et les soirs forts ne compensent pas.
:::

:::manipuler modele=frequence famille=pari valeurs=-110,-10,90,190,290,390,490,590,640 probas=0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.2 graine=4 n=0 n_min=0 n_max=1000 n_pas=50 unite_x=€ experience="nuits avec 160 kg préparés" masquer=esperance ref=K03 kp=PROB-201.C2:coupee titre="Et mille nuits à 160 kg ?"
La gérante veut essayer plus que la moyenne. L'apprenti crie au gaspillage. Même demande, autre quantité.
--- apres ---
Plus de restes, et pourtant plus de gain. Il faut comprendre pourquoi, et savoir où s'arrêter.
:::

:::predire ref=K04 kp=PROB-201.C2:coupee titre="Un kilo de plus, un seul"
Oublie les cent premiers kilos. Regarde seulement le suivant.
--- apres ---
Tant que le dernier kilo rapporte plus qu'il ne coûte, on continue. Garde cette idée : elle reviendra avec une formule.
:::

## Le point d'équilibre d'une courbe {#S2}

:::predire ref=K05 kp=PROB-201.C2:moyenne confiance=oui titre="Une forme qui penche"
Hors saison, la demande change de forme. Imagine la densité découpée dans du carton, posée sur un doigt.
--- apres ---
La moyenne est le **point d'équilibre** du carton. Reste à le calculer.
:::

:::manipuler modele=loi famille=finie valeurs=20,60,100,140,180 probas=0.36,0.28,0.2,0.12,0.04 seuil=100 seuil_min=0 seuil_max=200 seuil_pas=20 nom_x="demande" masquer=esperance ref=K06 kp=PROB-201.C2:moyenne titre="Cinq tranches de carton"
Coupe la densité en cinq tranches de $40$ kg. Tu retrouves une loi discrète, et une moyenne que tu sais faire.
--- apres ---
$68$ kg avec cinq tranches. Avec cent tranches, ce serait plus juste. Avec une infinité, c'est une **intégrale**.
:::

:::exemple ref=K07 kp=PROB-201.C2:moyenne pourquoi_apres=1 titre="Des tranches infiniment fines"
Demande décroissante : $f(x) = \frac{200 - x}{20\,000}$ entre $0$ et $200$ kg.
--- etape but="Peser une tranche" ---
Sa valeur $x$, fois sa probabilité $f(x)\,\mathrm{d}x$.
--- etape but="Additionner toutes les tranches" ---
$\int_0^{200} \frac{200x - x^2}{20\,000}\,\mathrm{d}x = \frac{1}{20\,000}\left(4\,000\,000 - \frac{8\,000\,000}{3}\right)$.
--- etape but="Lire et contrôler" ---
$\frac{200}{3} \approx 66{,}7$ kg : au tiers, du côté lourd.
:::

:::carte ref=K08/1 kp=PROB-201.C2:moyenne lire=def-esperance figure=pivot titre="L'espérance d'une densité"
$$E(X) = \int_{-\infty}^{+\infty} x\,f(x)\,\mathrm{d}x$$
Hors de l'intervalle annoncé, $f$ vaut $0$ : l'intégrale s'y réduit. Les livres écrivent souvent $\mathbb{E}[X]$.
:::

:::piege ref=K09 kp=PROB-201.C2:moyenne confiance=oui titre="Trois centres pour une même forme"
Le plus fréquent, le milieu des soirs, le point d'équilibre : trois nombres différents.
--- apres ---
Avant de citer « le centre », dis **lequel**. Pour des salaires ou des dégâts, l'écart peut être énorme.
:::

:::estompe ref=K10 kp=PROB-201.C2:sans-moyenne montrer=0 titre="Une moyenne qui s'échappe"
**L'idée** : couper à $M$ heures, calculer, puis laisser $M$ grandir.
--- etape but="Couper à M" ---
$\int_1^M x \times \frac{1}{x^2}\,\mathrm{d}x = \left[\ln x\right]_1^M = \ln M$.
--- etape but="Essayer un grand M" ---
$\ln 1\,000 \approx 6{,}9$.
--- etape but="Laisser M grandir" ---
$\ln M$ n'a pas de plafond : la moyenne n'existe pas.
:::

:::recap refs=P1 titre="Sans regarder"
:::

## La moyenne d'un calcul n'est pas le calcul de la moyenne {#S3}

:::predire ref=K11 kp=PROB-201.C2:fonction confiance=oui titre="Le camion de livraison"
La glace part en camion. Le chauffeur annonce une durée à partir de sa vitesse moyenne.
--- apres ---
Prendre la moyenne, puis calculer : c'est rapide, et souvent faux. Il faut **calculer, puis prendre la moyenne**.
:::

:::estompe ref=K12 kp=PROB-201.C2:fonction montrer=0 titre="Calculer d'abord, moyenner ensuite"
**L'idée** : chaque vitesse $v$ donne une durée. On pèse les durées par la densité des vitesses.
--- etape but="La densité des vitesses" ---
$\frac{1}{100 - 50} = 0{,}02$.
--- etape but="Peser les durées" ---
$\int_{50}^{100} \frac{6\,000}{v} \times 0{,}02\,\mathrm{d}v = 120\ln 2 \approx 83{,}2$ min.
:::

:::carte ref=K13/1 kp=PROB-201.C2:fonction lire=prop-transfert titre="Pas besoin d'une nouvelle densité"
$$E(g(X)) = \int_{-\infty}^{+\infty} g(x)\,f(x)\,\mathrm{d}x$$
On garde la densité de $X$, on change seulement ce que l'on pèse. $E(X^k)$ s'appelle le **moment d'ordre** $k$.
:::

:::piege ref=K14 kp=PROB-201.C2:fonction confiance=oui titre="Quand a-t-on le droit ?"
Parfois, le raccourci du chauffeur est juste. Une seule de ces quantités le permet à coup sûr.
--- apres ---
Une droite traverse la moyenne, une courbe la déforme. Prix, durées, intérêts : presque tout est courbe.
:::

:::recap refs=P2,K08/2 titre="Sans regarder"
:::

## Mesurer l'étalement {#S4}

:::predire ref=K15 kp=PROB-201.C2:variance titre="À quelle distance du centre ?"
Deux demandes peuvent avoir la même moyenne, l'une tranquille, l'autre folle. Commençons par `random()`.
--- apres ---
Même recette que dans le premier cours : la moyenne des carrés, moins le carré de la moyenne. Seules les sommes deviennent des intégrales.
:::

:::estompe ref=K16 kp=PROB-201.C2:variance montrer=0 titre="L'étalement de random()"
**L'idée** : $V(U) = E(U^2) - E(U)^2$, puis la racine.
--- etape but="La moyenne des carrés" ---
$\int_0^1 u^2\,\mathrm{d}u = \frac13$.
--- etape but="Retirer le carré de la moyenne" ---
$\frac13 - \frac14 = \frac{1}{12}$.
--- etape but="Prendre la racine" ---
$\sigma = \sqrt{\frac{1}{12}} \approx 0{,}289$.
:::

:::carte ref=K17 kp=PROB-201.C2:variance lire=def-variance titre="Variance et écart-type"
$$V(X) = E(X^2) - E(X)^2 \qquad \sigma = \sqrt{V(X)}$$
La variance est en kg², l'écart-type en kg. Essaie sur la demande décroissante.
:::

:::carte ref=K18/1 kp=PROB-201.C2:affine lire=prop-affine titre="Étirer et décaler"
$E(aX + b) = aE(X) + b$, et $V(aX + b) = a^2V(X)$. Le décalage $b$ disparaît : il déplace tout le monde ensemble.
:::

:::carte ref=K19/1 kp=PROB-201.C2:affine lire=prop-uniforme titre="Toutes les uniformes d'un coup"
Une uniforme sur $[a \,; b]$, c'est $a + (b - a)U$. Sa moyenne est le milieu, sa variance $\frac{(b - a)^2}{12}$. Aucune intégrale à refaire.
:::

:::piege ref=K20 kp=PROB-201.C2:affine confiance=oui titre="Centrer, réduire"
Retirer la moyenne, c'est **centrer**. Diviser par l'écart-type, c'est **réduire**.
--- apres ---
Moyenne $0$, écart-type $1$, même silhouette. On change l'unité, pas la loi.
:::

:::piege ref=K21 kp=PROB-201.C2:sans-moyenne confiance=oui titre="Une moyenne, mais pas de variance"
La panne à la moyenne infinie n'était pas un cas isolé.
--- apres ---
Sur ces lois, un seul très grand cas peut écraser tous les autres. Les krachs et les catastrophes leur ressemblent parfois.
:::

:::recap refs=P3,K13/2 titre="Sans regarder"
:::

## Quand quelque chose coupe le gain {#S5}

:::predire ref=K22 kp=PROB-201.C2:coupee confiance=oui titre="Le stock coupe la vente"
Retour à l'atelier. Demande uniforme, $100$ en moyenne ; $100$ kg préparés.
--- apres ---
Les bons soirs sont coupés, les mauvais restent entiers. C'est l'erreur du chauffeur, sous un autre costume.
:::

:::estompe ref=K23 kp=PROB-201.C2:coupee montrer=0 titre="Deux sortes de soirs"
**L'idée** : couper l'intégrale là où la règle change.
--- etape but="Les soirs faibles" ---
On vend $x$ : $\int_0^{100} \frac{x}{200}\,\mathrm{d}x = 25$.
--- etape but="Les soirs forts" ---
On vend $100$, une fois sur deux : $50$.
--- etape but="Additionner" ---
$25 + 50 = 75$ kg.
:::

:::carte ref=K24 kp=PROB-201.C2:coupee titre="Des kilos numérotés"
Autre façon de voir. Colle un numéro sur chaque kilo, de $0$ à $q$. Les clients prennent toujours le plus petit numéro.
:::

:::carte ref=K25/1 kp=PROB-201.C2:coupee lire=prop-coupee figure=coupee titre="Additionner les chances de partir"
Le kilo numéro $t$ part si la demande dépasse $t$. La vente moyenne est donc
$$E(\min(D \,; q)) = \int_0^q P(D > t)\,\mathrm{d}t.$$
Une seule aire, sans couper en deux.
:::

:::manipuler modele=fonction famille=trinome a=-0.0125 b=4 c=0 x=100 x_min=0 x_max=200 x_pas=10 nom_x="quantité préparée" nom_y="gain moyen" unite_x=kg unite_y=€ sans=racines,delta,formule masquer=sommet ref=K26 kp=PROB-201.C2:coupee titre="Le sommet du gain"
Cinq euros par kilo vendu, un euro par kilo préparé. Déplace la quantité jusqu'au meilleur gain moyen.
--- apres ---
Le sommet est plat : à $150$ ou $170$ kg, on perd à peine plus d'un euro. Mieux vaut une bonne règle qu'un calcul au gramme.
:::

:::python kp=PROB-201.C2:coupee titre="Laisser la machine essayer"
```python
prix = 5
cout = 1
meilleur = 0
choix = 0
for q in range(0, 201, 10):
    vendu = q - q * q / 400
    gain = prix * vendu - cout * q
    if gain > meilleur:
        meilleur = gain
        choix = q
print(choix, meilleur)
```
```sortie
160 320.0
```
--- apres ---
Change `cout` ou `prix`, puis relance : la bonne quantité bouge. Tu vas trouver la règle qu'elle suit.
:::

:::carte ref=K27/1 kp=PROB-201.C2:coupee lire=prop-quantite titre="La règle du dernier kilo"
Le dernier kilo rapporte $\text{prix} \times P(D > q)$ et coûte $\text{coût}$. À l'équilibre :
$$P(D > q) = \frac{\text{coût}}{\text{prix}}$$
La quantité à préparer est un **quantile** de la demande.
:::

:::pont ref=K28 kp=PROB-201.C2:coupee domaine=finance titre="Le même gain coupé, en bourse"
Un contrat qui verse ce qui dépasse un prix fixé, et jamais rien de négatif, s'appelle une **option d'achat**.
--- apres ---
Si le prix finissait à sa moyenne, le contrat ne verserait rien. Il vaut pourtant $2{,}5$ € : il ne garde que les bons côtés du hasard.
:::

:::travail duree=30 titre="Une quantité à décider"
Trouve une vraie décision de quantité : des plats pour une soirée, des tee-shirts, des places réservées.
--- grille ---
- Le coût d'une unité en trop et le manque à gagner d'une unité en moins sont chiffrés.
- La demande est encadrée : un minimum, un maximum, une forme.
- La quantité vient de la règle du dernier, pas de la moyenne.
- Une phrase dit ce qui la ferait changer.
--- apres ---
Compare avec ce que tu aurais décidé d'instinct. L'écart te dit quelle erreur tu crains le plus.
:::

:::recap refs=P4,K18/2,K25/2 titre="Sans regarder"
:::

## Comme un quant {#S6}

:::carte ref=K33 kp=PROB-201.C2:coupee titre="À toi : le coût double"
**Par où attaquer** : la règle du dernier kilo, puis le gain avec les quantités moyennes.
:::

:::carte ref=K29 kp=PROB-201.C2:fonction titre="À toi : la tige coupée, encore"
**Nomme** le petit morceau. **Encadre**. **Calcule**. **Contrôle** : un quotient n'est pas une droite.
:::

:::carte ref=K30 kp=PROB-201.C2:coupee titre="À toi : même moyenne, autre valeur"
**Par où attaquer** : les prix sous $100$ € comptent pour zéro, pas pour une perte.
:::

:::carte ref=K31 kp=PROB-201.C2:coupee titre="À toi : garder ou relancer ?"
**Par où attaquer** : combien vaut, en moyenne, ce que tu n'as pas encore vu ?
:::

:::carte ref=K32 kp=PROB-201.C2:variance titre="À toi : le meilleur résumé"
**Par où attaquer** : développe le carré, et regarde ce qui dépend de $c$.
:::

:::carte ref=K34 kp=PROB-201.C2:fonction confiance=oui titre="À toi : la ligne fausse"
Écoute un candidat répondre. Tout sonne bien. Une ligne ne tient pas.
:::
