## Lundi ou vendredi {#S1}

:::presentation
Un juge automatique note les réponses d'un modèle. On entraîne le modèle à monter cette note. Au début, il s'améliore vraiment. Puis la note continue de monter, et la qualité redescend. Tu apprends à mesurer le chemin parcouru, à le faire payer, et à t'arrêter à temps.
:::

:::objectifs
- Calculer l'éloignement entre deux versions d'un modèle.
- Calculer une récompense pénalisée par l'éloignement.
- Expliquer le gain plafonné, et ce qu'il ne protège pas.
- Trouver le moment où la vraie qualité redescend.
:::

## Mesurer l'éloignement {#S2}

:::definition id=def-eloignement titre="L'éloignement"
Une réponse $i$ a une chance $p_i$ avant l'entraînement, et $q_i$ après. L'éloignement est $\sum_i q_i \ln\frac{q_i}{p_i}$. C'est la **divergence de Kullback-Leibler** du nouveau modèle par rapport au départ. Compté en doublements, on remplace $\ln$ par le logarithme de base 2 : un doublement vaut $\ln 2 \approx 0{,}69$.

Deux cas à part. Une réponse qui n'est plus écrite ($q_i = 0$) compte pour 0. Si une réponse était impossible au départ ($p_i = 0$) et qu'elle est maintenant écrite ($q_i > 0$), l'éloignement est **infini** : aucun nombre de doublements ne fait sortir de zéro.
:::

:::propriete id=prop-positif titre="L'éloignement n'est pas négatif"
L'éloignement est positif ou nul, parfois infini. Il vaut zéro seulement si les deux modèles donnent les mêmes chances.
:::

:::demonstration de=prop-positif
**Premier cas.** Une réponse a $p_i = 0$ et $q_i > 0$. L'éloignement est infini, donc positif, et les deux modèles sont différents.

**Deuxième cas.** Partout où $q_i > 0$, on a aussi $p_i > 0$. Les sommes qui suivent portent seulement sur ces réponses, car les autres comptent pour 0. Pour tout $u > 0$, on a $\ln u \leq u - 1$, avec égalité seulement en $u = 1$. On l'applique à $u = p_i / q_i$, qui est bien positif :

$\sum q_i \ln\frac{p_i}{q_i} \leq \sum q_i \left(\frac{p_i}{q_i} - 1\right) = \sum p_i - \sum q_i \leq 1 - 1 = 0$.

La somme des $q_i$ vaut 1, car on n'a laissé de côté que des zéros. Celle des $p_i$ vaut 1 au plus, car on a pu laisser de côté des réponses que le départ écrivait. Le membre de gauche est l'opposé de l'éloignement, qui est donc positif ou nul.

**S'il vaut zéro**, chaque inégalité est une égalité. Donc $p_i = q_i$ sur les réponses gardées, et la somme de ces $p_i$ vaut 1. Il ne reste aucune chance pour les autres réponses : là, $p_i = 0 = q_i$. Les deux modèles donnent les mêmes chances partout.
:::

:::attention
L'éloignement n'est pas une distance ordinaire : échanger les deux modèles change en général le résultat. Et c'est une moyenne. Sur 1 000 demandes, 990 inchangées et 10 à un éloignement de 5 donnent 0,05.
:::

:::point id=P1 type=nombre reponse="3"
La chance d'une réponse passe de 0,05 à 0,4. Combien de doublements ?
:::

## Une récompense pénalisée {#S3}

:::definition id=def-penalisee titre="Récompense pénalisée"
On entraîne le modèle à monter : note $- \beta \times$ éloignement. Le nombre $\beta$ (« bêta ») est le **coefficient de pénalité** : le prix d'une unité d'éloignement, en points de note.
:::

:::propriete id=prop-sommet titre="Le prix fixe l'arrêt"
Soit $x$ la racine de l'éloignement. Si la note gagne $a x$, avec $a > 0$ et $\beta > 0$, la récompense pénalisée $a x - \beta x^2$ est la plus haute à $x = \frac{a}{2\beta}$, donc à un éloignement de $\left(\frac{a}{2\beta}\right)^2$.
:::

:::demonstration de=prop-sommet
On met le carré à part : $a x - \beta x^2 = \frac{a^2}{4\beta} - \beta \left(x - \frac{a}{2\beta}\right)^2$. Pour le vérifier, on développe : le terme en $x$ vaut $2\beta \times \frac{a}{2\beta}\, x = a x$, et les constantes s'annulent. Le carré est positif ou nul. On retire donc le moins quand il vaut zéro, à $x = \frac{a}{2\beta}$. Doubler $\beta$ divise $x$ par 2, et l'éloignement par 4.
:::

:::attention
Le coefficient n'a de sens qu'avec l'échelle des notes. Si les notes sont multipliées par 10, il faut le multiplier par 10 pour garder le même comportement.
:::

:::point id=P2 type=nombre reponse="6"
Note 10, éloignement 10, coefficient de pénalité 0,4. Quelle récompense reste-t-il ?
:::

## Avancer par petits pas {#S4}

:::definition id=def-plafond titre="Le gain plafonné"
Le **rapport** est la chance d'une réponse après correction, divisée par sa chance quand elle a été écrite. L'**avantage** est ce qu'elle vaut de mieux que prévu. On calcule deux gains : le rapport fois l'avantage, puis le même avec un rapport ramené entre 0,8 et 1,2. On garde le plus petit. C'est l'idée centrale de l'**optimisation de politique proximale**, ou PPO (Proximal Policy Optimization). La marge de 20 % est un réglage.
:::

