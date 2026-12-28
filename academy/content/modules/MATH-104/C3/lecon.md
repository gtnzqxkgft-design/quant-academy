## Le compteur qui monte {#S1}

:::presentation
Jusqu'ici, il fallait découper une aire en rectangles, additionner, puis passer à la limite. C'était long, et chaque fonction demandait une idée nouvelle. Dans ce chapitre, tout ce travail tient en deux lignes : on trouve une primitive, on la calcule à deux endroits, on soustrait. La raison est surprenante, et elle se prouve : additionner et dériver sont deux opérations inverses. En chemin, tu sauras quand arrêter un projet pour que son total soit le plus grand possible.
:::

:::objectifs
- Lire un cumul : quand un total monte, quand il baisse, quand il est au plus haut.
- Dériver un cumul sans le calculer, et prouver pourquoi cela marche.
- Calculer une intégrale avec une primitive, et contrôler le résultat.
- Passer d'une vitesse à une variation, puis au niveau final.
- Calculer l'aire entre deux courbes, et dériver quand la borne bouge.
:::

Le jeu en ligne, la cuve, la fusée d'essai, le four, le portefeuille et le placement sont des exemples fictifs.

Au temps $t$, en semaines depuis le lancement, un jeu en ligne rapporte $f(t) = 24 + 10t - t^2$ milliers d'euros (k€) par semaine. Le résultat monte jusqu'à $t = 5$, puis baisse, et devient négatif après $t = 12$ : les serveurs coûtent plus que les joueurs ne rapportent. Pour savoir ce qu'on a gagné **en tout**, il faut suivre une autre fonction.

:::definition id=def-cumul titre="Le cumul"
Soit $f$ une fonction continue sur un intervalle, et $a$ un point de cet intervalle. Le **cumul** de $f$ depuis $a$ est la fonction $A(x) = \int_a^x f(t)\,\mathrm{d}t$. La borne $a$ est fixe, le bout $x$ avance. $A(a) = 0$. La lettre $t$ parcourt l'intervalle ; elle disparaît du résultat.
:::

On évite d'écrire la même lettre au bout et à l'intérieur : $x$ dit où l'on s'arrête, $t$ passe par tous les instants d'avant. Des k€ par semaine, multipliés par des semaines, donnent des k€ : c'est l'unité du cumul.

Le signe de $f$ décide du sens du cumul : $f$ positive, il monte ; $f$ négative, il baisse. La taille de $f$ décide de sa vitesse. Le total du jeu monte le plus vite à $t = 5$, et il est au plus haut à $t = 12$. Entre les deux, le résultat baisse et le total monte encore.

:::exemple titre="Un cumul qu'on lit sur un triangle"
Donne $A(x) = \int_0^x 2t\,\mathrm{d}t$, pour $x \geq 0$.

--- solution ---

1. Sous la droite de hauteur $2t$, entre $0$ et $x$, il y a un triangle de base $x$ et de hauteur $2x$.
2. Son aire est $\dfrac{x \times 2x}{2} = x^2$. Donc $A(x) = x^2$.
3. La dérivée de $x^2$ est $2x$ : la hauteur de la droite au bout. Est-ce un hasard ?
:::

:::point id=P1 type=expression variables=x reponse="3x - 3"
On pose $A(x) = \int_1^x 3\,\mathrm{d}t$, pour $x \geq 1$. Donne $A(x)$ en fonction de `x`.
:::

## Sa vitesse, c'est la courbe {#S2}

À $t = 4$, le jeu rapporte $48$ k€ par semaine. Pendant le dixième de semaine qui suit, il gagne environ $48 \times 0{,}1 = 4{,}8$ k€. Le total monte donc à la vitesse de $48$ k€ par semaine. Cette phrase a l'air évidente ; c'est pourtant le théorème le plus utile de tout le module.

:::propriete id=prop-tfa titre="Théorème fondamental, première moitié"
Si $f$ est **continue** sur un intervalle contenant $a$, le cumul $A(x) = \int_a^x f(t)\,\mathrm{d}t$ est dérivable sur cet intervalle, et $A'(x) = f(x)$.
:::

:::demonstration de=prop-tfa
**Idée.** Le gain entre $x$ et $x + h$ est une tranche presque rectangulaire : largeur $h$, hauteur proche de $f(x)$.

