## Relancer la même formule {#S1}

:::presentation
Un vendeur annonce un taux de $4$ %. C'est faux, et aucun calcul direct ne donne le vrai. Une petite formule, relancée encore et encore, finit pourtant par le trouver. Dans ce chapitre, tu apprends à dire vers quoi va une telle suite, à le prouver, et à annoncer ton erreur avant même de connaître la réponse. Puis tu apprends à jeter, sans tricher, ce qui ne compte pas.
:::

:::objectifs
- Suivre une suite $u_{n+1} = f(u_n)$ sur un dessin, en escalier ou en toile.
- L'enfermer dans un intervalle stable, puis trouver son sens de variation.
- Trouver sa limite grâce à la continuité, et écarter les fausses solutions.
- Garantir une erreur, avec un nombre de tours calculé d'avance.
- Utiliser « équivalent » et « négligeable » sans se tromper.
:::

L'association, le prêt, les récoltes, l'étang, le guide et les programmes de ce chapitre sont des exemples fictifs. Dans les prêts, les versements sont annuels, en fin d'année, sans frais ni assurance.

Voici le contrat. On reçoit $10\,000$ € aujourd'hui. On rend dix fois $1\,400$ €, une fois par an, à partir de l'an prochain. Cela fait $4\,000$ € d'intérêts. « En dix ans, donc $4$ % par an », dit le vendeur.

Essayons $4$ %. Chaque année, la dette grossit de $4$ %, puis le versement la réduit : $10\,000$ ; $9\,000$ ; $7\,960$ ; … Après le dixième versement, il resterait $-2\,006$ € : on aurait trop payé. Avec $7$ %, il resterait $328$ € à rendre. Le vrai taux est entre les deux.

:::propriete id=prop-taux titre="Le taux du prêt se cache des deux côtés"
Le taux annuel $r > 0$ du prêt vérifie $r = 0{,}14 \left(1 - \dfrac{1}{(1 + r)^{10}}\right)$.
:::

:::demonstration de=prop-taux
**Idée.** Au bon taux, les dix versements, ramenés à aujourd'hui, valent exactement la somme prêtée.

1. $1\,400$ € versés dans $j$ années valent aujourd'hui $\dfrac{1\,400}{(1 + r)^j}$. Posons $q = \dfrac{1}{1 + r}$.
2. La somme des dix valeurs est géométrique : $1\,400\,(q + q^2 + \dots + q^{10}) = 1\,400 \, q \, \dfrac{1 - q^{10}}{1 - q}$.
3. Or $\dfrac{q}{1 - q} = \dfrac{1}{r}$. On obtient $10\,000 = \dfrac{1\,400}{r}\left(1 - \dfrac{1}{(1 + r)^{10}}\right)$. On multiplie par $r$ et l'on divise par $10\,000$.
:::

$r$ est des deux côtés du signe égal, et aucune manipulation simple ne l'isole. On essaie autre chose : mettre un taux au hasard à droite, regarder ce qui sort, et le remettre à droite.

:::python
```python
r = 0.05
for tour in range(1, 31):
    r = 0.14 * (1 - 1 / (1 + r) ** 10)
    if tour in (1, 2, 5, 10, 30):
        print(tour, round(100 * r, 3))
```
```sortie
1 5.405
2 5.73
5 6.305
10 6.583
30 6.637
```
:::

:::definition id=def-recurrente titre="Suite récurrente, point fixe"
Une suite est définie **par récurrence** quand son premier terme est donné et que chaque terme fabrique le suivant : $u_{n+1} = f(u_n)$. Un **point fixe** de $f$ est un nombre $\ell$ tel que $f(\ell) = \ell$ : la machine le laisse en place.
:::

La machine à taux a deux points fixes. L'un est près de $6{,}64$ %. L'autre est $0$ : lancée à $0$, elle n'en bouge pas. Il vérifie l'équation, mais pas le contrat, car à $0$ % on ne rendrait que $10\,000$ €. Partie de $0{,}1$ %, la machine quitte zéro et monte vers l'autre.

