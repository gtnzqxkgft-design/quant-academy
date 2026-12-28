## Couper un rectangle en deux {#S1}

:::mission ref=K01 kp=MATH-104.C4:choisir-u retour=S5 figure=dose titre="Accepter la dose, ou pas ?"
Une pharmacienne attend ta réponse. Tout se joue sur l'**exposition** : l'aire sous la courbe. Avec un relevé par heure, elle sait seulement que cette aire est entre $20$ et $30$ mg·h/L. Or on refuse la dose au-dessus de $28$ : les relevés ne tranchent pas.
--- apres ---
$32 - 128e^{-3} \approx 25{,}6$ : sous le seuil. « Pic × durée » donnait $35$ et faisait refuser une dose pourtant sous le seuil. Le produit $8t\,e^{-t/2}$ avait bien une primitive : il fallait dériver $8t$ et remonter l'exponentielle.
:::

:::predire ref=K02 confiance=oui kp=MATH-104.C4:parties titre="Le collègue trop pressé"
Pour intégrer un produit, l'idée qui vient toute seule est de multiplier deux primitives. Avant d'y croire, on la contrôle comme toujours : on dérive.
--- apres ---
Dériver un produit donne **deux** morceaux. Multiplier les primitives n'en prévoit qu'un. Et si, au lieu de cacher le second morceau, on s'en servait ?
:::

:::predire ref=K03 confiance=oui kp=MATH-104.C4:parties figure=rectangle-coupe titre="Deux surfaces, un seul total"
Aucune formule de la courbe, aucune intégrale à calculer. Un rectangle dans un autre, et une courbe qui partage ce qui reste.
--- apres ---
Deux surfaces, et leur total se lit sur les rectangles. Dès que tu connais l'une, tu as l'autre. Toute la méthode est là : échanger une surface difficile contre une facile.
:::

:::carte ref=K04 kp=MATH-104.C4:parties lire=prop-parties titre="L'intégration par parties"
Un produit $uv$ grandit par deux bandes : $(uv)' = u'v + uv'$. Ajoute-les toutes, de $a$ à $b$ :
$$\int_a^b uv' = \big[uv\big]_a^b - \int_a^b u'v.$$
Le crochet, c'est le grand rectangle moins le petit.
:::

:::exemple ref=K06 kp=MATH-104.C4:parties pourquoi_apres=2 titre="Un essai sans risque"
$\int_0^2 x \times 3x^2\,\mathrm{d}x = \int_0^2 3x^3\,\mathrm{d}x = 12$ : tu sais déjà le faire. Un outil neuf s'essaie là où l'on connaît la réponse.
--- etape but="Partager les rôles" ---
On dérive $u = x$ : $u' = 1$. On remonte $v' = 3x^2$ : $v = x^3$.
--- etape but="Appliquer la formule" ---
$\big[x \times x^3\big]_0^2 - \int_0^2 1 \times x^3\,\mathrm{d}x = 16 - \int_0^2 x^3\,\mathrm{d}x$.
--- etape but="Finir" ---
$\int_0^2 x^3\,\mathrm{d}x = 4$, et $16 - 4 = 12$. L'outil dit vrai.
:::

:::estompe ref=K05 kp=MATH-104.C4:parties montrer=0 titre="D'où elle sort : la preuve"
L'essai a marché une fois. Et toujours ? **L'idée** : la règle du produit, lue à l'envers.
--- etape but="Intégrer une dérivée" ---
$uv$ est une primitive de $(uv)'$ : l'intégrale vaut $\big[uv\big]_a^b$, la valeur en haut moins la valeur en bas.
--- etape but="Employer la règle du produit" ---
$\big[uv\big]_a^b = \int_a^b u'v + \int_a^b uv'$. On isole le second morceau : la formule est là.
--- etape but="Justifier" ---
$u'v + uv'$ est continue, car $u$, $v$, $u'$ et $v'$ le sont. Le théorème s'applique.
:::

:::piege ref=K07 kp=MATH-104.C4:parties confiance=oui titre="Une autre primitive, un autre résultat ?"
--- apres ---
N'importe quelle primitive convient pour $v$. D'habitude, on prend la plus simple. Mais retiens cette liberté : dans la dernière section, choisir une primitive **moins** évidente fera gagner la moitié du calcul.
:::

