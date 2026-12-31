## Une course gagnée {#S1}

:::presentation
Une table donne une case à chaque situation. Quand il y en a trop, un réseau estime les valeurs. Il devine des situations jamais vues, mais il peut aussi oublier, courir après sa propre cible, ou se croire meilleur qu'il n'est. Tu apprends à reconnaître ces défauts, à choisir un remède, et à vérifier qu'il marche.
:::

:::objectifs
- Montrer par le calcul comment une valeur estimée peut fuir.
- Nommer trois causes d'instabilité, et leur remède.
- Dire ce que chaque remède ne répare pas.
- Comparer deux méthodes sur plusieurs graines.
:::

## Une correction qui déborde {#S2}

:::definition id=def-approx titre="Valeur approchée"
Au lieu d'une case par situation, on calcule la valeur avec des poids. Le cas le plus simple a un seul poids : la valeur vaut $w \times x$, où $x$ est un nombre qui décrit la situation. Après une erreur $e$, le poids bouge de $\alpha\, e\, x$, où $\alpha$ est le pas. Toutes les situations qui utilisent $w$ bougent avec lui.
:::

:::point id=P1 type=nombre reponse="8"
Situation vue : $x = 1$, erreur 20, pas 0,1. De combien bouge la valeur d'une voisine avec $x = 4$ ?
:::

:::propriete id=prop-fuite titre="Une valeur peut fuir"
A vaut $w$, B vaut $2w$, A mène à B sans gain. Si l'on ne corrige que A, avec une actualisation $\gamma$ et un pas $\alpha$, chaque tour multiplie $w$ par $1 + \alpha(2\gamma - 1)$. En partant de $w \neq 0$, le poids s'éloigne de 0 dès que $\gamma > \frac{1}{2}$, alors que les vraies valeurs sont nulles.
:::

:::demonstration de=prop-fuite
La cible de A est $0 + \gamma \times 2w$. L'erreur est $2\gamma w - w = (2\gamma - 1)w$. Pour A, $x = 1$, donc le nouveau poids vaut $w + \alpha(2\gamma - 1)w$. Si $\gamma > \frac{1}{2}$, le facteur dépasse 1. Un pas plus petit rapproche ce facteur de 1, sans le faire passer dessous.
:::

Le remède, ici, est de corriger aussi B. Sa cible est 0, son erreur est $-2w$, et $x = 2$ : le poids bouge de $-4\alpha w$. Avec un pas de 0,1 et une actualisation de 0,9, B retire $0{,}4\,w$ quand A ajoute $0{,}08\,w$.

:::python
```python
def suivre(avec_b, n=50):
    w = 1
    for i in range(n):
        m = 0.1 * (1.8 * w - w)
        if avec_b:
            m = m - 0.4 * w
        w = w + m
    return w

print(f'{suivre(False):.2f}')
print(f'{suivre(True):.2f}')
```
:::

Le premier nombre dépasse 46, le second est nul à deux décimales. Seules les situations visitées ont changé.

:::attention
Trois ingrédients réunis rendent cette fuite possible : des poids partagés, des cibles tirées du réseau lui-même, et des exemples qui ne suivent pas la conduite étudiée. Dans notre cas, on visite A sans visiter B, alors que A mène à B. Les réunir ne provoque pas la fuite à chaque fois.
:::

## Rejouer des souvenirs mélangés {#S3}

:::definition id=def-memoire titre="Mémoire d'expériences"
Une expérience contient la situation, l'action, le gain et la situation suivante. La mémoire garde les dernières. À chaque correction, on en tire quelques-unes au hasard : des moments éloignés se mélangent, et une même expérience sert plusieurs fois.
:::

:::propriete id=prop-voisins titre="Des exemples voisins comptent moins"
Soit $n$ exemples de même variance $\sigma^2$, avec une corrélation $c \geq 0$ entre deux exemples quelconques. Leur moyenne est aussi floue que celle de $\dfrac{n}{1 + (n-1)c}$ exemples indépendants.
:::

:::demonstration de=prop-voisins
La variance de la somme contient $n$ variances $\sigma^2$, et $n(n-1)$ covariances $c\sigma^2$. Celle de la moyenne s'obtient en divisant par $n^2$ : $\frac{\sigma^2}{n}\left(1 + (n-1)c\right)$. Avec $m$ exemples indépendants, elle vaudrait $\frac{\sigma^2}{m}$. On égale les deux et on trouve $m$.
:::

:::point id=P2 type=nombre reponse="4"
16 exemples, avec une corrélation de 0,2 entre deux exemples. À combien d'exemples indépendants équivalent-ils ?
:::

:::attention
La mémoire contient d'anciennes conduites. Elle convient à une méthode qui recalcule sa cible avec la meilleure action suivante. Elle ne donne pas directement le gain moyen de la conduite d'aujourd'hui.
:::

## La cible qui bouge {#S4}

