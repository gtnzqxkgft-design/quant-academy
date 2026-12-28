## Un tas au milieu du champ {#S1}

:::mission ref=K01 kp=PROB-201.C1:simuler retour=S7 figure=champs titre="Le robot qui sème en tas"
Un robot semeur tourne au centre d'un champ rond (exemple fictif). À gauche, ce qu'il a fait. À droite, ce que veut l'agronome. Le stagiaire qui a écrit le programme ne voit pas l'erreur. Une seule ligne est à changer.
--- apres ---
`random()` donne des nombres bien étalés entre $0$ et $1$. La racine les pousse vers le bord, juste assez pour que deux surfaces égales reçoivent autant de graines. Tu ne l'as pas deviné : tu sais maintenant le retrouver pour n'importe quelle loi.
:::

:::manipuler modele=frequence famille=piece ref=K02 kp=PROB-201.C1:repartition confiance=oui titre="Combien au centre ?" p=0.25 graine=3 n=0 n_min=0 n_max=1000 n_pas=50 nom_a=dedans nom_b=dehors experience="graines semées au hasard dans le champ" masquer=probabilite
Fais d'abord ton pari. Puis lance le semis régulier que voudrait l'agronome : la courbe suit la part des graines « dedans », à moins de $5$ m du centre.
--- apres ---
La série finit à $257$ : le hasard bouge un peu. La surface, elle, dit $250$. Moitié moins loin, c'est quatre fois moins de terrain. Le robot du stagiaire en met deux fois trop.
:::

:::carte ref=K03 kp=PROB-201.C1:repartition titre="La même règle, à toute distance"
On note $R$ la distance au centre d'une graine prise au hasard. Majuscule : le hasard. Minuscule, $x$ ou $r$ : un nombre. Dans un semis régulier, la probabilité de tomber dans une zone est sa part de la surface.
:::

:::predire ref=K04 kp=PROB-201.C1:densite titre="Dix anneaux, cent graines chacun"
Alors d'où vient le tas ? Découpe le champ en anneaux d'un mètre de large. L'ancien programme donne en moyenne $100$ graines à chacun.
--- apres ---
Cent graines sur un mouchoir, cent autres sur dix-neuf mouchoirs : voilà le tas. Reste à comprendre comment une machine peut tirer « moins souvent près du centre ». Pour cela, il faut savoir décrire un hasard qui prend **toutes** les valeurs.
:::

## Un point ne pèse rien {#S2}

:::predire ref=K05 kp=PROB-201.C1:point-nul confiance=oui titre="Trois mètres, pile"
L'agronome te tend un capteur idéal : il mesure une distance sans aucun arrondi.
--- apres ---
Toutes les distances exactes sont dans ce cas. Et pourtant, chaque graine tombe quelque part. Les points ne disent rien : il faut regarder autre chose.
:::

:::estompe ref=K06 kp=PROB-201.C1:point-nul montrer=1 parties=b,c figure=anneaux titre="Rétrécis l'anneau"
Tu doutes de ce zéro ? Enferme la distance dans un anneau de plus en plus mince, entre $3$ et $3 + h$ mètres.
--- etape but="Un mètre de large" ---
$\dfrac{4^2 - 3^2}{100} = 0{,}07$, soit $7$ %.
--- etape but="Dix centimètres de large" ---
$\dfrac{3{,}1^2 - 3^2}{100} = \dfrac{0{,}61}{100} = 0{,}0061$.
--- etape but="N'importe quelle largeur" ---
$\dfrac{(3 + h)^2 - 3^2}{100} = \dfrac{6h + h^2}{100}$, qui tend vers $0$ avec $h$. Or $P(R = 3)$ ne dépasse aucun de ces nombres : elle est nulle.
:::

:::carte ref=K07 kp=PROB-201.C1:point-nul lire=def-continue titre="Compter, ou mesurer"
Une variable **discrète** prend des valeurs séparées : on additionne des bâtons. Une variable est **continue** si aucune valeur exacte n'a de probabilité : $P(X = a) = 0$ pour chaque nombre $a$. On mesure alors des intervalles, et $<$ ou $\leq$ donnent le même résultat.
:::

