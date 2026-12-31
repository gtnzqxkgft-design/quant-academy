## Un débit nul, un litre dehors {#S1}

:::presentation
Une pompe débite de plus en plus fort, de moins en moins longtemps. À chaque instant fixé, son débit finit par être nul, et pourtant un litre sort à chaque réglage. Dire qu'une suite de fonctions « tend vers » une fonction peut donc avoir deux sens. Le premier regarde un point à la fois. Le second regarde le pire point de chaque rang, et c'est lui qui permet de garder la continuité et d'échanger limite et intégrale.
:::

:::objectifs
- Trouver la limite simple d'une suite de fonctions, et voir si elle perd la continuité.
- Calculer ou majorer le plus grand écart, et dire si la convergence est uniforme.
- Démontrer qu'une limite uniforme de fonctions continues est continue.
- Échanger une limite et une intégrale quand c'est permis, et donner un cas où cela échoue.
:::

## Point par point {#S2}

:::definition id=def-simple titre="Convergence simple"
Les fonctions $f_n$ convergent simplement vers $f$ sur un intervalle $I$ si, pour chaque $x$ de $I$, la suite de nombres $f_n(x)$ tend vers $f(x)$. Autrement dit : pour chaque $x$ et chaque $\varepsilon > 0$, il existe un rang $N$ tel que $\lvert f_n(x) - f(x) \rvert < \varepsilon$ dès que $n \ge N$. Le rang $N$ peut dépendre de $\varepsilon$ et de $x$.
:::

:::exemple titre="Les puissances sur le segment de 0 à 1"
Quelle est la limite simple de $f_n(x) = x^n$ sur $[0 ; 1]$ ?

--- solution ---

