## Dans le brouillard {#S1}

:::mission ref=K01 kp=MATH-203.C5:gradient retour=S6 titre="Perdu en montagne"
Jusqu'ici, tu résolvais des équations. Avec mille variables, personne ne les résout à la main.
--- apres ---
Tu sais maintenant ce que fait un ordinateur quand il « optimise » : il marche dans le brouillard, un pas après l'autre. Et tu sais surtout quand **ne pas** le croire.
:::

:::predire ref=K02 kp=MATH-203.C5:gradient confiance=oui titre="Le bon réflexe"
Une règle très simple : la longueur du pas suit la pente.
--- apres ---
Nouvelle position = position − pas × pente. Une ligne de calcul, et c'est toute la méthode.
:::

:::estompe ref=K03 kp=MATH-203.C5:gradient montrer=1 parties=b titre="Tes deux premiers pas"
Le fond est en 3. Fais semblant de ne pas le savoir.
--- etape but="Premier pas" ---
Pente en $8$ : $10$. Position : $8 - 0{,}1 \times 10 = 7$.
--- etape but="Deuxième pas" ---
Le terrain a changé : on sent de nouveau la pente.
:::

:::carte ref=K04/1 kp=MATH-203.C5:gradient lire=def-descente titre="À toi : un pas"
Pente, puis pas, puis nouvelle position.
:::

:::recap refs=K04/2,P2 kp=MATH-203.C5:gradient titre="Sans regarder"
:::

## La taille du pas {#S2}

:::manipuler ref=K05 kp=MATH-203.C5:pas modele=fonction famille=affine m=-2 p=1 x=0.1 x_min=0 x_max=1.5 x_pas=0.1 nom_x="pas h" nom_y="facteur" sans=formule masquer=racines titre="Le facteur magique"
Change le pas. Le facteur dit ce que devient ta distance au fond.
:::

:::classer ref=K06 kp=MATH-203.C5:pas titre="Trois pas, trois destins"
Calcule le facteur $1 - 2h$. Regarde son signe, puis sa taille.
--- apres ---
Trop petit, on s'ennuie. Trop grand, on s'envole.
:::

:::piege ref=K07 kp=MATH-203.C5:pas confiance=oui figure=trois-pas titre="Ça monte !"
--- apres ---
Quand une descente remonte, le premier suspect est toujours le pas.
:::

:::carte ref=K08/1 kp=MATH-203.C5:pas lire=prop-pas titre="À toi : la limite"
Le facteur ne doit jamais dépasser 1 en taille.
:::

:::recap refs=K08/2,P1 kp=MATH-203.C5:pas titre="Sans regarder"
:::

## La forme de la vallée {#S3}

:::predire ref=K09 kp=MATH-203.C5:vallee confiance=oui titre="Le long couloir"
Deux directions, un seul pas.
--- apres ---
Ce n'est pas la profondeur qui ralentit. C'est la forme.
:::

:::exemple ref=K10 kp=MATH-203.C5:vallee pourquoi_apres=2 figure=zigzag titre="Un pas pour deux"
Chaque direction a sa courbure, donc son propre facteur.
--- etape but="La direction douce" ---
Courbure $1$.
--- etape but="La direction raide" ---
Courbure $9$ : le même pas agit neuf fois plus.
--- etape but="Un pas un peu plus grand" ---
$h = 0{,}3$ semble à peine plus grand que $0{,}2$.
:::

:::carte ref=K11 kp=MATH-203.C5:vallee titre="Qui décide ?"
Tu connais déjà ces courbures : ce sont les valeurs propres du chapitre 2.
:::

:::carte ref=K12/1 kp=MATH-203.C5:vallee titre="À toi : la vitesse d'une vallée"
Même avec le meilleur pas, la forme impose sa loi.
:::

:::piege ref=K13 kp=MATH-203.C5:vallee confiance=oui titre="Des euros et des millions"
--- apres ---
Mettre les variables à la même échelle : le geste le plus simple, et souvent le plus rentable.
:::

:::recap refs=K12/2,K04/3 kp=MATH-203.C5:vallee titre="Sans regarder"
:::

## Newton {#S4}

:::predire ref=K14 kp=MATH-203.C5:newton confiance=oui titre="Un sens de plus"
La pente dit dans quel sens aller. Qui dit **jusqu'où** ?
--- apres ---
Newton remplace la fonction par la parabole qui lui ressemble le plus, puis saute au fond de cette parabole.
:::

:::exemple ref=K15 kp=MATH-203.C5:newton pourquoi_apres=2 titre="En un seul saut"
Pente divisée par courbure : voilà la longueur du saut.
--- etape but="La pente" ---
$f'(x) = 4x - 12$.
--- etape but="La courbure" ---
On dérive encore une fois.
--- etape but="Le saut" ---
Position moins pente sur courbure.
:::