1. On prend $h > 0$. D'après la relation de Chasles, $A(x + h) - A(x) = \int_x^{x+h} f(t)\,\mathrm{d}t$.
2. Soient $m$ et $M$ la plus petite et la plus grande valeur de $f$ entre $x$ et $x + h$ ; elles existent, car $f$ est continue. L'inégalité de la moyenne donne $m\,h \leq A(x + h) - A(x) \leq M\,h$.
3. On divise par $h > 0$ : $m \leq \dfrac{A(x + h) - A(x)}{h} \leq M$.
4. Quand $h$ tend vers $0$, $m$ et $M$ sont pris de plus en plus près de $x$. Comme $f$ est continue en $x$, ils tendent tous deux vers $f(x)$.
5. D'après le théorème des gendarmes, le quotient tend vers $f(x)$. Pour $h < 0$, la tranche va de $x + h$ à $x$ : on divise deux quantités négatives, et l'encadrement est le même.
:::

La continuité ne sert qu'à l'étape 4, mais elle est indispensable. Si $f$ saute de $2$ à $5$ en $3$, le cumul ne saute pas : il change brusquement de pente. Sa courbe fait une pointe en $3$, sans dérivée.

:::exemple titre="Dériver sans calculer"
On pose $A(x) = \int_1^x \sqrt{t^2 + 9}\,\mathrm{d}t$. Combien vaut $A'(4)$ ?

--- solution ---

1. $\sqrt{t^2 + 9}$ est continue partout : le théorème s'applique.
2. $A'(x) = \sqrt{x^2 + 9}$. La borne $1$ ne joue aucun rôle : elle décale le cumul sans changer sa vitesse.
3. $A'(4) = \sqrt{25} = 5$.
:::

Le théorème répond aussi à une question restée ouverte. $e^{x^2}$ n'a pas de primitive qui s'écrive avec les fonctions habituelles. Elle en a pourtant une : $\int_0^x e^{t^2}\,\mathrm{d}t$. **Toute fonction continue sur un intervalle a une primitive** : son cumul. La courbe en cloche des probabilités est dans ce cas ; ses aires se calculent à la machine et se lisent dans des tables.

:::point id=P2 type=expression variables=x reponse="x/(x^2+1)"
On pose $A(x) = \int_5^x \dfrac{t}{t^2 + 1}\,\mathrm{d}t$. Donne $A'(x)$ en fonction de `x`.
:::

## Deux hauteurs suffisent {#S3}

Le cumul de $t^2$ depuis $0$ a pour dérivée $x^2$ et vaut $0$ en $0$. Une seule fonction fait cela : $\dfrac{x^3}{3}$. Donc $\int_0^3 t^2\,\mathrm{d}t = 9$, sans un seul rectangle.

:::propriete id=prop-calcul titre="Théorème fondamental, seconde moitié"
Si $f$ est continue sur $[a\,;b]$ et si $F$ est **une** primitive de $f$ sur cet intervalle, alors
$$\int_a^b f(x)\,\mathrm{d}x = F(b) - F(a).$$
On note cette différence $\big[F(x)\big]_a^b$.
:::

:::demonstration de=prop-calcul
**Idée.** Le cumul et $F$ sont deux primitives de la même fonction : elles ne diffèrent que d'une constante.

1. On pose $A(x) = \int_a^x f(t)\,\mathrm{d}t$. Par la première moitié, $A' = f$. Donc $(A - F)' = f - f = 0$ sur $[a\,;b]$.
2. Une fonction de dérivée nulle sur un intervalle est constante : $A(x) - F(x) = C$ pour tout $x$ de $[a\,;b]$.
3. En $x = a$, $A(a) = 0$, donc $C = -F(a)$.
4. En $x = b$, $A(b) = F(b) + C = F(b) - F(a)$.
:::

:::exemple titre="Un calcul complet"
Calcule $\int_1^3 \left(2x + \dfrac{6}{x^2}\right)\mathrm{d}x$.

--- solution ---

1. La fonction est continue sur $[1\,;3]$ : $0$ n'est pas dans l'intervalle.
2. Une primitive est $x^2 - \dfrac{6}{x}$.
3. En $3$ : $9 - 2 = 7$. En $1$ : $1 - 6 = -5$.
4. $7 - (-5) = 12$.
5. Contrôle : sur $[1\,;3]$, la fonction reste entre $5$ et $8$. Sur une largeur de $2$, l'aire est donc entre $10$ et $16$.
:::

La constante de la primitive ne compte pas : elle s'ajoute en haut, elle se retire en bas.

