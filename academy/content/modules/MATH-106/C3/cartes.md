## Mieux que la tangente {#S1}

:::mission ref=K01 kp=MATH-106.C3:majorer retour=S7 titre="Une puce, deux opérations"
Une balise flotte loin de la côte, sur une petite batterie. Sa puce sait additionner et multiplier, rien d'autre : pas de touche exponentielle. L'ingénieure de bord veut un résultat sûr, et personne ne sera là-bas pour le vérifier. Ton pari ? (Exemple fictif.)
--- apres ---
Une bonne approximation vient avec une garantie. Le premier terme laissé de côté donne la taille de l'erreur, et le degré se choisit d'après elle.
:::

:::predire ref=K02 kp=MATH-106.C3:coller titre="La droite tiendra-t-elle ?"
Première idée du technicien : la tangente. Une seule addition, et la batterie dort tranquille.
--- apres ---
La courbe se relève, la droite non. Il lui manque une **courbure** : un terme en $x^2$. Mais avec quel nombre devant ?
:::

:::predire ref=K03 kp=MATH-106.C3:coller titre="Un seul nombre à régler"
Le technicien garde $1 + x$ et ajoute $cx^2$. Il lui reste un bouton : $c$.
--- apres ---
Chaque point réclame son propre $c$. Regarde pourtant comment il bouge : plus on vient près de $0$, plus il baisse. Jusqu'où ?
:::

:::manipuler modele=limite f="(exp(x) - 1 - x)/x^2" en=0 limite=0.3 limite_min=0.3 limite_max=0.8 limite_pas=0.1 epsilon=0.1 delta=1 delta_min=0.1 delta_max=1 delta_pas=0.1 x_min=-1.5 x_max=1.5 y_min=0.2 y_max=0.9 ref=K04 kp=MATH-106.C3:coller titre="Le nombre que tous réclament"
La courbe donne le $c$ réclamé par chaque $x$. Choisis une hauteur, puis resserre la fenêtre autour de $0$ : la courbe doit tenir dans la bande.
--- apres ---
Aucun $c$ ne convient partout. Un seul convient **quand on s'approche**. Il reste à comprendre pourquoi c'est lui.
:::

:::carte ref=K05 kp=MATH-106.C3:coller lire=prop-courbure titre="Trois accords au départ"
On demande à la parabole d'avoir, en $0$, la même valeur, la même pente **et** la même dérivée seconde que $f$. Dériver $cx^2$ deux fois donne $2c$. Il faut donc $c = \dfrac{f''(0)}{2}$. Pour $e^x$, $f''(0) = 1$ : voilà d'où vient le $\dfrac{1}{2}$.
:::

:::piege ref=K06 kp=MATH-106.C3:coller confiance=oui titre="Deux fois moins loin"
--- apres ---
La tangente laisse une erreur qui fond comme $x^2$. La parabole, comme $x^3$. Un terme de plus ne corrige pas seulement : il fait fondre l'erreur plus vite. Et si l'on continuait ?
:::

:::recap refs=P1,K05/2 titre="Sans regarder"
:::

## Fabriquer les coefficients {#S2}

:::predire ref=K07 kp=MATH-106.C3:coefficients figure=polynomes titre="Un étage de plus"
Sur le dessin, le trait épais est $e^x$. Chaque degré de plus le suit un peu plus longtemps. Le degré $3$ attend encore son coefficient.
--- apres ---
Trois dérivations font tomber $3$, puis $2$, puis $1$. Le coefficient doit **compenser** ce produit. Devine ce qui tombera avec $x^4$.
:::

:::carte ref=K08 kp=MATH-106.C3:coefficients lire=def-coefficient titre="La règle, à tous les étages"
$k!$ se lit « factorielle $k$ » : $k! = k \times \dots \times 2 \times 1$, avec $0! = 1$. On note $f^{(k)}$ la dérivée prise $k$ fois, et $f^{(0)} = f$. Devant $x^k$, le coefficient est $\dfrac{f^{(k)}(0)}{k!}$ : la dérivée, divisée par ce que les dérivations ont fait tomber.
:::