:::piege ref=K08/1 kp=PROB-201.C1:point-nul confiance=oui titre="L'attente au feu"
--- apres ---
Une durée se mesure, et pourtant $T$ charge la valeur $0$. Elle n'est ni discrète ni continue : un mélange des deux. Avant d'écrire $P(X = a) = 0$, demande-toi si une valeur précise peut revenir souvent.
:::

:::carte ref=K09 kp=PROB-201.C1:point-nul titre="Le stagiaire s'emballe"
Il a compris qu'un point ne pèse rien. Il en tire une conclusion de trop, puis une autre.
:::

## Des probabilités par mètre {#S3}

:::predire ref=K10 kp=PROB-201.C1:densite titre="Ce qui survit quand tout s'écrase"
Une ville, un quartier, une rue : la population fond, mais « habitants **par** km² » garde un sens. Cherche ici le nombre qui résiste.
--- apres ---
$0{,}06$ **par mètre** : ce n'est pas une probabilité, c'est une probabilité par mètre. Et ce quotient-là, tu le connais : c'est la pente de $\dfrac{x^2}{100}$ en $3$.
:::

:::manipuler modele=secante ref=K11 kp=PROB-201.C1:densite titre="Une pente à lire" f="x^2/100" a=3 a_min=1 a_max=9 a_pas=1 h=1 h_crans=0.1,0.5,1 x_min=0 x_max=10 nom_x="distance (m)" nom_y="part plus près"
La courbe donne la part des graines tombées à moins de $x$ mètres. Prends le plus petit $h$, puis éloigne-toi du centre jusqu'à ce que la pente vaille $0{,}14$ par mètre.
--- apres ---
La pente grandit avec la distance : un anneau d'un mètre couvre plus de terrain loin du centre. En $x$, elle vaut $\dfrac{2x}{100} = \dfrac{x}{50}$.
:::

:::carte ref=K12/1 kp=PROB-201.C1:densite lire=def-densite figure=bande titre="La densité : une hauteur, pas une probabilité"
La **densité** $f$ dit combien il y a de probabilité par mètre, en chaque point. Une probabilité est une **aire** sous sa courbe :
$$P(a \leq X \leq b) = \int_a^b f(x)\,\mathrm{d}x.$$
On additionne des tranches de hauteur $f(x)$ et de largeur $\mathrm{d}x$.
:::

:::carte ref=K13/1 kp=PROB-201.C1:densite titre="De tête, sans intégrale"
Pour une bande mince, l'aire est presque un rectangle : hauteur fois largeur. L'agronome veut un ordre de grandeur, tout de suite, au bord du champ.
:::

:::exemple ref=K14 kp=PROB-201.C1:densite pourquoi_apres=2 titre="Le robot dévie de sa ligne"
Exemple fictif. L'écart $X$ entre une graine et la ligne visée, en décimètres, a pour densité $\dfrac{3}{4}(1 - x^2)$ entre $-1$ et $1$, et $0$ ailleurs. Quelle part des graines tombe à moins de $0{,}5$ dm de la ligne, d'un côté ou de l'autre ?
--- etape but="Dessiner avant de calculer" ---
Une bosse, haute au milieu. L'aire entre $-0{,}5$ et $0{,}5$ dépasse donc la moitié.
--- etape but="Doubler la moitié droite" ---
$P(-0{,}5 \leq X \leq 0{,}5) = 2\int_0^{0{,}5} \dfrac{3}{4}(1 - x^2)\,\mathrm{d}x$.
--- etape but="Intégrer" ---
$\dfrac{3}{2}\left[x - \dfrac{x^3}{3}\right]_0^{0{,}5} = \dfrac{3}{2}\left(\dfrac{1}{2} - \dfrac{1}{24}\right) = \dfrac{11}{16} \approx 69$ %.
:::

