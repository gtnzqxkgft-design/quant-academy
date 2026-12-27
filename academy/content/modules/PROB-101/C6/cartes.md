## Succès ou échec, encore et encore {#S1}

:::mission ref=K01 kp=PROB-101.C6:cumul retour=S5 titre="60 opérations gagnantes sur 100 : talent ou hasard ?"
Tu dois décider s'il faut lui confier de l'argent. Choisis une réponse et indique ta confiance.
--- apres ---
Environ $3$ % : rare pour **une** personne. Mais si $50$ opérateurs jouaient à pile ou face, $1{,}4$ d'entre eux feraient aussi bien en moyenne, et il y aurait $76$ % de chances d'en trouver au moins un. Avant d'admirer un résultat, demande combien de personnes ont essayé.
:::

:::predire ref=K02 kp=PROB-101.C6:reconnaitre titre="De quoi a-t-on besoin ?"
Opérations gagnantes, prêts non remboursés, pièces défectueuses : partout, la même question.
--- apres ---
Compter des succès dans des épreuves identiques et sans lien : c'est la **loi binomiale**. Elle tient en deux nombres.
:::

:::carte ref=K03 kp=PROB-101.C6:reconnaitre lire=def-binomiale titre="La loi binomiale"
On répète $n$ fois la même épreuve, avec la même probabilité de succès $p$, sans lien d'une fois à l'autre. Le nombre $X$ de succès suit la **loi binomiale** $B(n ; p)$. Un « succès » est juste l'événement que l'on compte : ce peut être une panne.
:::

:::classer ref=K04 kp=PROB-101.C6:reconnaitre titre="Binomiale ou pas ?"
Trois conditions : $n$ fixé d'avance, $p$ constant, épreuves sans lien.
:::

:::piege ref=K05 kp=PROB-101.C6:reconnaitre confiance=oui titre="Un sondage sans remise"
--- apres ---
C'est pourquoi la taille du pays compte à peine dans la précision d'un sondage. Ce qui compte, c'est le nombre de personnes interrogées.
:::

:::recap refs=K03,P1 titre="Sans regarder"
:::

## Compter les chemins {#S2}

:::predire ref=K06 kp=PROB-101.C6:formule titre="Trois trajets, un seul bilan"
Deux hausses et une baisse, dans trois ordres différents.
--- apres ---
Seul le nombre de hausses compte. Il suffit donc de calculer la probabilité d'**un** trajet, puis de compter les trajets.
:::

:::estompe ref=K07 kp=PROB-101.C6:formule figure=arbre-binomial montrer=1 titre="La formule, démontrée"
L'idée : tous les trajets qui ont le même bilan se valent. On en pèse un, puis on les compte.
--- etape but="Dessiner" ---
Chaque épreuve ajoute un étage à l'arbre. L'arbre montre $n = 3$.
--- etape but="Peser un trajet" ---
$k$ branches de succès, $n - k$ branches d'échec : $p^k(1-p)^{n-k}$.
--- etape but="Compter les trajets" ---
On choisit les $k$ étages des succès parmi $n$ : $\binom nk$.
--- etape but="Additionner" ---
$$P(X = k) = \binom nk\,p^k(1-p)^{n-k}.$$
:::

:::exemple ref=K08 kp=PROB-101.C6:formule pourquoi_apres=1 titre="Cinq prêts, deux défauts"
Chacun des $5$ prêts a $10$ % de risque de défaut, sans lien (exemple fictif). Quelle est la probabilité d'avoir exactement deux défauts ?
--- etape but="Peser un trajet" ---
Deux défauts, trois remboursements : $0{,}1^2 \times 0{,}9^3 = 0{,}00729$.
--- etape but="Compter" ---
$\binom52 = 10$ façons de choisir les deux prêts.
--- etape but="Multiplier" ---
$P(X = 2) = 10 \times 0{,}00729 = 0{,}0729$, soit environ $7$ %.
:::

:::estompe ref=K09 kp=PROB-101.C6:formule montrer=1 titre="Trois hausses en quatre jours"
À toi de peser, de compter et de multiplier.
--- etape but="Reconnaître la loi" ---
$X$ suit la loi $B(4 ; 0{,}6)$.
--- etape but="Peser un trajet" ---
$0{,}6^3 \times 0{,}4 = 0{,}0864$.
--- etape but="Compter" ---
La baisse a $4$ places possibles.
--- etape but="Multiplier" ---
$4 \times 0{,}0864 = 0{,}3456$.
:::

:::piege ref=K10 kp=PROB-101.C6:formule confiance=oui titre="Trois sur six, forcément ?"
--- apres ---
« Le plus probable » et « probable » sont deux choses différentes. Plus il y a d'épreuves, plus l'écart se creuse : tu le verras à la fin.
:::