:::piege ref=K09 kp=MATH-106.C3:coefficients confiance=oui titre="La fiche du tiroir"
--- apres ---
Quand tous les coefficients valent $1$, les dérivées valent $1$, $1$, $2$, $6$ : elles grandissent. Oublier les factorielles, ce n'est pas faire une petite erreur sur $e^x$. C'est calculer **une autre fonction**.
:::

:::exemple ref=K10 kp=MATH-106.C3:coefficients pourquoi_apres=4 titre="Un signal qui faiblit"
Sous l'eau, la lumière faiblit comme $f(x) = e^{-2x}$, où $x$ est une profondeur. La puce veut l'ordre $3$, en $0$. Quatre gestes, dans cet ordre.
--- etape but="Dériver" ---
$-2e^{-2x}$, puis $4e^{-2x}$, puis $-8e^{-2x}$.
--- etape but="Se placer en 0" ---
$1$, $-2$, $4$, $-8$. On ne garde que des nombres.
--- etape but="Diviser par les factorielles" ---
$\dfrac{1}{1} = 1$, $\dfrac{-2}{1} = -2$, $\dfrac{4}{2} = 2$, $\dfrac{-8}{6} = -\dfrac{4}{3}$.
--- etape but="Assembler" ---
$e^{-2x} \approx 1 - 2x + 2x^2 - \dfrac{4}{3}x^3$.
:::

:::estompe ref=K11 kp=MATH-106.C3:coefficients montrer=1 titre="Un inverse, sans division"
Deux dérivées sont prêtes. À toi de finir, de te placer en $0$, puis de diviser.
--- etape but="Dériver" ---
$-\dfrac{1}{(1+x)^2}$, puis $\dfrac{2}{(1+x)^3}$. La troisième est pour toi.
--- etape but="Se placer en 0" ---
La troisième est $-\dfrac{6}{(1+x)^4}$. En $0$ : $1$, $-1$, $2$, $-6$.
--- etape but="Diviser et assembler" ---
Par $1$, $1$, $2$ et $6$ : $1 - x + x^2 - x^3$.
:::

:::carte ref=K12 kp=MATH-106.C3:coefficients titre="À toi : le logarithme"
Le capteur de lumière répond en logarithme. Personne n'a préparé les dérivées, cette fois. L'une d'elles vient pourtant de servir.
:::

:::python kp=MATH-106.C3:coefficients titre="La puce calcule : chaque terme fabrique le suivant"
```python
x = 0.5
somme = 1
terme = 1
for k in range(1, 4):
    terme = terme * x / k
    somme = somme + terme
    print(k, round(somme, 4))
```
```sortie
1 1.5
2 1.625
3 1.6458
```
--- apres ---
Personne n'a recalculé $x^3$ ni $3!$ depuis le début. Chaque tour coûte peu, et la somme bouge de moins en moins. Mais à quel tour s'arrêter, sans la vraie valeur pour comparer ? Garde cette question.
:::

:::pont ref=K13 kp=MATH-106.C3:coefficients domaine=physique titre="Le drone qui freine"
En physique, tu as appris $x_0 + v_0t + \dfrac{1}{2}at^2$. Regarde : la valeur, la dérivée, puis la **moitié** de la dérivée seconde. C'est exact si l'accélération est constante. Et si elle change ?
:::

:::recap refs=K08/2,K05/3 titre="Sans regarder"
:::

## Choisir son point d'appui {#S3}

:::predire ref=K14 kp=MATH-106.C3:polynome titre="Il faut une racine carrée"
Le technicien prépare sa feuille : « On part de $0$, comme pour $e^x$. »
--- apres ---
Un polynôme s'appuie sur un point où l'on connaît tout : la valeur, la pente, la suite. Ce point n'est pas forcément $0$. Il reste à réécrire la formule ailleurs.
:::

