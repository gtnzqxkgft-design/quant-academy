## Quatre pages pour ce soir {#S1}

:::presentation
Un article court répond à une question et permet au lecteur de vérifier la réponse. Tu apprends à mettre une preuve en face de chaque phrase, à remonter une citation jusqu'à sa mesure, à dessiner sans gonfler un écart, et à chiffrer ce que tu ne sais pas.
:::

:::objectifs
- Ranger chaque affirmation à côté de sa preuve.
- Remonter une citation jusqu'à une mesure.
- Choisir une figure qui ne déforme pas l'écart.
- Écrire les limites sans les cacher, avec leur effet sur le résultat.
:::

## Une affirmation, sa preuve {#S2}

:::definition id=def-preuve titre="Affirmation et preuve"
Une affirmation est une phrase qui pourrait être fausse. Sa preuve est le tableau, la figure, le calcul ou la source qui aurait pu lui donner tort. La phrase nomme le domaine testé, le nombre obtenu et sa marge.
:::

:::methode titre="Le tableau à deux colonnes"
1. À gauche, chaque affirmation de l'article, résumé compris.
2. À droite, la pièce qui la soutient.
3. Case de droite vide : on mesure, on affaiblit la phrase, ou on la retire.
4. Pièce sans phrase à gauche : on la retire, ou on écrit la phrase oubliée.
:::

Les affirmations triées trouvent ensuite leur place dans les pages. Le plan ci-dessous est un usage courant, pas une règle : les longueurs sont indicatives, et les consignes de la revue ou du jury passent avant.

:::methode titre="Un plan pour quatre pages"
1. Résumé, quelques lignes : la question, la réponse, son nombre et sa marge. Rien qui ne soit montré plus loin.
2. Question et travaux voisins, un peu moins d'une page : ce que l'on cherche, ce que d'autres ont mesuré, ce qui manque.
3. Méthode, environ une page : données, réglages, nombre d'essais, critère choisi d'avance. Un lecteur doit pouvoir refaire l'expérience.
4. Résultats, un peu plus d'une page : chaque affirmation à côté de son tableau ou de sa figure, résultats gênants compris.
5. Limites, une demi-page : les cas non testés, les résultats écartés, et leur effet sur la réponse.
6. Références, la place qui reste : les sources que tu as lues, ou « cité par ».
:::

Une conclusion s'appuie souvent sur plusieurs affirmations. Elle n'est alors jamais plus sûre que la plus fragile d'entre elles, et elle l'est souvent moins.

:::propriete id=prop-risques titre="Les risques s'ajoutent, au pire"
Une conclusion a besoin de $k$ affirmations. La numéro $i$ est fausse avec une probabilité $r_i$. Alors la probabilité que toutes soient justes vaut au moins $1 - (r_1 + \dots + r_k)$, que les erreurs soient liées ou non.
:::

:::demonstration de=prop-risques
Commençons par deux affirmations. La probabilité qu'au moins une soit fausse vaut $r_1 + r_2$, moins la probabilité que les deux soient fausses ensemble. Ce que l'on retire est positif ou nul, donc le total ne dépasse pas $r_1 + r_2$.

On ajoute une troisième affirmation. Le même calcul, appliqué à « l'une des deux premières est fausse » et à « la troisième est fausse », donne au plus $r_1 + r_2 + r_3$. On continue ainsi jusqu'à $k$.

« Toutes justes » est le contraire de « au moins une fausse ». Sa probabilité vaut donc au moins $1 - (r_1 + \dots + r_k)$.
:::

Avec trois affirmations sûres à 90 %, on obtient au moins 0,7. Si elles sont indépendantes, le produit donne 0,729. Si elles reposent toutes sur le même jeu de données et tombent ensemble, la chance que tout soit juste monte à 0,9, mais une seule erreur dans ce jeu emporte tout.