:::recap refs=P1,K04 kp=MATH-104.C4:parties titre="De tête, avant de continuer"
:::

## Qui dériver ? {#S2}

:::predire ref=K08 confiance=oui kp=MATH-104.C4:choisir-u titre="Deux façons de partager"
Retour à $\int_0^1 x e^x\,\mathrm{d}x$. Il y a deux rôles et deux facteurs, donc deux essais possibles. Écris seulement la première ligne de chacun.
--- apres ---
Dans le second essai, la puissance **monte** de $1$ à $2$ : tu tournes le dos à la sortie. Dans le premier, $x$ devient $1$ et disparaît.
:::

:::estompe ref=K09 kp=MATH-104.C4:choisir-u montrer=1 titre="Le bon essai, jusqu'au bout"
Le crochet d'abord, avec ses deux bornes. L'intégrale qui reste ensuite.
--- etape but="Partager les rôles" ---
$u = x$ et $v' = e^x$, donc $u' = 1$ et $v = e^x$.
--- etape but="Le crochet" ---
$\big[x e^x\big]_0^1 = 1 \times e - 0 \times 1$.
--- etape but="Ce qui reste" ---
$\int_0^1 1 \times e^x\,\mathrm{d}x = \big[e^x\big]_0^1$ : la borne du bas compte, car $e^0 = 1$.
--- etape but="Assembler" ---
Le crochet moins ce qui reste. Les deux $e$ s'annulent.
:::

:::classer ref=K10 kp=MATH-104.C4:choisir-u titre="Quel facteur passe à la dérivée ?"
On dérive le facteur qui **se simplifie** en dérivant, pourvu qu'on sache remonter l'autre. Demande-toi ce que chacun devient, une fois dérivé, puis une fois remonté.
:::

:::carte ref=K11 kp=MATH-104.C4:choisir-u titre="À toi, sans aide : plus loin que 1"
Écris les quatre morceaux avant de commencer : $u$, $v'$, $u'$, $v$. Puis une seule ligne d'assemblage.
:::

:::predire ref=K12 confiance=oui kp=MATH-104.C4:ln-seul figure=ln-couche titre="Penche la tête"
$\ln x$ tout seul : aucune primitive en vue, et aucun produit à couper. Alors regarde la figure par le côté, depuis l'axe vertical.
--- apres ---
Tu viens d'intégrer un logarithme sans jamais le remonter, en mesurant la surface d'à côté. C'est le rectangle coupé du début, avec une exponentielle à la place du morceau facile.
:::

:::estompe ref=K13 kp=MATH-104.C4:ln-seul montrer=0 titre="Le facteur invisible"
Tout nombre est un produit : $\ln x = 1 \times \ln x$. Le second facteur était là depuis le début.
--- etape but="Partager les rôles" ---
On ne sait pas remonter $\ln x$, mais on sait le dériver. Donc $u = \ln x$ et $v' = 1$.
--- etape but="Simplifier ce qui reste" ---
$u' = \dfrac{1}{x}$ et $v = x$ : le produit $u'v$ vaut $1$.
--- etape but="Écrire la primitive" ---
$x \ln x - x$ est une primitive de $\ln x$. En $1$ elle vaut $-1$ : on ajoute $1$ pour partir de zéro.
:::

:::piege ref=K14 kp=MATH-104.C4:ln-seul confiance=oui titre="Un contrôle de cinq secondes"
--- apres ---
$\dfrac{1}{x}$ est la **dérivée** de $\ln x$, pas sa primitive. Avant de rendre une intégrale, compare son signe et sa taille à ceux de la fonction : ce coup d'œil attrape beaucoup de fautes.
:::

