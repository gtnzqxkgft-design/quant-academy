## Le saut {#S1}

:::mission ref=K01 kp=MATH-103.C2:continue retour=S5 titre="Le bénéfice qu'il ne faudrait pas gagner"
Un associé affolé : « Refuse la commande ! Un euro de bénéfice en plus et on change de taux d'impôt ! » Ce barème est réel ; le taux réduit est réservé aux petites sociétés qui remplissent certaines conditions. A-t-il raison de s'inquiéter ?
--- apres ---
Le taux saute de $15$ à $25$ %. L'impôt, lui, vaut $6\,375$ € des deux côtés de $42\,500$ € : il ne saute pas. Une fonction sans saut s'appelle une fonction **continue**.
:::

:::predire ref=K02 kp=MATH-103.C2:gauche-droite titre="Une minute de trop"
Tu regardes ta montre en revenant vers la voiture.
--- apres ---
Un même point, deux valeurs approchées : l'une en venant de la gauche, l'autre en venant de la droite. Cette fois, le prix saute vraiment.
:::

:::carte ref=K03 kp=MATH-103.C2:gauche-droite lire=def-gauche-droite figure=points-pleins titre="S'approcher par la gauche, par la droite"
La **limite à gauche** en $a$ se lit avec des $x$ plus petits que $a$ ; la **limite à droite**, avec des $x$ plus grands. Si les deux sont égales, c'est **la** limite en $a$. Sur un dessin, le point plein marque la valeur, le point vide ce qui manque.
:::

:::piege ref=K04/1 kp=MATH-103.C2:gauche-droite confiance=oui titre="Le point déplacé"
--- apres ---
La limite raconte ce qui se passe **autour** du point. La valeur raconte ce qui se passe **au** point. Elles peuvent se contredire.
:::

:::manipuler modele=fonction famille=affine m=2 p=-3 p_min=-4 p_max=6 p_pas=1 compare=trinome compare_a=1 compare_b=0 compare_c=1 x=3 x_min=0 x_max=5 sans=racines ref=K05 kp=MATH-103.C2:continue titre="Recoller les morceaux"
Avant $3$, la courbe est la droite ; à partir de $3$, c'est la parabole. Fais glisser la droite jusqu'à ce que les deux se rejoignent en $x = 3$.
--- apres ---
Recoller, c'est demander que la limite d'un côté soit égale à la valeur de l'autre. Une petite équation suffit.
:::

:::carte ref=K06 kp=MATH-103.C2:continue lire=def-continue titre="Le mot pour le dire : « continue »"
$f$ est **continue en** $a$ si sa limite en $a$ existe **et** vaut $f(a)$. Ni trou, ni saut, ni point déplacé. Elle est continue sur un intervalle si elle l'est en chacun de ses points : on trace sa courbe sans lever le crayon.
:::

:::classer ref=K07 kp=MATH-103.C2:continue titre="Continue, ou pas ?"
Calcule la hauteur de chaque morceau en $0$, puis compare.
:::

:::pont ref=K08 kp=MATH-103.C2:continue domaine=finance titre="Un impôt sans marche d'escalier"
L'impôt sur les sociétés est continu : c'est une droite, puis une droite plus raide, recollées en $42\,500$ €. Calcule-le par morceaux.
--- apres ---
Le bénéfice **après** impôt augmente donc toujours quand on gagne plus. D'autres aides ou barèmes sautent vraiment : là, un euro de trop peut coûter cher.
:::

:::recap refs=P1,K04/2 titre="Sans regarder"
:::

## Un réglage, une tolérance {#S2}

:::predire ref=K09 kp=MATH-103.C2:epsilon-delta titre="Le client, la machine et l'erreur"
Aucun réglage n'est exact. La question est de savoir quelle erreur on peut se permettre.
--- apres ---
Le client fixe la tolérance sur le **résultat**. Toi, tu en déduis la précision du **réglage**. C'est encore un jeu à deux, dans le même ordre qu'avec les suites.
:::