:::attention
Le théorème demande une fonction continue **d'une borne à l'autre**. Écrire $\int_{-1}^{1} \dfrac{1}{x^2}\,\mathrm{d}x = \left[-\dfrac{1}{x}\right]_{-1}^{1} = -2$ est faux : $\dfrac{1}{x^2}$ n'existe pas en $0$. Le signe donnait l'alerte, puisque la fonction est positive.
:::

Pour le jeu, une primitive de $24 + 10t - t^2$ est $24t + 5t^2 - \dfrac{t^3}{3}$. Coupé à $t = 5$, il aurait gagné environ $203{,}33$ k€ ; à $t = 12$, il a gagné $432$ k€. La différence, $228{,}67$ k€, a été gagnée pendant que le résultat baissait.

:::python
```python
def F(t):
    a = 24*t + 5*t**2
    return a - t**3/3

somme = 0
for k in range(5, 12):
    hausse = F(k + 1) - F(k)
    somme = somme + hausse
print(round(somme, 2))
print(round(F(12) - F(5), 2))
```
```sortie
228.67
228.67
```
:::

Additionner sept hausses revient à soustraire deux hauteurs : chaque hauteur intermédiaire est ajoutée une fois, retirée une fois.

:::propriete id=prop-variation titre="L'intégrale d'une vitesse est une variation"
Si $F'$ est continue sur $[a\,;b]$, alors $F(b) = F(a) + \int_a^b F'(t)\,\mathrm{d}t$. **Niveau final = départ + variation.**
:::

L'intégrale seule ne donne pas le niveau. Une fusée d'essai vole à $60$ m/s quand un moteur lui donne une accélération de $4 + 2t$ m/s² pendant $10$ s. $\int_0^{10} (4 + 2t)\,\mathrm{d}t = 140$ : elle a gagné $140$ m/s et vole à $200$ m/s.

:::finance sans_donnees="exemple fictif : un portefeuille de 80 millions d'euros, résultats de la semaine et versement"
Un portefeuille passe de $80$ à $83{,}3$ millions d'euros (M€) en une semaine, alors que ses résultats quotidiens totalisent $0{,}3$ M€. Départ plus variation devrait donner $80{,}3$ : les $3$ M€ manquants viennent d'ailleurs, ici d'un versement. Avant de féliciter ou d'accuser, on sépare ce qui a été gagné de ce qui a été apporté.
:::

Le théorème redonne aussi un résultat connu. Si $f'$ est continue et positive ou nulle sur $[a\,;b]$, alors $f(b) - f(a) = \int_a^b f'(t)\,\mathrm{d}t \geq 0$ : $f$ ne descend pas. C'est un autre chemin que celui des accroissements finis ; il demande un peu plus, la continuité de $f'$.

:::point id=P3 type=nombre reponse="220" unite="°C"
Exemple fictif. Un four est à $20$ °C. Sa température monte à la vitesse de $30 - 2t$ degrés par minute, $t$ minutes après l'allumage. Quelle est sa température au bout de $10$ minutes, en °C ?
:::

## Entre deux courbes, et des bornes qui bougent {#S4}

Ton jeu rapporte $3t$ k€ par semaine, celui du concurrent $t^2$. Jusqu'à $t = 3$, tu gagnes plus que lui à chaque instant. Ton avance est l'aire entre les deux courbes, et elle est maximale à $t = 3$, à l'instant même où les deux jeux rapportent autant.

:::definition id=def-aire-entre titre="Aire entre deux courbes"
Si $f$ et $g$ sont continues et si $g \geq f$ sur $[a\,;b]$, l'aire entre leurs courbes est $\int_a^b \big(g(x) - f(x)\big)\,\mathrm{d}x$ : **haut moins bas**. La position de l'axe n'intervient pas. Quand les courbes se croisent, on coupe à chaque croisement.
:::

:::exemple titre="Une droite et une parabole"
Quelle est l'aire enfermée entre $y = x + 2$ et $y = x^2$ ?

--- solution ---

1. Croisements : $x^2 = x + 2$ donne $x = -1$ et $x = 2$.
2. En $x = 0$, la droite est à $2$ et la parabole à $0$ : la droite est en haut.
3. Une primitive de $x + 2 - x^2$ est $\dfrac{x^2}{2} + 2x - \dfrac{x^3}{3}$. En $2$ : $\dfrac{10}{3}$. En $-1$ : $-\dfrac{7}{6}$.
4. $\dfrac{10}{3} + \dfrac{7}{6} = \dfrac{27}{6} = \dfrac{9}{2}$.
:::

