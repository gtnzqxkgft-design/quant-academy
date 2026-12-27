## Une entrée, une seule sortie {#S1}

:::presentation
Un quant passe ses journées à répondre à une question : si ceci bouge, combien est-ce que je gagne ou je perds ? Cette phrase décrit une fonction. Ce chapitre part de ce que tu connais du lycée, image, antécédent, courbe, et l'utilise tout de suite sur le premier objet que dessine toute personne qui étudie une option : son gain selon le cours de l'action. Une seule règle donne la réponse pour tous les cours à la fois. Tu apprendras aussi à repérer les valeurs qu'une formule refuse, à remonter d'une sortie à ses entrées, et à lire une courbe sans te faire piéger par son dessin.
:::

:::objectifs
- Calculer une image, y compris celle d'un nombre négatif ou d'une expression.
- Utiliser une fonction définie par morceaux, comme le gain d'une option à l'échéance.
- Trouver l'ensemble de définition d'une fonction et tous les antécédents d'un nombre, par le calcul et sur une courbe.
- Lire les variations, le maximum et le minimum, et comparer deux courbes.
:::

Les options, les fonds et les cours de ce chapitre sont des exemples fictifs, sauf les deux clôtures du S&P 500, qui sont réelles. Rien ici n'est un conseil d'investissement.

:::definition id=def-fonction titre="Fonction et image"
Une **fonction** $f$ est une règle qui associe à chaque entrée $x$ une seule sortie, notée $f(x)$. Le nombre $f(x)$ s'appelle l'**image** de $x$. On la définit souvent par une formule : $f(x) = 2x + 1$, ou $f : x \mapsto 2x + 1$. Attention aux mots : $f$ est la règle, $f(x)$ est un nombre.
:::

À une date, une action a un seul cours de clôture : la clôture est une fonction de la date. L'inverse est faux. Un même cours de $80$ € peut avoir été atteint trois fois dans l'année : à l'entrée « $80$ € » correspondraient trois dates, ce n'est pas une fonction.

Calculer une image, c'est remplacer $x$ **partout**, avec des parenthèses.

:::exemple titre="Deux images à ne pas rater"
On définit $f(x) = x^2 - 3x$. Calcule $f(-5)$, puis $f(2a)$.

--- solution ---

1. $f(-5) = (-5)^2 - 3 \times (-5) = 25 + 15 = 40$. Sans parenthèses, on écrirait $-5^2 = -25$ : faux.
2. $f(2a) = (2a)^2 - 3 \times 2a = 4a^2 - 6a$. Le carré porte sur $2a$ en entier. Et $2f(a) = 2a^2 - 6a$ est autre chose : doubler l'entrée n'est pas doubler la sortie.
:::

:::attention
En général, $f(a + b)$ n'est pas $f(a) + f(b)$. Avec $f(x) = x^2$ : $f(3 + 4) = 49$, mais $f(3) + f(4) = 25$. Une fonction n'est pas un nombre qu'on distribue.
:::

Certaines règles changent selon l'entrée. Un impôt par tranches, un tarif d'expédition, le gain d'une option : on parle de fonction **définie par morceaux**.

:::definition id=def-morceaux titre="Maximum de deux nombres, fonction par morceaux"
$\max(a ; b)$ est le plus grand des deux nombres $a$ et $b$ : $\max(7 ; 0) = 7$ et $\max(-7 ; 0) = 0$. La fonction $x \mapsto \max(x ; 0)$ est définie par morceaux : elle vaut $x$ quand $x > 0$, et $0$ sinon.
:::

Voici l'usage qui compte. Une **option d'achat** (*call*) est le droit, pas l'obligation, d'acheter une action à un prix fixé d'avance, le **prix d'exercice** (*strike*) $K$, à une date fixée, l'**échéance**. Ce droit se paie tout de suite : c'est la **prime** $c$. Ce jour-là, si l'action vaut $S$, le droit rapporte $S - K$ quand $S > K$, et rien sinon, puisque personne n'est obligé de s'en servir.

