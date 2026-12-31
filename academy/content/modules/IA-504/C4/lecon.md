## Dix places {#S1}

:::presentation
Une puce qui écrit une seule réponse à la fois passe surtout son temps à relire les poids du modèle. On groupe donc les demandes. Reste à savoir combien en grouper, quand les faire entrer, et jusqu'où charger la puce avant que l'attente explose. Tous les nombres de cette leçon sont inventés.
:::

:::objectifs
- Calculer le débit d'un lot, et le délai de chaque lecteur.
- Comparer lots fixes et lots continus sur une file.
- Trouver le point où l'attente explose, et l'effet de la dispersion des durées.
- Compter les demandes qui tiennent en mémoire.
:::

## Grouper les demandes {#S2}

:::definition id=def-lot titre="Pas, lot, débit"
Un **pas** écrit un jeton pour chaque demande présente. Le **lot** est l'ensemble des $n$ demandes présentes. Si un pas dure $a + b\,n$ millisecondes, le **débit** vaut $\frac{1\,000\,n}{a + b\,n}$ jetons par seconde. Chaque lecteur en reçoit $\frac{1\,000}{a + b\,n}$.
:::

La part fixe $a$ vient surtout de la lecture des poids, faite une fois pour tout le lot. Quand $n$ grandit, le débit monte vers $1\,000 / b$ sans l'atteindre, et chaque lecteur attend plus longtemps entre deux jetons.

Ce modèle est une droite, donc une simplification. Sur une vraie puce, on mesure la durée d'un pas pour plusieurs tailles de lot avant de s'en servir.

:::point id=P1 type=nombre reponse="400"
Un pas dure 30 ms, plus 1 ms par demande. Le lot a 20 demandes. Combien de jetons par seconde, en tout ?
:::

## Remplir les places vides {#S3}

:::definition id=def-continu titre="Lots fixes, lots continus"
**Lot fixe** : les demandes partent ensemble, et personne n'entre avant la fin de la plus longue. **Lot continu** : après chaque pas, les réponses finies sortent et des demandes de la file prennent leur place.
:::

Dans cette partie, on compte en cases : une place pendant un pas. Cela suppose des pas de même durée. En réalité, un pas avec des places vides est un peu plus court, puisque la part par demande n'est payée que pour les demandes présentes. La part fixe, elle, est payée en entier.

:::propriete id=prop-gain titre="Le gain a un plafond"
Avec $N$ places, une file déjà pleine et des pas de même durée, les lots continus vont au plus $N$ fois plus vite que les lots fixes.
:::

:::demonstration de=prop-gain
Soit $S$ le nombre total de jetons à écrire. En lots fixes, la réponse la plus longue du lot écrit à chaque pas : chaque pas produit au moins un jeton, donc il faut au plus $S$ pas. Avec $N$ places, un pas produit au plus $N$ jetons : quelle que soit la méthode, il faut au moins $S / N$ pas. Le rapport des deux nombres de pas ne dépasse donc pas $S / (S / N) = N$.
:::

Voici huit demandes sur quatre places, traitées des deux façons.

:::python
```python
longs = [3, 20, 5, 2, 4, 18, 6, 2]
places = 4

fixe = 0
for i in range(0, len(longs), places):
    fixe += max(longs[i:i + places])     # on attend la plus longue

fins = [0] * places
for n in longs:
    t = min(fins)                        # la place libre le plus tôt
    fins.remove(t)
    fins.append(t + n)
continu = max(fins)

for nom, pas in (('fixe', fixe), ('continu', continu)):
    part = 100 * sum(longs) / (places * pas)
    print(f'{nom:8s} {pas} pas, {part:.0f} % de cases utiles')
```
:::

Les lots fixes demandent 38 pas, avec 39 % de cases utiles. Les lots continus en demandent 21, avec 71 %. Les cases encore vides sont à la fin, quand la file est épuisée.

Si les huit réponses avaient la même longueur, les deux méthodes donneraient le même nombre de pas.

:::attention
Faire entrer une demande oblige à lire sa question. Si le texte est long, cette lecture bloque les autres réponses. On la découpe en morceaux, glissés entre les jetons des autres.
:::

:::point id=P2 type=nombre reponse="37.5" unite="%"
Un lot fixe de quatre demandes : 5, 5, 10 et 40 jetons. Quelle part des cases sert, en % ?
:::

## Quand l'attente explose {#S4}

:::definition id=def-usage titre="L'usage"
Il arrive $\lambda$ demandes par seconde (« lambda »), et chacune occupe la puce $s$ secondes en moyenne. L'**usage** $u = \lambda\,s$ est la part du temps où la puce travaille, tant que $u$ reste inférieur à 1.
:::

:::propriete id=prop-attente titre="Le temps passé dans la file"
Une demande est servie à la fois, dans l'ordre. Les arrivées se font au hasard, à un rythme moyen constant, et les durées sont sans mémoire : savoir depuis quand une réponse dure n'apprend rien sur ce qui reste. Si $u < 1$, le temps passé moyen, attente et service, vaut $T = \frac{s}{1 - u}$.
:::

