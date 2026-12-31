## Le contenu d'une poche {#S1}

:::presentation
Ce chapitre construit l'intégrale de Lebesgue en trois temps : les fonctions étagées, les fonctions positives, puis les fonctions de signe quelconque. Il montre qu'une somme, une aire et une espérance sont trois cas du même objet, et se termine par une inégalité qui sert partout.
:::

:::objectifs
- Intégrer une fonction étagée.
- Définir l'intégrale d'une fonction positive, et reconnaître qu'elle est infinie.
- Intégrer une fonction de signe quelconque, et dire quand c'est permis.
- Énoncer et démontrer l'inégalité de Markov.
:::

:::attention
Dans une lettre à Paul Montel, Lebesgue compare les deux intégrales à une somme à payer. On peut sortir pièces et billets dans l'ordre où ils viennent : c'est la méthode de Riemann. On peut aussi les trier par valeur, puis compter chaque tas : c'est la sienne.
:::

## Trier avant de compter {#S2}

:::definition id=def-etagee titre="Fonction étagée et son intégrale"
Une fonction est **étagée** si elle est mesurable et ne prend qu'un nombre fini de valeurs, $v_1, \dots, v_n$, respectivement sur les ensembles $A_1, \dots, A_n$. Si ces valeurs sont positives, son **intégrale** est $v_1\, m(A_1) + \dots + v_n\, m(A_n)$.
:::

:::propriete id=prop-lineaire titre="Additionner deux étagées"
L'intégrale d'une somme de fonctions étagées est la somme de leurs intégrales, même si leurs marches se chevauchent.
:::

:::demonstration de=prop-lineaire
On découpe l'espace en morceaux assez petits pour que les deux fonctions soient constantes sur chacun. Sur un tel morceau $C$, la première vaut $v$ et la seconde $w$ : la somme vaut $v + w$, et contribue pour $(v + w)\, m(C) = v\, m(C) + w\, m(C)$. En regroupant tous les morceaux, et puisque la mesure additionne les morceaux séparés, on retrouve les deux intégrales.
:::

:::exemple titre="La fonction D"
Quelle est l'intégrale, sur $[0 ; 1]$, de la fonction qui vaut 1 aux rationnels et 0 ailleurs ?

--- solution ---

Les rationnels ont une mesure nulle. Les irrationnels ont une mesure de 1. L'intégrale vaut $1 \times 0 + 0 \times 1 = 0$.
:::

:::point id=P1 type=nombre reponse="3.6"
Une fonction vaut 5 sur une partie de longueur 0,4, et 1 sur le reste d'un segment de longueur 2. Quelle est son intégrale ?
:::

## Monter par en dessous {#S3}

:::definition id=def-positive titre="Intégrale d'une fonction positive"
Soit $f$ mesurable et positive. Son **intégrale** est le plus petit majorant des intégrales de toutes les fonctions étagées positives placées sous $f$. C'est un nombre positif, ou l'infini.
:::

:::exemple titre="Une fonction non bornée"
Que vaut l'intégrale de $\frac{1}{\sqrt x}$ sur $]0 ; 1]$ ?

--- solution ---

On coupe la fonction à la hauteur $M$, avec $M \ge 1$. Elle dépasse $M$ quand $x < \frac{1}{M^2}$. L'aire sous la fonction coupée vaut $M \times \frac{1}{M^2} + 2 - \frac{2}{M} = 2 - \frac{1}{M}$. Elle tend vers 2 quand $M$ grandit. L'intégrale vaut 2.
:::

:::propriete id=prop-etages titre="Compter par étages"
Si $f$ ne prend que des valeurs entières positives, son intégrale est la somme des mesures des ensembles où $f$ atteint au moins 1, au moins 2, au moins 3, et ainsi de suite.
:::

:::demonstration de=prop-etages
Un point où $f$ vaut 3 appartient à trois de ces ensembles : « au moins 1 », « au moins 2 », « au moins 3 ». Il est donc compté trois fois, ce qui est exactement la valeur de $f$. Si $f$ prend une infinité de valeurs, on passe à la limite par en dessous : le chapitre 4 dira pourquoi c'est permis.
:::

:::python
```python
def etages(L):
    total = 0
    for k in range(1, max(L) + 1):
        for x in L:
            if x >= k:
                total += 1
    return total

L = [2, 0, 3, 7]
print(etages(L), sum(L))
```
```sortie
12 12
```
:::

:::point id=P2 type=nombre reponse="1.1"
Une fonction à valeurs entières atteint au moins 1 sur une longueur de 0,8, au moins 2 sur une longueur de 0,3, et n'atteint pas 3. Quelle est son intégrale ?
:::

