## Six lignes bien propres {#S1}

:::presentation
Une preuve fausse ressemble beaucoup à une preuve. Ce chapitre apprend à trouver l'endroit où elle casse, à relire la sienne comme si un inconnu l'avait écrite, et à comprendre ce qu'un assistant de preuve vérifie, et ce qu'il ne vérifie pas. Les erreurs célèbres y sont racontées avec leurs dates.
:::

:::objectifs
- Trouver l'erreur d'une preuve fausse et convaincante.
- Relire sa propre preuve, ligne par ligne.
- Dire ce qu'apporte un assistant de preuve, et ce qu'il laisse à notre charge.
- Garder ce qui tient encore, une fois l'erreur trouvée.
:::

## Là où cela casse {#S2}

:::definition id=def-faille titre="Faille"
La **faille** d'une preuve est la première étape qui ne suit pas de ce qui précède. Les plus fréquentes : diviser par zéro, sauter le premier cas d'une récurrence, lire une propriété sur un dessin, déplacer une infinité de termes sans en avoir le droit.
:::

:::exemple titre="Deux égale un"
Soit $a = b$. Alors $a^2 = ab$, puis $a^2 - b^2 = ab - b^2$, puis $(a - b)(a + b) = b(a - b)$, puis $a + b = b$, et enfin $2b = b$, donc $2 = 1$. Trouver la faille.

--- solution ---

On remplace $a$ et $b$ par 3. Les trois premières égalités donnent $9 = 9$, $0 = 0$ et $0 = 0$. La quatrième donne $6 = 3$. L'erreur est donc entre la troisième et la quatrième : on a divisé par $a - b$, qui vaut zéro.
:::

:::exemple titre="Tous les chevaux de la même couleur"
« Un cheval a la couleur de lui-même. Si $n$ chevaux ont toujours la même couleur, alors $n + 1$ aussi : les $n$ premiers sont pareils, les $n$ derniers aussi, et les deux groupes ont des chevaux en commun. » Trouver la faille.

--- solution ---

Les deux groupes ont $n - 1$ chevaux en commun. Pour $n = 1$, il y en a **zéro**. Le passage de 1 à 2 est donc faux, et toute la suite s'appuie dessus. Les passages suivants sont corrects, et ils ne servent à rien.
:::

:::attention
On cherche avec ardeur l'erreur d'une preuve qui arrive à $2 = 1$. On cherche mollement celle d'une preuve qui arrive à ce que l'on espérait. La seconde en a plus besoin.
:::

:::point id=P1 type=nombre reponse="0"
Dans la preuve de « 2 = 1 », on prend $a = b = 3$. Par quel nombre a-t-on divisé ?
:::

## Se relire comme un inconnu {#S3}

:::definition id=def-relire titre="Relecture active"
Une **relecture active** donne à chaque ligne sa raison, par écrit : une hypothèse, un lemme, une définition, un calcul. Une ligne sans raison est un trou, ou une découverte.
:::

:::methode titre="Relire sa preuve en quatre passages"
1. Attendre une nuit.
2. Écrire la raison de chaque ligne dans la marge.
3. Tester les égalités suspectes avec des nombres qui ne sont ni 0 ni 1, dont un négatif.
4. L'expliquer à voix haute à quelqu'un qui demandera pourquoi.
:::

:::attention
Un test réussi ne démontre pas une égalité. Un test manqué suffit à la rejeter. Et une conclusion juste ne prouve pas que le chemin l'était.
:::

:::python
```python
def fausse(g, d):
    for i in range(len(g)):
        if g[i] != d[i]:
            return i + 1
    return 0

a = b = 3
g = [a*a, a*a - b*b, a + b]
d = [a*b, a*b - b*b, b]
print(fausse(g, d))
```
```sortie
3
```
:::

:::point id=P2 type=nombre reponse="4"
On teste $(a + b)^2 = a^2 + b^2$ avec $a = 2$ et $b = 1$. Quel est l'écart entre les deux côtés ?
:::

## Des erreurs qui ont duré {#S4}

:::exemple titre="Quatre couleurs"
En 1879, Alfred Kempe publie une preuve : quatre couleurs suffisent pour colorier une carte plane sans que deux pays voisins aient la même. Que s'est-il passé ensuite ?

--- solution ---

En 1890, Percy Heawood montre une erreur, onze ans après. Avec la méthode de Kempe, il démontre tout de même que **cinq** couleurs suffisent. En 1976, Kenneth Appel et Wolfgang Haken démontrent le théorème des quatre couleurs avec l'aide d'un ordinateur, en réduisant toutes les cartes à une liste finie de cas : 1 936 d'abord, 1 482 ensuite.
:::