:::carte ref=K15 kp=MATH-106.C3:polynome lire=def-taylor figure=appui titre="Le polynôme de Taylor"
Au point $a$, on avance de l'**écart** $h = x - a$. Le **polynôme de Taylor** de $f$ en $a$, **à l'ordre $n$**, est $P_n(x) = f(a) + f'(a)(x-a) + \dfrac{f''(a)}{2!}(x-a)^2 + \dots + \dfrac{f^{(n)}(a)}{n!}(x-a)^n$. Rien n'a changé, sauf que l'écart remplace $x$.
:::

:::exemple ref=K16 kp=MATH-106.C3:polynome pourquoi_apres=4 titre="Racine de 4,4, sans touche racine"
$f(x) = \sqrt{x}$, appui en $4$, ordre $2$.
--- etape but="Dériver" ---
$f'(x) = \dfrac{1}{2\sqrt{x}}$ et $f''(x) = -\dfrac{1}{4x\sqrt{x}}$.
--- etape but="Se placer en 4" ---
$2$, $\dfrac{1}{4}$ et $-\dfrac{1}{32}$.
--- etape but="Diviser, puis écrire avec h" ---
$\sqrt{4 + h} \approx 2 + \dfrac{h}{4} - \dfrac{h^2}{64}$.
--- etape but="Avancer de 0,4" ---
$2 + 0{,}1 - 0{,}0025 = 2{,}0975$. La vraie valeur est $2{,}097618$ : un crayon suffit pour s'en approcher à un ou deux dix-millièmes.
:::

:::piege ref=K17 kp=MATH-106.C3:polynome confiance=oui titre="Une formule trop belle"
--- apres ---
Un contrôle qui prend cinq secondes : en $x = a$, un polynôme de Taylor **doit** rendre $f(a)$. Tous les termes suivants s'y annulent, parce que l'écart y est nul.
:::

:::estompe ref=K18 kp=MATH-106.C3:polynome montrer=1 titre="Partager la batterie"
La charge se partage entre $2{,}1$ heures de veille. Il faut $\dfrac{1}{2{,}1}$, et la puce ne sait pas diviser.
--- etape but="Dériver" ---
$f'(x) = -\dfrac{1}{x^2}$ et $f''(x) = \dfrac{2}{x^3}$.
--- etape but="Se placer en 2" ---
$\dfrac{1}{2}$, $-\dfrac{1}{4}$ et $\dfrac{1}{4}$.
--- etape but="Écrire, puis avancer de 0,1" ---
$\dfrac{1}{2} - \dfrac{h}{4} + \dfrac{h^2}{8}$ : $0{,}5 - 0{,}025 + 0{,}00125$.
:::

:::pont ref=K19 kp=MATH-106.C3:polynome domaine=finance titre="Le prix d'un titre quand les taux sautent"
En finance, on connaît souvent le prix d'aujourd'hui, sa pente et sa courbure. Le point d'appui est le taux du jour. C'est un polynôme de Taylor, sous d'autres noms : la **sensibilité** vient de la pente, la **convexité** de la courbure.
:::

:::recap refs=P2,K15/2 titre="Sans regarder"
:::

## Rien n'est perdu {#S4}

:::predire ref=K20 kp=MATH-106.C3:reste-integral titre="Ce qu'on a laissé derrière"
Assez d'à-peu-près. Cherchons une **égalité**. On commence par l'approximation la plus grossière du monde.
--- apres ---
Ce qu'on laisse de côté s'appelle le **reste** : vrai moins gardé. Le voilà sous forme d'intégrale, sans rien perdre. Peut-on en faire sortir le terme de la tangente ?
:::

:::piege ref=K21 kp=MATH-106.C3:reste-integral confiance=oui titre="Laquelle des primitives de 1 ?"
Rappel : $\displaystyle\int_a^b uv' = \big[uv\big]_a^b - \int_a^b u'v$. Ici, $v' = 1$, et $v$ est à choisir.
--- apres ---
Toutes les primitives de $1$ donnent une égalité vraie. Une seule fait disparaître la pente à l'arrivée, qu'on ne connaît pas : celle qui est **nulle en $x$**.
:::

:::carte ref=K22 kp=MATH-106.C3:reste-integral titre="À toi : la preuve en désordre"
Tu as le départ et la bonne primitive. Il ne manque que l'ordre des lignes pour que la tangente sorte de l'intégrale.
:::