:::attention
Entre $x$ et $x^3$, sur $[-1\,;1]$, l'intégrale de la différence est nulle : à gauche de $0$, c'est $x^3$ qui est en haut. L'aire totale vaut $\dfrac{1}{4} + \dfrac{1}{4} = \dfrac{1}{2}$.
:::

Dernière situation : le bout de l'intervalle n'est plus $x$, mais une fonction de $x$.

:::propriete id=prop-borne titre="Dériver quand la borne bouge"
Si $f$ est continue et $u$ dérivable, $B(x) = \int_a^{u(x)} f(t)\,\mathrm{d}t$ a pour dérivée $B'(x) = f\big(u(x)\big) \times u'(x)$ : **hauteur au bout, fois vitesse du bout**.
:::

:::demonstration de=prop-borne
**Idée.** $B$ est un cumul dans lequel on a remplacé le bout.

1. On pose $A(x) = \int_a^x f(t)\,\mathrm{d}t$. Alors $B(x) = A\big(u(x)\big)$ : c'est une composée.
2. $A' = f$ par le théorème, et $u$ est dérivable.
3. La règle de la composée donne $B'(x) = A'\big(u(x)\big) \times u'(x) = f\big(u(x)\big) \times u'(x)$.
:::

Pour $B(x) = \int_0^{x^3} \sqrt{1 + t^2}\,\mathrm{d}t$ : le bout est $x^3$, sa vitesse est $3x^2$, la hauteur au bout est $\sqrt{1 + x^6}$. Donc $B'(x) = 3x^2 \sqrt{1 + x^6}$, sans connaître $B$.

Quand c'est la borne du **bas** qui bouge, un signe apparaît. Ce qu'il reste à gagner avec le jeu, $R(x) = \int_x^{12} f(t)\,\mathrm{d}t$, vaut $-\int_{12}^x f(t)\,\mathrm{d}t$. Donc $R'(x) = -f(x)$ : ce qui reste diminue exactement de ce qui rentre.

:::point id=P4 type=expression variables=x reponse="2x*exp(x^2)"
On pose $B(x) = \int_0^{x^2} e^t\,\mathrm{d}t$. Donne $B'(x)$ en fonction de `x`. L'exponentielle se tape `exp(…)`.
:::

## Comme un quant {#S5}

**Ne calcule que ce qu'on te demande.** Pour trouver un maximum de $\int_0^x (t^2 - 5t + 6)\,e^t\,\mathrm{d}t$, on n'a pas besoin de cette intégrale : sa dérivée est sous les yeux, et son signe suffit.

**Reconnais un taux d'accroissement.** $\dfrac{1}{x}\int_0^x e^{-t^2}\,\mathrm{d}t$ a la forme $\dfrac{A(x) - A(0)}{x - 0}$. Sa limite en $0$ est donc $A'(0)$, la hauteur de la courbe en $0$.

**Dérive une égalité.** Si $\int_a^x f(t)\,\mathrm{d}t = x^2 - 9$ pour tout $x$, dériver donne $f$, et choisir $x = a$ donne $a$. La même idée ouvre $f(x) = 5 + \int_0^x 0{,}04\,f(t)\,\mathrm{d}t$ : l'inconnue sort de l'intégrale, et l'on reconnaît une exponentielle.

**Cherche les rectangles dans une somme.** $\dfrac{1}{n+1} + \dots + \dfrac{1}{2n}$ est une somme à droite pour $\dfrac{1}{x}$ entre $1$ et $2$. Le théorème donne la limite, qu'aucune addition ne donnerait exactement.

:::resume
- Cumul : $A(x) = \int_a^x f(t)\,\mathrm{d}t$. Il monte là où $f > 0$, il est au plus haut quand $f$ passe du positif au négatif.
- Première moitié : si $f$ est continue, $A' = f$. Toute fonction continue a donc une primitive.
- Seconde moitié : $\int_a^b f(x)\,\mathrm{d}x = \big[F(x)\big]_a^b = F(b) - F(a)$, si $f$ est continue d'une borne à l'autre.
- Niveau final = départ + intégrale de la vitesse.
- Aire entre deux courbes : haut moins bas, en coupant à chaque croisement.
- Borne qui bouge : hauteur au bout, fois vitesse du bout. Borne du bas : signe moins.
:::

:::references
- [mit-18-01] couvre : les deux moitiés du théorème fondamental, aires entre deux courbes, bornes variables, en vidéo ; en anglais.
- [exo7-analyse] couvre : primitive d'une fonction continue, calcul d'intégrales et preuve du théorème ; en français.
:::
