## L'étage d'en dessous {#S1}

:::presentation
Une fête foraine, des jetons, un caissier qui ne croit que ce qu'on lui prouve. Il veut des garanties sur **tous** les entiers, et il y en a une infinité. Essayer ne finit jamais. Il existe pourtant une façon d'en venir à bout en trois temps : prouver le premier étage, prouver qu'on monte d'un étage, conclure. À la fin, tu sauras l'écrire, et la faire tomber quand elle est fausse.
:::

:::objectifs
- Passer d'un étage au suivant sans tout recalculer.
- Rédiger une récurrence en trois temps, sans supposer ce qu'on veut prouver.
- Prouver une inégalité, et dire à quelle ligne sert chaque hypothèse.
- Choisir le bon étage de départ.
- Trouver la marche cassée d'une fausse récurrence.
- Reconnaître quand il faut s'appuyer sur plusieurs étages : la récurrence forte.
:::

La fête, ses stands, ses jetons et ses copies sont des exemples fictifs.

:::definition id=def-recurrence titre="Raisonnement par récurrence"
Soit $P(n)$ une phrase qui parle d'un entier $n$, et $n_0$ un entier de départ. Si
- $P(n_0)$ est vraie (**initialisation**),
- et si, pour tout entier $n \geq n_0$, $P(n)$ vraie entraîne $P(n + 1)$ vraie (**hérédité**),

alors $P(n)$ est vraie pour **tout** entier $n \geq n_0$.
:::

Pense à une file de dominos. L'initialisation pousse le premier. L'hérédité garantit que chaque domino qui tombe renverse le suivant. S'il en restait un debout, il y aurait un premier domino debout ; or celui d'avant est tombé, et l'a renversé.

:::propriete id=prop-somme titre="Somme des premiers entiers"
Pour tout entier $n \geq 1$, $1 + 2 + \dots + n = \dfrac{n(n + 1)}{2}$.
:::

:::demonstration de=prop-somme
Pour $n \geq 1$, on pose $P(n)$ : « $1 + 2 + \dots + n = \dfrac{n(n + 1)}{2}$ ».

**Initialisation.** $\dfrac{1 \times 2}{2} = 1$ : $P(1)$ est vraie.

**Hérédité.** Soit $n \geq 1$ tel que $P(n)$ soit vraie. On ajoute $n + 1$ :

$$1 + 2 + \dots + n + (n + 1) = \frac{n(n + 1)}{2} + (n + 1) = \frac{(n + 1)(n + 2)}{2}$$

C'est $P(n + 1)$.

**Conclusion.** Par récurrence, l'égalité est vraie pour tout entier $n \geq 1$.
:::

:::exemple titre="La formule au travail"
Combien de matchs dans un tournoi de $24$ équipes, si chacune joue une fois contre chacune des autres ?

--- solution ---

1. On fait entrer les équipes une par une. La deuxième apporte $1$ match, la troisième $2$, la vingt-quatrième $23$.
2. Le total est $1 + 2 + \dots + 23 = \dfrac{23 \times 24}{2} = 276$.
:::

:::point id=P1 type=expression reponse="2n + 2" variables=n
$P(n)$ : « $2 + 4 + 6 + \dots + 2n = n(n + 1)$ ». Pour passer de $P(n)$ à $P(n + 1)$, quel terme ajoute-t-on des deux côtés ?
:::

## Rédiger en trois temps {#S2}

:::methode titre="Rédiger une récurrence"
1. Écris la phrase : $P(n)$ : « … », entre guillemets, avec les valeurs de $n$ concernées.
2. **Initialisation.** Vérifie $P$ au premier rang de l'énoncé, en calculant les deux côtés.
3. **Hérédité.** « Soit $n \geq \dots$ tel que $P(n)$ soit vraie. » Pars de $P(n)$ et arrive à $P(n + 1)$. Écris $P(n + 1)$ au brouillon avant de commencer.
4. **Conclusion.** « Par récurrence, $P(n)$ est vraie pour tout $n \geq \dots$ »
:::