:::estompe ref=K16 kp=MATH-104.C4:choisir-u montrer=0 titre="La dose, enfin calculée"
La pharmacienne attend toujours. Même outil, avec un signe moins qui traîne dans l'exponentielle.
--- etape but="Remonter l'exponentielle" ---
La dérivée de $-2e^{-t/2}$ est $-2 \times \left(-\dfrac{1}{2}\right)e^{-t/2} = e^{-t/2}$.
--- etape but="Le crochet" ---
$\big[-16t\,e^{-t/2}\big]_0^6 = -96e^{-3}$ : le bas vaut $0$.
--- etape but="Ce qui reste" ---
$u'v = -16e^{-t/2}$, dont une primitive est $32e^{-t/2}$ : l'intégrale vaut $32e^{-3} - 32$.
--- etape but="Assembler" ---
$-96e^{-3} - (32e^{-3} - 32) = 32 - 128e^{-3}$.
:::

:::manipuler modele=secante f="32 - (16*t + 32)*exp(-t/2)" lettre=t a=1 a_min=1 a_max=12 a_pas=1 h=0.01 h_crans=0.01,0.1 x_min=0 x_max=13 sans=formule nom_x="heures" nom_y="exposition, mg·h/L" ref=K17 kp=MATH-104.C4:choisir-u titre="Jusqu'à quelle heure ?"
Le patient reste plus longtemps que prévu. Avance le point $a$ heure par heure : $f(a)$ est l'exposition accumulée depuis la prise, à l'heure $a$.
--- apres ---
Regarde aussi la pente : c'est la concentration du moment, comme au chapitre précédent. Passé $2$ h, elle faiblit : l'exposition monte encore, mais de moins en moins vite.
:::

:::recap refs=P2,K15 kp=MATH-104.C4:ln-seul titre="Deux intégrales, aucune aide"
:::

## Changer de graduation {#S3}

:::predire ref=K18 confiance=oui kp=MATH-104.C4:affine titre="Soixante fois trop de médicament"
Une pompe, deux façons de compter le temps. L'une des deux va déclencher une alarme.
--- apres ---
La largeur est multipliée par $60$, donc la hauteur doit être divisée par $60$ : la surface ne bouge pas. Changer de variable, c'est changer la graduation de l'axe **et** corriger la hauteur.
:::

:::estompe ref=K19 kp=MATH-104.C4:affine montrer=0 titre="Un cube sans le développer"
Développer $(2x+1)^3$ marcherait. On préfère une graduation où l'expression s'appelle simplement $u$.
--- etape but="Regraduer les bornes" ---
En $x = 0$, $u = 1$. En $x = 2$, $u = 5$. Les anciennes bornes ne servent plus.
--- etape but="Corriger la largeur" ---
$u$ avance $2$ fois plus vite que $x$ : $\mathrm{d}u = 2\,\mathrm{d}x$, donc $\mathrm{d}x = \dfrac{\mathrm{d}u}{2}$.
--- etape but="Calculer" ---
$\dfrac{1}{2}\int_1^5 u^3\,\mathrm{d}u = \dfrac{1}{2}\left[\dfrac{u^4}{4}\right]_1^5 = \dfrac{625 - 1}{8}$.
:::

:::piege ref=K26 kp=MATH-104.C4:affine confiance=oui titre="Deux rapports, deux nombres"
--- apres ---
Le volume de la pompe ne contient pas de temps dans son unité : il ne bouge pas. L'exposition, si. Avant de crier à l'erreur, écris l'unité : hauteur $\times$ largeur.
:::

:::manipuler modele=secante f="x^2 + 1" a=1 a_min=1 a_max=4 a_pas=1 h=0.5 h_crans=0.01,0.1,0.5 x_min=0 x_max=5 masquer=derivee nom_y=u ref=K20 kp=MATH-104.C4:substitution titre="Une graduation qui s'étire"
Cette fois, la nouvelle graduation est $u = x^2 + 1$. Prends la plus petite tranche, $h = 0{,}01$, et promène-la : en $1$, en $2$, puis en $3$. De $f(a)$ à $f(a+h)$, garde-t-elle la même largeur en $u$ ?
--- apres ---
La même tranche devient $0{,}02$ en $1$, $0{,}04$ en $2$, $0{,}06$ en $3$. L'étirement change d'un endroit à l'autre : il vaut $2x$, la dérivée de $u$. On l'écrit $\mathrm{d}u = u'(x)\,\mathrm{d}x$.
:::

