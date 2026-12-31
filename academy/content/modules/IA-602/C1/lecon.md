## Le cheval qui compte {#S1}

:::presentation
Un sujet peut t'occuper dix ans. Une question peut recevoir une réponse en deux mois. Tu apprends à passer de l'un à l'autre, à écrire d'avance ce qui te donnerait tort, et à vérifier que ta mesure et ton budget permettent de trancher.
:::

:::objectifs
- Transformer un sujet en question mesurable.
- Écrire ce qui te ferait dire non.
- Vérifier que la marge permet de choisir entre deux hypothèses.
- Estimer le coût avant de commencer.
:::

Le cheval Hans donnait le résultat d'un calcul en tapant du sabot. Oskar Pfungst a comparé deux situations. Quand le questionneur connaissait le nombre, Hans réussissait 98 % de 42 essais. Quand personne ne le connaissait, il réussissait 8 % de 49 essais. L'écart est de 90 points : le cheval avait besoin que quelqu'un sache.

## Du sujet à la question {#S2}

:::definition id=def-question titre="Question mesurable"
Une question mesurable nomme quatre choses : ce que l'on étudie, ce à quoi on le compare, le terrain d'essai, et la mesure. Exemple inventé : « Sur 400 factures, un modèle relu par un second fait-il moins d'erreurs que seul ? »
:::

:::methode titre="Resserrer un sujet"
1. Écris le sujet en quelques mots.
2. Tires-en un effet que l'on pourrait observer.
3. Choisis deux situations qui diffèrent par une seule chose.
4. Choisis ce que tu comptes, et sur quoi.
5. Relis : la conclusion doit garder la taille de la question.
:::

:::attention
Une question peut être mesurable et passer à côté du sujet. Compter les lignes de code est facile. Cela ne dit pas si le travail est mieux fait.
:::

:::point id=P1 type=nombre reponse="35"
Situation 1 : 30 réussites sur 40 essais. Situation 2 : 20 sur 50. Quel écart entre les deux taux, en points de pourcentage ?
:::

## Ce qui te ferait dire non {#S3}

:::definition id=def-hypothese titre="Hypothèse et seuil de refus"
Une hypothèse est une réponse annoncée avant la mesure, et qui peut être fausse. Son seuil de refus dit quels résultats te la feraient abandonner. Il s'écrit avant de voir les résultats, et il se lit avec la marge.
:::

Exemple inventé : tu annonces un gain d'au moins 5 points. Tu mesures 3 points, à 1 point près. Le gain est entre 2 et 4 : tu rejettes l'hypothèse. Avec une marge de 3 points, il serait entre 0 et 6. Tu ne pourrais ni la rejeter, ni la confirmer.

Pouvoir échouer ne suffit pas. Il faut aussi qu'une idée fausse ait peu de chances de passer. Prends l'annonce « au moins 3 réussites sur 4 », et quelqu'un qui répond à pile ou face. Il y a 16 suites possibles, et 5 conviennent. Le hasard passe donc avec une chance de $5/16$, soit environ 31 %.

Avec 10 questions, le seuil change tout.

:::python
```python
import math

def hasard(n, s, p):
    t = 0
    for k in range(s, n + 1):
        c = math.comb(n, k)
        q = (1 - p)**(n - k)
        t += c * p**k * q
    return t

for s in (6, 8, 10):
    t = hasard(10, s, 0.5)
    print(s, round(t, 3))
```
:::

Le hasard atteint 6 sur 10 avec une chance de 0,377. Il atteint 8 sur 10 avec une chance de 0,055, et 10 sur 10 avec une chance de 0,001.

:::attention
Un seuil perd sa valeur si l'on multiplie les tentatives. Avec 20 mesures, et un seuil que le hasard dépasse une fois sur 20, on attend en moyenne un dépassement sans aucun effet réel.
:::

:::point id=P2 type=nombre reponse="1" unite="%"
Chaque question propose 10 réponses, dont une bonne. Tu annonces 2 réussites sur 2. Quelle chance a le hasard de faire tenir l'annonce, en % ?
:::

## Une mesure qui tranche {#S4}

:::propriete id=prop-demi titre="La moitié de l'écart"
Deux hypothèses annoncent $a$ et $b$, avec $a < b$. On mesure $x$, à plus ou moins $m$. Si $m < \frac{b - a}{2}$, l'intervalle de $x - m$ à $x + m$ ne contient pas les deux annonces, quel que soit $x$.
:::

:::demonstration de=prop-demi
Supposons que l'intervalle contienne $a$ et $b$. Alors $x - m \le a$ et $b \le x + m$. En soustrayant, $b - a \le (x + m) - (x - m) = 2m$, donc $m \ge \frac{b - a}{2}$. Si $m$ est plus petit que cette moitié, la supposition est impossible.
:::

Avant l'éclipse de 1919, Newton donnait 0,87 seconde d'arc et Einstein 1,75. La limite était donc de 0,44. À Principe, on a mesuré 1,61, avec une marge de 0,30 ou de 0,40 selon la source : une seule annonce restait dans l'intervalle.

À Sobral, on a mesuré 1,98, avec une marge de 0,12 ou de 0,16 selon la source. Aucune des deux annonces n'est dans l'intervalle. La règle « dedans ou dehors » ne suffit plus. Avec la marge de 0,12, Einstein est à environ 2 marges, et Newton à plus de 9.

:::propriete id=prop-marge titre="La marge d'un seul taux"
On mesure un seul taux de réussite, sur $n$ questions indépendantes. Sa marge vaut au plus environ $\frac{100}{\sqrt{n}}$ points. Elle couvre alors le vrai taux environ 95 fois sur 100, si $n$ est assez grand et si le taux n'est pas trop proche de 0 ou de 1.
:::