:::piege ref=K15 kp=PROB-201.C1:densite confiance=oui titre="Même champ, autre unité"
--- apres ---
Une densité peut dépasser $1$, et de beaucoup. Seule l'aire est bornée : le champ ne mesure que $0{,}01$ km, et le triangle a toujours une aire de $1$.
:::

:::pont ref=K16 kp=PROB-201.C1:densite domaine=physique titre="L'atome qui ressemble à ton champ"
Dans un atome d'hydrogène au repos, la distance de l'électron au noyau est aléatoire. On la compte en rayons de Bohr, la taille typique de l'atome. À quelle fréquence le trouve-t-on à moins d'un rayon ?
--- apres ---
Le nuage est le plus dense **sur** le noyau, et pourtant la densité de la distance y est nulle. Comme au centre de ton champ : tout près d'un point, il n'y a presque pas de place.
:::

:::recap refs=P1,K08/2,P2 kp=PROB-201.C1:densite titre="Sans regarder"
:::

## Le total doit faire un {#S4}

:::predire ref=K17 kp=PROB-201.C1:constante titre="Le réglage que personne n'a noté"
Deuxième parcelle : une bande droite de $10$ m, où le robot ralentit au milieu. Le stagiaire connaît la forme de la densité. Il a perdu son réglage $k$, et il n'y a personne à qui le demander.
--- apres ---
La forme ne suffit pas : c'est le total qui fixe la hauteur. Une graine tombe forcément quelque part.
:::

:::carte ref=K18/1 kp=PROB-201.C1:constante lire=prop-densite titre="Les deux contrôles"
Une fonction $f$, continue sauf peut-être en quelques points, est une densité si :
1. $f(x) \geq 0$ partout ;
2. $\int_{-\infty}^{+\infty} f(x)\,\mathrm{d}x = 1$.

Hors de l'intervalle annoncé, elle vaut $0$ : l'intégrale se réduit à cet intervalle. À toi.
:::

:::piege ref=K19 kp=PROB-201.C1:constante confiance=oui titre="Le total est bon. Et alors ?"
--- apres ---
Une probabilité négative : cette fonction n'est pas une densité. Dans le total, le morceau négatif s'est caché derrière un morceau trop grand. Regarde le signe **avant** d'intégrer.
:::

:::classer ref=K20 kp=PROB-201.C1:constante titre="Densité, ou imposteur ?"
Chaque fonction est nulle hors de l'intervalle indiqué. Le signe d'abord, le total ensuite.
:::

## Compter depuis le début {#S5}

:::predire ref=K21 kp=PROB-201.C1:repartition figure=autonomie titre="La batterie du robot"
Le robot est électrique. Sa batterie peut lâcher à tout moment, mais surtout après $8$ heures (exemple fictif). L'agronome a $9$ heures de travail devant elle.
--- apres ---
Deux rectangles : $0{,}4$, puis $0{,}3$. Refaire cette addition à chaque question serait pénible. Autant la faire une fois pour toutes, pour **chaque** durée.
:::

:::carte ref=K22/1 kp=PROB-201.C1:repartition lire=def-repartition figure=cumul titre="La fonction de répartition"
Elle compte tout ce qui est arrivé jusqu'à $x$ :
$$F(x) = P(X \leq x) = \int_{-\infty}^{x} f(t)\,\mathrm{d}t.$$
On dit « la répartition ». Elle monte de $0$ à $1$ et ne redescend pas. Une aire devient une soustraction : $P(a < X \leq b) = F(b) - F(a)$.
:::

:::estompe ref=K23 kp=PROB-201.C1:repartition montrer=1 parties=b,c titre="Un morceau à la fois"
Toujours la batterie. Une formule par morceau, et aucun morceau oublié.
--- etape but="Jusqu'à 8 heures" ---
$F(x) = 0$ avant $0$, puis $F(x) = 0{,}05x$ entre $0$ et $8$.
--- etape but="Entre 8 et 10 heures" ---
$0{,}4$ est déjà acquis. On ajoute $0{,}3(x - 8)$ : $F(x) = 0{,}3x - 2$.
--- etape but="Après 10 heures" ---
Tout est arrivé : $F(x) = 1$. Contrôle : en $10$, le morceau d'avant donne $3 - 2 = 1$, les deux se rejoignent.
:::