:::carte ref=K21 kp=MATH-104.C4:substitution lire=prop-changement figure=graduation-etiree titre="Le changement de variable"
Si $u$ est dérivable, de dérivée continue, et $f$ continue :
$$\int_a^b f(u(x))\,u'(x)\,\mathrm{d}x = \int_{u(a)}^{u(b)} f(u)\,\mathrm{d}u.$$
Trois choses changent ensemble : la fonction, la largeur, **les bornes**.
:::

:::carte ref=K22 kp=MATH-104.C4:substitution titre="À toi : la copie déchirée"
Cinq morceaux d'un même calcul, en désordre. Suis ce que devient chaque pièce : la fonction, puis la largeur, puis les bornes.
:::

:::estompe ref=K23 kp=MATH-104.C4:substitution montrer=0 titre="Pourquoi on a le droit : la preuve"
**L'idée** : la dérivée d'une composée, lue à l'envers. Soit $F$ une primitive de $f$.
--- etape but="Dériver la composée" ---
La dérivée de $F(u(x))$ est $F'(u(x))\,u'(x) = f(u(x))\,u'(x)$ : exactement ce qu'on intègre.
--- etape but="Employer le théorème" ---
L'intégrale de gauche vaut donc $F(u(b)) - F(u(a))$.
--- etape but="Lire ce nombre autrement" ---
C'est aussi $\big[F(u)\big]_{u(a)}^{u(b)}$, l'intégrale de $f$ entre les nouvelles bornes.
:::

:::carte ref=K24 kp=MATH-104.C4:substitution titre="À toi, sans aide : cherche la dérivée cachée"
Un facteur a l'air de gêner. Demande-toi de qui il est la dérivée : tu sauras quoi appeler $u$.
:::

:::piege ref=K25 kp=MATH-104.C4:substitution confiance=oui titre="La surface avalée"
--- apres ---
Avant d'écrire $x$ en fonction de $u$, vérifie qu'une seule valeur de $x$ répond à chaque $u$. Sinon, coupe l'intervalle : ici en $0$, deux morceaux de $\dfrac{1}{3}$.
:::