:::propriete id=prop-option titre="Le gain net de l'acheteur d'une option d'achat"
Avec un prix d'exercice $K$, une prime $c > 0$ et un cours $S$ à l'échéance, le gain net de l'acheteur est
$$g(S) = \max(S - K ; 0) - c.$$
Il vaut $-c$ pour tout $S \leq K$, il est nul pour $S = K + c$, et il n'a pas de plafond.
:::

:::demonstration de=prop-option
**Idée.** Regarder séparément les deux morceaux : le droit ne sert pas, ou il sert.

1. Si $S \leq K$, alors $S - K \leq 0$, donc $\max(S - K ; 0) = 0$ et $g(S) = -c$. La perte est limitée à la prime.
2. Si $S > K$, alors $\max(S - K ; 0) = S - K$ et $g(S) = S - K - c$.
3. Sur le premier morceau, $g(S) = -c$ n'est jamais nul. Sur le second, $S - K - c = 0$ donne $S = K + c$, un cours supérieur à $K$ puisque la prime $c$ est positive.
4. Sur le second morceau, chaque euro de hausse du cours ajoute un euro au gain : aucun plafond.
:::

:::exemple titre="Trois cours, trois résultats"
Exemple fictif. Une option d'achat a un prix d'exercice de $60$ € et une prime de $4$ €. Que gagne l'acheteur si l'action finit à $55$, $62$ ou $70$ € ?

--- solution ---

1. À $55$ € : $\max(-5 ; 0) - 4 = -4$ €. Le droit ne sert pas.
2. À $62$ € : $\max(2 ; 0) - 4 = -2$ €. Il faut l'utiliser quand même : sans rien faire, on finirait à $-4$ €. La prime est déjà dépensée, elle ne compte plus dans la décision.
3. À $70$ € : $\max(10 ; 0) - 4 = 6$ €. Le seuil, où l'on ne gagne ni ne perd, est à $60 + 4 = 64$ €.
:::

L'**option de vente** (*put*) est le miroir : c'est le droit de **vendre** l'action au prix $K$. Il sert quand le cours baisse, et le gain net de l'acheteur est $\max(K - S ; 0) - c$. Son seuil est sous le prix d'exercice : $K - c$.

:::python
```python
def gain(cours):
    if cours > 50:
        return cours - 53
    return -3


for s in [45, 50, 53, 60]:
    print(s, gain(s))
```
```sortie
45 -3
50 -3
53 0
60 7
```
:::

Une fonction Python peut suivre exactement la définition par morceaux : un `if`, deux `return`. Ici, le prix d'exercice est $50$ € et la prime $3$ €.

:::point id=P1 type=nombre reponse="-17"
On définit $f(x) = 3 - x^2 + x$. Que vaut $f(-4)$ ?
:::

## Ce que la fonction accepte {#S2}

Une formule peut refuser une entrée. Un programme qui l'ignore s'arrête au milieu de la nuit, sur la seule ligne où un cours valait zéro.

:::definition id=def-ensemble titre="Ensemble de définition"
L'**ensemble de définition** $D_f$ d'une fonction $f$ est l'ensemble des nombres qu'elle accepte, ceux pour lesquels $f(x)$ se calcule. Deux opérations refusent des nombres : la division par $0$, et la racine carrée d'un nombre strictement négatif. À cela s'ajoutent les contraintes du réel : un cours, une durée, un nombre d'actions ne sont pas négatifs.
:::

:::methode titre="Trouver un ensemble de définition"
1. Écris une condition par opération dangereuse : dénominateur $\neq 0$, nombre sous la racine $\geq 0$.
2. Ajoute les contraintes de la situation.
3. Garde les nombres qui passent **toutes** les conditions.
:::

:::exemple titre="Une racine et un dénominateur"
Trouve l'ensemble de définition de $g(x) = \dfrac{\sqrt{10 - 2x}}{x - 1}$.

--- solution ---

1. Racine : $10 - 2x \geq 0$, donc $-2x \geq -10$ et $x \leq 5$. On a divisé par $-2$, le sens a changé.
2. Dénominateur : $x - 1 \neq 0$, donc $x \neq 1$.
3. On garde les nombres au plus égaux à $5$, sauf $1$ : $D_g = \left]-\infty ; 1\right[ \cup \left]1 ; 5\right]$. En $5$, $g(5) = \dfrac{\sqrt{0}}{4} = 0$ : la borne est acceptée.
:::

