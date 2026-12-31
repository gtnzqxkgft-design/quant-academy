## Une seule pièce à installer {#S1}

:::presentation
Un article propose souvent plusieurs nouveautés à la fois, et une seule note finale. Tu apprends à trouver quelle pièce porte le gain, à voir quand deux pièces dépendent l'une de l'autre, et à séparer « cette pièce sert » de « elle sert pour cette raison ». Les notes sont inventées, sauf mention d'une étude. Sauf mention contraire, on les suppose mesurées sans bruit, pour voir le mécanisme seul.
:::

:::objectifs
- Dire quelle pièce porte vraiment le gain.
- Repérer deux pièces qui n'agissent qu'ensemble.
- Choisir les versions à essayer avec un budget limité.
- Séparer l'utilité d'une pièce et son explication.
:::

## Retirer une pièce {#S2}

:::definition id=def-ablation titre="Ablation"
Une ablation retire une pièce d'un modèle et laisse le reste en place. La perte par retrait est la note du modèle complet, moins la note sans la pièce.
:::

:::methode titre="Lire un tableau de retraits"
1. Calcule le gain total : complet moins départ.
2. Calcule chaque perte par retrait.
3. Additionne les pertes et compare au gain total.
4. Un écart net signale une dépendance ou du bruit. Une égalité ne prouve l'absence d'interaction qu'avec deux pièces, et au bruit près.
:::

:::attention
Une perte par retrait n'est pas une part du gain. Avec un gain de 15 points et des pertes de 12 et 10, les « parts » feraient 80 % et 67 %.
:::

:::exemple titre="Une égalité qui trompe"
A et B rapportent 10 points, mais seulement ensemble. C et D rapportent 10 points dès que l'une des deux est là. Que donne la comparaison entre les pertes et le gain ?

--- solution ---

Le gain total vaut 20. Retirer A coûte 10, retirer B coûte 10, retirer C ou D ne coûte rien. Les pertes font aussi 20, et pourtant les deux paires interagissent : ce que la première compte en trop compense ce que la seconde cache.
:::

:::point id=P1 type=nombre reponse="30" unite="%"
Complet : 82. Sans rien : 72. Sans A : 79. Quelle part du gain total disparaît sans A, en % ?
:::

## Deux pièces ensemble {#S3}

:::definition id=def-interaction titre="Interaction"
On note $z$ la note sans rien, $a$ avec A seule, $b$ avec B seule, $t$ avec les deux. L'interaction vaut $I = (t - z) - (a - z) - (b - z) = t - a - b + z$.
:::

:::propriete id=prop-ecart titre="Retirer moins ajouter"
Pour chacune des deux pièces, la perte par retrait moins le gain par ajout vaut $I$.
:::

:::demonstration de=prop-ecart
Retirer A du modèle complet fait passer de $t$ à $b$ : la perte vaut $t - b$. Ajouter A à rien fait passer de $z$ à $a$ : le gain vaut $a - z$. La différence est $(t - b) - (a - z) = t - b - a + z = I$. Pour B, on obtient $(t - a) - (b - z) = t - a - b + z$, le même nombre.
:::

Trois cas se lisent sur le signe. Si $I$ est positif, le gain commun dépasse la somme des gains : les pièces s'entraident, et le retrait dépasse ce que chacune ferait seule. Si $I$ est nul, retirer et ajouter donnent le même écart. Si $I$ est négatif, le gain commun est plus petit que la somme des gains, et le signe n'en dit pas plus.

Un signe négatif a au moins trois causes possibles :

- la redondance : les pièces font en partie le même travail ;
- la gêne : l'une empêche l'autre de bien agir ;
- le plafond : la note approche de son maximum, et il reste peu à gagner.

Il faut un autre essai pour les départager. Un test plus difficile, par exemple, éloigne la note de son plafond.

:::exemple titre="Deux retraits qui ne montrent rien"
Complet : 80. Sans A : 80. Sans B : 80. Sans les deux : 62. Peut-on supprimer A et B ?

--- solution ---

Non. Sans B, il reste A seule, à 80. Sans A, il reste B seule, à 80. L'interaction vaut $80 - 80 - 80 + 62 = -18$ : chacune suffit, et il en faut une. On peut supprimer A ou B, pas les deux.
:::