:::exemple titre="Un multiple de 4"
Prouver que $5^n - 1$ est un multiple de $4$ pour tout entier naturel $n$.

--- solution ---

1. $P(n)$ : « $5^n - 1$ est un multiple de $4$ ».
2. $5^0 - 1 = 0 = 4 \times 0$ : $P(0)$ est vraie.
3. Soit $n$ un entier naturel tel que $P(n)$ soit vraie. Il existe un entier $k$ tel que $5^n = 4k + 1$.
4. Alors $5^{n + 1} - 1 = 5(4k + 1) - 1 = 20k + 4 = 4(5k + 1)$, et $5k + 1$ est un entier : $P(n + 1)$ est vraie.
5. Par récurrence, $P(n)$ est vraie pour tout entier naturel $n$.
:::

:::attention
**Un seul $n$, pas tous.** « Supposons $P(n)$ vraie pour tout $n$ » suppose la conclusion. On fixe **un** $n$, et l'on suppose $P(n)$ le temps de monter d'un étage.

**Partir de $P(n)$, pas de $P(n + 1)$.** Une copie qui écrit la formule au rang $n + 1$, puis la simplifie jusqu'à celle du rang $n$, a fait le trajet à l'envers.
:::

:::exemple titre="Les angles d'un polygone"
Prouver que la somme des angles d'un polygone sans creux à $n$ côtés vaut $180(n - 2)$ degrés, pour $n \geq 3$.

--- solution ---

1. $n = 3$ : un triangle, $180$ degrés.
2. Soit $n \geq 3$ tel que la phrase soit vraie. On prend un polygone à $n + 1$ côtés, et on relie les deux voisins d'un sommet. Ce trait détache un triangle et laisse un polygone à $n$ côtés.
3. La somme vaut $180(n - 2) + 180 = 180(n - 1)$ : la phrase est vraie au rang $n + 1$.
4. Par récurrence, elle est vraie pour tout $n \geq 3$.
:::

:::point id=P2 type=nombre reponse="4"
On prouve que $6^n + 4$ est un multiple de $5$ pour tout entier naturel $n$.

1. $6^0 + 4 = 5$ : la phrase est vraie pour $n = 0$.
2. Soit $n$ tel que $6^n + 4 = 5k$, avec $k$ entier.
3. $6^{n + 1} + 4 = 6 \times 6^n + 4 = 6(6^n + 4) - 20$.
4. Donc $6^{n + 1} + 4 = 6 \times 5k - 20 = 5(6k - 4)$.
5. Donc $6^{n + 1} + 4$ est un multiple de $5$.

Quel est le numéro de la ligne où l'on **utilise** l'hypothèse de récurrence ?
:::

## Chaque hypothèse sert {#S3}

:::propriete id=prop-bernoulli titre="Inégalité de Bernoulli"
Soit $x$ un réel tel que $x \geq -1$. Pour tout entier naturel $n$, $(1 + x)^n \geq 1 + nx$.
:::

On convient que $(1 + x)^0 = 1$, même quand $x = -1$.

:::demonstration de=prop-bernoulli
Soit $x \geq -1$. $P(n)$ : « $(1 + x)^n \geq 1 + nx$ ».

**Initialisation.** $(1 + x)^0 = 1$ et $1 + 0 \times x = 1$ : $P(0)$ est vraie.

**Hérédité.** Soit $n$ un entier naturel tel que $P(n)$ soit vraie. Comme $x \geq -1$, on a $1 + x \geq 0$ : on peut multiplier par $1 + x$ en gardant le sens de l'inégalité.

$$(1 + x)^{n + 1} \geq (1 + nx)(1 + x) = 1 + (n + 1)x + nx^2$$

Or $nx^2 \geq 0$. Donc $(1 + x)^{n + 1} \geq 1 + (n + 1)x$ : $P(n + 1)$ est vraie.