:::attention
Un numérateur nul n'interdit rien : $\dfrac{0}{8} = 0$. C'est le dénominateur nul qui est interdit. Et un dénominateur comme $x^2 + 4$ ne s'annule jamais, puisqu'un carré est toujours positif ou nul : cette fonction accepte tous les nombres.
:::

L'ensemble de définition raconte parfois quelque chose. Après une perte de $x$ %, quel gain faut-il pour revenir au départ ?

:::exemple titre="Effacer une perte"
Un placement perd $x$ %. Quel gain, en %, le ramène au départ ? Que dit l'ensemble de définition ?

--- solution ---

1. Il reste $100 - x$ € sur $100$. Il faut multiplier par $\dfrac{100}{100 - x}$, ce qui est une hausse de $\dfrac{100}{100 - x} - 1 = \dfrac{x}{100 - x}$, soit $r(x) = \dfrac{100x}{100 - x}$ %.
2. Quelques valeurs : $r(10) \approx 11{,}1$, $r(50) = 100$, $r(90) = 900$. La courbe s'envole quand $x$ approche de $100$.
3. Une perte va de $0$ à $100$ %, et $100$ annule le dénominateur : $D_r = \left[0 ; 100\right[$. Traduction : aucune hausse n'efface une perte totale.
:::

:::point id=P2 type=ensemble reponse="]-inf ; 4]"
Écris l'ensemble de définition de $f(x) = \sqrt{12 - 3x}$. Tape un intervalle, avec `inf` pour l'infini.
:::

## Remonter à l'entrée {#S3}

« Combien vaut l'option si le cours finit à $70$ € ? » demande une image. « Quel cours faut-il pour gagner $10$ € ? » demande le contraire. Dans la pratique, la seconde question est la plus fréquente : on connaît le prix, on cherche ce qu'il suppose.

:::definition id=def-antecedent titre="Antécédent"
Un **antécédent** de $k$ par $f$ est une entrée $x$ telle que $f(x) = k$. Une entrée n'a qu'une image, mais une sortie peut avoir zéro, un ou plusieurs antécédents. Sur la courbe, on trace la droite horizontale à la hauteur $k$ : chaque point commun donne un antécédent, lu sur l'axe horizontal.
:::

:::exemple titre="Zéro, un, une infinité"
Exemple fictif. Le gain net d'une option d'achat est $g(S) = \max(S - 50 ; 0) - 3$. Trouve les antécédents de $10$, de $-3$ et de $-5$.

--- solution ---

1. De $10$ : il faut être sur le morceau où le droit sert, $S - 50 - 3 = 10$, donc $S = 63$. Un seul antécédent.
2. De $-3$ : tous les cours de $0$ à $50$ € conviennent. Une infinité d'antécédents, l'intervalle $\left[0 ; 50\right]$.
3. De $-5$ : $g(S)$ vaut toujours au moins $-3$. Aucun antécédent. Résoudre $S - 53 = -5$ sans réfléchir donnerait $S = 48$, qui n'est pas sur ce morceau : $g(48) = -3$.
:::

:::exemple titre="Deux antécédents par factorisation"
Trouve les antécédents de $5$ par $f(x) = x^2 - 9x + 5$.

--- solution ---

1. On écrit $x^2 - 9x + 5 = 5$, puis on retire $5$ : $x^2 - 9x = 0$.
2. On factorise : $x(x - 9) = 0$. Un produit est nul si l'un de ses facteurs l'est.
3. Les antécédents sont $0$ et $9$. Diviser par $x$ au lieu de factoriser ferait perdre $0$.
:::

Un mot de programmeur. Une fonction Python est une fonction au sens des maths si la même entrée donne toujours la même sortie. Dès qu'elle se souvient d'un appel précédent, ou qu'elle tire un nombre au hasard, ce n'est plus vrai. C'est une question sérieuse : un test sur données passées qui donne un résultat différent à chaque lancement ne prouve rien.

:::point id=P3 type=ensemble reponse="{-2 ; 4}"
Trouve tous les antécédents de $7$ par $f(x) = (x - 1)^2 - 2$. Écris-les entre accolades, avec « ; » entre les éléments.
:::

## Lire une courbe, comparer deux courbes {#S4}

:::definition id=def-variations titre="Variations et extremums"
Sur un intervalle, $f$ est **croissante** si, quand $x$ augmente, $f(x)$ augmente aussi ; elle est **décroissante** si $f(x)$ diminue. Le **maximum** de $f$ est la plus grande valeur qu'elle atteint, le **minimum** la plus petite ; on les appelle des **extremums**. Un extremum répond à deux questions distinctes : **combien**, une hauteur, et **où**, une abscisse.
:::

« Croissante » ne veut pas dire « positive ». Des résultats annuels de $-5$, $-3$, $-2$ puis $-1$ million d'euros sont croissants, et tous négatifs.

:::finance faits="sp500_pic_2007_10_09,sp500_creux_2009_03_09"
Avant la crise financière, la clôture la plus haute du S&P 500 est de 1 565,15 points, le 9 octobre 2007 ; la plus basse, pendant la crise, est de 676,53 points, le 9 mars 2009. « Combien » est un niveau en points, « où » est une date. Et ces deux points ne disent rien des séances qui les séparent : l'indice a fini bien plus bas, mais il n'a pas baissé chaque jour. « Décroissante » se vérifie sur tout le trajet, jamais sur deux points.
:::

La fonction carré est la plus utile à connaître par cœur, avec ses deux morceaux.

:::propriete id=prop-carre titre="Les variations du carré"
La fonction $x \mapsto x^2$ est décroissante sur $\left]-\infty ; 0\right]$ et croissante sur $\left[0 ; +\infty\right[$. Son minimum vaut $0$, atteint en $0$. Elle n'a pas de maximum.
:::

:::demonstration de=prop-carre
**Idée.** Comparer deux carrés, c'est regarder le signe de leur différence, qui se factorise.

1. Prenons $a < b$. Alors $b^2 - a^2 = (b - a)(b + a)$, et $b - a > 0$ : le signe est celui de $b + a$.
2. Si $a$ et $b$ sont positifs, $b + a > 0$, donc $b^2 > a^2$ : la fonction est croissante.
3. S'ils sont négatifs, $b + a < 0$, donc $b^2 < a^2$ : elle est décroissante.
4. Enfin, $x^2 \geq 0$ pour tout $x$, et $0^2 = 0$ : le minimum vaut $0$, atteint en $0$.
:::

On résume ces variations dans un **tableau de variations** : sur la première ligne, les valeurs de $x$ où le sens change ; sur la seconde, des flèches qui montent ou descendent, avec les hauteurs aux extrémités.

:::exemple titre="Un minimum sans calcul"
Quel est le minimum de $f(x) = (x - 3)^2 + 2$, et où est-il atteint ?

--- solution ---

1. Un carré vaut au moins $0$, donc $f(x) \geq 2$ pour tout $x$.
2. Ce carré vaut $0$ quand $x = 3$, et $f(3) = 2$.
3. Le minimum vaut $2$ (combien), atteint en $x = 3$ (où).
:::

Comparer deux courbes, c'est résoudre $f(x) \geq g(x)$ : les $x$ pour lesquels la première est au-dessus de la seconde, ou au même niveau. La réponse se lit toujours sur l'axe horizontal.

:::exemple titre="Acheter l'action, ou le droit de l'acheter ?"
Exemple fictif. Une action coûte $50$ €. Le droit de l'acheter à $50$ € dans trois mois coûte $3$ €. Pour quels cours $S$ à l'échéance le droit fait-il mieux que l'action ?

--- solution ---

1. L'action gagne $S - 50$. Le droit gagne $\max(S - 50 ; 0) - 3$.
2. Pour $S > 50$ : $S - 53$ contre $S - 50$. L'action gagne toujours $3$ € de plus.
3. Pour $S \leq 50$ : $-3$ contre $S - 50$. Le droit fait mieux quand $-3 > S - 50$, donc $S < 47$.
4. Sous $47$ €, le droit est préférable ; au-dessus, c'est l'action. La prime de $3$ € est le prix d'une perte limitée, comme pour une assurance.
:::

:::finance sans_donnees="exemple fictif : une option vendue"
Exemple fictif. Pour chaque acheteur d'option, il y a un vendeur, et ce que l'un gagne, l'autre le perd. Si l'acheteur a payé $4$ € le droit d'acheter à $100$ €, le gain du vendeur est $4 - \max(S - 100 ; 0)$ : la courbe de l'acheteur, retournée autour de l'axe horizontal. À $130$ €, l'acheteur gagne $26$ € et le vendeur perd $26$ €. Le vendeur gagne souvent une petite somme et perd parfois beaucoup : gain limité à la prime, perte sans limite. C'est pour cela qu'il se couvre, sujet du chapitre suivant.
:::

:::attention
Lis les axes avant la forme. Un cours qui passe de $98$ à $102$ € peut remplir toute l'image si l'axe est gradué de $98$ à $102$ : la hausse n'est que d'environ $4$ %. Un angle ou une hauteur sur l'écran ne sont pas des nombres.
:::

:::point id=P4 type=nombre reponse="6"
Une fonction $f$ est décroissante sur $\left[1 ; 4\right]$ et croissante sur $\left[4 ; 10\right]$. On sait que $f(1) = 6$, $f(4) = -2$ et $f(10) = 3$. Quel est le maximum de $f$ sur $\left[1 ; 10\right]$ ?
:::

:::point id=P5 type=ensemble reponse="]-inf ; 3]"
On définit $f(x) = 10 - 2x$ et $g(x) = x + 1$. Résous $f(x) \geq g(x)$. Tape un intervalle, avec `inf` pour l'infini.
:::

## Comme en entretien {#S5}

Une question d'entretien ne teste pas une formule. Elle teste ce que tu fais quand aucune formule ne vient. Quatre réflexes suffisent pour la plupart de celles qui portent sur des fonctions :

- **essayer un petit nombre** à la place du grand, et chercher ce qui se répète ;
- **choisir** l'entrée quand l'égalité est vraie pour toutes ;
- **découper** l'axe là où la règle change, puis traiter chaque morceau ;
- **bouger un peu** et regarder ce qui augmente et ce qui diminue.

:::exemple titre="Une fonction qui défait ce qu'elle fait"
On définit $f(x) = \dfrac{x + 1}{x - 1}$. Que vaut $f(f(f(f(2026))))$ ?

--- solution ---

1. **Comment y penser.** Quatre applications de suite : on espère que deux suffisent pour revenir au départ. On essaie un petit nombre.
2. $f(5) = \dfrac{6}{4} = \dfrac{3}{2}$, puis $f\left(\frac{3}{2}\right) = \dfrac{5/2}{1/2} = 5$. En deux pas, retour au départ.
3. Est-ce toujours vrai ? $\dfrac{x + 1}{x - 1} + 1 = \dfrac{2x}{x - 1}$ et $\dfrac{x + 1}{x - 1} - 1 = \dfrac{2}{x - 1}$. Leur quotient vaut $\dfrac{2x}{2} = x$. Oui, pour tout $x \neq 1$.
4. Quatre pas, c'est deux allers-retours : la réponse est $2026$.
:::

:::resume
- Une fonction donne une seule sortie par entrée. Pour une image, remplace $x$ partout, avec des parenthèses.
- Gain net de l'acheteur d'une option d'achat : $\max(S - K ; 0) - c$. Perte limitée à la prime, seuil en $K + c$. Option de vente : $\max(K - S ; 0) - c$, seuil en $K - c$. Le vendeur a l'opposé.
- Ensemble de définition : dénominateur non nul, nombre positif ou nul sous une racine, contraintes du réel.
- Une sortie peut avoir zéro, un ou plusieurs antécédents : résous $f(x) = k$ en entier.
- Extremum : « combien » est une hauteur, « où » est une abscisse. Croissante ne veut pas dire positive.
- $f(x) \geq g(x)$ : les $x$ où la courbe de $f$ est au-dessus de celle de $g$, ou au même niveau.
:::

:::references
- [openstax-college-algebra] couvre : les fonctions, leur ensemble de définition, leurs courbes, leurs variations et les fonctions définies par morceaux ; en anglais.
- [hull-options] couvre : les options d'achat et de vente, et leur gain à l'échéance ; en anglais.
:::
