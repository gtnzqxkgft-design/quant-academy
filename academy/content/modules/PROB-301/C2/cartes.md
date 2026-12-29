## Le budget de la nuit {#S1}

:::mission ref=K01 kp=PROB-301.C2:somme retour=S5 titre="Combien garder en caisse ?"
Des trottinettes tombent, l'assureur paie. La directrice veut un budget pour la nuit, et surtout une marge : de combien peut-on se tromper ?
--- apres ---
À la fin, tu sauras séparer deux hasards mêlés, et dire lequel coûte le plus cher. L'outil : la moyenne **quand on sait déjà quelque chose**.
:::

:::predire ref=K02 kp=PROB-301.C2:moyenne titre="Le kiosque et la météo"
Un problème plus calme pour commencer : un kiosque à glaces, trois météos, quatre moyennes.
--- apres ---
La moyenne « sachant chaud » a remplacé la moyenne de l'année. C'est toute l'idée du chapitre.
:::

## Une moyenne par situation {#S2}

:::predire ref=K03 kp=PROB-301.C2:moyenne confiance=oui titre="Prévoir la prévision"
Remonte d'un jour : tu ignores encore la météo. Ta prévision de demain, que peut-elle valoir ?
--- apres ---
Une prévision change avec l'information. Tant qu'elle n'est pas arrivée, la prévision est **au hasard**, elle aussi.
:::

:::classer ref=K04 kp=PROB-301.C2:moyenne titre="Nombre ou hasard ?"
Trois écritures presque pareilles. Regarde ce qui est écrit après la barre.
--- apres ---
Après la barre, une **valeur** : tu as un nombre. Après la barre, une **variable** : tu as une grandeur au hasard.
:::

:::carte ref=K05/1 kp=PROB-301.C2:moyenne lire=def-esperance-conditionnelle titre="Le mot : espérance conditionnelle"
C'est une moyenne ordinaire, faite avec la loi conditionnelle :
$$E(X \mid Y = y) = \sum_x x\,P(X = x \mid Y = y)$$
Si $Y$ reste au hasard, on écrit $E(X \mid Y)$ : elle prend la valeur de la situation qui arrive.
:::

:::carte ref=K06/1 kp=PROB-301.C2:moyenne titre="Avec une densité, pareil"
Pour des variables continues, l'intégrale remplace la somme. Mais si la coupe est plate, inutile d'intégrer : la moyenne est **au milieu**.
:::

:::exemple ref=K07 kp=PROB-301.C2:moyenne pourquoi_apres=3 titre="Une coupe qui monte"
Densité $x + y$ sur le carré de côté $1$. On commence par $y = 0$ ; tu feras $y = 1$.
--- etape but="Mesurer la coupe" ---
À $y = 0$, la coupe est $x$, d'aire $\frac12$.
--- etape but="Peser chaque x" ---
$\int_0^1 x \times x\,\mathrm{d}x = \frac13$.
--- etape but="Diviser" ---
$\frac{1/3}{1/2} = \frac23$ : la moyenne penche à droite, comme la coupe.
:::

:::carte ref=K08/1 kp=PROB-301.C2:moyenne lire=prop-connu titre="Ce qu'on sait sort de la moyenne"
Une fois $Y$ connue, elle se comporte comme un nombre :
$$E(XY \mid Y) = Y\,E(X \mid Y)$$
:::

:::recap refs=P1,K05/2,K34/1 titre="Sans regarder"
:::

## La moyenne des moyennes {#S3}

:::manipuler modele=loi famille=finie valeurs=40,100,200 probas=0.5,0.3,0.2 seuil=100 seuil_min=0 seuil_max=200 seuil_pas=20 nom_x="glaces, en moyenne" masquer=esperance ref=K09 kp=PROB-301.C2:totale titre="Trois prévisions, une année"
Les bâtons montrent les trois prévisions possibles, et leur fréquence. Où est le point d'équilibre ?
--- apres ---
$90$ : exactement la moyenne de l'année. On l'a retrouvée sans regarder un seul jour en détail.
:::

:::carte ref=K10/1 kp=PROB-301.C2:totale lire=prop-esperance-totale titre="L'espérance totale"
La moyenne des moyennes, pesée par les fréquences, redonne la moyenne générale :
$$E(X) = E\big(E(X \mid Y)\big)$$
Quand un problème est trop dur, choisis un $Y$ qui le rendrait facile.
:::

