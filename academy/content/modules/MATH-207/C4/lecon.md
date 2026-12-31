## Choisir une cuve {#S1}

:::presentation
Au lycée, l'intégrale est « l'aire sous la courbe ». Mais qu'est-ce qu'une aire, quand le bord est courbé ? La réponse de ce chapitre tient en une image : on coince la courbe entre des rectangles du dessus et des rectangles du dessous. Si les deux totaux se rejoignent, leur valeur commune est l'intégrale. S'ils gardent leur distance, il n'y a pas d'intégrale.
:::

:::objectifs
- Calculer une somme du dessus et une somme du dessous.
- Dire si une fonction est intégrable, avec un écart et un epsilon.
- Démontrer qu'une fonction continue sur un segment est intégrable.
- Démontrer le lien entre intégrale et dérivée, et s'en servir.
:::

## Au-dessus, en dessous {#S2}

:::definition id=def-sommes titre="Sommes du dessus et du dessous"
Soit $f$ une fonction bornée sur $[a\,;\,b]$, avec $a < b$. Un **découpage** est une liste finie de points $a = x_0 < x_1 < \dots < x_n = b$. Sur le morceau $[x_{i-1}\,;\,x_i]$, on note $m_i$ la borne inférieure de $f$ et $M_i$ sa borne supérieure.

La somme du dessous est $s = \sum m_i (x_i - x_{i-1})$. La somme du dessus est $S = \sum M_i (x_i - x_{i-1})$. On les appelle aussi sommes de Darboux.
:::

Si $f$ est continue, $m_i$ et $M_i$ sont la plus petite et la plus grande valeur du morceau. Si $f$ est croissante, ce sont les valeurs aux bouts gauche et droit.

:::exemple titre="La parabole, avec n morceaux"
On prend $f(x) = x^2$ sur $[0\,;\,1]$, coupé en $n$ morceaux égaux. Que valent les deux sommes ?

--- solution ---

1. **Largeur** : $\frac{1}{n}$. La fonction monte, donc $M_i = \left(\frac{i}{n}\right)^2$ et $m_i = \left(\frac{i-1}{n}\right)^2$.
2. **Formule admise** : $1^2 + 2^2 + \dots + n^2 = \frac{n(n+1)(2n+1)}{6}$.
3. **Dessus** : $S = \frac{(n+1)(2n+1)}{6n^2}$.
4. **Dessous** : $s = \frac{(n-1)(2n-1)}{6n^2}$.
5. **Avec dix morceaux** : $s = 0{,}285$ et $S = 0{,}385$. L'écart vaut $\frac{1}{n} = 0{,}1$.
6. **Limite** : les deux sommes tendent vers $\frac{1}{3}$.
:::

:::propriete id=prop-raff titre="Ajouter un point"
Quand on ajoute un point à un découpage, la somme du dessus baisse ou ne bouge pas. La somme du dessous monte ou ne bouge pas.
:::

:::demonstration de=prop-raff
On ajoute $c$ dans un morceau $[u\,;\,v]$, où la borne supérieure est $M$. Les autres morceaux ne changent pas.

Sur $[u\,;\,c]$ et sur $[c\,;\,v]$, les valeurs de $f$ sont aussi des valeurs prises sur $[u\,;\,v]$. Les deux nouvelles bornes supérieures $M'$ et $M''$ sont donc au plus $M$.

Les largeurs sont positives, donc $M'(c - u) + M''(v - c) \leq M(c - u) + M(v - c) = M(v - u)$. La somme du dessus n'a pas monté.

Pour le dessous, les deux nouvelles bornes inférieures sont au moins $m$, et le même calcul donne l'inégalité dans l'autre sens.
:::

:::point id=P1 type=nombre reponse="5"
$f$ est croissante sur $[0\,;\,2]$, avec $f(0) = 1$, $f(1) = 4$ et $f(2) = 6$. Quelle est la somme du dessous, avec des morceaux de largeur 1 ?
:::

## Quand les deux se rejoignent {#S3}

:::propriete id=prop-ordre titre="Le dessous ne dépasse pas le dessus"
Pour deux découpages quelconques $P$ et $Q$, la somme du dessous de $P$ est au plus la somme du dessus de $Q$.
:::