Dans un vrai tableau, chaque note porte du bruit, et une interaction en combine quatre.

:::propriete id=prop-bruit titre="Le bruit s'accumule"
Si les notes sont indépendantes et de même écart-type $\sigma$, une perte par retrait a un écart-type de $\sqrt{2}\,\sigma$, et une interaction de $2\sigma$. Avec $n$ graines indépendantes par version, on compare des moyennes, et ces deux valeurs sont divisées par $\sqrt{n}$.
:::

:::demonstration de=prop-bruit
Pour des notes indépendantes, les variances s'ajoutent, même quand on soustrait les notes. La perte $t - b$ a pour variance $\sigma^2 + \sigma^2 = 2\sigma^2$, donc pour écart-type $\sqrt{2}\,\sigma$. L'interaction $t - a - b + z$ a pour variance $4\sigma^2$, donc pour écart-type $2\sigma$. La moyenne de $n$ graines a pour variance $\sigma^2 / n$ : on remplace $\sigma$ par $\sigma / \sqrt{n}$.
:::

:::exemple titre="Trois points d'interaction, est-ce assez ?"
Quatre graines par version. D'une graine à l'autre, la note a un écart-type de 4 points. L'interaction mesurée vaut 3. Les pièces s'entraident-elles ?

--- solution ---

Chaque moyenne a un écart-type de $4 / \sqrt{4} = 2$, et l'interaction de $2 \times 2 = 4$. Les 3 points mesurés sont plus petits que cet écart-type : le hasard en donne souvent autant quand l'interaction est nulle. On ne conclut pas. Pour diviser ce bruit par deux, il faut quatre fois plus de graines, soit 16 par version.
:::

:::point id=P2 type=nombre reponse="12"
Rien : 50. A seule : 53. B seule : 52. Les deux : 67. Combien vaut l'interaction ?
:::

## Choisir les essais {#S4}

Avec $k$ pièces, présentes ou absentes, il y a $2^k$ versions. Dix pièces en donnent déjà 1 024, à multiplier par le nombre de graines. On commence donc par le modèle complet, le départ et chaque retrait. On ajoute ensuite les paires que l'on soupçonne : deux pièces qui agissent sur la même chose, ou dont l'une prépare le travail de l'autre.

:::propriete id=prop-partage titre="Un partage qui tombe juste"
La part moyenne d'une pièce est la moyenne de ses apports sur tous les ordres d'ajout. La somme des parts moyennes est égale au gain total.
:::

:::demonstration de=prop-partage
Prends un ordre d'ajout. On part de la note sans rien, on arrive à la note complète, et chaque apport est l'écart entre deux notes qui se suivent. Les notes du milieu s'annulent : la somme des apports vaut le gain total. C'est vrai pour chaque ordre, donc aussi pour la moyenne sur tous les ordres.
:::

Dans le modèle suivant, A et B rapportent 20 points, mais seulement ensemble. C en rapporte 4, seule ou non.

:::python
```python
from itertools import permutations

def note(v):
    s = 60
    if 'A' in v and 'B' in v:
        s += 20
    if 'C' in v:
        s += 4
    return s

ordres = list(permutations('ABC'))
for p in 'ABC':
    retrait = note('ABC') - note('ABC'.replace(p, ''))
    total = 0
    for o in ordres:
        i = o.index(p)
        total += note(o[:i + 1]) - note(o[:i])
    print(p, 'retrait', retrait, 'part moyenne', total / len(ordres))
```
:::

Les retraits donnent 20, 20 et 4, soit 44 points pour un gain de 24. Les parts moyennes donnent 10, 10 et 4, soit 24. Ce partage tombe juste, mais il ne dit pas que A seule rapporterait 10 points : elle n'en rapporterait aucun. Il faut donc lire aussi l'interaction.

Une part moyenne est bruitée, elle aussi. Avec deux pièces, celle de A vaut $\frac{(a - z) + (t - b)}{2}$ : quatre notes, puis une division par 2. Son écart-type est donc $2\sigma / 2 = \sigma$, celui d'une seule note. Un partage qui tombe juste peut être un partage du hasard.

:::point id=P3 type=nombre reponse="48"
4 pièces, toutes les combinaisons, 3 graines par version. Combien d'essais ?
:::