:::estompe ref=K23 kp=MATH-106.C3:reste-integral montrer=1 titre="Encore, et les factorielles arrivent"
La même idée, un étage plus haut.
--- etape but="Répartir les rôles" ---
On dérive $f''$. On prend une primitive de $x - t$, nulle à l'arrivée.
--- etape but="Intégrer par parties" ---
Il sort $\dfrac{f''(a)}{2}(x-a)^2$, et il reste $\displaystyle\int_a^x \dfrac{(x-t)^2}{2}f^{(3)}(t)\,\mathrm{d}t$.
--- etape but="Recommencer, de proche en proche" ---
On divise par $2$, puis par $2 \times 3$, puis par $2 \times 3 \times 4$ : c'est $n!$.
:::

:::carte ref=K24 kp=MATH-106.C3:reste-integral lire=prop-taylor titre="La formule de Taylor, exacte"
Si $f$ a $n + 1$ dérivées, continues entre $a$ et $x$, alors $f(x) = P_n(x) + R_n(x)$, avec un **reste** $R_n(x) = \displaystyle\int_a^x \dfrac{(x-t)^n}{n!}f^{(n+1)}(t)\,\mathrm{d}t$. C'est une égalité. Elle permet même de calculer une intégrale sans primitive.
:::

## Garantir {#S5}

:::predire ref=K25 kp=MATH-106.C3:majorer titre="Un plafond pour l'inconnu"
Retour en mer. La puce a gardé trois termes : $1{,}625$. Personne à bord ne connaît la vraie valeur, et il faut quand même s'engager sur l'erreur.
--- apres ---
Un **plafond** suffit. On remplace $e^t$ par $2$, et l'intégrale ne contient plus que des puissances : elle se calcule.
:::

:::estompe ref=K26 kp=MATH-106.C3:majorer montrer=1 titre="De l'intégrale à une formule"
Le reste contient une dérivée inconnue. On la recouvre par son plafond.
--- etape but="Mettre le plafond" ---
$\lvert R_n(x) \rvert \leq \displaystyle\int_a^x \dfrac{(x-t)^n}{n!}\,M\,\mathrm{d}t$, car $(x-t)^n$ est positif quand $t$ va de $a$ à $x$.
--- etape but="Intégrer la puissance" ---
$\displaystyle\int_a^x (x-t)^n\,\mathrm{d}t = \dfrac{(x-a)^{n+1}}{n+1}$.
--- etape but="Assembler" ---
$n! \times (n+1) = (n+1)!$, donc $\lvert R_n(x) \rvert \leq M\dfrac{(x-a)^{n+1}}{(n+1)!}$.
:::

:::carte ref=K27 kp=MATH-106.C3:majorer lire=prop-borne titre="La garantie"
Si $\lvert f^{(n+1)}(t) \rvert \leq M$ pour tout $t$ entre $a$ et $x$, alors $\lvert R_n(x) \rvert \leq M\dfrac{\lvert x - a \rvert^{n+1}}{(n+1)!}$. Pour la retrouver : c'est le terme **suivant**, avec $M$ à la place de la dérivée. Elle vaut aussi à gauche de $a$.
:::

:::piege ref=K28 kp=MATH-106.C3:majorer confiance=oui titre="Le pire endroit"
--- apres ---
$M = \dfrac{3}{256}$, et la garantie vaut $\dfrac{3}{256} \times \dfrac{0{,}4^3}{6} = 0{,}000125$. Cherche où la dérivée est la plus **grande**, pas où elle est la plus facile.
:::

:::carte ref=K29 kp=MATH-106.C3:majorer titre="À toi : deux carnets, deux promesses"
À terre, on compare les carnets de l'équipe. Ils parlent du même calcul, et n'affichent pas le même nombre.
:::