1. **Si $0 \le x < 1$** : $x^n$ tend vers 0, comme toute suite géométrique de raison comprise entre 0 et 1, 1 exclu.
2. **Si $x = 1$** : $1^n = 1$ à tous les rangs, donc la limite vaut 1.
3. **Bilan** : la limite vaut 0 sur $[0 ; 1[$ et 1 en 1. Chaque $f_n$ est continue, la limite ne l'est pas.
4. **Le rang dépend du point** : pour passer sous 0,1, il faut 4 rangs en 0,5, et 22 rangs en 0,9.
:::

:::point id=P1 type=nombre reponse="12"
$f_n(x) = \frac{3nx}{n + 2}$. Vers quoi tend $f_n(4)$ ?
:::

## Le pire écart {#S3}

:::definition id=def-uniforme titre="Norme uniforme et convergence uniforme"
La norme uniforme d'une fonction $g$ sur $I$, notée $\lVert g \rVert_\infty$, est la borne supérieure des nombres $\lvert g(x) \rvert$ pour $x$ dans $I$. Si $g$ n'est pas bornée, on dit que cette norme est infinie. Les $f_n$ convergent uniformément vers $f$ sur $I$ si $\lVert f_n - f \rVert_\infty$ tend vers 0.
:::

Cela revient à dire : pour chaque $\varepsilon > 0$, il existe un rang $N$, **le même pour tous les $x$**, à partir duquel $\lvert f_n(x) - f(x) \rvert < \varepsilon$. Sur un dessin, toute la courbe de $f_n$ tient alors dans une bande de demi-largeur $\varepsilon$ autour de $f$.

:::propriete id=prop-simple titre="Uniforme, donc simple"
Si $f_n$ converge uniformément vers $f$ sur $I$, alors $f_n$ converge simplement vers $f$ sur $I$. La réciproque est fausse.
:::

:::demonstration de=prop-simple
Fixons $x$ dans $I$. Par définition de la borne supérieure, $0 \le \lvert f_n(x) - f(x) \rvert \le \lVert f_n - f \rVert_\infty$. Le nombre de droite tend vers 0 par hypothèse. Par encadrement, $f_n(x)$ tend vers $f(x)$.

Pour la réciproque, prenons $x^n$ sur $[0 ; 1[$, de limite simple nulle. À $n$ fixé, $x^n$ tend vers 1 quand $x$ tend vers 1, par continuité, et reste sous 1. La borne supérieure vaut donc 1 à tous les rangs : elle ne tend pas vers 0.
:::

:::methode titre="Étudier une convergence uniforme"
1. Fixe $x$ et cherche la limite simple $f(x)$ : c'est le seul candidat.
2. Écris l'écart $\lvert f_n(x) - f(x) \rvert$.
3. Pour répondre **oui**, majore cet écart par un nombre sans $x$, qui tend vers 0.
4. Pour répondre **non**, trouve des points $x_n$ où l'écart ne tend pas vers 0.
5. Si tu hésites, cherche le maximum de l'écart avec une dérivée.
:::

:::exemple titre="Deux bosses qui se ressemblent"
Sur $[0 ; 1]$, compare $g_n(x) = \frac{x}{1 + n^2x^2}$ et $h_n(x) = \frac{nx}{1 + n^2x^2}$.

--- solution ---

1. **Limite simple** : nulle dans les deux cas.
2. **Une inégalité** : $(1 - nx)^2 \ge 0$ donne $2nx \le 1 + n^2x^2$, donc $h_n(x) \le \frac{1}{2}$. Il y a égalité quand $nx = 1$.
3. **Pour $h_n$** : la norme vaut $\frac{1}{2}$ à tous les rangs. La convergence n'est pas uniforme.
4. **Pour $g_n$** : $g_n = \frac{h_n}{n}$, donc sa norme vaut $\frac{1}{2n}$. La convergence est uniforme.
:::

:::attention
Une convergence uniforme se dit avec son intervalle. $x^n$ converge uniformément vers 0 sur $[0 ; 0{,}9]$, où la norme vaut $0{,}9^n$. Sur $[0 ; 1[$, la norme vaut 1, et la convergence n'est plus uniforme.
:::

:::point id=P2 type=nombre reponse="0.3"
$f_n(x) = \frac{3x^2}{n}$ sur $[0 ; 2]$ tend vers 0. Que vaut $\lVert f_n \rVert_\infty$ pour $n = 40$ ?
:::

## La continuité passe à la limite {#S4}

:::propriete id=prop-continue titre="Limite uniforme de fonctions continues"
Si les $f_n$ sont continues sur un intervalle $I$ et convergent uniformément vers $f$ sur $I$, alors $f$ est continue sur $I$.
:::

:::demonstration de=prop-continue
1. Fixons $c$ dans $I$ et $\varepsilon > 0$. On cherche $\delta > 0$ tel que $\lvert f(x) - f(c) \rvert < \varepsilon$ dès que $x$ est dans $I$ et $\lvert x - c \rvert < \delta$.
2. La convergence est uniforme : il existe $N$ tel que $\lVert f_N - f \rVert_\infty < \frac{\varepsilon}{3}$. Ce rang ne dépend d'aucun $x$.
3. $f_N$ est continue en $c$ : il existe $\delta > 0$ tel que $\lvert f_N(x) - f_N(c) \rvert < \frac{\varepsilon}{3}$ dès que $x$ est dans $I$ et $\lvert x - c \rvert < \delta$.
4. Prenons un tel $x$. Par l'inégalité triangulaire, $\lvert f(x) - f(c) \rvert \le \lvert f(x) - f_N(x) \rvert + \lvert f_N(x) - f_N(c) \rvert + \lvert f_N(c) - f(c) \rvert$.
5. Le premier et le troisième morceau sont au plus $\lVert f_N - f \rVert_\infty < \frac{\varepsilon}{3}$. Le deuxième est sous $\frac{\varepsilon}{3}$ par la ligne 3.
6. Le total est sous $\varepsilon$. Donc $f$ est continue en $c$, et $c$ était quelconque dans $I$.
:::

À quoi sert chaque hypothèse ?

- **Sans la convergence uniforme** : $x^n$ sur $[0 ; 1]$. Les $f_n$ sont continues, la limite saute en 1. Dans la preuve, la ligne 2 donnerait un rang qui dépend de $x$, et $\delta$ en dépendrait aussi.
- **Sans la continuité des $f_n$** : prenons $H$, qui vaut 0 avant 0,5 et 1 à partir de 0,5. Alors $H + \frac{1}{n}$ converge uniformément vers $H$, qui n'est pas continue. La ligne 3 manque.

:::attention
Le théorème se lit dans un seul sens. Une limite continue ne prouve pas que la convergence est uniforme : $\frac{nx}{1 + n^2x^2}$ tend vers la fonction nulle sur $[0 ; 1]$, avec une norme qui reste à $\frac{1}{2}$. En revanche, si des $f_n$ continues ont une limite simple discontinue, la convergence n'est pas uniforme.
:::

:::point id=P3 type=nombre reponse="0.02"
Dans la preuve, on part de $\varepsilon = 0{,}06$, partagé également. Quelle part revient à chaque morceau ?
:::

## Limite et intégrale {#S5}

:::propriete id=prop-integrale titre="Échanger limite et intégrale"
Si les $f_n$ sont continues sur le segment $[a ; b]$ et convergent uniformément vers $f$, alors $\int_a^b f_n(x)\,\mathrm{d}x$ tend vers $\int_a^b f(x)\,\mathrm{d}x$. L'écart entre les deux est au plus $(b - a)\lVert f_n - f \rVert_\infty$.
:::

:::demonstration de=prop-integrale
1. $f$ est continue, comme limite uniforme de fonctions continues. Elle est donc intégrable sur $[a ; b]$.
2. Par linéarité, l'écart des deux intégrales est $\int_a^b (f_n(x) - f(x))\,\mathrm{d}x$.
3. La valeur absolue d'une intégrale est au plus l'intégrale de la valeur absolue : l'écart est au plus $\int_a^b \lvert f_n(x) - f(x) \rvert\,\mathrm{d}x$.
4. Pour tout $x$ de $[a ; b]$, $\lvert f_n(x) - f(x) \rvert \le \lVert f_n - f \rVert_\infty$. L'intégrale garde l'ordre, et celle d'une constante est cette constante fois $b - a$. L'écart est donc au plus $(b - a)\lVert f_n - f \rVert_\infty$.
5. $b - a$ est fixé et la norme tend vers 0 : l'écart tend vers 0.
:::

:::exemple titre="Un échange permis"
Vers quoi tend $\int_0^2 \left(x^3 + \frac{\sin(nx)}{n}\right)\mathrm{d}x$ ?

--- solution ---

1. **Limite simple** : $x^3$, car le sinus reste entre −1 et 1.
2. **Plus grand écart** : au plus $\frac{1}{n}$, un nombre sans $x$ qui tend vers 0. La convergence est uniforme.
3. **Échange** : les fonctions sont continues sur un segment. La limite est $\int_0^2 x^3\,\mathrm{d}x = \frac{2^4}{4} = 4$.
4. **Contrôle** : au rang 100, l'écart est au plus $2 \times \frac{1}{100} = 0{,}02$.
:::

À quoi sert chaque hypothèse ?

- **Sans la convergence uniforme** : un triangle de base $[0 ; \frac{4}{n}]$ et de hauteur $3n$ a une aire de 6 à tous les rangs. Sa limite simple est nulle, donc d'aire 0.
- **Sans segment fixé** : sur $[0 ; +\infty[$, un triangle de base $[0 ; 4n]$ et de hauteur $\frac{4}{n}$ converge uniformément vers 0. Son aire reste égale à 8.
- **La continuité des $f_n$** sert à la ligne 1, pour que toutes les intégrales existent. Prenons $D$, qui vaut 1 sur les rationnels et 0 ailleurs. La suite constante $f_n = D$ converge uniformément vers $D$, mais $D$ n'a pas d'intégrale de Riemann : ses sommes supérieures sur $[0 ; 1]$ valent 1, ses sommes inférieures valent 0. Si les $f_n$ sont seulement intégrables, le résultat reste vrai (admis).

:::attention
La convergence uniforme suffit, elle n'est pas nécessaire. $\int_0^1 x^n\,\mathrm{d}x = \frac{1}{n+1}$ tend vers 0, qui est l'intégrale de la limite, alors que la convergence n'est pas uniforme sur $[0 ; 1]$.
:::

:::point id=P4 type=nombre reponse="0.12"
Sur $[2 ; 6]$, $f_n$ et $f$ sont continues et $\lVert f_n - f \rVert_\infty = 0{,}03$. Quel majorant en tires-tu pour l'écart entre leurs intégrales ?
:::

## Comme en entretien {#S6}

:::exemple titre="Répondre à une question ouverte"
« $f_n(x) = nx(1 - x)^n$ sur $[0 ; 1]$ : la convergence est-elle uniforme ? »

--- solution ---

1. **Limite simple** : 0 en $x = 0$ et en $x = 1$. Entre les deux, $n(1 - x)^n$ tend vers 0, car la puissance l'emporte sur $n$. La limite est nulle.
2. **Un point qui suit la bosse** : en $x = \frac{1}{n}$, on trouve $\left(1 - \frac{1}{n}\right)^n$.
3. **Sa limite** : ce nombre tend vers $e^{-1} \approx 0{,}37$ (limite classique, admise ici).
4. **Conclusion** : l'écart en ce point ne tend pas vers 0, donc la norme non plus.
5. **À dire** : « La limite simple est nulle. Mais au point $\frac{1}{n}$, la fonction reste proche de 0,37, donc la convergence n'est pas uniforme. »
:::

:::methode titre="Tenir une réponse en deux phrases"
1. Donne la limite simple.
2. Donne un majorant sans $x$ si c'est uniforme, ou un point $x_n$ gênant si ce ne l'est pas.
3. Si l'on te demande un échange, nomme les trois conditions : fonctions continues, segment fixé, convergence uniforme.
:::

**Ton tour.** Pour ton carnet, écris sans regarder la preuve qu'une limite uniforme de fonctions continues est continue. Souligne la ligne qui utilise la convergence uniforme, et celle qui utilise la continuité. Ajoute un contre-exemple à côté de chacune.

## Récapitulatif {#S7}

:::resume
- Simple : un point à la fois.
- Uniforme : le plus grand écart tend vers 0.
- Uniforme entraîne simple, pas l'inverse.
- Limite uniforme de fonctions continues : continue.
- Sur un segment, l'uniforme permet d'échanger limite et intégrale.
- Pour refuser l'uniforme : suivre la bosse, ou trouver un saut.
:::

:::references
- [mit-18-100a] couvre : les suites de fonctions, la continuité et l'intégrale de Riemann ; en anglais.
- [exo7-analyse] couvre : les suites, les fonctions continues et les intégrales ; en français.
:::