:::manipuler modele=loi famille=binomiale ref=K11 kp=PROB-101.C6:cumul titre="À partir de quand est-ce rare ?" n=8 p=0.5 seuil=4 seuil_min=0 seuil_max=8 seuil_pas=1 nom_x="nombre de piles"
Déplace le seuil. Le total affiché additionne tous les bâtons à partir de lui : c'est la probabilité que le hasard fasse **au moins** aussi bien.
--- apres ---
Un seuil fixé d'avance sépare ce que le hasard fait couramment de ce qu'il fait rarement. C'est la règle que tu appliquerais à un joueur, à un médicament ou à une stratégie.
:::

:::carte ref=K12 kp=PROB-101.C6:formule titre="À toi, sans aide"
Peser un trajet, compter les trajets, multiplier.
:::

:::exemple ref=K13 kp=PROB-101.C6:cumul pourquoi_apres=1 titre="Au moins deux défauts sur dix"
Dix prêts, $5$ % de risque chacun, sans lien (exemple fictif). Quelle est la probabilité d'au moins deux défauts ?
--- etape but="Choisir le chemin court" ---
Additionner $2$, $3$, …, $10$ défauts demande neuf calculs. Le contraire en demande moins.
--- etape but="Calculer le contraire" ---
$0{,}95^{10} \approx 0{,}599$ et $10 \times 0{,}05 \times 0{,}95^9 \approx 0{,}315$.
--- etape but="Retrancher" ---
$1 - 0{,}599 - 0{,}315 = 0{,}086$, soit environ $9$ %.
:::

:::pont ref=K14 kp=PROB-101.C6:formule domaine=finance titre="L'arbre qui évalue les options"
Un quant représente souvent un cours par un arbre : à chaque étape, il monte ou il baisse. Les trajets se rejoignent : hausse puis baisse donne le même prix que baisse puis hausse.
--- apres ---
Trois étapes, quatre prix finaux, pondérés par $1$, $3$, $3$ et $1$ trajets. Avec des centaines d'étapes très courtes, cet **arbre binomial** donne le prix d'une vraie option cotée. Tu en évalueras une en exercice.
:::

:::python kp=PROB-101.C6:cumul titre="Au moins trois piles en quatre lancers"
```python
trajets = [1, 4, 6, 4, 1]
un = 0.5**4
total = 0
for k in range(3, 5):
    part = trajets[k] * un
    total = total + part
print(total)
```
```sortie
0.3125
```
--- apres ---
La liste donne le nombre de trajets à $0$, $1$, $2$, $3$ et $4$ piles. Avec une pièce équilibrée, chaque trajet de quatre lancers a la même probabilité, `un`. La boucle prend $k = 3$, puis $k = 4$ : $0{,}25 + 0{,}0625 = 0{,}3125$.
:::

:::recap refs=K12,P2 titre="Sans regarder"
:::

## Le centre et la largeur {#S3}

:::predire ref=K15 kp=PROB-101.C6:centre titre="Deux défauts attendus"
La banque a prévu deux défauts. A-t-elle prévu juste ?
--- apres ---
Une bonne prévision ne se juge pas sur un seul résultat. Il faut donner le centre **et** la largeur.
:::

:::estompe ref=K16 kp=PROB-101.C6:centre montrer=1 titre="Le centre, démontré en deux lignes"
L'idée : un nombre de succès est une somme de compteurs, et les espérances s'additionnent toujours.
--- etape but="Découper" ---
$X = X_1 + \dots + X_n$ : un compteur par épreuve.
--- etape but="Un compteur" ---
$E(X_i) = 1 \times p + 0 \times (1 - p) = p$.
--- etape but="Additionner" ---
$E(X) = p + p + \dots + p = np$.
:::

:::manipuler modele=loi famille=binomiale ref=K17 kp=PROB-101.C6:largeur titre="Plus de lancers, quelle largeur ?" n=25 n_min=25 n_max=100 n_pas=25 p=0.5 nom_x="nombre de piles" masquer=esperance
Va de $25$ à $100$ lancers et suis l'écart-type. Le curseur s'arrête à $100$ : à toi de prolonger.
--- apres ---
$n$ fois $16$, écart-type fois $4$. Le hasard grandit, mais beaucoup moins vite que le nombre d'essais.
:::

:::carte ref=K18 kp=PROB-101.C6:largeur figure=trois-largeurs lire=prop-esperance titre="La largeur"
Un compteur a pour variance $p(1-p)$. Les épreuves sont sans lien, donc les variances s'additionnent :
$$V(X) = np(1-p), \quad \text{donc}$$
$$\sigma(X) = \sqrt{np(1-p)}.$$
En nombre, la loi s'élargit comme $\sqrt n$. En **proportion**, elle se resserre.
:::

:::exemple ref=K19 kp=PROB-101.C6:largeur pourquoi_apres=1 titre="55 jours gagnants sur 100 : chance ou talent ?"
Ta stratégie a gagné $55$ jours sur $100$ (exemple fictif). As-tu trouvé quelque chose ?
--- etape but="Imaginer le hasard seul" ---
Sans talent, le nombre de jours gagnants suit $B(100 ; 0{,}5)$ : centre $50$, écart-type $\sqrt{25} = 5$.
--- etape but="Mesurer l'écart" ---
Tu es à **un** écart-type du centre.
--- etape but="Chiffrer" ---
Le hasard fait au moins aussi bien dans $18$ % des cas : près d'une fois sur cinq.
--- etape but="Conclure" ---
Ces $100$ jours ne prouvent rien, ni dans un sens ni dans l'autre.
:::