:::manipuler modele=limite f="x^2" en=3 limite=9 epsilon=0.61 delta=0.5 delta_min=0.05 delta_max=0.5 delta_pas=0.05 x_min=2 x_max=4 ref=K10 kp=MATH-103.C2:epsilon-delta titre="La tolérance de l'atelier"
La bande horizontale est la tolérance sur l'aire. Resserre la bande verticale, celle du côté, jusqu'à ce que la courbe ne sorte plus.
--- apres ---
Resserrer le réglage finit toujours par suffire. Si le client devient plus exigeant, tu resserres encore : voilà ce que veut dire « $x^2$ tend vers $9$ quand $x$ tend vers $3$ ».
:::

:::carte ref=K11 kp=MATH-103.C2:epsilon-delta lire=def-eps-delta titre="L'atelier, en une phrase"
La tolérance du client s'écrit $\varepsilon$ (« epsilon »), la précision de l'atelier s'écrit $\delta$ (« delta »). Un détail : on ne demande rien en $a$ lui-même, seulement tout près. Remets la phrase des livres dans l'ordre du jeu.
:::

:::piege ref=K12 kp=MATH-103.C2:epsilon-delta confiance=oui titre="Deux côtés, une seule distance"
--- apres ---
Une courbe n'est pas aussi raide des deux côtés. Le côté le plus exigeant décide. C'est la même idée que « le plus grand des deux rangs » : on prend ce qui satisfait tout le monde.
:::

:::estompe ref=K13 kp=MATH-103.C2:epsilon-delta montrer=0 titre="Une droite est continue : la preuve"
**L'idée** : mesurer combien la fonction grossit les écarts.
--- etape but="Mesurer l'écart du résultat" ---
$(3x + 1) - 7 = 3(x - 2)$ : la distance à $7$ est $3$ fois la distance $d$ entre $x$ et $2$.
--- etape but="Répondre à la tolérance" ---
$3d \leq m$ dès que $d \leq \dfrac{m}{3}$. On choisit $\delta = \dfrac{m}{3}$.
--- etape but="Conclure" ---
Pour chaque tolérance, il existe une précision : $3x + 1$ tend vers $7$, qui est sa valeur en $2$. La fonction est continue en $2$.
:::

:::predire ref=K14 kp=MATH-103.C2:prolonger titre="Juste à côté d'un point interdit"
En $3$, on lirait $\dfrac{0}{0}$ : aucun sens. Mais tout près, la calculatrice répond.
--- apres ---
La fonction n'a pas de valeur en $3$, mais elle a une limite. Il manque un seul point à la courbe : on peut le reboucher.
:::

:::exemple ref=K15 kp=MATH-103.C2:prolonger pourquoi_apres=2 titre="Boucher un trou"
Trouve la limite de $\dfrac{x^2 - 9}{x - 3}$ en $3$, sans calculatrice.
--- etape but="Factoriser le haut" ---
$x^2 - 9 = (x - 3)(x + 3)$ : le facteur qui s'annule apparaît en haut et en bas.
--- etape but="Simplifier" ---
Pour $x \neq 3$, il reste $x + 3$.
--- etape but="Passer à la limite" ---
$x + 3$ tend vers $6$. En choisissant $6$ comme valeur en $3$, on obtient une fonction continue.
:::

:::carte ref=K16 kp=MATH-103.C2:prolonger titre="À toi, sans aide : un autre trou"
Le haut s'annule au même endroit que le bas : c'est l'indice qui dit de factoriser.
:::

:::piege ref=K17 kp=MATH-103.C2:prolonger confiance=oui titre="Trou, ou mur ?"
--- apres ---
Haut et bas s'annulent : c'est peut-être un trou, factorise. Seul le bas s'annule : c'est un mur, la fonction part à l'infini. Regarde toujours le haut.
:::

:::pont ref=K18 kp=MATH-103.C2:continue domaine=physique titre="La glace qui fond"
Presque tout est continu dans la nature : une position, une vitesse, une température au cours du temps. Mais pas tout.
--- apres ---
La même chose se produit quand l'eau bout. Ces sauts ont un nom, les changements d'état, et ils servent à stocker de la chaleur sans changer de température.
:::

:::recap refs=P2,K06 titre="Sans regarder"
:::

## Vers l'infini {#S3}

