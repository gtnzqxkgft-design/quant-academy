## Deux places pour un kiosque {#S1}

:::presentation
Tu choisis, tu vois le résultat de ton choix, et rien des autres. Faut-il reprendre ce qui a marché, ou essayer ce que tu connais mal ? Tu apprends à chiffrer ce que coûte chaque façon de faire, puis à écrire une règle qui dose ses essais.
:::

:::objectifs
- Calculer le regret d'une suite de choix.
- Montrer pourquoi un hasard constant coûte une droite.
- Calculer l'indice d'une borne de confiance, et dire d'où vient sa marge.
- Comparer les deux règles sur les mêmes bras, et voir ce qu'une preuve ne dit pas.
:::

## Compter ce que l'on a manqué {#S2}

Chaque choix possible s'appelle un **bras**, comme celui d'une machine à sous. Le problème entier s'appelle un **bandit**. Explorer, c'est jouer un bras pour le connaître. Exploiter, c'est jouer celui que l'on croit le meilleur.

:::definition id=def-regret titre="Le regret"
Soit $\mu_i$ le gain moyen réel du bras $i$, et $\mu^*$ le plus grand de ces gains. Un tour sur le bras $i$ coûte l'écart $\Delta_i = \mu^* - \mu_i$. Si le bras $i$ a été joué $N_i$ fois, le regret vaut $\sum_i N_i \Delta_i$.
:::

Le regret compare des moyennes réelles, pas des gains reçus. Un coup de chance sur un mauvais bras n'efface pas son coût. Dans la vie, on ne connaît pas les $\mu_i$ : le regret sert surtout à juger une règle, par le calcul ou en simulation.

:::point id=P1 type=nombre reponse="3"
A rapporte 0,8 en moyenne, B 0,5. Tu as joué B 10 fois, et A le reste du temps. Quel est ton regret ?
:::

## Garder une part de hasard {#S3}

Le choix **glouton** prend la meilleure moyenne observée. Il peut rester bloqué : si A réussit son premier essai et si B rate le sien, B n'est plus joué, même s'il est meilleur. On ajoute donc une part de hasard $p$ : à chaque tour, avec une chance $p$, on tire le bras au sort.

:::propriete id=prop-droite titre="Un hasard constant coûte une droite"
Avec deux bras d'écart $\Delta$ et une part de hasard constante $p$, le regret moyen après $n$ tours est au moins $n \, p \, \Delta / 2$.
:::

:::demonstration de=prop-droite
À chaque tour, on tire au sort avec une chance $p$. Le tirage tombe sur le mauvais bras une fois sur deux. Le mauvais bras est donc joué avec une chance d'au moins $p/2$, quoi que l'on sache déjà. Chaque tour coûte au moins $p\Delta/2$ en moyenne. On additionne $n$ tours. Si le meilleur bras est déjà connu, il y a égalité.
:::

Et si la part de hasard diminue ? Prenons deux bras d'écart 0,2, le meilleur étant déjà connu, et une part de $10/t$ au tour $t$, sans dépasser 1. Le regret vaut environ 5,6 après 1 000 tours et 7,9 après 10 000. Avec 10 % de hasard constant, il vaut 10, puis 100. Ce calcul laisse un danger de côté : si le hasard baisse trop vite, on peut ne pas repérer le meilleur bras.

:::point id=P2 type=nombre reponse="12"
Deux bras d'écart 0,3, le meilleur est connu. La part de hasard reste à 0,1. Quel est le regret moyen après 800 tours ?
:::

## Être optimiste avec mesure {#S4}

Le hasard essaie aussi des bras que l'on sait mauvais. Une **borne de confiance** vise plutôt ceux dont on doute. L'indice d'un bras est sa moyenne observée, plus une marge qui dépend de son nombre d'essais. On joue le plus grand indice. La règle étudiée ici s'appelle **UCB1**. Les lettres UCB viennent de l'anglais *upper confidence bound*, « borne supérieure de confiance ».

:::propriete id=prop-borne titre="La marge vient du risque accepté"
Les gains sont entre 0 et 1, et les $n$ essais sont indépendants. Avec la marge $b = \sqrt{\frac{2 \ln t}{n}}$, la chance que la vraie moyenne dépasse la moyenne observée d'au moins $b$ est au plus $1/t^4$.
:::