:::demonstration de=prop-ordre
Soit $R$ le découpage formé des points de $P$ et de $Q$. On passe de $P$ à $R$, et de $Q$ à $R$, en ajoutant des points un par un.

D'après la propriété précédente, $s(P) \leq s(R)$ et $S(R) \leq S(Q)$. Dans $R$, chaque $m_i$ est au plus $M_i$ et les largeurs sont positives, donc $s(R) \leq S(R)$.

En mettant bout à bout : $s(P) \leq s(R) \leq S(R) \leq S(Q)$.
:::

:::definition id=def-integ titre="Fonction intégrable"
Soit $f$ bornée sur $[a\,;\,b]$. On note $A$ la borne supérieure des sommes du dessous et $B$ la borne inférieure des sommes du dessus. D'après la propriété précédente, $A \leq B$. La fonction est **intégrable** si $A = B$. Cette valeur commune est l'intégrale, notée $\int_a^b f(x)\,\mathrm{d}x$.
:::

:::propriete id=prop-crit titre="Critère de l'écart"
Une fonction bornée $f$ est intégrable si et seulement si, pour tout $\varepsilon > 0$, il existe un découpage tel que $S - s \leq \varepsilon$.
:::

:::demonstration de=prop-crit
**Si le critère est vrai.** Soit $\varepsilon > 0$, et un découpage tel que $S - s \leq \varepsilon$. On a $s \leq A \leq B \leq S$, donc $0 \leq B - A \leq \varepsilon$. C'est vrai pour tout $\varepsilon > 0$, donc $B - A = 0$.

**Si la fonction est intégrable.** Soit $\varepsilon > 0$. Par définition des bornes, il existe $P$ avec $s(P) \geq A - \frac{\varepsilon}{2}$ et $Q$ avec $S(Q) \leq B + \frac{\varepsilon}{2}$. Soit $R$ le découpage qui réunit leurs points. Alors $S(R) - s(R) \leq S(Q) - s(P) \leq B - A + \varepsilon$. Or $A = B$, donc l'écart de $R$ est au plus $\varepsilon$.
:::

:::propriete id=prop-mono titre="Fonctions monotones"
Une fonction monotone sur $[a\,;\,b]$, c'est-à-dire croissante ou décroissante, est intégrable. Avec $n$ morceaux égaux, l'écart $S - s$ vaut la variation totale de $f$, sans son signe, multipliée par $\frac{b - a}{n}$.
:::

:::demonstration de=prop-mono
Supposons $f$ croissante. Elle est bornée, car ses valeurs sont entre $f(a)$ et $f(b)$. Sur chaque morceau, $M_i - m_i = f(x_i) - f(x_{i-1})$.

Toutes les largeurs valent $\frac{b - a}{n}$, donc $S - s = \frac{b - a}{n} \sum \left(f(x_i) - f(x_{i-1})\right)$. Dans cette somme, chaque terme du milieu s'annule avec le suivant. Il reste $f(b) - f(a)$.

L'écart $\frac{(b - a)(f(b) - f(a))}{n}$ tend vers 0 quand $n$ grandit : le critère s'applique. Si $f$ est décroissante, on échange les deux bouts de chaque morceau.
:::

:::attention
**Bornée** est nécessaire à la définition. Prends $f(x) = \frac{1}{x}$ sur $]0\,;\,1]$ et $f(0) = 0$ : sur le premier morceau, il n'y a pas de borne supérieure finie.

**Bornée** ne suffit pas. La fonction qui vaut 1 sur les rationnels et 0 ailleurs donne $s = 0$ et $S = 1$ sur $[0\,;\,1]$, pour tout découpage.
:::

:::point id=P2 type=nombre reponse="0.24"
$f$ est croissante et monte de 6 en tout, sur un segment de longueur 2, coupé en 50 morceaux égaux. Quel est l'écart entre les deux sommes ?
:::

## Continue, donc intégrable {#S4}

:::propriete id=prop-continue titre="Continuité et intégrabilité"
Une fonction continue sur un segment $[a\,;\,b]$ est intégrable sur ce segment.
:::