:::carte ref=K24 kp=PROB-201.C1:repartition lire=prop-derivee titre="Le chemin du retour"
$F$ additionne les tranches de $f$, donc sa pente est $f$. Partout où $f$ est continue :
$$F'(x) = f(x).$$
On intègre pour monter de $f$ à $F$, on dérive pour redescendre. Essaie sur la batterie de secours.
:::

:::manipuler modele=fonction famille=trinome ref=K25 kp=PROB-201.C1:quantile confiance=oui titre="La moitié des graines" a=0.01 b=0 c=0 niveau=0.5 x=0 x_min=0 x_max=10 x_pas=0.1 sans=racines,delta,sommet nom_x=distance unite_x=m nom_y="part plus près" masquer=antecedent
Un pari d'abord. Ensuite, éloigne-toi du centre jusqu'à ce que la courbe atteigne la ligne $0{,}5$ : une graine sur deux est alors plus près.
--- apres ---
Pas $5$ m : ce disque-là ne contient qu'un quart du terrain. La distance que tu as trouvée s'appelle la **médiane**. Elle n'a aucune raison d'être au milieu.
:::

:::carte ref=K26/1 kp=PROB-201.C1:quantile lire=def-quantile titre="Lire la courbe à l'envers"
Le **quantile d'ordre** $p$, noté $q_p$, laisse une part $p$ en dessous de lui :
$$F(q_p) = p.$$
D'habitude, tu as la distance et tu cherches la probabilité. Ici, c'est l'inverse. La médiane est $q_{0{,}5}$.
:::

:::estompe ref=K27 kp=PROB-201.C1:quantile montrer=0 titre="Ce qu'on imprime sur la notice"
Le vendeur veut une phrase simple : « durée dépassée $15$ fois sur $100$ ». Laquelle ?
--- etape but="Traduire « dépassée »" ---
Au-dessus : $0{,}15$. En dessous : $F(q) = 1 - 0{,}15 = 0{,}85$.
--- etape but="Choisir le morceau, puis résoudre" ---
$F(8) = 0{,}4$ ne suffit pas : $q$ vient après $8$ h. $0{,}3q - 2 = 0{,}85$ donne $q = 9{,}5$ h, soit $9$ h $30$.
:::

:::pont ref=K28 kp=PROB-201.C1:quantile domaine=finance titre="La question du directeur des risques"
Il ne demande pas « combien perd-on d'habitude ? ». Il demande : « quelle perte ne dépasse-t-on qu'une séance sur cent ? » Exemple fictif.
--- apres ---
C'est un quantile, d'ordre $0{,}99$. Les banques l'appellent *value at risk*, « valeur en risque ». Il dit où commence la mauvaise zone. Il ne dit pas combien on y perd.
:::

:::recap refs=P3,P4,K12/2 kp=PROB-201.C1:quantile titre="Sans regarder"
:::

## Fabriquer n'importe quelle loi {#S6}

:::predire ref=K29/1 kp=PROB-201.C1:simuler titre="Une machine qui ne sait faire qu'une chose"
`random()` tire un nombre $U$ de densité constante entre $0$ et $1$ : on dit **uniforme**. L'aire est un rectangle, donc $P(U \leq u) = u$. Le stagiaire essaie une racine, un peu au hasard.
--- apres ---
$16$ % : exactement ce qu'un semis régulier demande à moins de $4$ m. Coup de chance, ou règle générale ?
:::

:::carte ref=K30 kp=PROB-201.C1:simuler titre="À toi : la preuve en cinq lignes"
Une seule idée : transformer une question sur $R$ en une question sur $U$, la seule à laquelle on sait répondre. C'est **passer par la répartition**. On fixe $r$ entre $0$ et $10$.
:::