:::predire ref=K19 kp=MATH-103.C2:asymptotes titre="Tout près, et très loin"
Une même formule, regardée à deux échelles.
--- apres ---
Deux comportements : un **mur** près de $3$, un **palier** très loin. La courbe est guidée par deux droites qu'elle ne dessine pas.
:::

:::carte ref=K20 kp=MATH-103.C2:asymptotes lire=def-infinie titre="Une limite infinie en un point"
$f$ tend vers $+\infty$ en $a$ par la droite si, pour tout plancher donné, $f(x)$ reste au-dessus dès que $x$ est assez près de $a$, à droite. Vers $-\infty$, c'est la même chose avec un plafond. Toute la difficulté est dans le **signe**.
:::

:::classer ref=K21 kp=MATH-103.C2:asymptotes titre="Vers le haut ou vers le bas"
Diviser par un nombre minuscule donne un nombre énorme. Reste à trouver son signe.
:::

:::carte ref=K22 kp=MATH-103.C2:asymptotes lire=def-asymptotes figure=quatre-branches titre="Les deux droites qui guident la courbe"
Une **asymptote verticale** est une droite $x = a$ près de laquelle la courbe part à l'infini. Une **asymptote horizontale** est une droite $y = \ell$ dont la courbe s'approche très loin. Une droite se donne par son équation, pas par un nombre seul.
:::

:::piege ref=K23 kp=MATH-103.C2:asymptotes confiance=oui titre="La droite qu'on ne toucherait jamais"
--- apres ---
« S'approche sans jamais toucher » est une phrase qu'on lit souvent. Elle est fausse : une limite ne dit rien de ce qui se passe en chemin.
:::

:::estompe ref=K24 kp=MATH-103.C2:asymptotes montrer=0 titre="Toutes les asymptotes d'une courbe"
D'abord les murs, puis le palier, puis les signes.
--- etape but="Chercher les murs" ---
$x^2 - x - 6 = (x + 2)(x - 3)$ s'annule en $-2$ et en $3$, et le haut n'y est pas nul.
--- etape but="Chercher le palier" ---
Les termes en $x^2$ commandent : $\dfrac{-2}{1} = -2$, donc $y = -2$.
--- etape but="Étudier un côté du mur" ---
Juste après $3$ : le haut est proche de $-13$, le bas petit et positif. La courbe plonge vers $-\infty$.
:::

:::pont ref=K25 kp=MATH-103.C2:asymptotes domaine=finance titre="Quand le taux s'approche de zéro"
Un titre qui verse la même somme pour toujours existe vraiment, sous le nom de rente perpétuelle. Son prix dépend du taux, et cette dépendance a un mur.
--- apres ---
Près de ce mur, une minuscule variation de taux déplace énormément le prix. C'est pourquoi les titres très longs sont si nerveux quand les taux sont bas.
:::

:::recap refs=P3,K16 titre="Sans regarder"
:::

## Forcément une solution {#S4}

:::predire ref=K26 kp=MATH-103.C2:valeurs-intermediaires titre="Passer par sept cents mètres"
Personne n'a suivi la randonneuse. On ne connaît que deux altitudes.
--- apres ---
Sans rien savoir du chemin, on est certain d'un passage. C'est la force de la continuité : elle prouve qu'une chose existe sans la montrer.
:::

:::manipuler modele=fonction famille=trinome a=1 b=1 c=-8 x=0 x_min=0 x_max=4 x_pas=0.5 sans=racines,delta,sommet ref=K27 kp=MATH-103.C2:valeurs-intermediaires titre="Quelque part entre deux"
Avance de demi en demi et surveille le signe de la hauteur. Où la courbe traverse-t-elle l'axe ?
--- apres ---
Tu n'as pas trouvé la solution, tu l'as **enfermée**. C'est déjà beaucoup : on peut maintenant resserrer.
:::

:::carte ref=K28 kp=MATH-103.C2:valeurs-intermediaires lire=prop-tvi titre="Le théorème des valeurs intermédiaires"
Si $f$ est **continue** sur $[a \, ; b]$, elle prend au moins une fois chaque valeur comprise entre $f(a)$ et $f(b)$. En particulier, si $f(a)$ et $f(b)$ sont de signes contraires, $f(x) = 0$ a une solution entre $a$ et $b$.
:::