Essai avec des nombres : $f(x) = x^2$ sur $[0\,;\,3]$, pour un écart d'au plus 0,9. La pente est au plus 6. On permet $0{,}9 \div 3 = 0{,}3$ de hauteur par morceau, donc une largeur de $0{,}3 \div 6 = 0{,}05$, soit 60 morceaux. La preuve fait ce chemin sans les nombres.

:::demonstration de=prop-continue
Une fonction continue sur un segment est bornée : les sommes existent.

1. Soit $\varepsilon > 0$. On pose $\varepsilon' = \frac{\varepsilon}{b - a}$, qui est positif.
2. Sur un segment, $f$ est **uniformément** continue. Il existe donc $\delta > 0$ tel que deux points distants de moins de $\delta$ ont des images distantes d'au plus $\varepsilon'$. Le même $\delta$ sert partout.
3. On découpe $[a\,;\,b]$ en morceaux de largeur inférieure à $\delta$.
4. Sur chaque morceau, $f$ atteint son maximum $M_i$ et son minimum $m_i$. Les deux points où elle les atteint sont distants de moins de $\delta$, donc $M_i - m_i \leq \varepsilon'$.
5. On additionne : $S - s = \sum (M_i - m_i)(x_i - x_{i-1}) \leq \varepsilon' \sum (x_i - x_{i-1}) = \varepsilon'(b - a) = \varepsilon$.

Le critère de l'écart est vérifié, donc $f$ est intégrable.
:::

:::attention
**Le segment fermé** compte. La fonction $\frac{1}{x}$ est continue sur $]0\,;\,1]$, mais aucun $\delta$ ne sert partout, et elle n'est pas bornée.

**La continuité** ne peut pas être retirée sans rien mettre à la place : la fonction qui vaut 1 sur les rationnels et 0 ailleurs n'est pas intégrable.

**La réciproque est fausse.** Une fonction qui vaut 0 puis 1 a un saut, et elle est intégrable : le saut tient dans un morceau aussi étroit que l'on veut.
:::

:::methode titre="Trouver un nombre de morceaux suffisant"
1. Trouve un nombre $c$ qui majore la pente, sans son signe.
2. Divise l'écart visé par la longueur du segment : c'est l'écart de hauteur permis.
3. Divise cette hauteur par $c$ : c'est la largeur des morceaux.
4. Divise la longueur du segment par cette largeur, puis arrondis à l'entier supérieur.
:::

:::point id=P3 type=nombre reponse="0.2"
On veut un écart total de 0,6 sur un segment de longueur 3. Quel écart de hauteur, le même sur chaque morceau, donne ce total ?
:::

## L'aire qui avance {#S5}

On admet la relation de Chasles : si $f$ est intégrable sur un segment, elle l'est sur chaque segment plus petit, et les aires de deux morceaux voisins s'ajoutent.

:::propriete id=prop-fond titre="Théorème fondamental, première partie"
Soit $f$ intégrable sur $[a\,;\,b]$, et $F(x) = \int_a^x f(t)\,\mathrm{d}t$. Si $f$ est continue en un point $c$ de $[a\,;\,b]$, alors $F$ est dérivable en $c$ et $F'(c) = f(c)$. Au bord, il s'agit de la dérivée d'un seul côté.
:::

Essai avec des nombres : $f(t) = t^2$ et $c = 2$. L'aire entre 2 et 2,1 est entre $0{,}1 \times 4$ et $0{,}1 \times 4{,}41$. Le quotient $\frac{F(2{,}1) - F(2)}{0{,}1}$ est donc entre 4 et 4,41.

:::demonstration de=prop-fond
Soit $\varepsilon > 0$. La continuité en $c$ donne $\delta > 0$ tel que, pour tout $t$ du segment à une distance de $c$ inférieure à $\delta$, on a $f(c) - \varepsilon \leq f(t) \leq f(c) + \varepsilon$.

Prenons $0 < h < \delta$, avec $c + h$ dans le segment. Par Chasles, $F(c + h) - F(c)$ est l'intégrale de $f$ sur $[c\,;\,c + h]$. Avec un seul morceau, la somme du dessous est au moins $h(f(c) - \varepsilon)$ et la somme du dessus au plus $h(f(c) + \varepsilon)$. L'intégrale est entre les deux.

On divise par $h > 0$ : $f(c) - \varepsilon \leq \frac{F(c + h) - F(c)}{h} \leq f(c) + \varepsilon$.