:::demonstration de=prop-borne
On admet l'inégalité de Hoeffding : cette chance est au plus $e^{-2nb^2}$. On veut $e^{-2nb^2} = t^{-4} = e^{-4 \ln t}$. Les exposants sont égaux : $2nb^2 = 4 \ln t$. Donc $b^2 = \frac{2 \ln t}{n}$, et $b$ est sa racine positive.
:::

Le même plafond vaut dans l'autre sens, quand la moyenne observée dépasse la vraie d'au moins $b$.

Pourquoi un risque aussi petit que $1/t^4$ ? À chaque tour, chaque bras peut avoir reçu 1, 2, ou jusqu'à $t$ essais. Il faut couvrir tous ces cas, puis additionner sur tous les tours. Avec $1/t^4$, la somme reste bornée.

:::methode titre="Jouer avec une borne de confiance"
1. Ramène les gains entre 0 et 1. S'ils vont de 0 à $M$, tu peux aussi les garder et multiplier la marge par $M$.
2. Essaie chaque bras une fois.
3. Calcule sa moyenne observée.
4. Ajoute la marge $\sqrt{2 \ln t / n}$.
5. Joue le plus grand indice.
6. Note le gain et recommence à l'étape 3.
:::

Pour le kiosque, une recette peut aller de 0 à 200 €, par exemple. Une marge de 0,4 € n'aurait alors aucun sens : il faut 0,4 × 200, soit 80 €.

:::attention
Un grand indice ne désigne pas forcément le meilleur bras. Il peut venir d'une bonne moyenne, ou d'un manque d'essais.
:::

:::point id=P3 type=nombre reponse="0.9"
Un bras a une moyenne de 0,5 sur 100 essais, et $\ln t = 8$. Quel est son indice ?
:::

## Comparer les règles, voir leurs limites {#S5}

Auer, Cesa-Bianchi et Fischer ont démontré en 2002 que le regret d'UCB1 grandit au plus comme un logarithme.

:::propriete id=prop-log titre="Le plafond du regret d'UCB1"
Les gains sont indépendants, entre 0 et 1, et les moyennes sont fixes. Pour tout nombre de tours $n$, le regret moyen d'UCB1 est au plus $\sum_i \frac{8 \ln n}{\Delta_i}$, plus une constante qui ne dépend pas de $n$. La somme porte sur les bras moins bons que le meilleur.
:::

:::demonstration de=prop-log
Voici l'idée. Prends un bras moins bon, d'écart $\Delta$, déjà joué $N$ fois.

Sa marge est au plus $\sqrt{2 \ln n / N}$. Elle passe sous $\Delta/2$ dès que $N \geq 8 \ln n / \Delta^2$.

Suppose alors que les moyennes observées de ce bras et du meilleur restent à moins d'une marge des vraies. L'indice du mauvais bras est sous sa vraie moyenne plus deux marges, donc sous $\mu^*$. L'indice du meilleur bras est au-dessus de $\mu^*$. Le mauvais bras n'est pas choisi.

Il ne peut donc être rejoué que si une moyenne sort de sa marge. Au tour $t$, on couvre au plus $t$ nombres d'essais pour chacun des deux bras : ce risque est au plus $2t \times 1/t^4 = 2/t^3$. La somme de ces risques sur tous les tours est finie.

Le mauvais bras est donc joué au plus $8 \ln n / \Delta^2$ fois, plus une constante, en moyenne. Chaque fois coûte $\Delta$ : on obtient $8 \ln n / \Delta$.
:::

De 1 000 à 1 000 000 de tours, $\ln n$ double, alors qu'une droite est multipliée par mille. Un petit écart rend le plafond plus haut : deux bras proches sont longs à départager.

Ce résultat vaut pour tout nombre de tours, mais c'est un plafond, pas le regret lui-même. Avec deux bras d'écart 0,2, son terme principal vaut $40 \ln n$. À 1 000 tours, il autorise déjà 276, alors que le pire regret possible est 200 : il est vrai, et il n'apprend rien. De plus, le résultat linéaire ne vise que le hasard constant. Dans les essais du même article, un hasard décroissant bien réglé fait à peu près aussi bien qu'une variante réglée de la borne. Enfin, le théorème suppose des moyennes fixes : si le meilleur bras change, un long passé ralentit la règle.

Pour comparer vraiment, on fait jouer les deux règles sur les mêmes bras, avec plusieurs **graines**. Une graine est le nombre de départ qui fixe la suite des tirages : la même graine redonne la même partie.

