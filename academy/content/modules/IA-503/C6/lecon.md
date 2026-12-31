## Des semaines sans dormir {#S1}

:::presentation
Un grand entraînement dure des semaines, sur des milliers de machines qui tombent en panne. Pendant ce temps, on ne voit presque rien : des courbes. Ce chapitre montre comment les lire, comment séparer un vrai problème d'un simple bruit, et comment choisir quand sauver et d'où repartir.
:::

:::objectifs
- Prévoir la première valeur de la perte, et reconnaître quatre formes de courbe.
- Comparer une baisse au bruit de la mesure.
- Calculer le temps moyen entre deux pannes.
- Démontrer et appliquer la règle de Young pour l'intervalle entre deux sauvegardes.
:::

## Quatre formes à reconnaître {#S2}

:::definition id=def-pertes titre="Perte d'entraînement, perte de validation"
La **perte d'entraînement** se mesure sur les textes que le modèle est en train de lire. La **perte de validation** se mesure sur des textes gardés à part, qu'il ne lit jamais pour apprendre. Pour un jeton, la perte est $-\ln p$, où $p$ est la chance que le modèle donnait au bon jeton.
:::

:::propriete id=prop-depart titre="La première valeur se prévoit"
Un modèle qui donne la même chance à chacun de ses $V$ jetons a une perte de $\ln V$.
:::

:::demonstration de=prop-depart
Chaque jeton reçoit la chance $\frac{1}{V}$. Quel que soit le bon jeton, la perte vaut $-\ln\frac{1}{V} = \ln V$. La moyenne sur un lot de textes vaut donc $\ln V$ aussi.
:::

Avec 50 000 jetons, on attend environ 10,8. Une première valeur de 35 veut dire que le modèle est très sûr de lui, et qu'il se trompe : on cherche une erreur avant de payer la suite.

| Ce que l'on voit | Ce que l'on fait |
|---|---|
| La perte baisse de plus en plus lentement, la validation suit | On continue |
| Un pic d'une étape, puis retour à la normale | On note l'étape, et on continue |
| La perte monte depuis des centaines d'étapes | On revient à une sauvegarde d'avant |
| La perte n'a jamais bougé | On cherche une erreur dans le programme |

Une cinquième forme demande les deux courbes : la perte d'entraînement baisse, celle de validation remonte. Le modèle apprend ses textes par cœur. On garde alors les poids du record de validation, à condition de les avoir sauvés.

:::attention
La forme oriente le geste. Elle ne donne pas toujours la cause : une divergence peut venir d'un pas trop grand, d'un lot abîmé ou d'une puce qui calcule faux.
:::

:::point id=P1 type=nombre reponse="3000"
La perte de validation vaut 2,4, puis 2,1, puis 2,0, puis 2,2, puis 2,5, aux étapes 1 000, 2 000, 3 000, 4 000 et 5 000. Le modèle de quelle étape gardes-tu ?
:::

## Le bruit et la pente {#S3}

Chaque étape lit un autre lot de textes. La perte saute donc d'une étape à l'autre, même quand le modèle change très peu.

:::definition id=def-lissage titre="Moyenne mobile exponentielle"
On avance avec $m_t = k\,m_{t-1} + (1-k)\,x_t$, où $x_t$ est la nouvelle mesure et $k$ un poids entre 0 et 1. Plus $k$ est proche de 1, plus la courbe est lisse, et plus elle réagit tard.
:::

:::propriete id=prop-memoire titre="Le passé s'efface par produits"
Dans $m_t$, une mesure vieille de $n$ étapes a le poids $(1-k)\,k^n$.
:::

:::demonstration de=prop-memoire
On remplace $m_{t-1}$ par $k\,m_{t-2} + (1-k)\,x_{t-1}$. La mesure $x_{t-1}$ reçoit le poids $k(1-k)$. À chaque remplacement suivant, une mesure plus ancienne reçoit un facteur $k$ de plus. Après $n$ remplacements, le facteur est $k^n$.
:::

