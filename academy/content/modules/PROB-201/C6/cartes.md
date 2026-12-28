## Une nuit suffit-elle ? {#S1}

:::mission ref=K01 kp=PROB-201.C6:tcl retour=S6 titre="Une nuit pour une étoile"
La nuit tombe sur le petit observatoire. L'astronome réserve la coupole, mais une nuit coûte cher. « Une seule suffira », promet le technicien. Elle veut savoir **à quel point** il en est sûr.
--- apres ---
Deux réponses honnêtes à une même question. La garantie tient pour toutes les lois, et coûte quatre nuits. L'approximation tient en une seule, à condition d'en vérifier les hypothèses.
:::

:::predire ref=K02 kp=PROB-201.C6:grands-nombres confiance=oui titre="Le hasard doit bien compenser"
Le technicien regarde l'écran : dix poses au-dessus de la moyenne, à la suite. Il sourit.
--- apres ---
Aucune mémoire, aucune compensation. Si une moyenne se calme, c'est pour une **autre** raison. Laquelle ?
:::

## Des garanties sans connaître la loi {#S2}

:::predire ref=K03 kp=PROB-201.C6:markov confiance=oui titre="Une moyenne, et rien d'autre"
La notice de la caméra ne donne qu'un seul nombre. Peut-on déjà promettre quelque chose ?
--- apres ---
Une moyenne basse interdit les valeurs énormes **trop souvent**. Voyons pourquoi.
:::

:::exemple ref=K04 kp=PROB-201.C6:markov pourquoi_apres=2 titre="Compter les rayons"
Au plus, combien de poses sur $100$ peuvent avoir reçu $10$ rayons ou plus, si la moyenne est de $2$ ?
--- etape but="Traduire la moyenne en total" ---
$100 \times 2 = 200$ rayons à distribuer.
--- etape but="Servir les poses très touchées" ---
Chacune en prend au moins $10$.
--- etape but="Compter" ---
$\frac{200}{10} = 20$ poses au plus, soit $\frac{2}{10}$ : la moyenne, divisée par le seuil.
:::

:::carte ref=K05/1 kp=PROB-201.C6:markov lire=prop-markov figure=queue titre="L'inégalité de Markov"
Si $X \geq 0$ et $a > 0$ :
$$P(X \geq a) \leq \frac{E(X)}{a}$$
Un **plafond**, sans rien savoir d'autre que la moyenne.
:::

:::piege ref=K06 kp=PROB-201.C6:markov confiance=oui titre="La règle qui dit zéro"
Une règle vraie, un calcul juste, et une conclusion absurde.
--- apres ---
Avant Markov, un seul contrôle : la variable peut-elle être **négative** ? Si oui, on s'arrête.
:::

:::estompe ref=K07 kp=PROB-201.C6:tchebychev montrer=0 titre="Et si l'on connaît aussi l'écart-type ?"
**L'idée** : le carré d'un écart n'est jamais négatif. On peut donc lui appliquer Markov.
--- etape but="Deux écarts-types" ---
$\frac{\sigma^2}{4\sigma^2} = \frac14$.
--- etape but="Cinq écarts-types" ---
$\frac{\sigma^2}{25\sigma^2} = \frac{1}{25}$.
:::

:::carte ref=K08/1 kp=PROB-201.C6:tchebychev lire=prop-tchebychev titre="L'inégalité de Tchebychev"
Pour toute loi de variance $\sigma^2$ et toute marge $\varepsilon > 0$ :
$$P(\lvert X - \mu \rvert \geq \varepsilon) \leq \frac{\sigma^2}{\varepsilon^2}$$
Une garantie, même si la loi est inconnue.
:::

:::piege ref=K09 kp=PROB-201.C6:tchebychev confiance=oui titre="Deux nombres pour une question"
L'astronome compare deux livres. Ils ne donnent pas le même résultat.
--- apres ---
Un plafond n'est pas une estimation. On l'utilise quand on ne sait **rien** de la loi, ou quand une erreur coûterait très cher.
:::

:::recap refs=P1,P2 titre="Sans regarder"
:::

## La moyenne se calme {#S3}

:::predire ref=K10 kp=PROB-201.C6:grands-nombres confiance=oui titre="Deux fois plus précis"
L'image est encore trop bruitée. L'astronome veut une erreur deux fois plus petite.
--- apres ---
La précision coûte cher : chaque fois qu'on divise l'erreur par deux, on **quadruple** le travail.
:::