:::point id=P1 type=nombre reponse="2.4"
$u_0 = 5$ et $u_{n+1} = \dfrac{12}{u_n + 1}$. Combien vaut $u_3$ ?
:::

## L'escalier et la toile {#S2}

Le prix de l'oignon est haut cette année : $100$ € la tonne. Tout le monde en plante, et l'an prochain le prix s'effondre. Alors plus personne n'en plante, et il remonte. Un modèle simple : $p_{n+1} = 90 - 0{,}5\,p_n$. On calcule $100$ ; $40$ ; $70$ ; $55$ ; $62{,}5$. Le prix saute de part et d'autre de $60$, de moins en moins loin.

:::definition id=def-escalier titre="Suivre la suite sur un dessin"
On trace la courbe de $f$ et la droite $y = x$. La courbe **calcule** : au-dessus de $u_n$, sa hauteur est $u_{n+1}$. La droite **recopie** : elle transforme la hauteur $u_{n+1}$ en un nouveau départ sur l'axe horizontal. Le trajet entre les deux est un **escalier** quand la courbe monte, une **toile d'araignée** quand elle descend. Les points fixes sont les croisements.
:::

Pour une fonction affine de pente $a \neq 1$ et de point fixe $\ell$, tout se calcule : $f(x) - \ell = a\,(x - \ell)$. L'écart au point fixe est multiplié par $a$ à chaque tour. Donc $u_n - \ell = a^n\,(u_0 - \ell)$.

| Pente $a$ | Trajet | Écart à $\ell$ |
|---|---|---|
| entre $0$ et $1$ | escalier | fond |
| entre $-1$ et $0$ | toile | fond |
| plus grande que $1$ | escalier | grandit |
| plus petite que $-1$ | toile | grandit |
| égale à $-1$ | carré | change de côté, garde sa taille |

:::exemple titre="Même équilibre, autre destin"
Dans une autre vallée, $p_{n+1} = 150 - 1{,}5\,p_n$ et $p_0 = 70$. Le prix va-t-il vers l'équilibre ?

--- solution ---

1. Le point fixe : $x = 150 - 1{,}5x$ donne $2{,}5x = 150$, donc $x = 60$.
2. L'écart est multiplié par $-1{,}5$ : $10$ ; $-15$ ; $22{,}5$ ; $-33{,}75$.
3. Les prix : $70$ ; $45$ ; $82{,}5$ ; $26{,}25$. Ils s'éloignent. L'équilibre existe, mais il n'attire pas.
:::

:::finance sans_donnees="exemple fictif : le prix d'une récolte qui dépend de celui de l'année précédente"
Les économistes appellent ce modèle la **toile d'araignée** (*cobweb*, en anglais). Il explique comment un prix peut osciller sans qu'aucun événement extérieur ne le pousse. Stocker une partie des récoltes adoucit la pente, et peut transformer une toile qui s'ouvre en une toile qui se referme.
:::

:::point id=P2 type=nombre reponse="500"
Un étang : chaque printemps, il reste $80$ % des truites de l'an passé, et l'on en ajoute $100$. L'effectif suit $u_{n+1} = 0{,}8u_n + 100$. Vers quel nombre va-t-il ?
:::

## Enfermer, monter, conclure {#S3}

$u_0 = 0$ et $u_{n+1} = \sqrt{6 + u_n}$ : $0$ ; $2{,}45$ ; $2{,}91$ ; $2{,}98$ ; $2{,}997$. La suite semble monter vers $3$ sans le dépasser. Il faut une preuve qui tienne pour tous les tours à la fois.

:::definition id=def-stable titre="Intervalle stable"
Un intervalle $I$ est **stable** par $f$ si, pour tout $x \in I$, $f(x) \in I$.
:::

Si $I$ est stable et si $u_0 \in I$, alors tous les $u_n$ sont dans $I$. C'est une récurrence d'une ligne : si $u_n \in I$, alors $u_{n+1} = f(u_n) \in I$. Quand $f$ est croissante sur $I = [a \, ; b]$, il suffit de vérifier que $f(a) \geq a$ et $f(b) \leq b$.