Pour $-\delta < h < 0$, on fait le même calcul sur $[c + h\,;\,c]$, de largeur $-h$. L'aire $F(c) - F(c + h)$, divisée par $-h$, donne le même quotient et le même encadrement.

Le quotient est donc à une distance d'au plus $\varepsilon$ de $f(c)$ dès que $h$ est assez proche de 0. C'est la définition de $F'(c) = f(c)$.
:::

:::propriete id=prop-calcul titre="Théorème fondamental, seconde partie"
Soit $f$ continue sur $[a\,;\,b]$, et $G$ une primitive de $f$ : une fonction dérivable sur $[a\,;\,b]$ telle que $G' = f$. Alors $\int_a^b f(x)\,\mathrm{d}x = G(b) - G(a)$.
:::

:::demonstration de=prop-calcul
$f$ est continue sur le segment, donc elle est intégrable et $F$ existe. D'après la première partie, $F' = f$ en tout point. Donc $(G - F)' = f - f = 0$.

Une fonction dérivable sur un segment, de dérivée nulle, y est constante : c'est une conséquence des accroissements finis. Donc $G(b) - F(b) = G(a) - F(a)$, c'est-à-dire $G(b) - G(a) = F(b) - F(a)$.

Or $F(a) = 0$, car l'aire est prise sur un segment réduit à un point, et $F(b)$ est l'intégrale cherchée.
:::

:::attention
Sans la continuité de $f$ en $c$, la dérivée peut manquer. Sur $[0\,;\,2]$, si $f$ vaut 0 avant 1 et 1 à partir de 1, alors $F$ vaut 0 jusqu'à 1, puis $x - 1$. Elle est continue, mais elle a un angle en 1.
:::

:::point id=P4 type=nombre reponse="10"
Que vaut l'intégrale de $2x + 3$ entre 0 et 2 ?
:::

## Comme en entretien {#S6}

:::exemple titre="La cuve, avec deux finesses de relevés"
Exemple inventé. Un débit ne fait que baisser, de 50 à 15 litres par heure, en trois heures. Quelle garantie donnent des relevés chaque heure, puis chaque demi-heure ?

--- solution ---

1. **Chaque heure** : 50, 40, 25, 15. Dessus : $50 + 40 + 25 = 115$ L. Dessous : $40 + 25 + 15 = 80$ L.
2. **Chaque demi-heure** : 50, 46, 40, 32, 25, 19, 15. Dessus : $0{,}5 \times 212 = 106$ L. Dessous : $0{,}5 \times 177 = 88{,}5$ L.
3. **Écarts** : 35 L, puis 17,5 L. C'est la baisse totale, 35, fois la largeur d'un morceau.
4. **Décision** : avec les relevés serrés, une cuve de 110 L suffit à coup sûr. Avec les relevés horaires, on ne pouvait pas le garantir.
5. **Limite** : tout repose sur l'hypothèse que le débit ne remonte pas entre deux relevés.
:::

Devant une question sur l'intégrabilité, raisonne dans cet ordre. La fonction est-elle bornée ? Est-elle continue, ou monotone ? Sinon, peut-on enfermer ses points difficiles dans des morceaux de largeur totale très petite ?

**Ton tour.** Écris de mémoire la preuve « continue, donc intégrable ». À côté de chaque ligne, note l'hypothèse qu'elle utilise. Laquelle disparaît si tu ouvres le segment ?

## Récapitulatif {#S7}

:::resume
- Dessus : la borne supérieure sur chaque morceau, fois la largeur. Dessous : la borne inférieure.
- Ajouter un point resserre les deux.
- Intégrable : pour tout epsilon, un découpage a un écart d'au plus epsilon.
- Continue sur un segment, donc intégrable. La réciproque est fausse.
- Là où la fonction est continue, dériver l'aire redonne la hauteur.
- Primitive connue : l'intégrale est une différence.
:::

:::references
- [exo7-analyse] couvre : les fonctions continues, la dérivée, les accroissements finis et les intégrales ; en français.
- [mit-18-100a] couvre : la continuité, la dérivation et l'intégrale de Riemann, dans un cours complet d'analyse réelle ; en anglais.
:::