:::definition id=def-copie titre="Réseau cible"
C'est une copie gelée du réseau. Elle fournit la cible : le gain, plus la meilleure valeur suivante selon la copie, actualisée. Le réseau en cours est corrigé vers cette cible. Après un certain nombre de corrections, on recopie.
:::

:::point id=P3 type=nombre reponse="28"
Gain 1, actualisation 0,9. La meilleure suite vaut 30 selon la copie, et 40 selon le réseau en cours. Quelle est la cible, avec un réseau cible ?
:::

Entre deux recopies, la cible est fixe. Mais dans le cas de A et B, où B n'est pas corrigée, chaque recopie multiplie $w$ par $2\gamma$, si l'on corrige assez longtemps entre les deux. Avec 0,9, c'est 1,8 : la fuite continue.

Le maximum pose un autre problème. Deux actions valent 0, et le réseau se trompe de $+1$ ou $-1$ sur chacune. La plus grande note vaut $+1$ trois fois sur quatre, donc $0{,}5$ en moyenne. On réduit cet optimisme avec deux réseaux : l'un choisit l'action, l'autre la note. Le remède est d'autant plus utile que leurs erreurs sont différentes.

:::methode titre="Trois causes, trois remèdes"
1. Des exemples qui se suivent et se ressemblent : une mémoire d'expériences.
2. Une cible qui bouge à chaque correction : un réseau cible.
3. Un maximum qui retient les erreurs heureuses : un réseau choisit, un autre note.

Puis compare les valeurs annoncées aux gains obtenus dans des parties entières.
:::

## Une seule course ne prouve rien {#S5}

:::definition id=def-graine titre="Graine et erreur type"
Une graine est le nombre qui fixe les tirages au hasard : poids de départ, essais, exemples tirés. Si l'écart type d'une graine à l'autre vaut $s$, la moyenne de $n$ graines indépendantes a un flou, appelé erreur type, de $s / \sqrt{n}$.
:::

:::point id=P4 type=nombre reponse="20" unite="points"
D'une graine à l'autre, l'écart type est de 60 points. Quelle est l'erreur type de la moyenne de 9 graines ?
:::

Une partie d'échecs se termine par un gain, un nul ou une perte. Trois issues donnent au plus $\log_2 3 \approx 1{,}58$ bit. L'article sur le programme Giraffe en tire la conséquence : il faut énormément de parties pour prouver un petit progrès.

Le calcul le confirme. Prenons des parties gagnées ou perdues, à peu près une fois sur deux : l'écart type d'une partie vaut environ 0,5, donc l'erreur type de la part de victoires vaut environ $0{,}5 / \sqrt{n}$. On prend souvent une marge d'erreur de deux erreurs types, soit $1/\sqrt{n}$ : elle contient l'écart dû au hasard dans environ 95 % des cas. Pour que cette marge descende à 0,01, il faut déjà 10 000 parties.

:::methode titre="Comparer deux méthodes"
1. Fixe la mesure et le nombre de graines avant de commencer.
2. Donne le même budget de réglage aux deux.
3. Lance-les sur des graines neuves.
4. Calcule l'écart moyen et son erreur type.
5. Montre chaque résultat, pas seulement le meilleur.
:::

:::attention
Un écart plus petit que son flou ne prouve pas que les deux méthodes se valent. Il dit que l'expérience est trop petite pour les départager.
:::

## Comme en entretien {#S6}

:::exemple titre="« Notre agent est devenu instable »"
Les valeurs estimées montent sans arrêt, et le score chute. L'équipe propose de diviser le pas par dix. Qu'en penses-tu ?

--- solution ---

« Un pas plus petit peut ralentir la montée sans en ôter la cause. Je compare d'abord les valeurs au plus grand gain possible : si elles le dépassent, elles sont fausses. Ensuite, je cherche d'où vient la cible. Est-elle gelée entre deux corrections ? Le maximum est-il choisi et noté par le même réseau ? Les exemples couvrent-ils les situations d'où viennent les cibles ? Je change une seule chose à la fois, et je relance sur plusieurs graines. »

En deux phrases : « Je vérifie que les valeurs sont possibles, puis je cherche ce qui relève la cible. Je teste un remède à la fois, sur plusieurs graines. »
:::

## Récapitulatif {#S7}

:::resume
- Des poids partagés : corriger ici déplace ailleurs.
- A vaut $w$, B vaut $2w$, A seule corrigée : fuite si $\gamma > \frac{1}{2}$.
- La mémoire mélange les moments, la copie fige la cible, deux réseaux réduisent l'optimisme.
- Aucun de ces remèdes ne garantit la convergence.
- Une erreur faible sur ses propres cibles ne prouve rien.
- On compare des moyennes, avec leur flou.
:::

:::references
- [giraffe-2015] couvre : pourquoi des résultats de parties mesurent mal un petit progrès. En anglais.
- [stanford-cs229] couvre : un cours avancé de machine learning, pour aller plus loin. En anglais.
:::
