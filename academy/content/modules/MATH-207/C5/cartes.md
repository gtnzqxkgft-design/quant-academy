## Un débit nul, un litre dehors {#S1}

:::mission ref=K01 kp=MATH-207.C5:integrale retour=S5 titre="Quelle réserve pour la pompe ?"
Tu dimensionnes le réservoir d'une pompe inventée. Le technicien propose de le supprimer.
--- apres ---
Une limite prise instant par instant ne dit rien du total. Pour passer de l'une à l'autre, il suffit, avec des fonctions continues sur un segment fixé, que le plus grand écart tende vers 0. Ce n'est pas toujours nécessaire.
:::

:::predire ref=K02 kp=MATH-207.C5:simple titre="Une courbe qui s'écrase"
Suis un point à la fois, puis le dernier.
--- apres ---
Des courbes sans trou, et une limite qui saute. La limite point par point peut perdre la continuité.
:::

## Point par point {#S2}

:::carte ref=K03/1 kp=MATH-207.C5:simple lire=def-simple titre="Un point fixé, une suite de nombres"
Une fois $x$ fixé, il ne reste qu'une suite ordinaire.
:::

:::exemple ref=K04/3 kp=MATH-207.C5:simple pourquoi_apres=1 titre="Le rang utile en un point"
Au point 0,8, avec le seuil 0,3.
--- etape but="Descendre" ---
$0{,}8^4 \approx 0{,}41$, puis $0{,}8^5 \approx 0{,}33$ : pas encore.
--- etape but="Passer sous le seuil" ---
$0{,}8^6 \approx 0{,}26$. Le premier rang est 6.
--- etape but="La lecture" ---
Plus près de 1, il faudrait attendre plus longtemps.
:::

:::manipuler ref=K05 kp=MATH-207.C5:simple modele=fonction famille=exponentielle u0=100 taux=-0.5 x=0 x_min=0 x_max=10 x_pas=1 y_min=0 y_max=100 niveau=12.5 nom_x="rang n" nom_y="hauteur, en %" sans=formule masquer=antecedent titre="Regarder un seul point descendre"
Ici, $x$ ne bouge pas. C'est le rang qui avance.
--- apres ---
Un autre point donnerait une autre courbe, et un autre rang.
:::

:::carte ref=K06 kp=MATH-207.C5:simple titre="L'ordre des mots"
Lis la définition en notant qui est choisi avant qui.
:::

:::estompe ref=K07 kp=MATH-207.C5:simple montrer=0 titre="Un saut en zéro"
**L'idée** : le point 0 ne voit pas passer $n$.
--- etape but="Le point 0" ---
$\frac{6}{2} = 3$.
--- etape but="Un point voisin" ---
$\frac{6}{2 + 2} = 1{,}5$ au rang 200.
--- etape but="Le même point, plus tard" ---
Le dénominateur grandit sans fin : 0.
:::

:::recap refs=P1,K04/1 kp=MATH-207.C5:simple titre="Limite en un point"
:::

## Le pire écart {#S3}

:::predire ref=K09 kp=MATH-207.C5:uniforme titre="Le point le plus en retard"
Tu as le droit de choisir $x$ après avoir vu le rang.
--- apres ---
À chaque rang, un point est encore en retard. La borne supérieure des écarts mesure ce retard : on la note $\lVert f_n - f \rVert_\infty$.
:::

:::carte ref=K10/1 kp=MATH-207.C5:uniforme lire=def-uniforme titre="Un seul nombre par rang"
La norme uniforme résume tout l'intervalle par son plus grand écart.
:::

:::carte ref=K13 kp=MATH-207.C5:uniforme titre="La marche à suivre"
Deux limites interviennent, à deux moments différents.
:::

:::estompe ref=K11 kp=MATH-207.C5:uniforme montrer=0 titre="La bosse qui glisse"
**L'idée** : suivre la bosse, au lieu de rester sur place.
--- etape but="Un point fixé" ---
Le bas grandit plus vite que le haut : 0.
--- etape but="Le point qui suit la bosse" ---
$\frac{1}{1 + 1} = 0{,}5$.
--- etape but="La conclusion" ---
Le plus grand écart ne tend pas vers 0.
:::

:::carte ref=K12/1 kp=MATH-207.C5:uniforme titre="Une bosse qui baisse"
Presque la même formule, avec un $n$ de moins en haut.
:::

:::carte ref=K14/1 kp=MATH-207.C5:uniforme titre="Couper le bord"
On s'arrête avant 1, là où rien n'est en retard longtemps.
:::

:::piege ref=K15 kp=MATH-207.C5:uniforme confiance=oui titre="Tous les segments, ou l'intervalle entier ?"
Compare les normes, pas les points.
--- apres ---
Une convergence uniforme se dit avec son intervalle. Changer l'intervalle peut changer la réponse.
:::

:::recap refs=P2,K12/2 kp=MATH-207.C5:uniforme titre="Plus grand écart"
:::

## La continuité passe à la limite {#S4}