:::propriete id=prop-sens titre="Le premier pas décide du sens"
Soit $I$ un intervalle stable par $f$, avec $f$ **croissante** sur $I$ et $u_0 \in I$. Si $u_1 \geq u_0$, la suite $(u_n)$ est croissante. Si $u_1 \leq u_0$, elle est décroissante.
:::

:::demonstration de=prop-sens
**Idée.** Une fonction croissante conserve l'ordre, donc elle recopie le premier pas à chaque tour.

1. Supposons $u_0 \leq u_1$. C'est la propriété $u_n \leq u_{n+1}$ au rang $0$.
2. Supposons $u_n \leq u_{n+1}$. Ces deux nombres sont dans $I$, et $f$ y est croissante : $f(u_n) \leq f(u_{n+1})$, c'est-à-dire $u_{n+1} \leq u_{n+2}$.
3. Par récurrence, $u_n \leq u_{n+1}$ pour tout $n$. L'autre cas se traite de la même façon, avec $\geq$.
:::

:::attention
« $f$ est croissante, donc la suite est croissante » est faux. Avec $f(x) = \sqrt{6 + x}$ et $u_0 = 10$, on obtient $10$ ; $4$ ; $3{,}16$ ; $3{,}03$ : la suite descend. Et si $f$ est **décroissante**, elle renverse l'ordre à chaque tour : les termes de rang pair vont dans un sens, ceux de rang impair dans l'autre.
:::

:::propriete id=prop-limite titre="La limite est un point fixe, si f y est continue"
Soit $I$ un intervalle fermé, stable par $f$, et $u_0 \in I$. **Si** $(u_n)$ converge vers $\ell$, alors $\ell \in I$. Si de plus $f$ est continue **en $\ell$**, alors $f(\ell) = \ell$.
:::

:::demonstration de=prop-limite
**Idée.** $f(u_n)$ et $u_{n+1}$ sont une seule et même suite, regardée de deux façons.

1. Les termes sont dans $I$, un intervalle fermé. Les inégalités larges passent à la limite, comme on l'a vu au chapitre *Calculer avec les limites, preuves comprises* : $\ell \in I$.
2. $u_n$ tend vers $\ell$ et $f$ est continue en $\ell$ : $f(u_n)$ tend vers $f(\ell)$.
3. Mais $f(u_n) = u_{n+1}$, qui tend aussi vers $\ell$. Une suite n'a qu'une limite : $f(\ell) = \ell$.
:::

:::exemple titre="La copie entière"
$u_0 = 0$ et $u_{n+1} = \sqrt{6 + u_n}$. Étudier la convergence.

--- solution ---

1. **Enfermer.** $f(x) = \sqrt{6 + x}$ est croissante, $f(0) \approx 2{,}45 \geq 0$ et $f(3) = 3$ : $[0 \, ; 3]$ est stable. Donc $0 \leq u_n \leq 3$ pour tout $n$.
2. **Monter.** $u_1 = \sqrt{6} \geq 0 = u_0$, et $f$ est croissante : $(u_n)$ est croissante. Majorée par $3$, elle converge vers un $\ell$ de $[0 \, ; 3]$, d'après le théorème de la limite monotone.
3. **Conclure.** $f$ est continue en $\ell$ : $\ell = \sqrt{6 + \ell}$, donc $\ell^2 - \ell - 6 = 0$, c'est-à-dire $\ell = 3$ ou $\ell = -2$. Comme $\ell \geq 0$, $\ell = 3$.
:::

Chaque étape sert. Sans la première et la deuxième, on ne saurait pas que la suite converge : $u_{n+1} = 3u_n - 4$ a pour seul point fixe $2$, et pourtant, partie de $2{,}01$, elle vaut $4{,}43$ au cinquième tour. Sans la continuité, la troisième tombe : prends $f(x) = 1 + \dfrac{x}{2}$ pour $x \neq 2$ et $f(2) = 0$. Depuis $0$, on obtient $1$ ; $1{,}5$ ; $1{,}75$ ; … qui tend vers $2$, et $2$ n'est pas un point fixe.