## La pièce et son explication {#S5}

Un article compare souvent une méthode nouvelle et complète à une méthode ancienne et nue. Deux choses changent alors : l'idée, et les petits ajouts du programme. Une étude de 2020 a examiné PPO et TRPO, deux méthodes d'apprentissage par renforcement, où un programme apprend par essais et récompenses. Elle attribue l'essentiel de l'avance de PPO à de petits ajouts de code. Pour isoler l'idée, on donne les mêmes ajouts aux deux méthodes.

Cette comparaison dit ce que l'idée ajoute une fois les ajouts en place. Elle ne partage pas le mérite, car l'idée et les ajouts peuvent interagir, comme deux pièces.

:::exemple titre="La quatrième version"
Notes inventées. Ancienne : 50. Ancienne avec ajouts : 62. Nouvelle sans ajouts : 61. Nouvelle avec ajouts : 65. Quelle part des 15 points vient de l'idée ?

--- solution ---

Cela dépend de l'ordre. En premier, l'idée apporte $61 - 50 = 11$ points, soit 73 %. Après les ajouts, elle en apporte $65 - 62 = 3$, soit 20 %. L'interaction vaut $65 - 61 - 62 + 50 = -8$. Un article qui ne montre pas la nouvelle méthode sans ses ajouts ne permet pas de faire ce calcul : demande cette version.
:::

Une pièce utile peut aussi être mal expliquée. La *batch normalization* recentre les signaux entre les couches d'un réseau, et l'on expliquait souvent son succès par des signaux plus stables. En 2018, une équipe a ajouté exprès du bruit variable après cette étape : la performance n'a presque pas bougé. Le résultat met en cause l'explication, pas l'utilité de la pièce.

:::methode titre="Trois questions, trois essais"
1. La pièce sert-elle ici ? Retire-la, règle de nouveau la version réduite, puis compare au modèle complet.
2. Le gain vient-il de sa taille ? Remplace-la par une pièce neutre de même taille.
3. Son explication est-elle juste ? Garde la pièce, et supprime la cause supposée.
:::

:::attention
Une version réduite qui garde les réglages du modèle complet part avec un handicap. L'écart mesure alors la pièce et les réglages à la fois.
:::

:::point id=P4 type=nombre reponse="20" unite="%"
Ancienne méthode : 10. Ancienne avec les ajouts de code : 42. Nouvelle avec les mêmes ajouts : 50. Une fois les ajouts en place, quelle part de l'écart total l'idée nouvelle ajoute-t-elle, en % ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Quelle pièce garderiez-vous ? »"
Départ : 70. Complet, avec A, B et C : 84. Sans A : 71. Sans B : 72. Sans C : 83. On ne peut pas tout maintenir.

--- solution ---

Raisonne d'abord sur les pertes : 13, 12 et 1, soit 26 points pour un gain de 14. Si le bruit est faible, A et B dépendent sans doute l'une de l'autre. C semble peu utile, mais une autre pièce couvre peut-être son absence.

En deux phrases : « Je garde A et B ensemble, car les retirer séparément coûte presque tout le gain à chaque fois. Avant de supprimer C, je relance la comparaison avec plusieurs graines, et j'essaie A et B sans elle, réglées de nouveau. »
:::

## Récapitulatif {#S7}

:::resume
- Une perte par retrait mesure une pièce en présence des autres.
- Compare la somme des pertes au gain total. Une égalité ne suffit pas à prouver l'indépendance au-delà de deux pièces.
- Interaction : $t - a - b + z$. Positive, le gain commun dépasse la somme des gains. Négative, il est plus petit : redondance, gêne ou plafond, à départager par un autre essai.
- Une interaction a un écart-type de $2\sigma$, divisé par $\sqrt{n}$ avec $n$ graines par version.
- $k$ pièces donnent $2^k$ versions : on choisit les essais.
- L'ordre des ajouts change le mérite de chacun, y compris entre une idée et des ajouts de code.
- Une pièce utile peut avoir une explication fausse.
:::

:::references
- [engstrom-2020] couvre : la part des ajouts de code dans l'avance de PPO sur TRPO. En anglais.
- [santurkar-2018] couvre : l'expérience du bruit ajouté après la batch normalization. En anglais.
:::