**Conclusion.** Par récurrence, l'inégalité est vraie pour tout entier naturel $n$.
:::

Sans la condition, tout s'écroule. Avec $x = -3$ et $n = 5$ : $(-2)^5 = -32$, contre $1 - 15 = -14$. L'hypothèse $x \geq -1$ sert à une seule ligne, mais sans elle cette ligne est fausse.

:::finance faits="livret_a_taux_aout_2026_pct"
Un Livret A rapporte $1{,}7$ % par an depuis août 2026. Si ce taux ne bougeait pas, $1\,000$ € deviendraient en dix ans au moins $1\,000 \times (1 + 10 \times 0{,}017) = 1\,170$ €. Le calcul exact donne environ $1\,183{,}61$ €. L'écart, ce sont les intérêts des intérêts. Bernoulli dit qu'il n'est jamais négatif, à tout taux supérieur ou égal à $-100$ %.
:::

:::exemple titre="Choisir son départ"
À partir de quel rang a-t-on $2^n > n^2$ sans exception ? Le prouver.

--- solution ---

1. On essaie : vrai en $0$ et $1$, faux en $2$, $3$ et $4$, vrai en $5$ : $32 > 25$. On démarre à $5$.
2. Soit $n \geq 5$ tel que $2^n > n^2$. En doublant, $2^{n + 1} > 2n^2$.
3. Or $2n^2 - (n + 1)^2 = n^2 - 2n - 1 = (n - 1)^2 - 2$, positif puisque $n - 1 \geq 4$.
4. Donc $2^{n + 1} > (n + 1)^2$. Par récurrence, $2^n > n^2$ pour tout $n \geq 5$.
:::

:::attention
**Une hérédité juste ne prouve rien toute seule.** « $n(n + 1)$ est impair » se transmet de $n$ à $n + 1$, car $(n + 1)(n + 2) = n(n + 1) + 2(n + 1)$. Pourtant $n(n + 1)$ est toujours pair. La file est bien rangée, mais personne ne l'a poussée.
:::

:::point id=P3 type=nombre reponse="4"
On a prouvé ceci : pour tout $n \geq 1$, si $2^n \geq 4n$, alors $2^{n + 1} \geq 4(n + 1)$. Quel est le plus petit $n \geq 1$ auquel la récurrence peut démarrer ?
:::

## Trouver la marche cassée {#S4}

Un motif n'est pas une preuve. On tend un fil entre chaque paire de piquets plantés au bord d'une piste ronde, sans que trois fils se croisent au même endroit. Avec $1$, $2$, $3$, $4$, $5$ piquets, on compte $1$, $2$, $4$, $8$, $16$ zones. Avec six, on en compte $31$. La vraie règle est ailleurs : on part d'une zone, chaque fil en ajoute une, et chaque croisement une de plus.

:::methode titre="Casser une récurrence"
1. Vérifie l'initialisation, au rang exact de l'énoncé.
2. Joue l'hérédité au **plus petit** passage : de $n_0$ à $n_0 + 1$. C'est là que les fausses preuves cassent le plus souvent.
3. Cherche ce que l'hérédité utilise en silence : un objet en commun, un nombre non nul, deux rangs au lieu d'un.
4. Donne le verdict précis : « la marche casse de … à …, parce que … »
:::

:::exemple titre="Tous les ballons ont la même couleur"
$P(n)$ : « $n$ ballons quelconques ont tous la même couleur ». $P(1)$ est vraie. Soit $n \geq 1$ tel que $P(n)$ soit vraie, et $n + 1$ ballons en rang. Les $n$ premiers ont une même couleur, les $n$ derniers aussi. Les deux groupes ont un ballon en commun : tous ont donc la même couleur. Où est la faute ?

--- solution ---