:::exemple titre="Trois réponses dans un même tour"
La marge est de 20 %. Une bonne réponse (avantage 2) a un rapport de 1,5. Une mauvaise (avantage −2) a un rapport de 0,5. Une autre mauvaise a un rapport de 1,5. Quel gain compte-t-on pour chacune ?

--- solution ---

La première : le plus petit de 3 et 2,4, donc 2,4. Monter encore ne rapporte rien. La deuxième : le plus petit de −1 et −1,6, donc −1,6. Baisser encore ne rapporte rien non plus. La troisième : le plus petit de −3 et −2,4, donc −3. Elle est partie du mauvais côté, et la faire redescendre rapporte.
:::

:::attention
Le plafond compare au modèle qui vient d'écrire, pas au modèle de départ. Dix tours à 1,2 multiplient une chance par 6 environ. Il coupe le gain, il n'interdit pas le mouvement.
:::

:::point id=P3 type=nombre reponse="7.2"
Une bonne réponse passe de 0,1 à 0,3. Son avantage vaut 6. Le rapport est plafonné à 1,2. Quel gain compte-t-on ?
:::

## Quand la vraie qualité redescend {#S5}

Gao, Schulman et Hilton (2023) remplacent les humains par un modèle de note « étalon », puis entraînent un deuxième modèle de note sur ses choix. Ils optimisent le second et mesurent avec le premier. La vraie qualité grimpe d'abord à peu près comme la racine de l'éloignement, puis redescend. Ce phénomène s'appelle la **suroptimisation**.

Leur étalon est lui aussi un modèle. L'expérience montre comment une note apprise se sépare de sa référence. Elle ne dit pas à quel éloignement cela arrivera avec tes juges et tes demandes.

Voici un cas inventé, avec trois réponses : ordinaire, utile, flatteuse. Le juge appris surestime la flatteuse, qui est rare au départ. On penche de plus en plus fort vers les réponses bien notées.

:::python
```python
from math import exp, log

depart = [0.70, 0.28, 0.02]   # ordinaire, utile, flatteuse
apprise = [0, 2, 3]           # ce que dit le juge
vraie = [0, 2, -4]            # ce que cela vaut

for force in (0, 0.5, 1, 2):
    poids = [p * exp(force * n) for p, n in zip(depart, apprise)]
    q = [w / sum(poids) for w in poids]
    kl = sum(b * log(b / a) for a, b in zip(depart, q))
    juge = sum(b * n for b, n in zip(q, apprise))
    vrai = sum(b * v for b, v in zip(q, vraie))
    print(f'force {force}  éloignement {kl:.2f}  apprise {juge:.2f}  vraie {vrai:.2f}')
```
:::

La note apprise monte à chaque ligne. La vraie qualité part de 0,48, passe à 0,75, puis à 0,80, et tombe à −0,07. Au début, le modèle remplace surtout l'ordinaire par l'utile. Ensuite, il ne reste presque plus d'ordinaire à remplacer, et la flatteuse prend la place de l'utile.

:::methode titre="Choisir l'arrêt"
1. Enregistre une version à plusieurs éloignements.
2. Mesure chacune avec un étalon qui ne sert pas à l'entraînement.
3. Garde celle où l'étalon est le plus haut. À égalité, garde la plus proche du départ.
4. Relis les demandes qui ont le plus bougé.
:::

:::attention
Dans l'expérience de Gao et ses collègues, la pénalité fait monter la note apprise à éloignement égal, sans gain mesuré sur la note étalon. Elle sert de frein. Ce n'est pas une preuve de qualité.
:::

:::point id=P4 type=nombre reponse="16"
La vraie qualité suit encore la racine de l'éloignement. À un éloignement de 4, elle a gagné 3 points. À quel éloignement en gagne-t-elle 6 ?
:::

## Comme en entretien {#S6}

:::exemple titre="« La note a encore pris deux points »"
Ton équipe veut mettre en service la dernière version. L'éloignement est passé de 5 à 20 en une semaine. Que réponds-tu ?

--- solution ---

Le raisonnement : la note qui monte est celle que l'on optimise, elle ne peut pas servir de preuve. L'éloignement a été multiplié par 4. Même si la règle de la racine tenait encore, le gain réel ne ferait que doubler. Et cette règle cesse de tenir à un moment que l'on ne connaît pas d'avance. Il faut donc une mesure extérieure, sur la version d'avant et sur la nouvelle.

En deux phrases : « Je fais noter les deux versions par des experts, sur des demandes neuves, avec celles qui ont le plus bougé. Si la dernière ne fait pas mieux, je garde l'ancienne, qui est plus proche du départ. »
:::

## Récapitulatif {#S7}

:::resume
- L'éloignement est une moyenne de logarithmes de rapports, pesée par les chances d'après.
- Il est infini si le modèle écrit une réponse impossible au départ.
- Récompense pénalisée : la note, moins le coefficient fois l'éloignement.
- Le gain plafonné retient près du modèle d'hier, la pénalité près du départ.
- La note apprise peut monter pendant que la vraie qualité redescend.
- On s'arrête d'après une mesure qui ne sert pas à l'entraînement.
:::

:::references
- [gao-2023] couvre : l'écart entre la note apprise et la note étalon, et l'effet de la pénalité. En anglais.
- [lois-echelle-2026] couvre : un résumé de la courbe de Gao et de ses collègues. En anglais.
- [coastrunners-airi] couvre : l'agent de la course de bateaux et son score. Source secondaire, en anglais.
- [arxiv-instructgpt] couvre : les trois étapes, dont l'apprentissage par renforcement sur un modèle de récompense. En anglais.
:::