:::predire ref=K20 kp=MATH-207.C5:continue titre="Un saut à la limite"
Imagine une bande fine autour de la limite, et une courbe sans trou qui doit y tenir.
--- apres ---
Reste à démontrer la phrase qui sert ici : une limite uniforme de fonctions continues est continue.
:::

:::carte ref=K16/1 kp=MATH-207.C5:continue titre="Un détour en trois morceaux"
On ne sait rien de $f$ directement. On passe par $f_N$.
:::

:::carte ref=K18 kp=MATH-207.C5:continue titre="Choisir le bon détour"
Pour chaque pas, demande-toi quelle hypothèse le rend petit.
:::

:::carte ref=K17 kp=MATH-207.C5:continue lire=prop-continue titre="La démonstration, ligne par ligne"
Chaque ligne se sert de ce que les précédentes ont donné.
:::

:::estompe ref=K19 kp=MATH-207.C5:continue montrer=0 titre="La même preuve, avec des nombres"
**L'idée** : partager $\varepsilon$, choisir le rang, puis le voisinage.
--- etape but="Partager" ---
$1{,}5 \div 3 = 0{,}5$.
--- etape but="Le rang" ---
$\frac{3}{6} = 0{,}5$, donc $N = 6$.
--- etape but="Le voisinage" ---
$0{,}5 \div 2{,}5 = 0{,}2$.
:::

:::piege ref=K22 kp=MATH-207.C5:continue confiance=oui titre="Une preuve qui a l'air juste"
Note, à chaque ligne, ce qui dépend de quoi.
--- apres ---
Un rang commun à tous les points : voilà ce que l'hypothèse uniforme apporte à la preuve.
:::

:::carte ref=K21 kp=MATH-207.C5:continue titre="Retirer l'autre hypothèse"
Gardons la convergence uniforme. Que se passe-t-il si les $f_n$ ne sont plus continues ?
:::

:::recap refs=P3,K16/2 kp=MATH-207.C5:continue titre="Trois morceaux"
:::

## Limite et intégrale {#S5}

:::carte ref=K23/1 kp=MATH-207.C5:integrale lire=prop-integrale titre="Un rectangle pour majorer"
Deux courbes qui se suivent de près enferment peu d'aire entre elles.
:::

:::carte ref=K26 kp=MATH-207.C5:integrale titre="Cinq lignes, cinq raisons"
La limite uniforme $f$ est continue, donc son intégrale existe.
:::

:::carte ref=K25/1 kp=MATH-207.C5:integrale titre="Échanger, puis calculer"
Vérifie d'abord que l'échange est permis.
:::

:::estompe ref=K24 kp=MATH-207.C5:integrale montrer=0 titre="La pompe, en triangle"
**L'idée** : la base rétrécit, le sommet monte.
--- etape but="La base" ---
$\frac{4}{10} = 0{,}4$.
--- etape but="L'aire" ---
$\frac{0{,}4 \times 30}{2} = 6$.
--- etape but="La limite" ---
Chaque point finit hors de la base : fonction nulle, aire 0.
:::

:::piege ref=K29 kp=MATH-207.C5:integrale confiance=oui titre="Le chemin inverse"
Les intégrales convergent. Peut-on remonter à la norme ?
--- apres ---
Une condition suffisante n'est pas une condition nécessaire. L'échange peut marcher par un autre chemin.
:::

:::recap refs=P4,K25/2 kp=MATH-207.C5:integrale titre="Échange"
:::

## Comme en entretien {#S6}

:::carte ref=K08 kp=MATH-207.C5:simple titre="Donner un exemple tout de suite"
Teste chaque suite en 0, puis en un autre point.
:::

:::estompe ref=K27 kp=MATH-207.C5:uniforme montrer=0 titre="Trouver le sommet"
**L'idée** : le facteur $1 - x$ écrase le bord où $x^n$ traîne.
--- etape but="La place, au rang 4" ---
$4 - 5x = 0$, donc $x = 0{,}8$.
--- etape but="La hauteur, au rang 4" ---
$0{,}8^4 \times 0{,}2 = 0{,}08192$.
--- etape but="À tous les rangs" ---
$f_n'(x) = x^{n-1}(n - (n+1)x)$ change de signe en $\frac{n}{n+1}$ : c'est le maximum. Sa hauteur est au plus $\frac{1}{n+1}$, qui tend vers 0.
:::

:::predire ref=K28 kp=MATH-207.C5:continue titre="Le théorème à l'envers"
Cherche un exemple avant de répondre.
--- apres ---
Un seul contre-exemple suffit pour refuser une phrase générale. Garde la bosse qui glisse en mémoire.
:::

:::estompe ref=K30 kp=MATH-207.C5:integrale montrer=0 titre="Un triangle qui s'aplatit"
**L'idée** : de moins en moins haut, de plus en plus long.
--- etape but="La hauteur" ---
$\frac{4}{50} = 0{,}08$.
--- etape but="L'aire" ---
$\frac{4n}{2} \times \frac{4}{n} = 8$.
--- etape but="L'hypothèse absente" ---
La longueur de l'intervalle n'est pas fixée.
:::

:::recap refs=K10/2,K23/2 kp=MATH-207.C5:integrale titre="Hauteur et longueur"
:::