1. On joue le passage de $1$ à $2$ : deux ballons. Le premier groupe est le ballon de gauche, le second celui de droite.
2. Les deux groupes ont $n - 1 = 0$ ballon en commun. La phrase « ils ont un ballon en commun » est fausse pour $n = 1$.
3. Pour $n \geq 2$, le raisonnement tient. La marche casse de $1$ à $2$, et nulle part ailleurs.
:::

:::finance sans_donnees="raisonnement sur une dette, exemple fictif"
« Je peux rembourser $1$ €. Et si je peux rembourser $n$ €, un euro de plus ne change rien. Donc je peux tout rembourser. » Le départ est vrai, la conclusion est fausse : la marche est donc fausse. Il existe un $n$ que l'on peut rembourser sans pouvoir rembourser $n + 1$. On ne sait pas le montrer du doigt, mais il existe. Un plafond de crédit sert aussi à fixer cette limite avant que la réalité ne le fasse.
:::

:::point id=P4 type=nombre reponse="3"
Une copie prouve $P(1)$. Puis, pour tout $n \geq 1$, elle passe de $P(n)$ à $P(n + 1)$ par un calcul qui **divise par $n - 3$**. Le reste est juste. Jusqu'à quel étage la preuve monte-t-elle ?
:::

## Quand une seule marche ne suffit pas {#S5}

:::definition id=def-forte titre="Récurrence forte"
Si
- $P(n_0)$ est vraie,
- et si, pour tout $n \geq n_0$, le fait que $P(n_0), P(n_0 + 1), \dots, P(n)$ soient **toutes** vraies entraîne $P(n + 1)$,

alors $P(n)$ est vraie pour tout entier $n \geq n_0$.
:::

On ne triche pas : quand on arrive à l'étage $n + 1$, tous les étages d'en dessous sont déjà construits. On choisit la récurrence forte quand l'étage $n + 1$ s'appuie sur un étage plus bas que $n$, ou sur un étage que l'on ne connaît pas d'avance.

Un entier $n \geq 2$ est **premier** si ses seuls diviseurs positifs sont $1$ et lui-même : $2$, $3$, $5$, $7$, $11$…

:::propriete id=prop-premiers titre="Tout entier se casse en nombres premiers"
Tout entier $n \geq 2$ est un produit de nombres premiers. Un nombre premier est un produit à un seul facteur.
:::

:::demonstration de=prop-premiers
$P(n)$ : « $n$ est un produit de nombres premiers ».

**Initialisation.** $2$ est premier : $P(2)$ est vraie.

**Hérédité.** Soit $n \geq 2$ tel que $P(2), P(3), \dots, P(n)$ soient vraies.
- Si $n + 1$ est premier, il est à lui seul le produit.
- Sinon, $n + 1 = ab$, avec $a$ et $b$ entiers, $2 \leq a \leq n$ et $2 \leq b \leq n$. Par hypothèse, $a$ et $b$ sont des produits de nombres premiers, donc $ab$ aussi.

Dans les deux cas, $P(n + 1)$ est vraie.

**Conclusion.** Par récurrence forte, tout entier $n \geq 2$ est un produit de nombres premiers.
:::

Un prochain module montrera qu'il n'y a qu'une seule façon de casser un nombre, à l'ordre près, et que les nombres premiers ne s'arrêtent jamais.

:::exemple titre="Des jetons de 3 € et de 5 €"
Prouver que tout prix entier d'au moins $8$ € se paie avec des jetons de $3$ € et de $5$ €, sans rendre la monnaie.

--- solution ---

1. $8 = 3 + 5$, $9 = 3 + 3 + 3$ et $10 = 5 + 5$ : trois départs.
2. Soit $n \geq 10$. On suppose que tous les prix de $8$ à $n$ se paient.
3. $n + 1 - 3 = n - 2$ est compris entre $8$ et $n$ : il se paie. Avec un jeton de $3$ € de plus, $n + 1$ se paie.
4. Par récurrence forte, tout prix d'au moins $8$ € se paie.
:::

