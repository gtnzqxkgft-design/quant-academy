## Là où tout est plat {#S1}

:::mission ref=K01 kp=MATH-202.C4:nature retour=S5 titre="Deux boutons, une note"
Un atelier règle une imprimante 3D. Trop chaud, ça coule. Trop vite, les couches ne collent pas. L'apprenti a tout essayé, bouton par bouton. Exemple fictif.
--- apres ---
L'apprenti n'a testé que deux directions. Le déterminant de la hessienne les regarde toutes à la fois : $-5$, donc une selle.
:::

:::predire ref=K02 kp=MATH-202.C4:points-critiques titre="Au point le plus haut"
On ne connaît pas la formule. On sait seulement que rien ne fait mieux autour.
--- apres ---
Même raisonnement vers le nord. Au sommet, **toutes** les pentes sont nulles : le gradient est nul.
:::

:::carte ref=K04/1 kp=MATH-202.C4:points-critiques lire=def-critique titre="Le mot : point critique"
Un **point critique** est un point où $\nabla f = (0 \,; 0)$. Un maximum ou un minimum à l'intérieur du domaine en est toujours un. C'est la liste des **candidats**.
:::

:::carte ref=K03 kp=MATH-202.C4:points-critiques titre="La méthode, dans l'ordre"
Trouver les candidats, c'est résoudre un système. Rien de plus.
:::

:::piege ref=K05 kp=MATH-202.C4:points-critiques confiance=oui titre="Plat, donc extrême ?"
Le gradient est nul. L'apprenti veut déjà conclure.
--- apres ---
Un point critique n'est qu'un **candidat**. Un col est plat aussi. On l'appelle une **selle**, comme celle d'un cheval.
:::

:::piege ref=K06 kp=MATH-202.C4:points-critiques confiance=oui titre="Et si on est au bord ?"
Une machine a des limites. On ne peut pas pousser plus loin.
--- apres ---
Pente nulle : seulement pour un point **intérieur**. Sur le bord, on peut être au meilleur endroit avec une pente non nulle.
:::

:::recap refs=P1 titre="Sans regarder"
:::

## Plus fin que le plan {#S2}

:::manipuler modele=secante f="exp(x)" a=0 h=0.4 h_crans=0.05,0.1,0.2,0.4 x_min=-0.5 x_max=1 approximation=oui ref=K09 kp=MATH-202.C4:ordre-2 titre="L'erreur de la tangente"
Au sommet, le plan tangent est plat : il ne dit plus rien. Ce qui compte, c'est son **erreur**. Regarde-la d'abord à une variable.
--- apres ---
L'erreur suit $\frac{h^2}{2}$. C'est la **courbure** qui parle : la dérivée seconde.
:::