:::point id=P1 type=nombre reponse="0.8" forme=probabilite
Une conclusion a besoin de quatre affirmations. Chacune a 5 % de risque d'être fausse. Sans rien supposer d'autre, quelle est la chance minimale que toutes soient justes ?
:::

## Remonter une citation {#S3}

:::definition id=def-chemin titre="Chemin de citation"
Un chemin de citation part d'un article, suit une citation, puis une autre, et s'arrête à une mesure. Deux chemins différents peuvent finir à la même mesure.
:::

:::propriete id=prop-chemins titre="Beaucoup de chemins, une seule mesure"
Le nombre de chemins d'un article vers une mesure est la somme des nombres de chemins de tout ce qu'il cite, la mesure comptant pour 1. Si chaque nouvel article cite la mesure et tous les articles précédents, le $n$-ième article a $2^{n-1}$ chemins.
:::

:::demonstration de=prop-chemins
Un chemin commence par une seule citation. On trie donc les chemins selon ce premier pas, et on additionne.

Notons $c_n$ le nombre de chemins du $n$-ième article. Le premier cite seulement la mesure : $c_1 = 1$. Le suivant du $n$-ième cite tout ce que le $n$-ième citait, ce qui donne déjà $c_n$ chemins. Il cite aussi le $n$-ième lui-même, ce qui en ajoute $c_n$. Donc $c_{n+1} = 2\,c_n$, et $c_n = 2^{n-1}$.
:::

:::python
```python
def ch(cite, a):
    if a == "M":
        return 1
    n = 0
    for b in cite[a]:
        n = n + ch(cite, b)
    return n

cite = {"A": "M"}
for x in "BCDEFGHIJ":
    cite[x] = "M" + "".join(cite)

total = 0
for x in cite:
    total = total + len(cite[x])
print(total, "citations")
print(ch(cite, "J"), "chemins")
```
:::

Le programme compte 55 citations et 512 chemins depuis le dixième article. Il n'y a pourtant qu'une mesure.

Le réseau étudié par Steven Greenberg, publié en 2009, contient 242 articles, 675 citations et 220 553 chemins en faveur d'une croyance sur une maladie musculaire. L'auteur y décrit des hypothèses devenues des « faits » par le seul jeu des citations, sans donnée nouvelle.

:::methode titre="Vérifier une phrase citée"
1. Ouvre l'article cité et cherche le nombre.
2. S'il renvoie à un autre article, ouvre l'autre.
3. Arrête-toi à une mesure, et lis sa marge et ses réserves.
4. Si tu n'as pas pu remonter jusque-là, écris « cité par ».
:::

:::point id=P2 type=nombre reponse="9"
D cite la mesure, B et C. B a 3 chemins vers la mesure, C en a 5. Combien D en a-t-il ?
:::

## Montrer sans tromper {#S4}

:::definition id=def-gonfle titre="Le facteur d'exagération"
Deux barres valent $a$ et $b$, et l'axe commence à $c$, plus petit que $a$ et $b$. L'œil voit le rapport $\frac{a - c}{b - c}$. Le vrai rapport est $\frac{a}{b}$. Le premier divisé par le second mesure ce que la coupure ajoute.
:::

Pour 60 et 40 avec un axe coupé à 30, l'œil voit un rapport de 3 au lieu de 1,5 : l'écart est gonflé deux fois.

:::attention
La règle « une barre part de zéro » ne suffit pas à choisir la bonne grandeur. Entre 99 % et 99,5 % de réussite, deux barres depuis zéro semblent égales, alors que les erreurs passent de 10 à 5 pour 1 000. On trace alors les erreurs, depuis zéro, et on écrit aussi les deux taux de réussite.
:::

:::methode titre="Ce qu'une légende doit dire"
1. Ce que montre chaque axe, et s'il est coupé.
2. Le nombre d'essais, et s'ils y sont tous.
3. Ce que mesure la marge dessinée : l'écart entre les essais, ou l'incertitude sur la moyenne.
4. La phrase de l'article que la figure soutient.
:::