:::demonstration de=prop-marge
Une réussite compte 1, un raté 0 : la variance d'une question est $p(1 - p)$. Les questions sont indépendantes, donc leurs variances s'ajoutent, et la variance du taux vaut $p(1 - p)/n$. Or $p(1 - p) = \frac{1}{4} - \left(p - \frac{1}{2}\right)^2 \le \frac{1}{4}$. L'écart type du taux vaut donc au plus $\frac{1}{2\sqrt{n}}$.

Quand $n$ est grand et que $p$ n'est pas trop proche de 0 ou de 1, le théorème central limite dit que le taux suit à peu près une loi normale. Une loi normale reste à moins de $1{,}96$ écart type de son centre 95 fois sur 100. On arrondit à 2 : la marge vaut au plus environ $\frac{1}{\sqrt{n}}$, soit $\frac{100}{\sqrt{n}}$ points.
:::

:::attention
Cette règle compare un taux à une valeur annoncée. L'écart entre deux taux a une autre marge.

- **Deux séries indépendantes**, de $n$ essais chacune : les variances s'ajoutent. La marge de l'écart vaut au plus environ $\frac{100\sqrt{2}}{\sqrt{n}}$ points. À marge égale, il faut deux fois plus d'essais par série.
- **Les mêmes documents pour les deux modèles** : les résultats sont liés. On calcule la différence document par document, puis la marge de la moyenne de ces différences.
:::

Exemple : avec 400 questions, la marge d'un taux est d'environ 5 points. Pour l'écart entre deux séries indépendantes de 400 questions, elle est d'environ 7 points.

:::attention
La marge compte le hasard du tirage, pas les défauts du terrain. Exemple inventé : 69 % sur 500 questions, mais 61 % sur les 300 que le modèle n'avait pas vues à l'entraînement. Le premier nombre est précis, et il répond à une autre question.
:::

:::point id=P3 type=nombre reponse="6"
Une hypothèse annonce 55 %, l'autre 67 %. En dessous de quelle marge, en points, aucun résultat ne gardera les deux ?
:::

## Utile et faisable {#S5}

:::definition id=def-contribution titre="Contribution"
Une contribution est ce que ton travail change pour quelqu'un : une croyance, un choix, une façon de faire. Être le premier ne suffit pas.
:::

:::methode titre="Quatre vérifications avant de commencer"
1. Écris la phrase que tu publierais si c'est oui, puis celle si c'est non.
2. Calcule la marge de ce que tu mesures : un seul taux, ou un écart entre deux taux. Compare-la à la moitié de la distance entre tes deux hypothèses.
3. Compte les heures : méthodes × jeux de données × graines × durée, plus la préparation.
4. Garde une réserve pour les ratés. Si le total dépasse, réduis la question.
:::

Un résultat nul est utile s'il est précis. Un gain nul mesuré à 2 points près écarte un gain de 5 points. Mesuré à 8 points près, il ne l'écarte pas.

:::point id=P4 type=nombre reponse="60" unite="h"
3 méthodes, 2 jeux de données, 5 graines, 2 heures par entraînement. Combien d'heures de calcul ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Je veux étudier la confiance dans les modèles »"
Un étudiant a deux mois et 100 heures de calcul. Aide-le à trouver sa question. Les nombres sont inventés.

--- solution ---

**La question.** « Confiance » est un sujet. Un effet observable : quand un modèle annonce « sûr à 90 % », a-t-il raison 90 fois sur 100 ? Le terrain : des questions écrites pour l'occasion. La mesure : son taux de réussite sur les questions annoncées à 90 %.

**Les deux hypothèses.** Bien réglé : le vrai taux est 90 %. Trop sûr de lui : le vrai taux est 80 %. Elles sont à 10 points l'une de l'autre, donc la marge doit rester sous 5 points. On compare un seul taux à des valeurs annoncées : la règle $100/\sqrt{n}$ s'applique, et demande un peu plus de 400 questions annoncées à 90 %.

**Les phrases prévues.**

- Seul 90 reste dans l'intervalle : « Un excès de confiance de 10 points est écarté. »
- Seul 80 reste : « Le modèle est trop sûr de lui, et 10 points d'excès est compatible avec la mesure. »
- Aucun des deux ne reste, par exemple 85 à 4 près : « Ni 90 ni 80. Je donne le taux et sa marge, sans choisir. »

**Le coût.** Quelques heures, si le modèle existe déjà.

**À dire en deux phrases.** « Quand ce modèle se dit sûr à 90 %, je mesure son vrai taux de réussite à moins de 5 points près, pour choisir entre 90 et 80. Si aucun des deux ne reste dans l'intervalle, je donne le taux et sa marge, sans désigner de gagnant. »
:::

## Récapitulatif {#S7}

:::resume
- Une question nomme l'objet, le terrain et la mesure.
- Le seuil de refus s'écrit avant la mesure.
- Le hasard doit rarement faire tenir l'annonce.
- La marge doit rester sous la moitié de l'écart annoncé.
- L'écart entre deux taux a sa propre marge.
- La marge ne voit pas un terrain d'essai faussé.
- Le oui et le non doivent être utiles.
:::

:::references
- [animalbrainwork-hans] couvre : les séries d'essais de Pfungst avec le cheval Hans. Source secondaire, en anglais.
- [naked-scientists-eclipse] couvre : les deux prédictions de 1919 et les mesures de Sobral et de Principe. En anglais.
- [arxiv-1912-07674] couvre : d'autres marges d'erreur pour les mêmes mesures. En anglais.
:::