:::definition id=def-reste titre="Ce qui tient encore"
Quand une étape tombe, on cherche ce que la preuve démontre **sans elle** : un cas particulier, un énoncé plus faible, ou une méthode réutilisable. Une preuve fausse peut contenir une idée juste.
:::

:::exemple titre="Les oranges de Kepler"
En 1998, Thomas Hales annonce une preuve de la conjecture de Kepler : aucun empilement de boules égales n'est plus serré que celui de l'épicier. Comment la vérifier ?

--- solution ---

Douze relecteurs y travaillent des années, sans pouvoir tout certifier. Hales lance alors un projet pour la faire vérifier entièrement par des assistants de preuve. Il se termine en août 2014, seize ans après l'annonce.
:::

:::attention
« Publié » veut dire relu, pas infaillible. C'est une bonne raison de faire confiance, et ce n'est pas une démonstration.
:::

:::point id=P3 type=nombre unite="ans" reponse="11"
La preuve de Kempe paraît en 1879. Son erreur est montrée en 1890. Combien d'années a-t-elle été acceptée ?
:::

## Ce que vérifie une machine {#S5}

:::definition id=def-assistant titre="Assistant de preuve"
Un **assistant de preuve** est un logiciel dans lequel on écrit un énoncé et sa preuve dans un langage très précis. Il contrôle que **chaque pas** suit les règles de la logique. Lean, Coq, Isabelle et HOL Light en sont des exemples.
:::

:::propriete id=prop-vide titre="Un énoncé peut être vrai et vide"
Si aucun $x$ ne vérifie l'hypothèse $H(x)$, alors « pour tout $x$, $H(x)$ entraîne $C(x)$ » est vrai, quelle que soit la conclusion $C$.
:::

:::demonstration de=prop-vide
Pour démentir l'énoncé, il faudrait un $x$ qui vérifie $H(x)$ et pas $C(x)$. Or aucun $x$ ne vérifie $H(x)$. Il n'existe donc pas de contre-exemple.
:::

:::exemple titre="Douter de soi, avec méthode"
Fin 2020, Peter Scholze demande publiquement que l'on vérifie avec une machine une preuve sur laquelle il compte beaucoup. Que s'est-il passé ?

--- solution ---

Une équipe menée par Johan Commelin écrit la preuve en Lean. Elle termine en juillet 2022. L'énoncé principal était correct. La machine a contrôlé les étapes. Les humains ont dû choisir les définitions, et vérifier qu'elles disaient bien ce qu'ils voulaient.
:::

:::attention
La machine ne sait pas ce que tu voulais dire. Lis toi-même l'énoncé et **toutes** ses définitions. Et demande-toi si l'hypothèse concerne quelqu'un.
:::

:::point id=P4 type=nombre unite="%" reponse="2"
Une preuve formelle (fictive) fait 5 000 lignes, dont 100 pour l'énoncé et ses définitions. Quelle part dois-tu lire toi-même ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le gâteau de Lucien"
Mon grand-oncle Lucien fait un gâteau au yaourt. Il le fait depuis toujours, et il le rate depuis toujours. Plat, avec un bord dur. « C'est le four. » Il avait changé de four trois fois. Un dimanche, il m'a demandé de regarder. Que faire ?

--- solution ---

Je lui ai dit : « Fais-le, et dis-moi pourquoi tu fais chaque chose. » La farine, parce qu'il en faut. Les œufs, pareil. La levure, il l'a prise dans un pot sans étiquette. « Parce que c'est la levure. » J'ai goûté. C'était de la fécule. Depuis quand ? Il s'est assis. Le pot venait de sa mère. Nous avons refait le gâteau. Il a monté, il a monté, il a touché la grille. Lucien l'a regardé par la vitre, les mains sur les genoux. « Il est moins bon », a-t-il dit. Il en a repris deux fois.
:::

## Récapitulatif {#S7}

:::resume
Cherche la première ligne qui ne suit pas : division, premier cas, dessin. Relis après une nuit, une raison par ligne, des nombres sans complaisance. Une erreur trouvée laisse souvent quelque chose debout. Une machine vérifie chaque pas, jamais l'intention : lis l'énoncé toi-même.
:::

:::references
- [mactutor-quatre-couleurs] couvre : Kempe, Heawood, puis la preuve par ordinateur de 1976.
- [hales-flyspeck-2015] couvre : la vérification formelle de la preuve de Kepler.
- [hales-retour-2024] couvre : le récit de la relecture, et de ses suites.
- [lean-liquid-2022] couvre : la vérification demandée par Peter Scholze.
:::