:::carte ref=K20 kp=PROB-101.C6:largeur titre="Le même taux, dix fois plus longtemps"
Repère : avec beaucoup d'épreuves, le hasard reste à moins de deux écarts-types du centre environ $95$ fois sur $100$.
:::

:::piege ref=K21 kp=PROB-101.C6:largeur confiance=oui titre="Le nombre et la proportion"
--- apres ---
En nombre, l'écart habituel grandit : de $5$ à $50$ piles. En proportion, il fond. Celui qui attend que « ça s'équilibre » confond les deux.
:::

:::pont ref=K22 kp=PROB-101.C6:largeur domaine=ia titre="Combien d'images pour croire un score ?"
Deux modèles affichent $80$ % et $83$ % de réussite sur $100$ images. Le second est-il meilleur ? Avec un écart-type de $4$ points, impossible à dire.
--- apres ---
Un gain de $1$ point de précision coûte très cher en données. Avant de comparer deux scores, demande toujours sur combien d'exemples ils ont été mesurés.
:::

:::pont ref=K23 kp=PROB-101.C6:largeur domaine=physique titre="Pourquoi les photos de nuit ont du grain"
La lumière arrive par grains, les **photons**. Quand $p$ est minuscule, $1 - p$ vaut presque $1$, et $\sqrt{np(1-p)}$ devient presque $\sqrt{np}$.
--- apres ---
Peu de lumière, peu de photons, grandes fluctuations relatives : l'image a du grain. Avec cent fois plus de lumière, le grain est dix fois plus discret.
:::

:::recap refs=K18,P3 titre="Sans regarder"
:::

## Quand le modèle casse {#S4}

:::pont ref=K24 kp=PROB-101.C6:limites domaine=finance titre="Les tempêtes n'arrivent pas seules"
La loi binomiale suppose des épreuves sans lien. Vérifions sur un indice réel.
--- apres ---
On en a observé $52$ : deux fois plus que prévu. Les séances agitées se suivent. Un modèle qui les suppose indépendantes sous-estime les mauvaises semaines, celles qui ruinent.
:::

:::carte ref=K25 kp=PROB-101.C6:limites titre="À toi : tous ensemble, ou aucun"
Le même nombre de défauts en moyenne. La même largeur ?
:::

:::piege ref=K26 kp=PROB-101.C6:limites confiance=oui titre="Dix piles de suite"
--- apres ---
Un classement des meilleurs gérants, seul, ne prouve rien : il faut savoir combien de gérants ont été regardés. Un bon réflexe : recommencer l'expérience avec la même personne, **après** l'avoir choisie.
:::

:::recap refs=K25,P4 titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K27 kp=PROB-101.C6:formule titre="À toi : moitié pile, exactement"
Réponds d'abord sans calculer.
--- apres ---
La proportion se rapproche de $50$ %, mais le nombre **exact** devient de plus en plus improbable : les mêmes chances se partagent entre plus de résultats. $24{,}6$ % contre $8{,}0$ %.
:::

:::carte ref=K28 kp=PROB-101.C6:cumul titre="À toi : parier sur le double six"
Un pari célèbre chez les joueurs du dix-septième siècle. Le prendrais-tu à un contre un ?
--- apres ---
À un contre un, ce pari fait perdre de l'argent, d'un cheveu. Avec $25$ lancers, on passe à $50{,}6$ % et il devient bon. Le raisonnement rapide, $24 \times \dfrac{1}{36}$, compte plusieurs fois les parties où le double six sort deux fois.
:::

:::carte ref=K29 kp=PROB-101.C6:formule titre="À toi : une pièce de plus"
Il existe une solution sans aucun $\binom nk$.
--- apres ---
Tu as forcément plus de piles que lui, ou plus de faces, et jamais les deux. Pile et face jouent le même rôle : une chance sur deux. Une symétrie bien vue remplace une page de calcul.
:::

:::carte ref=K30 kp=PROB-101.C6:cumul titre="À toi : match court ou match long ?"
Le meilleur joueur a-t-il intérêt à faire durer ?
--- apres ---
Plus on répète, plus un petit avantage l'emporte sur la chance. Le meilleur veut un match long, le moins bon un match court. Un quant qui a un petit avantage cherche beaucoup de petits paris, pas un gros.
:::

:::carte ref=K31 kp=PROB-101.C6:largeur titre="À toi : combien de temps pour prouver un talent ?"
La question que tout quant se pose devant une stratégie. Compare deux vitesses.
--- apres ---
L'avantage grandit comme $n$, le hasard comme $\sqrt n$. Un avantage deux fois plus petit demande donc **quatre** fois plus d'opérations pour être prouvé. À une opération par jour de bourse, $2\,500$ opérations font près de dix ans.
:::