:::pont ref=K27 kp=MATH-104.C4:substitution domaine=finance titre="Un an de zigzags, deux nombres"
Un cours monte, descend, remonte. Sur chaque petite durée, on note sa hausse **en proportion**, $\dfrac{S'(t)\,\mathrm{d}t}{S(t)}$, et l'on additionne tout. Faut-il connaître le chemin ?
--- apres ---
C'est le rendement logarithmique, que tu connais déjà : un changement de variable, avec $u = S(t)$. Le chemin disparaît, seuls restent les deux bouts. Un vrai cours n'est pas aussi lisse : c'est un modèle.
:::

:::pont ref=K28 kp=MATH-104.C4:substitution domaine=physique titre="D'où sort l'énergie d'une voiture lancée"
Démarrage nerveux ou tout en douceur : l'énergie donnée à la voiture est-elle la même à l'arrivée ? Pose $u = v(t)$.
--- apres ---
$\int_0^T m\,v'(t)\,v(t)\,\mathrm{d}t = \dfrac{1}{2}m\,v(T)^2$ : la formule de l'énergie cinétique est un changement de variable. La façon d'accélérer n'y entre pas.
:::

:::recap refs=P3,K29,K11 kp=MATH-104.C4:substitution titre="Trois calculs mélangés"
:::

## Couper une fraction {#S4}

:::predire ref=K30 confiance=oui kp=MATH-104.C4:fractions titre="Deux soustractions d'école"
$\int_1^3 \dfrac{\mathrm{d}x}{x(x+1)}$ : aucune dérivée en vue, et par parties c'est pire. Commence plutôt par deux soustractions.
--- apres ---
Ce bloc était une soustraction déguisée. Chaque morceau a une primitive que tu connais depuis longtemps.
:::

:::estompe ref=K31 kp=MATH-104.C4:fractions montrer=1 titre="Deux logarithmes au lieu d'un mur"
Une fois la fraction coupée, il ne reste que deux petites intégrales.
--- etape but="Couper" ---
$\dfrac{1}{x(x+1)} = \dfrac{1}{x} - \dfrac{1}{x+1}$.
--- etape but="Le premier morceau" ---
$\big[\ln x\big]_1^3 = \ln 3 - 0$.
--- etape but="Le second morceau" ---
$\big[\ln(x+1)\big]_1^3 = \ln 4 - \ln 2 = \ln\dfrac{4}{2}$. Que $4 - 2$ fasse aussi $2$ est un hasard : la règle est le quotient.
--- etape but="Assembler" ---
$\ln 3 - \ln 2 = \ln\dfrac{3}{2}$.
:::

:::piege ref=K32 kp=MATH-104.C4:fractions confiance=oui titre="Le même geste, un cran plus loin"
--- apres ---
Un seul essai, en $x = 1$, suffit à voir qu'il manque un nombre. Une découpe se teste toujours sur une valeur avant de l'intégrer.
:::

:::pont ref=K34 kp=MATH-104.C4:fractions domaine=pro titre="Combien de temps pour convaincre ?"
Un produit se répand par le bouche-à-oreille : il faut des gens convaincus **et** des gens à convaincre. Une durée, c'est une distance divisée par une vitesse, tranche après tranche.
--- apres ---
Avec le même modèle, passer de $1$ à $20$ % prend environ $3{,}2$ ans, et de $80$ à $99$ % autant. Le milieu va vite : ce sont les deux bouts qui traînent.
:::

:::classer ref=K35 kp=MATH-104.C4:outil figure=arbre-des-outils titre="L'établi : prends le bon outil"
Ne calcule rien. Regarde chaque intégrale et décide par où tu l'attaques.
:::

:::recap refs=P4,K33,K15 kp=MATH-104.C4:outil titre="Trier d'abord, calculer ensuite"
:::

## Comme un quant {#S5}

:::carte ref=K36 kp=MATH-104.C4:ln-seul titre="À toi : un seul facteur, encore"
Tu connais l'outil. Mais une primitive de $1$ n'est pas forcément $x$ : laquelle rend la suite très courte ?
:::

:::carte ref=K37 kp=MATH-104.C4:outil titre="À toi : une puissance à ne pas développer"
Développer donnerait des dizaines de termes. Où la puissance serait-elle le plus à l'aise ?
:::

:::carte ref=K38 kp=MATH-104.C4:outil titre="À toi : la racine prisonnière"
La dérivée de $\sqrt{x}$ n'est nulle part, et elle n'existe pas en $0$. Alors lis la formule dans l'autre sens.
:::

:::carte ref=K39 kp=MATH-104.C4:substitution confiance=oui titre="À toi : personne ne sait la remonter"
Aucune primitive simple. Et pourtant la réponse tient en une ligne. Retourne l'intervalle comme une crêpe, et regarde l'intégrale qui apparaît.
:::

:::carte ref=K40 kp=MATH-104.C4:choisir-u titre="À toi : l'escalier"
Une intégrale pour chaque entier $n$. Au lieu de les calculer toutes, trouve la marche qui mène de l'une à la suivante. Garde ta borne sous la main : elle va servir.
--- apres ---
Un ordinateur garde environ seize chiffres : son $I_0$ est faux d'un rien, de l'ordre de $10^{-16}$. Que devient cette erreur, si chaque marche la multiplie par $n$ ? Pour t'aider : $1 \times 2 \times \dots \times 20 \approx 2{,}4 \times 10^{18}$.
:::

:::python kp=MATH-104.C4:choisir-u titre="La machine monte l'escalier"
```python
# I(n) = e - n * I(n-1)
e = 2.718281828459045
I = e - 1
for n in range(1, 21):
    I = e - n * I
# ta borne : entre 0 et 0.13
if 0 < I < 0.13:
    print("possible")
else:
    print("impossible")
```
```sortie
impossible
```
--- apres ---
La machine trouve $I_{20} \approx -129$. La formule est juste, le programme aussi. C'est l'arrondi du départ qui a grossi plus de deux milliards de milliards de fois. Sans ta borne, qui l'aurait vu ?
:::