:::attention
**Reculer de $3$ demande trois départs.** Avec le seul départ $8$, on n'atteint que $8$, $11$, $14$… Les prix $9$ et $10$ resteraient sans preuve, et toutes leurs files avec eux.
:::

Une machine peut chercher les prix impayables. Un prix $n$ se paie quand $n - 3$ ou $n - 5$ se paie : le programme relit ses propres étages.

:::python
```python
paye = [0]
refus = []
for n in range(1, 61):
    if n - 3 in paye or n - 5 in paye:
        paye.append(n)
    else:
        refus.append(n)
print(refus)
```
```sortie
[1, 2, 4, 7]
```
:::

Il s'arrête à $60$. C'est la preuve, pas le programme, qui parle de tous les prix.

:::point id=P5 type=nombre reponse="15"
Tout prix entier d'au moins $12$ € se paie avec des jetons de $4$ € et de $5$ €. Pour le prouver, on recule d'un jeton de $4$ €. Quel est le **dernier** départ à vérifier à la main ?
:::

## Comme un quant {#S6}

Devant un problème avec un grand nombre, on ne l'attaque pas de front. On descend au plus petit cas, et l'on cherche la marche.

:::methode titre="Chercher l'étage d'en dessous"
1. Remplace le grand nombre par $1$, $2$, $3$, et note les résultats.
2. Demande-toi ce que le dernier objet ajoute : une rangée, une équipe, un disque.
3. Devine la formule, puis prouve-la : deviner n'est pas prouver.
4. Si l'on recule de plusieurs rangs, compte les départs.
:::

:::exemple titre="La même promesse, prouvée sans récurrence forte"
Prouver autrement que tout prix d'au moins $8$ € se paie avec des jetons de $3$ € et de $5$ €.

--- solution ---

1. $8 = 3 + 5$.
2. Soit $n \geq 8$ un prix que l'on sait payer. S'il y a un jeton de $5$, on le change en deux jetons de $3$ : on paie $n + 1$.
3. Sinon, $n$ est un multiple de $3$ et vaut au moins $9$ : il y a au moins trois jetons de $3$. On les change en deux jetons de $5$ : on paie $n + 1$.
4. En deux phrases : « $8$ se paie. Et de $n$ à $n + 1$, un $5$ devient deux $3$, ou trois $3$ deviennent deux $5$. »
:::

:::exemple titre="La tour de disques"
On déplace une tour de disques d'un piquet à un autre, un disque à la fois, sans jamais en poser un sur un plus étroit. Un troisième piquet sert d'appui. Combien de coups, au minimum, pour $n$ disques ?

--- solution ---

1. Le plus large ne bouge que si les autres sont tous sur le troisième piquet. Si $n$ disques demandent $T$ coups, $n + 1$ disques en demandent $2T + 1$.
2. Les totaux sont $1$, $3$, $7$, $15$… On devine $2^n - 1$.
3. $2^1 - 1 = 1$. Et si $T = 2^n - 1$, alors $2T + 1 = 2^{n + 1} - 1$. La formule est prouvée : $8$ disques demandent $255$ coups.
:::

:::resume
- Récurrence : un premier étage, une marche, une conclusion.
- Hérédité : on fixe **un** $n$, on suppose $P(n)$, on arrive à $P(n + 1)$.
- $1 + 2 + \dots + n = \dfrac{n(n + 1)}{2}$. Si $x \geq -1$, $(1 + x)^n \geq 1 + nx$.
- Sans premier étage vrai, une hérédité juste ne prouve rien.
- Pour casser une fausse récurrence, on la joue au plus petit passage.
- Récurrence forte : on s'appuie sur tous les étages construits. Reculer de $k$ rangs demande $k$ départs.
- Tout entier $n \geq 2$ est un produit de nombres premiers.
:::

:::references
- [exo7-algebre] couvre : raisonnement par récurrence, rédaction en trois temps, exercices corrigés ; en français.
- [lehman-mcs] couvre : récurrence simple et forte, fausses preuves, jeux et problèmes de jetons ; en anglais.
:::