:::estompe ref=K11 kp=PROB-301.C2:totale montrer=0 titre="Le bâton cassé deux fois"
**L'idée** : si on connaissait le premier morceau, le second serait facile. Alors on fait comme si.
--- etape but="Faire comme si" ---
Sachant $Y = 0{,}6$ : la moitié, $0{,}3$.
--- etape but="Prendre la moyenne" ---
$E\left(\frac{Y}{2}\right) = \frac{0{,}5}{2} = 0{,}25$.
:::

:::estompe ref=K12 kp=PROB-301.C2:pas montrer=0 titre="Attendre un six"
**L'idée** : regarder ce qui se passe au **premier** lancer. S'il rate, on se retrouve exactement au départ.
--- etape but="La chance de recommencer" ---
Cinq faces sur six : $\frac56$.
--- etape but="L'équation" ---
$x - \frac56 x = 1$, donc $\frac{x}{6} = 1$.
:::

:::carte ref=K13/1 kp=PROB-301.C2:pas lire=prop-premier-succes titre="Le premier succès"
Si chaque essai réussit avec la probabilité $p$, sans mémoire, il faut en moyenne
$$\frac{1}{p}$$
essais. Une chance sur mille ? Mille essais, en moyenne.
:::

:::piege ref=K14 kp=PROB-301.C2:pas confiance=oui titre="Garder ou relancer ?"
Un $3$, dans la main. Et le droit de retenter ta chance, une fois.
--- apres ---
On ne compare pas « gagner » et « perdre ». On compare ce qu'on a à la **moyenne de la suite**.
:::

:::carte ref=K15 kp=PROB-301.C2:pas titre="Le prix d'un droit"
Pouvoir refuser, cela vaut de l'argent. Combien ? Sépare les deux cas : je garde, je relance.
:::

:::carte ref=K16/1 kp=PROB-301.C2:pas figure=souris titre="La souris sans mémoire"
Trois portes, trois suites possibles. Note $x$ le temps moyen depuis le départ, et écris-le de trois façons.
:::

:::recap refs=P2,P6,K13/2 titre="Sans regarder"
:::

## La meilleure prévision {#S4}

:::predire ref=K17 kp=PROB-301.C2:prevision confiance=oui titre="Un seul délai à annoncer"
Le client déteste les surprises : une erreur deux fois plus grande l'énerve quatre fois plus.
--- apres ---
Avec le carré, c'est la **moyenne** qui gagne. Elle n'est pourtant ni le délai le plus fréquent, ni le milieu.
:::

:::manipuler modele=fonction famille=trinome a=1 b=-6 c=16 x=1 x_min=0 x_max=8 x_pas=0.5 y_min=0 y_max=34 sans=racines,formule masquer=sommet nom_x="délai annoncé (jours)" nom_y="pénalité moyenne" ref=K18 kp=PROB-301.C2:prevision titre="Le creux de la courbe"
Fais glisser ton annonce. La pénalité descend, puis remonte. Jusqu'où descend-elle ?
--- apres ---
Le creux est à la moyenne, et sa hauteur est la **variance**. Même la meilleure annonce laisse ce hasard-là.
:::

:::carte ref=K19/1 kp=PROB-301.C2:prevision lire=prop-meilleure titre="Le prix d'une annonce"
$$E\big((X - a)^2\big) = V(X) + \big(E(X) - a\big)^2$$
Le premier morceau, tu le subis. Le second, tu le choisis. Et si tu connais $Y$, la meilleure annonce devient $E(X \mid Y)$.
:::

:::piege ref=K20 kp=PROB-301.C2:prevision confiance=oui titre="Et sans le carré ?"
Le client compte maintenant les jours d'erreur, un par un.
--- apres ---
Avant de dire « la meilleure prévision », demande toujours : meilleure **pour quelle pénalité** ?
:::

:::recap refs=P3,K19/2 titre="Sans regarder"
:::

## Deux sources de doute {#S5}

:::predire ref=K21 kp=PROB-301.C2:variance figure=kiosque titre="Que vaut un bulletin météo ?"
Chaque point est une moyenne, chaque barre un écart-type de part et d'autre.
--- apres ---
Une information vaut beaucoup quand les situations sont **loin** les unes des autres, et régulières chacune.
:::

:::estompe ref=K22 kp=PROB-301.C2:variance montrer=0 figure=kiosque titre="Dedans, et entre"
**L'idée** : mesurer d'abord la longueur des barres, puis la distance entre les points.
--- etape but="Dedans" ---
$0{,}5 \times 100 + 0{,}3 \times 400 + 0{,}2 \times 1\,600 = 490$.
--- etape but="Entre" ---
$11\,800 - 8\,100 = 3\,700$.
--- etape but="Additionner" ---
$490 + 3\,700 = 4\,190$.
:::