:::point id=P3 type=nombre reponse="4"
$u_0 = 1$ et $u_{n+1} = \sqrt{2u_n + 8}$. On a déjà montré que $[0 \, ; 4]$ est stable et que la suite est croissante. Quelle est sa limite ?
:::

## Combien de tours pour être sûr ? {#S4}

Un programme s'arrête quand deux tours de suite diffèrent de moins de $0{,}01$ point. Il affiche $6{,}62$ %, alors que le vrai taux est $6{,}64$ %. (Un **point** est l'écart entre $6$ % et $7$ %.) Un petit pas ne dit pas combien de petits pas il reste. Il faut borner l'erreur elle-même.

:::propriete id=prop-geometrique titre="Une erreur qui fond comme une suite géométrique"
Soit $I$ un intervalle fermé, stable par $f$, avec $f$ dérivable sur $I$. On suppose qu'il existe une constante $k < 1$ telle que $\lvert f'(x) \rvert \leq k$ pour **tout** $x \in I$, et que $f$ a un point fixe $\ell$ dans $I$. Alors, pour tout $u_0 \in I$ et tout $n$ :

$$\lvert u_n - \ell \rvert \leq k^n \, \lvert u_0 - \ell \rvert$$

En particulier, $(u_n)$ converge vers $\ell$.
:::

:::demonstration de=prop-geometrique
**Idée.** Les accroissements finis comparent la distance après un tour à la distance avant.

1. $u_{n+1} - \ell = f(u_n) - f(\ell)$, car $\ell$ est un point fixe.
2. $u_n$ et $\ell$ sont dans $I$, où $\lvert f' \rvert \leq k$. L'inégalité des accroissements finis donne $\lvert u_{n+1} - \ell \rvert \leq k \, \lvert u_n - \ell \rvert$.
3. Par récurrence, $\lvert u_n - \ell \rvert \leq k^n \, \lvert u_0 - \ell \rvert$. Comme $0 \leq k < 1$, $k^n$ tend vers $0$ : la suite tend vers $\ell$.
:::

On ne connaît pas $\ell$, donc pas non plus $\lvert u_0 - \ell \rvert$. Peu importe : $u_0$ et $\ell$ sont tous les deux dans $I$, et leur distance ne dépasse pas la **longueur** de $I$. Ce théorème donne d'un seul coup la convergence et le devis.

:::exemple titre="Un millionième, garanti"
$u_0 = 0$ et $u_{n+1} = \sqrt{6 + u_n}$. Combien de tours garantissent une erreur d'au plus $10^{-6}$ ?

--- solution ---

1. Sur $[0 \, ; 3]$, $f'(x) = \dfrac{1}{2\sqrt{6 + x}}$ est la plus grande en $0$ : $f'(0) \approx 0{,}2041$. On arrondit vers le haut : $k = 0{,}205$.
2. L'erreur est au plus $3 \times 0{,}205^n$.
3. $3 \times 0{,}205^9 \approx 1{,}9 \times 10^{-6}$, trop grand. $3 \times 0{,}205^{10} \approx 4 \times 10^{-7}$. Dix tours suffisent, à coup sûr. En réalité, neuf suffisaient déjà.
:::

:::attention
$k$ se prend au **pire endroit** de $I$, pas au point fixe. Et il faut un même $k$ strictement inférieur à $1$ pour tout l'intervalle : « $\lvert f'(x) \rvert < 1$ pour tout $x$ » ne suffit pas, comme on le verra à la fin.
:::

Pour le prêt, l'intervalle de $6$ % à $7$ % est stable : la machine envoie $6$ % sur $6{,}18$ % et $7$ % sur $6{,}88$ %, et elle est croissante. Sa pente $\dfrac{1{,}4}{(1 + r)^{11}}$ décroît : elle vaut au plus $0{,}738$, sa valeur à $6$ % arrondie par excès. Un point fixe existe dans cet intervalle, par le théorème des valeurs intermédiaires. En partant de $6{,}5$ %, l'erreur est au plus $0{,}5 \times 0{,}738^n$ point. Treize tours garantissent $0{,}01$ point. En réalité, huit suffisent.