:::demonstration de=prop-attente
On admet deux faits. Celui qui arrive au hasard trouve en moyenne $N$ demandes, le nombre moyen de présentes. Et $N = \lambda\,T$ : le nombre de présentes est le rythme des arrivées, multiplié par le temps que chacune reste.

Les durées sont sans mémoire, donc chaque demande trouvée, même celle en cours, prendra encore $s$ en moyenne. En ajoutant son propre service : $T = N\,s + s$.

On remplace $N$ : $T = \lambda\,s\,T + s = u\,T + s$. D'où $(1 - u)\,T = s$, puis $T = s / (1 - u)$.
:::

Pour $s = 2$ secondes, voici le temps passé moyen :

- usage de 50 % : 4 s ;
- usage de 80 % : 10 s ;
- usage de 90 % : 20 s ;
- usage de 95 % : 40 s ;
- usage de 99 % : 200 s.

De 50 à 80 %, on ajoute 6 secondes. De 95 à 99 %, on en ajoute 160. Il n'y a pas de seuil précis : c'est le délai promis qui dit où s'arrêter.

Et si les durées ne sont pas sans mémoire ? Il faut alors connaître leur dispersion.

:::propriete id=prop-dispersion titre="La dispersion allonge l'attente"
Une demande est servie à la fois, dans l'ordre, avec des arrivées au hasard à un rythme moyen constant. Les durées sont quelconques, indépendantes entre elles et des arrivées. Soit $c$ leur écart type divisé par leur moyenne $s$. Si $u < 1$, l'attente moyenne avant le service vaut $W = \frac{u\,s\,(1 + c^2)}{2\,(1 - u)}$.
:::

:::demonstration de=prop-dispersion
Celui qui arrive attend deux choses : la fin de la réponse en cours, puis les demandes qui étaient déjà dans la file.

La file contient en moyenne $\lambda\,W$ demandes, et chacune prendra $s$ : cela fait $\lambda\,W\,s = u\,W$.

Reste la réponse en cours. Pendant une réponse de durée $x$, le temps restant descend de $x$ à $0$ : sur un dessin, c'est un triangle d'aire $x^2 / 2$. Il commence $\lambda$ réponses par seconde, donc le temps restant moyen, compté comme nul quand la puce est libre, vaut $R = \lambda\,E(x^2) / 2$.

Or $E(x^2)$ est la variance plus le carré de la moyenne : $c^2 s^2 + s^2$. Donc $R = \lambda\,s^2 (1 + c^2) / 2 = u\,s\,(1 + c^2) / 2$.

Enfin $W = u\,W + R$, d'où $W = R / (1 - u)$.
:::

Prenons $s = 2$ secondes et un usage de 80 %. Seule la dispersion change :

- durées toutes égales, $c = 0$ : 4 s d'attente ;
- durées sans mémoire, $c = 1$ : 8 s, comme avec la première formule (10 s passées, dont 2 de service) ;
- quelques réponses très longues, $c = 3$ : 40 s.

Même usage, même durée moyenne, dix fois plus d'attente entre la première ligne et la dernière. L'usage seul ne suffit donc pas pour prévoir l'attente.

:::attention
Ces formules supposent des arrivées au hasard. Des demandes identiques, envoyées à intervalle fixe, n'attendent pas tant que $u \leq 1$. Un vrai service écrit aussi plusieurs réponses à la fois : les formules donnent la forme de la courbe, pas la valeur exacte. Et si $u > 1$, la file grandit tant que le pic dure.
:::

Avec plusieurs places, on simule. Les demandes arrivent au hasard, et une réponse fait 5 jetons trois fois sur quatre, 45 jetons une fois sur quatre. Le temps se compte en pas, supposés de même durée. En lots fixes, dès que le lot est fini, on prend les demandes présentes, quatre au plus.

:::python
```python
import random

places = 4

def attente(rythme, continu):
    rng = random.Random(1)               # les mêmes demandes pour les deux méthodes
    t, file = 0, []
    for _ in range(4000):
        t += rng.expovariate(rythme)     # une arrivée au hasard
        file.append((t, rng.choice([5, 5, 5, 45])))
    fins, total, i = [0] * places, 0, 0
    while i < len(file):
        if continu:
            k = fins.index(min(fins))    # la place libre le plus tôt
            a, n = file[i]
            debut = max(a, fins[k])
            fins[k] = debut + n
            total += debut - a
            i += 1
        else:
            debut = max(file[i][0], max(fins))   # tout le lot doit être fini
            lot = [(a, n) for a, n in file[i:i + places] if a <= debut]
            fins = [debut + max(n for a, n in lot)] * places
            total += sum(debut - a for a, n in lot)
            i += len(lot)
    return total / len(file)

print('arrivées par pas, attente fixe, attente continue')
for rythme in (0.05, 0.10, 0.15, 0.20, 0.25):
    print(f'{rythme:.2f}  {attente(rythme, False):8.1f}  {attente(rythme, True):8.1f}')
```
:::

Avant de lancer, on peut prévoir où chaque colonne explose.