:::propriete id=prop-bruit titre="Le bruit d'une moyenne"
La moyenne de $n$ mesures indépendantes, de même écart-type $\sigma$, a pour écart-type $\frac{\sigma}{\sqrt{n}}$.
:::

:::demonstration de=prop-bruit
Les variances de mesures indépendantes s'ajoutent : la somme a pour variance $n\sigma^2$. Diviser par $n$ divise la variance par $n^2$. Il reste $\frac{\sigma^2}{n}$, dont la racine est $\frac{\sigma}{\sqrt{n}}$.
:::

:::exemple titre="La perte baisse-t-elle encore ?"
Nombres inventés. La baisse attendue est de 0,01 par millier d'étapes. On mesure toutes les 10 étapes, avec un bruit de 0,05. Un millier d'étapes suffit-il pour voir la baisse ?

--- solution ---

Un millier d'étapes donne 100 mesures : le bruit de leur moyenne est $0{,}05 / 10 = 0{,}005$. On compare deux moyennes, donc le bruit de l'écart est $0{,}005 \times \sqrt{2} \approx 0{,}007$.

La baisse de 0,01 fait 1,4 fois ce bruit. C'est trop peu pour conclure. Avec quatre milliers d'étapes de chaque côté, la baisse attendue est quatre fois plus grande, et le bruit deux fois plus petit : l'écart fait alors plus de 11 fois le bruit.

Ce calcul suppose des mesures indépendantes. Si deux lots voisins se ressemblent, le vrai bruit est plus grand.
:::

:::point id=P2 type=nombre reponse="2.6"
L'ancienne moyenne vaut 2,5 et garde un poids de 0,8. La nouvelle mesure vaut 3. Quelle est la nouvelle moyenne ?
:::

## Dix mille machines {#S4}

:::definition id=def-temps titre="Temps moyen entre deux pannes"
C'est la durée totale, divisée par le nombre de pannes. Si une seule panne arrête tout, si les machines sont semblables et si leurs pannes n'ont aucun lien, $n$ machines ont un temps moyen $n$ fois plus court qu'une seule.
:::

L'entraînement de Llama 3 405B, suivi pendant 54 jours, s'est arrêté 466 fois, dont 419 sans prévenir. Environ 78 % de ces arrêts imprévus viennent du matériel, de façon sûre ou soupçonnée. Le temps utile a pourtant dépassé 90 %.

Deux rythmes circulent : une panne toutes les 3 heures, ou toutes les 2,78 heures. Les deux sont justes. Le premier divise les 1 296 heures par les 419 arrêts imprévus. Le second compte les 466 arrêts. Pour choisir quand sauver, on prend le premier : avant un arrêt prévu, on sauve exprès.

:::definition id=def-muette titre="Panne muette"
Une panne est muette quand la machine continue de travailler et donne des résultats faux, sans message.
:::

Chez ByteDance, en trois mois et sur 9 600 processeurs, un système a compté 38 236 pannes visibles et 5 948 pannes muettes. Il donne l'alerte quand la perte, ou la taille des corrections, est multipliée par 5. Ces nombres viennent d'un article qui cite l'étude d'origine.

:::point id=P3 type=nombre reponse="6" unite="h"
Un entraînement de 30 jours a connu 120 pannes. Combien d'heures entre deux pannes, en moyenne ?
:::

## Quand sauver, d'où repartir {#S5}

:::propriete id=prop-young titre="La règle de Young"
Une sauvegarde dure $c$. Une panne arrive toutes les $m$ en moyenne, et fait refaire en moyenne la moitié d'un intervalle. Si $c$ est petit devant $m$, la perte de temps est la plus petite quand on sauve toutes les $T = \sqrt{2\,c\,m}$.
:::