:::estompe ref=K16 kp=MATH-203.C5:newton montrer=1 parties=b,c titre="De plus en plus vite"
$f(x) = x - \ln x$ n'est pas une parabole. Il faut plusieurs sauts.
--- etape but="Premier saut" ---
$2 \times 0{,}5 - 0{,}5^2 = 0{,}75$.
--- etape but="Deuxième saut" ---
Même formule, à partir de $0{,}75$.
--- etape but="Et ensuite ?" ---
Compare les distances au fond : $0{,}5$, puis $0{,}25$, puis $0{,}0625$.
:::

:::piege ref=K17 kp=MATH-203.C5:newton confiance=oui titre="Un départ trop loin"
--- apres ---
On commence souvent par quelques pas de gradient, prudents, et l'on passe à Newton près du fond.
:::

:::carte ref=K18/1 kp=MATH-203.C5:newton lire=def-newton titre="À toi : le saut"
Trois nombres suffisent.
:::

:::carte ref=K19 kp=MATH-203.C5:newton titre="Le prix de la vitesse"
Si Newton est si rapide, pourquoi ne pas l'utiliser partout ?
:::

:::recap refs=K18/2,P3 kp=MATH-203.C5:newton titre="Sans regarder"
:::

## Savoir s'arrêter {#S5}

:::predire ref=K20 kp=MATH-203.C5:arret confiance=oui titre="Arrivé, ou pas ?"
Tu ne vois toujours rien.
--- apres ---
On arrête quand la pente passe sous un petit seuil choisi à l'avance.
:::

:::piege ref=K21 kp=MATH-203.C5:arret confiance=oui titre="Il ne bouge plus"
--- apres ---
Ne confonds pas « je suis arrivé » et « j'avance trop lentement ».
:::

:::classer ref=K22 kp=MATH-203.C5:arret titre="Que dit la machine ?"
Lis bien la raison de l'arrêt.
--- apres ---
Beaucoup de mauvaises décisions viennent d'un message que personne n'a lu.
:::

:::carte ref=K23 kp=MATH-203.C5:arret titre="La distance qui fond"
Chaque pas garde 80 % de la distance.
:::

:::carte ref=K24 kp=MATH-203.C5:arret titre="Combien de pas ?"
Tu veux trois chiffres exacts de plus.
:::

:::recap refs=P4,K12/3 kp=MATH-203.C5:arret titre="Sans regarder"
:::

## Sur la machine {#S6}

:::python kp=MATH-203.C5:vallee titre="Quatre vallées, quatre durées"
```python
def descente(k):
    # vallée : (x² + k y²) / 2, courbures 1 et k
    h = 2 / (1 + k)          # le meilleur pas
    x, y, n = k, 1.0, 0
    while max(abs(x), abs(k * y)) > 1e-6:
        x, y = x - h * x, y - h * k * y
        n += 1
    return n

for k in [3, 9, 99, 999]:
    print("courbures 1 et", k, ":", descente(k), "pas")
```
```sortie
courbures 1 et 3 : 22 pas
courbures 1 et 9 : 72 pas
courbures 1 et 99 : 912 pas
courbures 1 et 999 : 10351 pas
```
--- apres ---
Remplace `2 / (1 + k)` par `2.1 / k` et ajoute une limite au nombre de pas : tu verras la descente s'envoler.
:::

:::carte ref=K25 kp=MATH-203.C5:vallee titre="Lire la sortie"
Une vallée dix fois plus allongée, avec le même programme.
:::

:::carte ref=K26 kp=MATH-203.C5:arret titre="Et les limites ?"
Tu connais les limites du chapitre 4. La descente, elle, ne les voit pas.
:::

:::piege ref=K27 kp=MATH-203.C5:arret confiance=oui titre="Deux départs, deux arrivées"
--- apres ---
Avant de croire un optimum, une question : la fonction est-elle convexe ? Sinon, on multiplie les départs.
:::

:::recap refs=K08/3,K18/3 kp=MATH-203.C5:pas titre="Sans regarder"
:::

## Comme un quant {#S7}

:::exemple ref=K28 kp=MATH-203.C5:gradient pourquoi_apres=2 titre="Trouver un bêta sans formule"
Une erreur à rendre la plus petite possible, un seul nombre à régler.
--- etape but="Sentir la pente" ---
$E'(b) = 10b - 12$.
--- etape but="Avancer" ---
Contre la pente, avec le pas $0{,}05$.
--- etape but="Contrôler" ---
Ici, on peut calculer le fond exact.
:::

:::pont ref=K30 kp=MATH-203.C5:pas domaine=ia titre="Apprendre, c'est descendre"
Des millions de réglages, une erreur à réduire, et la même ligne de calcul que la tienne.
:::

:::carte ref=K31 kp=MATH-203.C5:newton titre="« Gradient ou Newton ? »"
Le jury attend une réponse nuancée, en une phrase.
:::

:::carte ref=K29 kp=MATH-203.C5:newton titre="Relis ce candidat"
Trois phrases, une seule erreur.
:::