**Lots continus.** Une réponse fait $0{,}75 \times 5 + 0{,}25 \times 45 = 15$ jetons en moyenne. Quatre places servent donc au plus $4 / 15 \approx 0{,}27$ demande par pas.

**Lots fixes.** Un lot plein ne dure 5 pas que si ses quatre réponses sont courtes, avec une chance de $0{,}75^4 \approx 0{,}32$. Sinon il dure 45 pas. Sa durée moyenne est d'environ 32 pas, donc on sert au plus $4 / 32{,}4 \approx 0{,}12$ demande par pas.

À partir de 0,15 arrivée par pas, les lots fixes ne suivent plus : leur file grandit sans fin, et la moyenne affichée monterait encore avec plus de demandes simulées. Les lots continus, eux, tiennent jusqu'à la dernière ligne, mais elle correspond à un usage de 94 % : leur attente y monte aussi. Changer de méthode déplace le point où l'attente explose. Cela ne le supprime pas.

:::point id=P3 type=nombre reponse="20" unite="s"
Une demande est servie à la fois, avec des arrivées au hasard et des durées sans mémoire. Elle occupe la puce 3 s en moyenne. L'usage est de 85 %. Combien de secondes passe-t-elle en tout, en moyenne ?
:::

## La mémoire par pages {#S5}

:::definition id=def-page titre="Une page"
Une **page** est un petit bloc de mémoire de taille fixe, par exemple la place de 16 jetons. Une demande reçoit une page quand elle en a besoin, et rend toutes ses pages quand elle a fini.
:::

:::propriete id=prop-page titre="Ce que l'on perd"
Avec des pages de $t$ jetons, une demande laisse au plus $t - 1$ cases vides : seule sa dernière page est entamée, et elle contient au moins un jeton.
:::

:::methode titre="Trouver ce qui casse en premier"
1. Limite de la mémoire : compte les demandes qui tiennent, avec une réserve pour leur croissance. Divise par le nombre de secondes où chacune garde son cache.
2. Limite du débit : prends les jetons par seconde mesurés pour cette taille de lot. Divise par les jetons d'une réponse.
3. Les deux limites sont maintenant en demandes par seconde. La plus petite casse d'abord.
4. Compare-la aux arrivées par seconde, et garde une part libre pour les vagues.
:::

Un exemple : 120 demandes tiennent en mémoire, et chacune garde son cache 10 s. La mémoire supporte 12 demandes par seconde. Le débit est de 4 000 jetons par seconde, pour des réponses de 400 jetons : il supporte 10 demandes par seconde. Ici, le débit casse d'abord. Si chaque demande gardait son cache 15 s, la mémoire n'en supporterait plus que 8, et ce serait elle.

:::point id=P4 type=nombre reponse="24"
Il reste 36 Go pour les caches. Un jeton prend 0,5 Mo. On réserve 3 000 jetons par demande. Combien de demandes tiennent ? (1 Go = 1 000 Mo)
:::

## Comme en entretien {#S6}

:::exemple titre="« Le service est lent depuis hier »"
L'usage est passé de 85 à 95 %, et le débit a monté d'autant, d'environ 12 %. Les lecteurs attendent beaucoup plus longtemps leur premier mot. Que dis-tu ?

--- solution ---

« Le débit a monté, donc la puce n'est pas en panne : elle reçoit plus de travail. Mais la part libre est passée de 15 à 5 %. Avec des arrivées au hasard et une durée de service inchangée, le temps passé est à peu près multiplié par trois. Je vérifie d'abord que l'attente est bien dans la file, avant le premier jeton. Je regarde ensuite d'où vient le travail en plus : des demandes plus nombreuses, ou des réponses plus longues. Dans le second cas, la durée de service monte aussi, et l'attente s'allonge encore. En attendant, je déplace vers la nuit les tâches sans lecteur pressé. Si la charge doit durer, il faut une puce de plus. »

En deux phrases : « Un peu plus de travail a mangé presque toute la part libre, donc la moindre vague fait la queue. Je retire de la charge ou j'ajoute de la capacité, et je surveille l'attente, pas seulement le débit. »
:::

## Récapitulatif {#S7}

:::resume
- Grouper partage la part fixe, mais allonge chaque pas.
- Les lots continus remplissent les places vides, et repoussent le point où l'attente explose.
- Arrivées au hasard, durées sans mémoire, une demande à la fois : temps passé = service / part libre.
- À usage égal, des durées plus dispersées allongent l'attente.
- Demandes présentes = arrivées par seconde × temps passé.
- Les pages évitent de réserver le pire cas.
- Pour comparer mémoire et débit, on les convertit en demandes par seconde.
:::

:::references
- [arxiv-int8] couvre : passer presque toutes les valeurs d'un modèle à 8 bits, sans perte mesurée. Des poids plus légers laissent plus de mémoire aux caches. Ne couvre ni les lots ni les files. En anglais.
- [arxiv-attention] couvre : le mécanisme d'attention, d'où viennent les clés et les valeurs gardées en mémoire. Les calculs de lots et de files de ce chapitre n'en sont pas tirés. En anglais.
:::