:::manipuler modele=limite u="racine(100/n)" limite=0 epsilon=5 epsilon_crans=1,2,5 rang=1 rang_min=1 rang_max=200 rang_pas=1 n_max=200 y_min=0 y_max=11 sans=formule ref=K11 kp=PROB-201.C6:grands-nombres titre="L'erreur, pose après pose"
Chaque point est l'écart-type de la moyenne après $n$ poses. Règle la marge sur $1$, puis cherche le bon rang.
--- apres ---
La chute est rapide au début, puis très lente. Les vingt-cinq premières poses font plus que les cent suivantes.
:::

:::estompe ref=K12 kp=PROB-201.C6:grands-nombres montrer=0 titre="D'où vient la racine ?"
**L'idée** : additionner les variances, puis diviser le total par le nombre de poses.
--- etape but="Le total" ---
$25 \times 100 = 2\,500$, donc un écart-type de $50$.
--- etape but="La moyenne" ---
$\frac{50}{25} = 2$, c'est-à-dire $\frac{10}{\sqrt{25}}$.
:::

:::carte ref=K13/1 kp=PROB-201.C6:grands-nombres lire=prop-moyenne figure=resserre titre="L'écart-type d'une moyenne"
Pour $n$ mesures **indépendantes** d'écart-type $\sigma$ :
$$\sigma(M_n) = \frac{\sigma}{\sqrt{n}}$$
Le total s'étale, la moyenne se resserre.
:::

:::carte ref=K14 kp=PROB-201.C6:grands-nombres lire=prop-lgn titre="La loi des grands nombres"
Pour n'importe quelle marge fixée, le risque de s'en écarter tend vers $0$. Tu as tous les outils : remets la preuve en ordre.
:::

:::piege ref=K15 kp=PROB-201.C6:grands-nombres confiance=oui titre="Et le nombre de piles ?"
« Plus on lance, plus on se rapproche de la moitié. » Oui, mais **quoi** se rapproche ?
--- apres ---
Rien ne compense : les anciens écarts sont **noyés** dans la masse des nouveaux lancers.
:::

:::carte ref=K17 kp=PROB-201.C6:tchebychev titre="La garantie de l'astronome"
« Je veux une promesse qui tienne quel que soit le bruit. » Donne-lui le nombre de poses.
:::

:::recap refs=P3,K05/2,K08/2 titre="Sans regarder"
:::

## La cloche sort de n'importe quoi {#S4}

:::predire ref=K18 kp=PROB-201.C6:tcl confiance=oui titre="Douze hasards plats"
Chaque nombre vient d'un rectangle, plat comme une table. On en additionne douze.
--- apres ---
La cloche apparaît toute seule. Elle ne vient pas des nombres, mais de l'**addition**.
:::

:::python kp=PROB-201.C6:tcl titre="Dix mille totaux"
```python
from random import random, seed
seed(5)
loin = 0
for essai in range(10000):
    total = 0
    for i in range(12):
        total = total + random()
    if abs(total - 6) > 2:
        loin = loin + 1
print(loin)
```
```sortie
471
```
--- apres ---
Le total a pour moyenne $6$ et pour écart-type $1$. Une vraie cloche en annonce $455$ à plus de deux écarts-types. Remplace `random()` par `random()**2` : la cloche résiste.
:::

:::carte ref=K20/1 kp=PROB-201.C6:tcl lire=prop-tcl figure=formes titre="Le théorème central limite"
Mesures indépendantes, de même loi, de variance finie non nulle. Quand $n$ grandit,
$$P\left(\frac{M_n - \mu}{\sigma / \sqrt{n}} \leq z\right) \to \Phi(z)$$
**Quelle que soit** la loi de départ.
:::

:::estompe ref=K19 kp=PROB-201.C6:tcl montrer=0 titre="Combien de poses, avec la cloche ?"
**L'idée** : demander que $1{,}96$ écart-type de la moyenne tienne dans la marge.
--- etape but="Isoler la racine" ---
$\frac{1{,}96 \times 10}{\sqrt{n}} \leq 1$, donc $\sqrt{n} \geq 19{,}6$.
--- etape but="Mettre au carré, arrondir vers le haut" ---
$n \geq 384{,}16$ : $385$ poses, soit $6$ h $25$.
:::

:::piege ref=K21 kp=PROB-201.C6:tcl confiance=oui titre="Mille poses"
Le technicien a retenu : « Avec beaucoup de poses, tout devient normal. »
--- apres ---
Retiens la phrase exacte : la **moyenne** de nombreuses mesures suit à peu près une cloche. Pas les mesures.
:::

:::carte ref=K22 kp=PROB-201.C6:tcl titre="Et avec toute la nuit ?"
L'astronome utilise ses $480$ poses. Quel risque lui reste-t-il ?
:::