:::carte ref=K23/1 kp=PROB-301.C2:variance lire=prop-variance-totale titre="La variance totale"
$$V(X) = E\big(V(X \mid Y)\big) + V\big(E(X \mid Y)\big)$$
À gauche, ce qui **reste** quand on connaît $Y$. À droite, ce que $Y$ **explique**.
:::

:::piege ref=K24 kp=PROB-301.C2:variance confiance=oui titre="Une information qui ne sert à rien ?"
Le jour de la semaine change la loi des ventes. Change-t-il ton annonce ?
--- apres ---
$Y$ peut tout dire du **risque** et rien de la **moyenne**. En finance, c'est courant : on prévoit mieux l'agitation que la direction.
:::

:::carte ref=K25/1 kp=PROB-301.C2:variance titre="La part expliquée"
Ce que $Y$ explique, divisé par le total. C'est l'idée du $R^2$ d'une régression.
:::

:::estompe ref=K26 kp=PROB-301.C2:somme montrer=0 titre="La nuit, enfin"
**L'idée** : faire comme si on connaissait $N$. Le total est alors une somme de $N$ coûts, facile.
--- etape but="La moyenne" ---
$4 \times 500 = 2\,000$.
--- etape but="Dedans" ---
$4 \times 90\,000 = 360\,000$.
--- etape but="Entre" ---
$500^2 \times 4 = 1\,000\,000$.
--- etape but="La racine" ---
$\sqrt{1\,360\,000} \approx 1\,166$.
:::

:::carte ref=K27/1 kp=PROB-301.C2:somme lire=prop-somme-aleatoire titre="Un nombre inconnu de termes"
$N$ termes indépendants, de même loi que $C$, et $N$ au hasard :
$$V(S) = E(N)\,V(C) + V(N)\,E(C)^2$$
Le hasard des termes, puis le hasard de leur nombre.
:::

:::carte ref=K28 kp=PROB-301.C2:somme titre="Un seul levier"
La directrice ne peut financer qu'une mesure. Compare les deux morceaux avant de répondre.
:::

:::recap refs=P4,P5,K25/2 titre="Sans regarder"
:::

## Comme un quant {#S6}

:::predire ref=K29 kp=PROB-301.C2:pas confiance=oui titre="Pile pile contre pile face"
Deux suites de deux lancers, aussi probables l'une que l'autre. Vous partez en même temps.
--- apres ---
La chance d'une suite ne dit pas combien on l'attend. Ce qui compte, c'est ce que tu **gardes** quand tu rates.
:::

:::estompe ref=K30 kp=PROB-301.C2:pas montrer=0 figure=etats titre="Deux situations, deux équations"
**L'idée** : une inconnue par situation. À chaque lancer, on paie $1$ et on suit une flèche.
--- etape but="Depuis le départ" ---
Pile mène à $y$, face laisse à $x$.
--- etape but="Après un pile" ---
Pile termine, face ramène à $x$.
--- etape but="Remplacer" ---
$x = 2 + y = 3 + \frac{x}{2}$.
:::

:::python kp=PROB-301.C2:pas titre="Vingt mille attentes"
```python
from random import choice, seed
seed(1)

def attente(suite):
    vus = ""
    while not vus.endswith(suite):
        vus = vus + choice("PF")
    return len(vus)

for suite in ["PP", "PF"]:
    total = 0
    for essai in range(20000):
        total = total + attente(suite)
    print(suite, total / 20000)
```
```sortie
PP 5.98275
PF 4.001
```
--- apres ---
$6$ et $4$, au hasard près. Essaie « PFP » : devine d'abord si elle fait attendre plus que « PPP ».
:::

:::carte ref=K31 kp=PROB-301.C2:pas titre="À toi : deux relances"
**Remonte le temps** : la valeur du jeu à une relance devient ton nouveau seuil.
:::

:::carte ref=K33 kp=PROB-301.C2:pas titre="À toi : la collection"
**Découpe** l'attente en morceaux. Dans chacun, la chance de réussir est fixe.
:::

:::carte ref=K35 kp=PROB-301.C2:totale titre="À toi : des dés qui lancent des dés"
**Fais comme si** le premier dé était connu.
:::

:::carte ref=K32 kp=PROB-301.C2:totale confiance=oui titre="À toi : la phrase fausse"
Trois phrases, dont deux que tu viens de démontrer.
:::