:::point id=P3 type=nombre reponse="3"
Deux barres valent 45 % et 35 %. L'axe commence à 30 %. À l'œil, combien de fois la première est-elle plus haute que la seconde ?
:::

## Écrire les limites {#S5}

:::propriete id=prop-bornes titre="Encadrer ce qui manque"
Sur $n$ questions, $k$ réponses sont justes et $m$ n'ont pas pu être notées. Le vrai score est compris entre $\frac{k}{n}$ et $\frac{k + m}{n}$. La largeur de cet intervalle vaut $\frac{m}{n}$.
:::

:::demonstration de=prop-bornes
Parmi les $m$ réponses non notées, un nombre inconnu $j$ est juste, avec $0 \le j \le m$. Le vrai score vaut $\frac{k + j}{n}$. Il est le plus petit pour $j = 0$ et le plus grand pour $j = m$. La différence des deux vaut $\frac{m}{n}$. On n'a rien supposé sur les réponses absentes.
:::

Diviser par les seules réponses notées suppose que les absentes leur ressemblent. C'est parfois faux : les réponses illisibles sont peut-être aussi les plus mauvaises.

:::methode titre="Un résultat écarté, en quatre phrases"
1. Ce qui a été écarté.
2. La raison, et comment on peut la vérifier.
3. Le moment du choix : avant ou après avoir vu le résultat.
4. La conclusion avec et sans ce résultat.
:::

En 1919, un second instrument de Sobral a donné 0,93 seconde d'arc, près des 0,87 de Newton. L'équipe a écarté ce résultat. Une nouvelle mesure des plaques, en 1979, a trouvé 1,87 ± 0,13. Cet intervalle va de 1,74 à 2,00 : il contient la prévision d'Einstein, 1,75, et pas celle de Newton. Le lecteur de 1919 n'avait pas cette nouvelle mesure. Il avait besoin de voir le nombre écarté et la raison.

:::point id=P4 type=nombre reponse="76" unite="%"
250 questions, 190 réponses justes, 25 non notées. Au pire, quel est le score sur toutes les questions, en % ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Pourquoi avoir écarté cette série ? »"
Une équipe inventée a six séries de mesures et en écarte une. Le gain moyen vaut 3 points sur cinq séries. La série écartée donne −3. Que répondre au jury ?

--- solution ---

On calcule d'abord ce que change le choix. Total sur cinq séries : $5 \times 3 = 15$. Avec la sixième : $(15 - 3) / 6 = 2$. Le gain baisse d'un tiers et reste positif, mais il faut encore sa marge.

On cherche ensuite si la raison était connue avant le résultat, et si une trace le montre dans le carnet.

En deux phrases : « Nous avons écarté la série 4 à cause d'une panne notée le jour même, avant de calculer le gain. Avec elle, le gain passe de 3 à 2 points, et les deux nombres sont dans le tableau. »
:::

## Récapitulatif {#S7}

:::resume
- En face de chaque phrase, une pièce qui aurait pu lui donner tort.
- Une conclusion n'est jamais plus sûre que son appui le plus fragile.
- Mille citations peuvent mener à une seule mesure.
- Un axe coupé change le message.
- Une limite utile nomme un cas, son effet, et le test qui trancherait.
- Un résultat écarté se montre, avec sa raison.
:::

:::references
- [greenberg-2009] couvre : le réseau de 242 articles, 675 citations et 220 553 chemins. En anglais.
- [greenberg-2009-texte] couvre : les 94 % de 214 citations qui vont aux articles favorables. En anglais.
- [arxiv-1912-07674] couvre : le résultat écarté de 0,93 et la nouvelle mesure de 1979. En anglais.
- [naked-scientists-eclipse] couvre : les deux prévisions et les mesures de 1919. En anglais.
:::