Prévois avant de lancer. L'écart est de 0,4 et le hasard de 10 % : il coûte au moins 0,02 par tour en moyenne, soit 200 après 10 000 tours. Pour la borne, le mauvais bras recule à peu près quand sa marge vaut l'écart, soit après $2 \ln n / 0{,}4^2$ essais, environ 115. Cela donne un regret de l'ordre de 46. Et après 100 tours, laquelle vois-tu devant ?

:::python
```python
import math
import random
import statistics

vrai = [0.4, 0.8]
horizons = [100, 1000, 10000]

def partie(regle, graine):
    rng = random.Random(graine)
    nb, somme = [0, 0], [0, 0]
    regret, releve = 0, []
    for t in range(1, horizons[-1] + 1):
        if t <= 2:
            bras = t - 1                   # un essai de chaque bras
        elif regle == 'hasard' and rng.random() < 0.1:
            bras = rng.randrange(2)
        else:
            ind = []
            for i in range(2):
                v = somme[i] / nb[i]
                if regle == 'borne':
                    v += math.sqrt(2 * math.log(t) / nb[i])
                ind.append(v)
            bras = ind.index(max(ind))
        if rng.random() < vrai[bras]:
            somme[bras] += 1
        nb[bras] += 1
        regret += max(vrai) - vrai[bras]
        if t in horizons:
            releve.append(regret)
    return releve

for regle in ('hasard', 'borne'):
    parties = [partie(regle, g) for g in range(20)]
    print(regle)
    for k, n in enumerate(horizons):
        r = [p[k] for p in parties]
        m = statistics.mean(r)
        e = statistics.stdev(r)
        print(f'  {n} tours : regret {m:.1f}, écart-type {e:.1f}')
```
:::

Lis trois choses dans le résultat. Comment chaque regret passe-t-il de 1 000 à 10 000 tours ? L'ordre des deux règles est-il le même aux trois horizons ? L'écart entre elles est-il grand devant l'écart-type, qui mesure la dispersion d'une partie à l'autre ? Change ensuite `vrai` pour rapprocher les deux bras, et recommence.

Apprendre vite et encaisser vite sont deux buts différents. En 1985, un essai sur des nouveau-nés en détresse respiratoire modifiait les chances du tirage après chaque résultat. Onze bébés ont reçu l'ECMO, une oxygénation du sang hors du corps, et ont survécu. Le seul qui a reçu le soin habituel est mort. Un seul cas dit très peu de ce soin. John Worrall précise que deux des douze bébés ont été traités après l'arrêt prévu : il faut donner les deux comptes. Cette critique vise cet essai et sa règle, pas tous les tirages adaptatifs.

:::point id=P4 type=nombre reponse="0.01" forme=probabilite
Un bras réussit avec une chance de 0,9. Quelle est la chance que ses deux premiers essais, indépendants, ratent tous les deux ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Quelle règle pour nos trois messages d'accueil ? »"
Le site inventé reçoit 2 000 visiteurs par jour. Le message choisi restera en place un mois. Comment réponds-tu ?

--- solution ---

Raisonne en trois temps. Le temps qui reste : environ 60 000 visiteurs, donc des essais peuvent être rentables. La stabilité : les goûts changent-ils entre la semaine et le week-end ? Le but : encaisser pendant le mois, ou savoir de façon sûre lequel est le meilleur ?

Puis dis-le en deux phrases : « Si les taux sont stables et que le but est d'encaisser, je prends une borne de confiance, et je la compare en simulation à un hasard décroissant. Si le but est de mesurer l'écart entre les messages, je garde des parts égales plus longtemps, et j'accepte un regret plus grand. »
:::

## Récapitulatif {#S7}

:::resume
- Le regret additionne les écarts au meilleur bras.
- Sans essais, un mauvais départ peut tromper longtemps.
- Un hasard constant coûte une droite, UCB1 au plus un logarithme.
- L'indice : la moyenne plus une prime au doute.
- Le bon dosage dépend du temps, de la stabilité et du but.
:::

:::references
- [auer-2002] couvre : le regret d'UCB1 et du hasard constant. En anglais.
- [robertson-rar-pmc] couvre : le bilan de l'essai de 1985. En anglais.
- [worrall-2006] couvre : la critique de cet essai. En anglais.
:::