## Les gains et les pertes {#S4}

:::definition id=def-integrable titre="Fonction intégrable"
Pour $f$ mesurable, on pose $f^+ = f$ là où $f$ est positive, et 0 ailleurs ; $f^- = -f$ là où $f$ est négative, et 0 ailleurs. Alors $f = f^+ - f^-$ et $|f| = f^+ + f^-$. La fonction $f$ est **intégrable** si l'intégrale de $|f|$ est finie. Son intégrale est celle de $f^+$ moins celle de $f^-$.
:::

:::propriete id=prop-triangle titre="Valeur absolue"
Si $f$ est intégrable, la valeur absolue de son intégrale est au plus l'intégrale de $|f|$.
:::

:::demonstration de=prop-triangle
Notons $p$ l'intégrale de $f^+$ et $n$ celle de $f^-$, deux nombres positifs. L'intégrale de $f$ vaut $p - n$, celle de $|f|$ vaut $p + n$. Or $p - n \le p + n$ et $n - p \le p + n$.
:::

:::attention
La somme $1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \dots$ tend vers $\ln 2$, environ 0,693. En prenant deux termes positifs, puis un négatif, elle tend vers $\frac{3}{2} \ln 2$, environ 1,04. La fonction correspondante n'est pas intégrable : ses gains et ses pertes sont tous deux infinis.
:::

:::point id=P3 type=nombre reponse="-1"
Une fonction vaut 6 sur une longueur de 0,5 et $-2$ sur une longueur de 2. Quelle est son intégrale ?
:::

## Une intégrale pour tout {#S5}

:::definition id=def-esperance titre="Espérance"
L'**espérance** d'une variable aléatoire $X$ est son intégrale par rapport à la probabilité. Avec la mesure qui **compte** les éléments, l'intégrale d'une fonction sur les entiers est la **somme** de ses valeurs.
:::

:::propriete id=prop-markov titre="Inégalité de Markov"
Si $X$ est positive, de moyenne $m$, alors pour tout $a > 0$ la probabilité que $X$ atteigne $a$ est au plus $\frac{m}{a}$.
:::

:::demonstration de=prop-markov
Soit $g$ la fonction étagée qui vaut $a$ quand $X \ge a$, et 0 sinon. Comme $X$ est positive, $g \le X$ partout. L'intégrale de $g$ est donc au plus celle de $X$. Or l'intégrale de $g$ vaut $a$ multiplié par la probabilité que $X \ge a$. On divise par $a$.
:::

:::propriete id=prop-nulle titre="Intégrale nulle"
Si $f$ est positive et d'intégrale nulle, alors $f$ est nulle presque partout.
:::

:::demonstration de=prop-nulle
Pour chaque entier $n \ge 1$, le raisonnement de Markov montre que l'ensemble où $f \ge \frac{1}{n}$ a une mesure au plus égale à $n \times 0 = 0$. L'ensemble où $f$ est strictement positive est la réunion de ces ensembles, que l'on peut numéroter. Sa mesure est au plus une somme de zéros.
:::

:::point id=P4 type=nombre reponse="0.25"
Une quantité positive vaut 3 en moyenne. Quelle est, au plus, la probabilité qu'elle atteigne 12 ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« Une attente qui n'est ni discrète ni continue »"
On te demande : « Trois fois sur dix, un client passe tout de suite. Sinon, il attend un temps réparti également entre 0 et 10 minutes. Comment calculez-vous l'attente moyenne ? »

--- solution ---

« Cette loi n'a pas de densité, car le point 0 pèse 0,3. Ce n'est pas non plus une liste de valeurs. Mais c'est une mesure, et l'espérance est l'intégrale pour cette mesure. Je sépare les deux morceaux : $0{,}3 \times 0 + 0{,}7 \times 5 = 3{,}5$ minutes. »
:::

## Récapitulatif {#S7}

:::resume
- Étagée : valeur fois mesure, puis somme.
- Positive : le plafond des étagées placées dessous.
- Signe quelconque : gains moins pertes, si $|f|$ a une intégrale finie.
- L'espérance est une intégrale.
- Markov : au plus la moyenne sur le seuil.
:::

:::references
- [mit-18-125] couvre : la construction de l'intégrale, séances 2 et 3.
- [strick-lebesgue] couvre : l'image des pièces triées, dans la lettre à Paul Montel.
- [mit-18-102] couvre : la même construction, dans un cours d'analyse fonctionnelle.
:::