:::finance sans_donnees="exemple fictif : un prêt de 10 000 €, dix versements annuels de 1 400 €"
Pourquoi la division du vendeur est-elle fausse ? Parce que la dette fond. Sur les dix années, l'emprunteur doit en moyenne $6\,027$ €, et non $10\,000$ €. Il paie en moyenne $400$ € d'intérêts par an : $\dfrac{400}{6\,027} \approx 6{,}64$ %.
:::

:::point id=P4 type=nombre reponse="10"
$I$ est un intervalle fermé de longueur $8$, stable par $f$, qui y a un point fixe. Sur $I$, $\lvert f' \rvert \leq 0{,}5$. Quel est le plus petit nombre de tours qui garantit une erreur d'au plus $0{,}01$, sans rien savoir de plus sur $u_0 \in I$ ?
:::

## Ce qui compte, ce qui ne compte plus {#S5}

L'association imprime un guide : $5\,000$ € de frais fixes, puis $3$ € par exemplaire. Peut-on oublier les frais fixes ? Pour cent exemplaires, sûrement pas. À partir de $166\,667$ exemplaires, ils pèsent moins de $1$ % du reste.

:::definition id=def-negligeable titre="Négligeable devant"
Soit $(v_n)$ une suite dont les termes ne sont pas nuls à partir d'un certain rang. $(u_n)$ est **négligeable devant** $(v_n)$ si $\dfrac{u_n}{v_n}$ tend vers $0$. Les livres écrivent $u_n = o(v_n)$, et lisent « petit o de $v_n$ ».
:::

Négligeable ne veut pas dire petit. $5n$ vaut cinq millions quand $n$ vaut un million, et $5n$ est pourtant négligeable devant $n^2$. Les croissances comparées du cours sur les limites se redisent ainsi : $\ln n$ est négligeable devant $\sqrt{n}$, $n$ devant $n^2$, et toute puissance de $n$ devant $2^n$.

:::definition id=def-equivalent titre="Équivalent"
Avec les mêmes conditions, $(u_n)$ est **équivalente** à $(v_n)$ si $\dfrac{u_n}{v_n}$ tend vers $1$. On note $u_n \sim v_n$.
:::

Dire $u_n \sim v_n$, c'est dire que la différence $u_n - v_n$ est négligeable devant $v_n$. Elle peut quand même être énorme : $n^2 + 5n \sim n^2$, et l'écart $5n$ grandit sans fin. L'équivalence parle de **facteur**, pas d'écart. On n'écrit jamais « $u_n \sim 0$ » : on ne divise pas par zéro.

:::propriete id=prop-produit titre="Ce que l'on a le droit de faire"
Si $u_n \sim v_n$ et $a_n \sim b_n$, alors $u_n a_n \sim v_n b_n$, $\dfrac{u_n}{a_n} \sim \dfrac{v_n}{b_n}$, et $u_n^p \sim v_n^p$ pour tout entier **fixe** $p$.
:::

:::demonstration de=prop-produit
**Idée.** Le quotient de deux produits est le produit des deux quotients.

1. $\dfrac{u_n a_n}{v_n b_n} = \dfrac{u_n}{v_n} \times \dfrac{a_n}{b_n}$, qui tend vers $1 \times 1 = 1$, d'après la limite d'un produit.
2. De même, $\dfrac{u_n / a_n}{v_n / b_n} = \dfrac{u_n / v_n}{a_n / b_n}$ tend vers $\dfrac{1}{1} = 1$.
3. Pour la puissance $p > 0$, on multiplie $p$ fois la même équivalence. Pour $p < 0$, on passe à l'inverse.
:::

:::attention
**On n'additionne pas des équivalents.** $n^2 + 5n \sim n^2$ et $-n^2 \sim -n^2 + n$ sont vraies. En additionnant, on obtiendrait $5n \sim n$, qui est faux. Les gros termes se sont détruits, et il ne reste que ce que l'on avait négligé.
:::