:::demonstration de=prop-young
La part du temps passée à sauver est $\frac{c}{T}$. Chaque panne fait refaire $\frac{T}{2}$ en moyenne, donc la part refaite est $\frac{T}{2m}$. Il faut rendre $P = \frac{c}{T} + \frac{T}{2m}$ le plus petit possible.

Le produit des deux termes vaut $\frac{c}{2m}$ : il ne dépend pas de $T$. Quand un produit de deux nombres positifs est fixé, leur somme est la plus petite s'ils sont égaux. On écrit $\frac{c}{T} = \frac{T}{2m}$, donc $T^2 = 2\,c\,m$.
:::

Au meilleur intervalle, on perd autant à sauver qu'à refaire. Avec $c = 5$ et $m = 360$ minutes, on trouve $T = 60$ minutes et une perte totale de 16,7 %. À 240 minutes, elle monte à 35,4 %.

Cette règle oublie le temps de redémarrage. Daly l'a corrigée pour en tenir compte. Pour un ordre de grandeur, la version simple suffit.

:::python
```python
import random

random.seed(2)
c, m = 5, 360          # en minutes

def essai(T, but=60000):
    fait, temps = 0, 0
    panne = random.expovariate(1/m)
    while fait < but:
        fin = temps + T + c
        if panne < fin:     # à refaire
            temps = panne
            panne = temps
            panne += random.expovariate(1/m)
        else:
            temps, fait = fin, fait + T
    return 100 * (temps/fait - 1)

for T in [15, 30, 60, 120, 240]:
    print(T, round(essai(T)), "%")
```
:::

Le programme tire des pannes au hasard. La perte est faible autour de 60 minutes, et bien plus forte aux deux bouts. Ses nombres dépassent un peu la formule, qui est une approximation.

:::methode titre="Repartir après une explosion"
1. Arrête, et garde les courbes et les journaux.
2. Remonte jusqu'à la **première** étape anormale, qui précède souvent l'explosion.
3. Choisis une sauvegarde faite avant cette étape.
4. Change une seule chose, puis relance.
5. Surveille le passage de l'étape où tout avait commencé.
:::

:::point id=P4 type=nombre reponse="30" unite="min"
Une sauvegarde prend 3 minutes. Une panne arrive toutes les 150 minutes. Quel intervalle donne la règle de Young ?
:::

## Comme en entretien {#S6}

:::exemple titre="« La perte a explosé cette nuit. Que faites-vous ? »"
Exemple inventé. Les sauvegardes datent des étapes 12 000, 12 200 et 12 400. La perte explose à l'étape 12 450. Que réponds-tu ?

--- solution ---

**Le raisonnement.** La sauvegarde la plus récente n'est pas forcément saine. On cherche quand la taille des corrections a changé. Si c'est à l'étape 12 150, les sauvegardes 12 200 et 12 400 contiennent déjà le problème.

**En deux phrases.** « J'arrête, je garde les courbes, et je cherche la première étape anormale. Je repars de la sauvegarde d'avant, ici 12 000, en ne changeant qu'une chose, pour savoir ce qui a réparé. »
:::

## Récapitulatif {#S7}

:::resume
- Au départ, la perte vaut le logarithme du nombre de jetons.
- On lit deux courbes : textes lus, textes neufs.
- Le bruit d'une moyenne baisse comme une racine.
- Plus de machines, moins de temps entre deux pannes.
- Intervalle de Young : racine de $2\,c\,m$.
- On repart d'avant la première étape anormale.
:::

:::references
- [llama-2024] couvre : les arrêts comptés sur 54 jours, leurs causes et le temps utile. En anglais.
- [tomshardware-2024] couvre : le rythme d'une panne imprévue toutes les trois heures environ. En anglais.
- [byterobust-2025] couvre : le rythme de 2,78 heures et les pannes sans signal clair. En anglais.
- [ghost-2026] couvre : le compte des pannes visibles et muettes, et le seuil d'alerte. Source secondaire, en anglais.
- [daly-sauvegardes] couvre : la règle de Young et sa correction. En anglais.
:::