:::piege ref=K29 kp=MATH-103.C2:valeurs-intermediaires confiance=oui titre="Changer de signe sans passer par zéro"
--- apres ---
Avant d'employer ce théorème, dis toujours à voix haute : « elle est continue sur cet intervalle, parce que… ». C'est l'hypothèse que tout le monde oublie.
:::

:::estompe ref=K30 kp=MATH-103.C2:valeurs-intermediaires montrer=0 titre="Prouver sans résoudre"
Aucune formule simple ne donne la solution. On va prouver qu'elle existe quand même.
--- etape but="Regarder un bout" ---
$f(0) = -2$ : négatif.
--- etape but="Regarder l'autre bout" ---
$f(1) = 1 + 5 - 2 = 4$ : positif.
--- etape but="Conclure" ---
$f$ est continue, comme tout polynôme : elle s'annule au moins une fois entre $0$ et $1$.
:::

:::predire ref=K31 kp=MATH-103.C2:dichotomie titre="Un seul calcul de plus"
Tu as droit à un calcul. Le milieu est le point le plus instructif, quelle que soit la réponse.
--- apres ---
Un calcul, et la moitié de l'intervalle disparaît. Recommence, et l'incertitude est divisée par quatre, par huit, par seize.
:::

:::carte ref=K32 kp=MATH-103.C2:dichotomie titre="Une méthode qu'une machine peut suivre"
La même suite de gestes, répétée, enferme la solution d'aussi près que l'on veut. C'est ainsi que l'on cherche un mot dans un dictionnaire de papier.
:::

:::estompe ref=K33 kp=MATH-103.C2:dichotomie montrer=0 titre="Combien de coupes ? La preuve"
**L'idée** : suivre la longueur de l'intervalle, sans s'occuper de la fonction.
--- etape but="Compter les premières coupes" ---
$\dfrac{L}{2}$, puis $\dfrac{L}{4}$, puis $\dfrac{L}{8}$.
--- etape but="Généraliser" ---
Après $n$ coupes : $\dfrac{L}{2^n}$. L'erreur ne dépasse jamais cette longueur.
--- etape but="Atteindre une précision" ---
$\dfrac{1}{2^n} \leq 0{,}01$ équivaut à $2^n \geq 100$ : $2^6 = 64$ ne suffit pas, $2^7 = 128$ suffit.
:::

:::python kp=MATH-103.C2:dichotomie titre="Trois coupes, et la machine s'arrête"
```python
a = 0
b = 1
for i in range(3):
    m = (a + b) / 2
    if m**3 + m - 1 < 0:
        a = m
    else:
        b = m
    print(a, b)
```
```sortie
0.5 1
0.5 0.75
0.625 0.75
```
:::

:::pont ref=K34 kp=MATH-103.C2:dichotomie domaine=finance titre="Le rendement d'une obligation"
On connaît le prix, on cherche le taux. Aucune formule ne le donne directement : il faut le traquer.
--- apres ---
Quand quelqu'un dit « cette obligation rend $6{,}76$ % », un programme a fait exactement ce que tu viens de faire, une trentaine de fois en un clin d'œil.
:::

:::recap refs=P4,K20 titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K35 kp=MATH-103.C2:dichotomie titre="Un nombre parmi un million"
Imagine la question la plus utile, celle qui élimine autant de nombres que la réponse soit oui ou non.
:::

:::carte ref=K36 kp=MATH-103.C2:valeurs-intermediaires titre="Deux points opposés de l'équateur"
Aucune donnée, aucune formule. Et pourtant, on peut répondre avec certitude.
:::

:::carte ref=K37 kp=MATH-103.C2:prolonger titre="Un trou bien caché"
Impossible de factoriser tout de suite. Souviens-toi de la différence de deux racines.
:::

:::carte ref=K38 kp=MATH-103.C2:valeurs-intermediaires titre="Dix kilomètres en quarante minutes"
La moyenne est de $4$ minutes par kilomètre. Cela oblige-t-il à quelque chose ?
:::

:::carte ref=K39 kp=MATH-103.C2:valeurs-intermediaires confiance=oui titre="Le point qui ne bouge pas"
Dessine un carré, puis une courbe qui part du bord gauche et arrive au bord droit, sans sortir du carré.
:::