:::exemple titre="Garder le plus gros"
Donner un équivalent simple de $\dfrac{(4n + 1)(n^2 + 3)}{2n^2 + n}$.

--- solution ---

1. Dans chaque parenthèse, on garde le terme qui domine : $4n + 1 \sim 4n$ ; $n^2 + 3 \sim n^2$ ; $2n^2 + n \sim 2n^2$.
2. On multiplie et on divise : $\dfrac{4n \times n^2}{2n^2} = 2n$.
3. Le quotient est donc équivalent à $2n$.
:::

C'est ainsi que l'on prévoit un temps de calcul. Un programme qui fait $2n^2 + 400n$ opérations se comporte, pour $n$ très grand, comme $2n^2$ : dix fois plus de données, cent fois plus de temps.

:::point id=P5 type=expression reponse="3n^2" variables=n
Donne l'équivalent le plus simple de $\dfrac{6n^3 + n}{2n + 5}$, en fonction de `n`.
:::

## Comme un quant {#S6}

**Trois petits points.** $\sqrt{20 + \sqrt{20 + \dots}}$ désigne la limite de $u_{n+1} = \sqrt{20 + u_n}$ depuis $0$. $[0 \, ; 5]$ est stable, la suite monte, elle converge, et $\ell^2 - \ell - 20 = 0$ donne $5$. La solution $-4$ est écartée : tous les termes sont positifs.

**Un cheveu, $n$ fois.** $n + 1 \sim n$, mais $(n + 1)^n$ n'est pas équivalent à $n^n$ : le quotient $\left(1 + \dfrac{1}{n}\right)^n$ tend vers $e$. L'exposant grandit avec $n$, et les petites erreurs s'accumulent.

**La somme qui prend son temps.** Les accroissements finis donnent $\dfrac{1}{p + 1} \leq \ln(p + 1) - \ln p \leq \dfrac{1}{p}$. On additionne : $\ln(n + 1) \leq 1 + \dfrac{1}{2} + \dots + \dfrac{1}{n} \leq 1 + \ln n$. La somme est équivalente à $\ln n$. Pour dépasser $100$, il lui faut plus de $10^{43}$ termes.

**Une pente presque égale à un.** Pour $f(x) = x + \dfrac{1}{x}$ sur $[1 \, ; +\infty[$, on a $0 \leq f'(x) < 1$ partout, et aucun point fixe. Depuis $1$, $u_n^2 \geq 2n + 1$ : la suite tend vers $+\infty$. Aucun $k < 1$ ne convient pour tout l'intervalle.

**Une règle d'arrêt honnête.** Si $\lvert u_n - \ell \rvert \leq k \, \lvert u_{n-1} - \ell \rvert$ avec $k < 1$, l'inégalité triangulaire donne $\lvert u_n - \ell \rvert \leq \dfrac{k}{1 - k} \, \lvert u_n - u_{n-1} \rvert$. Le dernier pas borne enfin l'erreur, à condition de le multiplier.

:::resume
- $u_{n+1} = f(u_n)$ : la courbe calcule, la droite $y = x$ recopie. Un point fixe n'attire pas forcément.
- Intervalle stable, puis signe de $u_1 - u_0$ avec $f$ croissante : la suite est enfermée et monotone, donc elle converge.
- Ensuite seulement : si $f$ est continue en $\ell$, alors $f(\ell) = \ell$. On écarte les solutions hors de l'intervalle.
- Avec un même $k < 1$ sur tout $I$ : $\lvert u_n - \ell \rvert \leq k^n \, \lvert u_0 - \ell \rvert$. $k$ se prend au pire endroit et s'arrondit par excès.
- Négligeable : le quotient tend vers $0$. Équivalent : le quotient tend vers $1$.
- On multiplie, on divise, on élève à une puissance fixe des équivalents. On ne les additionne pas.
:::

:::references
- [exo7-analyse] couvre : les suites définies par récurrence, les fonctions croissantes et décroissantes, les suites équivalentes et négligeables ; en français.
:::