:::python kp=PROB-201.C1:simuler titre="Les deux programmes, face à face"
```python
from math import sqrt
from random import random, seed

seed(1)
avant = 0
apres = 0
for i in range(1000):
    u = random()
    if 10 * u < 7:
        avant = avant + 1
    if 10 * sqrt(u) < 7:
        apres = apres + 1
# part des graines à moins de 7 m
print(round(avant / 1000, 1))
print(round(apres / 1000, 1))
```
```sortie
0.7
0.5
```
--- apres ---
Les mêmes tirages $u$, deux semis. Avec la racine, il faut $u < 0{,}49$ pour tomber à moins de $7$ m : une graine sur deux environ.
:::

:::carte ref=K31/1 kp=PROB-201.C1:simuler lire=prop-inverse figure=inverse titre="Tirer une hauteur, lire une distance"
Quand $F$ monte de $0$ à $1$ sans palier : tire $U$, puis résous $F(x) = U$. La solution $X = F^{-1}(U)$ a pour répartition $F$. Des hauteurs régulières donnent des valeurs serrées là où $F$ est raide. Essaie sur la première batterie.
:::

:::estompe ref=K32 kp=PROB-201.C1:simuler montrer=0 titre="D'une densité à une ligne de code"
On veut un tirage de densité $\dfrac{x^3}{4}$ sur $[0 \, ; 2]$, celle que tu as réglée tout à l'heure. La machine n'offre que $u$.
--- etape but="Monter de la densité à la répartition" ---
$F(x) = \int_0^x \dfrac{t^3}{4}\,\mathrm{d}t = \dfrac{x^4}{16}$ : elle vaut $0$ en $0$ et $1$ en $2$.
--- etape but="Lire à l'envers" ---
$\dfrac{x^4}{16} = u$ donne $x^4 = 16u$, puis $x = 2u^{1/4}$, positif. En Python : `x = 2 * random() ** 0.25`.
:::

:::piege ref=K33 kp=PROB-201.C1:simuler confiance=oui titre="Le carré d'un nombre bien étalé"
--- apres ---
$U^2$ n'est plus uniforme : un dixième des valeurs s'entasse sous $0{,}01$. Sa densité, $\dfrac{1}{2\sqrt{x}}$, devient infinie en $0$, et son aire fait pourtant $1$.
:::

:::recap refs=P5,K34,K26/2 kp=PROB-201.C1:simuler titre="Sans regarder"
:::

## Comme un quant {#S7}

:::carte ref=K35 kp=PROB-201.C1:densite titre="À toi : la tige coupée"
Parle à voix haute, dans cet ordre. Je **nomme** ce qui est au hasard. J'**encadre** la réponse. Je **calcule** par le chemin le plus court. Je **contrôle**. La correction suit ces quatre temps, puis donne les deux phrases à dire.
:::

:::carte ref=K36 kp=PROB-201.C1:simuler titre="À toi : la première phrase"
En entretien, on juge ton départ avant ton calcul. Choisis d'abord ce que tu dirais, puis finis.
:::

:::pont ref=K37 kp=PROB-201.C1:simuler domaine=finance titre="Les comptes qui sonnent faux"
Donne un premier avis en trois secondes. Puis traduis « commencer par $1$ » en une condition sur $U$.
--- apres ---
Beaucoup de listes de nombres étalées sur plusieurs ordres de grandeur commencent par $1$ environ trois fois sur dix : c'est la **loi de Benford**. Des auditeurs s'en servent pour repérer des comptes inventés, où les premiers chiffres sont trop réguliers. C'est un indice, pas une preuve.
:::

:::carte ref=K38 kp=PROB-201.C1:simuler titre="À toi : le stagiaire n'a plus de racine"
La touche est cassée. Il tire deux nombres et garde le plus grand. Bricolage, ou idée ?
:::

:::carte ref=K39 kp=PROB-201.C1:simuler titre="À toi : un tirage qui peut aller très loin"
Écris la ligne, calcule un risque, puis écoute un candidat répondre et trouve ce qui cloche.
:::