:::recap refs=P4,K13/2 titre="Sans regarder"
:::

## Quand y croire {#S5}

:::manipuler modele=loi famille=binomiale n=10 n_min=10 n_max=100 n_pas=10 p=0.1 nom_x="poses touchées" sans=ecart_type ref=K23 kp=PROB-201.C6:quand titre="La cloche arrive"
Avec $10$ poses, la forme bute contre le zéro. Ajoute des poses, jusqu'à ce qu'elle se décolle.
--- apres ---
Ce qui compte n'est pas $n$ seul, mais le nombre de succès **attendus**.
:::

:::carte ref=K24/1 kp=PROB-201.C6:quand lire=prop-controles titre="Deux contrôles avant la cloche"
Pour un comptage de $n$ essais de probabilité $p$, on vérifie :
$$np \geq 5 \quad \text{et} \quad n(1 - p) \geq 5$$
C'est une règle d'usage, pas un théorème.
:::

:::piege ref=K25 kp=PROB-201.C6:quand confiance=oui titre="Moins de zéro rayon"
Un calcul sans faute donne un résultat impossible.
--- apres ---
Un résultat absurde est un **signal** : l'outil est hors de son domaine.
:::

:::carte ref=K26 kp=PROB-201.C6:quand titre="Des barres sous une courbe"
Un comptage fait des barres, la cloche fait une aire. Il faut choisir où couper.
:::

:::predire ref=K27 kp=PROB-201.C6:echec confiance=oui titre="Une moyenne nerveuse"
Le technicien teste un nouveau capteur. Il attend que la moyenne se calme.
--- apres ---
Pas de moyenne finie, pas de loi des grands nombres. Fais-le tourner toi-même.
:::

:::python kp=PROB-201.C6:echec titre="La moyenne qui saute"
```python
from random import random, seed
seed(4)
total = 0
for i in range(1, 100001):
    total = total + 1 / (1 - random())
    if i in (100, 1000, 10000, 100000):
        print(i, round(total / i, 1))
```
```sortie
100 7.7
1000 7.7
10000 11.4
100000 165.6
```
--- apres ---
Change le nombre dans `seed` : l'histoire est différente à chaque fois. Une moyenne calme pendant mille tirages ne prouve rien.
:::

:::piege ref=K28 kp=PROB-201.C6:echec confiance=oui titre="Le voile de la nuit"
Un voile léger couvre le ciel toute la nuit. « Pas grave, dit le technicien, on a $480$ poses. »
--- apres ---
Une erreur **commune** à toutes les mesures ne se moyenne pas. Dix mille poses n'y changeraient rien.
:::

:::carte ref=K16 kp=PROB-201.C6:echec titre="La ligne qui casse"
Le voile ruine la preuve de la loi des grands nombres. Retrouve l'endroit exact.
:::

:::pont ref=K29 kp=PROB-201.C6:grands-nombres domaine=finance titre="D'une séance à une année"
En finance, on mesure le risque d'une journée, puis on l'annonce sur une année. Tu sais maintenant d'où vient ce facteur.
--- apres ---
C'est la fameuse racine de $252$. Elle suppose des séances **indépendantes** : ce n'est qu'une approximation.
:::

:::recap refs=P5,K20/2,K24/2 titre="Sans regarder"
:::

## Comme un quant {#S6}

:::carte ref=K35 kp=PROB-201.C6:tcl confiance=oui titre="À toi : la ligne fausse"
Trois phrases, dites avec la même assurance. L'une d'elles est répétée partout, et elle est fausse.
:::

:::carte ref=K30 kp=PROB-201.C6:tcl titre="À toi : un pour cent de trop"
**Encadre** d'abord : $51$ % de piles, est-ce banal ? Puis calcule l'écart-type.
:::

:::carte ref=K31 kp=PROB-201.C6:grands-nombres titre="À toi : les centimes perdus"
**Par où attaquer** : le pire cas ne dit rien du cas habituel. Additionne des variances.
:::

:::carte ref=K32 kp=PROB-201.C6:tcl titre="À toi : la fausse cloche"
**Par où attaquer** : pourquoi douze, et pas dix ? Calcule la variance.
:::

:::carte ref=K33 kp=PROB-201.C6:echec titre="À toi : jouerais-tu ?"
**Par où attaquer** : la moyenne et le cas typique ne racontent pas la même histoire. Calcule **les deux**.
:::

:::carte ref=K34 kp=PROB-201.C6:echec titre="À toi : avant de signer"
**Par où attaquer** : la formule en $\frac{\sigma}{\sqrt{n}}$ a une condition. Est-elle remplie ?
:::