:::estompe ref=K10 kp=MATH-202.C4:ordre-2 montrer=0 titre="D'où vient le un demi ?"
**L'idée** : partir d'une intégrale qui contient $g''$, et l'intégrer par parties.
--- etape but="Calculer le crochet" ---
$\left[(1 - t)g'(t)\right]_0^1 = -g'(0)$.
--- etape but="Calculer ce qui reste" ---
$\int_0^1 g'(t)\,\mathrm{d}t = g(1) - g(0)$.
--- etape but="Lire le un demi" ---
$\int_0^1 (1 - t)\,\mathrm{d}t = \frac12$ : c'est le poids de $g''$.
:::

:::predire ref=K07 kp=MATH-202.C4:derivees-secondes titre="Dériver dans les deux ordres"
À deux variables, on peut dériver deux fois par $x$, deux fois par $y$, ou une fois par chacune.
--- apres ---
L'ordre ne change rien, tant que les dérivées secondes sont continues. C'est le théorème de Schwarz, que nous admettons.
:::

:::carte ref=K08/1 kp=MATH-202.C4:derivees-secondes lire=def-hessienne titre="Le mot : hessienne"
La **hessienne** range les dérivées secondes : $\alpha = \partial_{xx} f$ et $\gamma = \partial_{yy} f$ sur la diagonale, $\beta = \partial_{xy} f$ aux deux autres places. Tape chaque ligne, séparée par une barre.
:::

:::carte ref=K11/1 kp=MATH-202.C4:ordre-2 lire=prop-ordre-2 titre="Le développement d'ordre 2"
Pour un petit pas $(h \,; k)$ :
$$f \approx \text{plan tangent} + \tfrac12\left(\alpha h^2 + 2\beta hk + \gamma k^2\right)$$
En un point critique, le plan est plat. Il ne reste que la parenthèse, qu'on appelle $Q$.
:::

:::recap refs=P2,K04/2 titre="Sans regarder"
:::

## Le carré qui tranche {#S3}

:::predire ref=K13 kp=MATH-202.C4:forme-quadratique titre="Que des plus, donc positif ?"
Tout se joue sur le signe de $Q$. Commençons par un exemple qui a l'air facile.
--- apres ---
Le terme croisé $hk$ change de signe selon la direction. Il peut battre les deux carrés.
:::

:::manipuler modele=fonction famille=trinome a=2 b=0 b_min=0 b_max=8 b_pas=1 c=2 x_min=-3 x_max=3 y_min=-7 y_max=20 sans=sommet,delta masquer=racines ref=K12 kp=MATH-202.C4:forme-quadratique titre="Le terme croisé grandit"
La courbe est la coupe $k = 1$ : $2h^2 + bh + 2$. Augmente $b$ et surveille le bas de la courbe.
--- apres ---
En dessous de $4$, toujours positif. Au-delà, il existe une direction qui descend. À $4$ pile, tout juste nul.
:::

:::exemple ref=K14 kp=MATH-202.C4:forme-quadratique pourquoi_apres=2 titre="Compléter le carré"
$Q = 2h^2 + 8hk + 7k^2$. Pour lire son signe, on fait disparaître le terme croisé.
--- etape but="Fabriquer un carré" ---
$h^2 + 4hk = (h + 2k)^2 - 4k^2$.
--- etape but="Rassembler" ---
$Q = 2(h + 2k)^2 - 8k^2 + 7k^2 = 2(h + 2k)^2 - k^2$.
--- etape but="Lire les signes" ---
Un carré en plus, un carré en moins : $Q$ change de signe.
:::

:::carte ref=K15/1 kp=MATH-202.C4:forme-quadratique lire=prop-carre titre="Deux carrés, deux signes"
On peut toujours écrire $Q$ avec deux carrés. Deux signes **plus** : cuvette. Deux signes **moins** : sommet. Un de chaque : selle.
:::

:::estompe ref=K19 kp=MATH-202.C4:nature montrer=0 titre="Une fois pour toutes"
**L'idée** : faire le même calcul avec des lettres, et ne plus jamais le refaire.
--- etape but="Ôter ce que le carré apporte en trop" ---
$\alpha \times \frac{\beta^2}{\alpha^2} = \frac{\beta^2}{\alpha}$, donc il reste $\gamma - \frac{\beta^2}{\alpha}$.
--- etape but="Reconnaître le déterminant" ---
$\gamma - \frac{\beta^2}{\alpha} = \frac{\alpha\gamma - \beta^2}{\alpha} = \frac{\det H}{\alpha}$.
--- etape but="Lire les signes" ---
$\det H > 0$ et $\alpha > 0$ : deux plus, donc $Q > 0$.
:::

:::carte ref=K18/1 kp=MATH-202.C4:nature lire=prop-nature figure=trois-cartes titre="Le verdict"
En un point critique, calcule $\det H = \alpha\gamma - \beta^2$. **Négatif** : selle. **Positif** : minimum si $\alpha > 0$, maximum si $\alpha < 0$. **Nul** : on ne peut pas conclure.
:::

:::classer ref=K17 kp=MATH-202.C4:nature titre="Quatre hessiennes à trier"
Dans l'ordre : le signe de $\det H$, puis celui de $\alpha$.
:::

:::piege ref=K16 kp=MATH-202.C4:nature confiance=oui titre="Retour à l'atelier"
Voici pourquoi l'apprenti s'est trompé.
--- apres ---
Deux coupes en forme de sommet, et pourtant une selle. Le terme croisé $\beta$ dit ce que les deux axes ne voient pas.
:::

:::recap refs=P3,K08/2 titre="Sans regarder"
:::

## Le meilleur, vraiment ? {#S4}

:::carte ref=K21 kp=MATH-202.C4:nature figure=carte-notes titre="La mission, jusqu'au bout"
La carte des notes. Trois points critiques : $(0 \,; 0)$, $(2 \,; 2)$ et $(-2 \,; -2)$. Le premier est une selle. Et les deux autres ?
:::

:::python kp=MATH-202.C4:nature titre="Essayer les 49 réglages"
```python
meilleure = 0
for x in range(-3, 4):
    for y in range(-3, 4):
        note = 70 - x*x - y*y + 3*x*y - (x*y)**2 / 8
        if note > meilleure:
            meilleure, a, b = note, x, y
print(a, b, meilleure)
```
```sortie
-2 -2 72.0
```
--- apres ---
Une grille **trouve**, elle ne prouve pas : entre deux réglages entiers, elle ne voit rien.
:::

:::predire ref=K22 kp=MATH-202.C4:nature titre="Où est passé l'autre gagnant ?"
Regarde la ligne `if` du programme.
--- apres ---
Un programme répond à la question qu'on lui a écrite, pas à celle qu'on avait en tête.
:::

:::piege ref=K20 kp=MATH-202.C4:nature confiance=oui titre="Quand le déterminant est nul"
Deux fonctions, une seule hessienne.
--- apres ---
$\det H = 0$ ne veut pas dire « selle », ni « minimum ». Il veut dire : **regarde autrement**.
:::

:::pont ref=K23 kp=MATH-202.C4:cout-deux-facteurs domaine=finance titre="Travail ou machines ?"
Un atelier fictif doit produire une quantité fixée. Plus de l'un, moins de l'autre.
--- apres ---
Au meilleur point, les trois termes sont égaux. Un euro de plus rapporte autant sur chaque facteur : c'est la règle des économistes.
:::

:::carte ref=K24/1 kp=MATH-202.C4:cout-deux-facteurs lire=prop-termes titre="Le même calcul, d'autres prix"
Pour $ax + by + \frac{c}{xy}$, les deux pentes nulles disent que $ax$, $by$ et $\frac{c}{xy}$ sont **égaux**. Vérifie-le, puis sers-t'en.
:::

:::piege ref=K25 kp=MATH-202.C4:cout-deux-facteurs confiance=oui titre="Le meilleur ici, ou partout ?"
La hessienne regarde les environs du point. Et le reste du domaine ?
--- apres ---
**Local** et **global** sont deux questions. Pour la seconde, regarde les bords et ce qui se passe très loin.
:::

:::pont ref=K27 kp=MATH-202.C4:nature domaine=physique titre="La bille qui revient"
Une bille cherche toujours à descendre. Ici, la hauteur représente l'énergie.
--- apres ---
Un équilibre est **stable** au fond d'une cuvette d'énergie. Un satellite ou un pont se règlent avec cette idée.
:::

:::pont ref=K26 kp=MATH-202.C4:points-critiques domaine=ia titre="La droite la plus proche"
Trois mesures, et aucune droite ne passe par les trois. On cherche la moins mauvaise.
--- apres ---
Une somme de carrés à deux inconnues, à rendre minimale. C'est le premier modèle que l'on apprend à une machine.
:::

:::travail duree=30 titre="Deux boutons chez toi"
Trouve un réglage à deux boutons : une douche, un café (dose et durée), la luminosité et le contraste d'un écran. Cherche le meilleur réglage.
--- grille ---
- Une note est définie avant de commencer.
- Chaque bouton est essayé seul, dans les deux sens.
- Les deux boutons sont essayés **ensemble**, dans deux directions au moins.
- Le résultat dit s'il y a un effet croisé.
--- apres ---
S'il y a un effet croisé, régler bouton par bouton ne suffit pas. C'est ce que dit $\beta$.
:::

:::recap refs=P4,K18/2 titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K28 kp=MATH-202.C4:nature titre="À toi : une case manque"
**Par où attaquer** : écris $\det H$ et regarde le signe de chaque morceau.
:::

:::carte ref=K29 kp=MATH-202.C4:forme-quadratique titre="À toi : jusqu'où ça tient ?"
**Par où attaquer** : juste avant de changer de signe, l'expression touche $0$.
:::

:::carte ref=K30 kp=MATH-202.C4:nature titre="À toi : un minimum partout sur une droite"
**Par où attaquer** : imagine une vallée bien droite, et écris-la avec un carré.
:::

:::carte ref=K31 kp=MATH-202.C4:cout-deux-facteurs titre="À toi : seul, mais pas le meilleur"
**Par où attaquer** : étudie le point critique, puis va voir loin, là où $1 + x$ devient négatif.
:::

:::carte ref=K32 kp=MATH-202.C4:nature confiance=oui titre="À toi : toutes les droites d'accord"
**Par où attaquer** : au chapitre 1, toutes les droites étaient d'accord aussi. Quelle courbe les a démenties ?
:::