:::estompe ref=K30 kp=MATH-106.C3:majorer montrer=1 titre="Ton logarithme, avec sa garantie"
Le polynôme est le tien. Il lui manque une promesse.
--- etape but="Nommer la dérivée suivante" ---
L'ordre est $3$ : c'est la dérivée **quatrième** qui compte.
--- etape but="La plafonner, puis garantir" ---
$M = 6$, et $6 \times \dfrac{0{,}2^4}{4!} = 0{,}0004$.
--- etape but="Voir la règle générale" ---
Pour $0 \leq x \leq 1$, la dérivée suivante ne dépasse pas $n!$, sans son signe. Il reste $\dfrac{n!}{(n+1)!}x^{n+1} = \dfrac{x^{n+1}}{n+1}$. Retiens-la : elle resservira.
:::

:::recap refs=P3,P4,K24/2 titre="Sans regarder"
:::

## Trop loin du point {#S6}

:::predire ref=K31 kp=MATH-106.C3:domaine titre="Un euro dans cinquante ans"
À terre, quelqu'un veut le prix d'aujourd'hui d'un euro versé dans cinquante ans, au taux continu de $10$ % : c'est $e^{-5}$. Il emprunte le polynôme de la balise.
--- apres ---
Un euro promis aurait un prix **négatif** : il faudrait te payer pour l'accepter. Le calcul est juste, et le polynôme aussi. Il ne parle que des environs de $0$, et $-5$ n'en fait plus partie.
:::

:::manipuler modele=fonction famille=trinome a=-0.5 b=2 c=-1.5 x=1 x_min=0.25 x_max=3.25 x_pas=0.25 compare=logarithme compare_k=1 y_min=-2 y_max=1.5 sans=racines,delta,sommet nom_a=polynôme nom_b=logarithme trace=complet ref=K32 kp=MATH-106.C3:domaine titre="Jusqu'où le croire ?"
Celui-ci s'appuie sur $1$. Éloigne-toi vers la droite, un cran à la fois, et compare les deux hauteurs.
--- apres ---
Près de $1$, on ne distingue pas les deux courbes. En $3$, le polynôme est retombé à $0$ alors que le logarithme monte encore. Rien, dans le polynôme, ne prévient : c'est la garantie qui le dit.
:::

:::classer ref=K33 kp=MATH-106.C3:domaine titre="Quelle garantie vaut quoi ?"
Une puissance, une factorielle, un coin de feuille. Aucun de ces calculs ne demande la vraie valeur.
:::

:::estompe ref=K34 kp=MATH-106.C3:domaine montrer=1 titre="Couper le chemin"
Le polynôme est bon près de $0$, et la réponse est loin. Au lieu d'étirer le polynôme, on raccourcit le chemin.
--- etape but="Choisir un petit pas" ---
En $-0{,}5$, le polynôme de la puce est bon.
--- etape but="Compter les pas" ---
$-5 = 10 \times (-0{,}5)$, donc $e^{-5} = \left(e^{-0{,}5}\right)^{10}$.
--- etape but="Et ajouter des termes ?" ---
Cela guérit-il toujours ? Pas toujours. Le dernier chapitre du module montrera une fonction qui résiste.
:::

## Comme un quant {#S7}

:::carte ref=K35 kp=MATH-106.C3:polynome titre="À toi : une feuille, une minute"
Le nombre est laid, et la calculatrice est restée dans le sac.
:::

:::carte ref=K36 kp=MATH-106.C3:majorer titre="À toi : une fonction presque inconnue"
On te donne trois informations sur $f$, et l'on te demande une certitude.
:::

:::pont ref=K37 kp=MATH-106.C3:polynome domaine=finance titre="Deux points de plus, deux points de moins"
« Le risque est le même dans les deux sens », dit un collègue. Vérifie.
:::

:::carte ref=K38 kp=MATH-106.C3:majorer titre="À toi : regarder des deux côtés"
Un programme n'a pas de formule pour dériver : il ne sait qu'évaluer $f$. Il a droit à deux évaluations. Où les placer ?
:::

:::pont ref=K39 kp=MATH-106.C3:coefficients domaine=info titre="Le même polynôme, moins cher"
Retour à la batterie. Deux écritures donnent le même nombre. La puce, elle, voit la différence.
:::
