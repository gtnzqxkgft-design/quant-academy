## Une infinité de passages {#S1}

:::presentation
Un loup se déplace sur une crête, et personne ne connaît sa règle. Peut-on quand même promettre quelque chose ? Oui, et cette promesse porte deux noms célèbres. Dans ce chapitre, tu apprends à tirer d'une suite désordonnée une partie qui converge, puis à prouver qu'une limite existe **sans jamais la connaître**. C'est la situation ordinaire de tout calcul fait par une machine.
:::

:::objectifs
- Distinguer « une infinité de fois » et « à partir d'un certain rang ».
- Reconnaître et construire une suite extraite.
- Prouver qu'une suite n'a pas de limite, avec deux extraites.
- Démontrer le théorème de Bolzano-Weierstrass en coupant en deux.
- Expliquer pourquoi des écarts qui tendent vers $0$ ne suffisent pas.
- Garantir une erreur sans connaître la limite, avec le critère de Cauchy.
:::

Les loups, les gardes, l'enclos et le programme de prix de ce chapitre sont des exemples fictifs.

Une crête droite de $16$ km, un loup qui n'en sort pas, un collier qui envoie sa position. On note $u_n$ la position du signal numéro $n$, en km depuis l'ouest, pour $n \geq 1$. On imagine que le collier émet **sans fin** : c'est un modèle, aucune pile ne dure autant.

On pose une caméra au km $5$. Elle voit à $100$ m de chaque côté. Deux phrases se ressemblent, et ne disent pas la même chose.

- « Le loup y est **à partir d'un certain rang** » : après ce rang, tous les signaux viennent de là.
- « Il y passe **une infinité de fois** » : après n'importe quel rang, aussi grand que l'on veut, il reste au moins un passage.

Avec $5 ; 9 ; 5 ; 9 ; \dots$, la seconde phrase est vraie et la première est fausse. Avec mille fois $5$, puis $9$ pour toujours, les deux sont fausses : mille est un nombre fini.

:::exemple titre="Presque là, sans fin"
Les signaux sont $u_n = 5 + \dfrac{6}{n}$. Combien viennent exactement du km $5$ ? À partir de quel rang sont-ils tous à $100$ m au plus ?

--- solution ---

1. $\dfrac{6}{n}$ n'est jamais nul : aucun signal ne vient exactement du km $5$.
2. $\dfrac{6}{n} \leq 0{,}1$ équivaut à $n \geq 60$. À partir du rang $60$, tous les signaux sont dans le champ.
:::

La bonne question n'est donc pas « où le loup repasse-t-il exactement ? », mais « **autour de quel point** revient-il une infinité de fois, aussi près que l'on veut ? ». Les livres appellent un tel point une **valeur d'adhérence** de la suite.

## Garder certains termes, dans l'ordre {#S2}

La pile faiblit : on ne lit plus que les signaux de rang $2 ; 5 ; 8 ; 11 ; \dots$ On obtient une nouvelle suite. Son terme numéro $n$ est, au départ, le terme de rang $3n - 1$.

:::definition id=def-extraite titre="Suite extraite"
Soit $\varphi$ une application qui à chaque numéro $n$ associe un rang $\varphi(n)$, et qui est **strictement croissante** : $\varphi(n) < \varphi(n + 1)$ pour tout $n$. La suite $(u_{\varphi(n)})$ est une **suite extraite** de $(u_n)$. On lit « u de fi de n ». Certains livres disent « sous-suite ».
:::

Deux conditions, donc : on avance strictement, et l'on ne s'arrête jamais. Les rangs $1 ; 4 ; 9 ; 16 ; \dots$ conviennent, avec des sauts de plus en plus grands. Les rangs $2 ; 1 ; 4 ; 3 ; \dots$ ne conviennent pas : on recule. Avec $\varphi(n) = 3 + (-1)^n$, on tourne entre $2$ et $4$ : ce n'est pas une extraite. Aucune formule n'est exigée : « les signaux reçus la nuit » convient, s'il y en a une infinité.

:::propriete id=prop-phi titre="Un terme gardé vient d'au moins aussi loin"
Si $\varphi$ est strictement croissante, à valeurs entières, et si $\varphi(1) \geq 1$, alors $\varphi(n) \geq n$ pour tout $n \geq 1$.
:::

:::demonstration de=prop-phi
Par récurrence. Pour $n = 1$, c'est l'hypothèse. Supposons $\varphi(n) \geq n$. Comme $\varphi(n + 1) > \varphi(n)$ et que ce sont des entiers, $\varphi(n + 1) \geq \varphi(n) + 1 \geq n + 1$.
:::

:::propriete id=prop-heritage titre="Ce qu'une extraite hérite"
Si $(u_n)$ tend vers $\ell$, alors toute suite extraite de $(u_n)$ tend vers $\ell$.
:::

:::demonstration de=prop-heritage
Soit $\varepsilon > 0$. Il existe $N$ tel que, pour tout $n \geq N$, $\lvert u_n - \ell \rvert \leq \varepsilon$. Soit $n \geq N$. Alors $\varphi(n) \geq n \geq N$, donc $\lvert u_{\varphi(n)} - \ell \rvert \leq \varepsilon$. Le même rang $N$ convient.
:::

Lu à l'envers, ce résultat devient une arme. **Si deux extraites ont des limites différentes, la suite n'a pas de limite.**

:::exemple titre="Deux lignes suffisent"
La suite $u_n = (-1)^n \left(1 + \dfrac{2}{n}\right)$ a-t-elle une limite ?

--- solution ---

1. $u_{2n} = 1 + \dfrac{1}{n}$ tend vers $1$.
2. $u_{2n+1} = -1 - \dfrac{2}{2n + 1}$ tend vers $-1$.
3. $1 \neq -1$ : $(u_n)$ n'a pas de limite.
:::

Le même argument marche avec $+\infty$ : si une extraite tend vers $+\infty$ et une autre vers un nombre, il n'y a pas de limite.

:::attention
Une seule extraite convergente ne dit pas que la suite converge. Si $u_{2n}$ tend vers $7$, la seule limite **possible** est $7$, mais les rangs impairs peuvent faire ce qu'ils veulent.
:::

:::propriete id=prop-recoller titre="Recoller les pairs et les impairs"
Si $(u_{2n})$ et $(u_{2n+1})$ tendent vers le **même** nombre $\ell$, alors $(u_n)$ tend vers $\ell$.
:::

:::demonstration de=prop-recoller
Soit $\varepsilon > 0$. Il existe $N_1$ et $N_2$ tels que $\lvert u_{2k} - \ell \rvert \leq \varepsilon$ pour $k \geq N_1$, et $\lvert u_{2k+1} - \ell \rvert \leq \varepsilon$ pour $k \geq N_2$. On pose $N = \max(2N_1, 2N_2 + 1)$. Soit $n \geq N$. Si $n = 2k$, alors $k \geq N_1$. Si $n = 2k + 1$, alors $k \geq N_2$. Dans les deux cas, $\lvert u_n - \ell \rvert \leq \varepsilon$.
:::

:::point id=P1 type=expression forme=limite reponse="7/2"
Soit $u_n = \dfrac{6n + (-1)^n n}{2n + 1}$. Quelle est la limite de l'extraite $(u_{2n})$ des termes de rang pair ?
:::

## Couper en deux, garder l'infini {#S3}

On trace un trait au milieu de la crête. Une infinité de signaux se répartit entre deux moitiés. Si chacune n'en contenait qu'un nombre fini, le total serait fini. **Au moins une moitié en contient donc une infinité.** Laquelle ? On ne sait pas. Neuf cents signaux sur les mille premiers peuvent venir de l'ouest, et tous les suivants de l'est.

On garde une bonne moitié. Elle contient une infinité de signaux : on peut recommencer. Après $n$ coupes, il reste un tronçon de $\dfrac{16\,000}{2^n}$ m.

:::exemple titre="Un tronçon d'au plus dix mètres"
Combien de coupes faut-il pour tenir un tronçon d'au plus $10$ m ?

--- solution ---

1. On veut $\dfrac{16\,000}{2^n} \leq 10$, donc $2^n \geq 1\,600$.
2. $2^{10} = 1\,024$ ne suffit pas : il reste $15{,}6$ m. $2^{11} = 2\,048$ suffit : il reste $7{,}8$ m.
3. **Onze** coupes.
:::

:::propriete id=thm-bw titre="Théorème de Bolzano-Weierstrass"
Toute suite **bornée** de réels a une suite extraite convergente.
:::

:::demonstration de=thm-bw
**Idée.** Couper en deux, garder une moitié qui contient une infinité de termes, recommencer, puis choisir un terme par tronçon.

1. **Couper.** La suite est bornée : tous ses termes sont dans un intervalle $[a_0\,; b_0]$. L'un des deux intervalles $\left[a_0\,; \dfrac{a_0 + b_0}{2}\right]$ et $\left[\dfrac{a_0 + b_0}{2}\,; b_0\right]$ contient $u_n$ pour une infinité de rangs $n$. On l'appelle $[a_1\,; b_1]$. On recommence : à chaque étape, $[a_{n+1}\,; b_{n+1}]$ est une moitié de $[a_n\,; b_n]$ qui contient les termes d'une infinité de rangs.
2. **Refermer.** $(a_n)$ est croissante, $(b_n)$ est décroissante, et $b_n - a_n = \dfrac{b_0 - a_0}{2^n}$ tend vers $0$ : ce sont deux suites adjacentes, vues au chapitre *Croissante et majorée*. Elles ont la même limite $\ell$.
3. **Choisir.** On prend pour $\varphi(1)$ un rang dont le terme est dans $[a_1\,; b_1]$. Une fois $\varphi(n)$ choisi, on prend pour $\varphi(n + 1)$ le plus petit rang **plus grand que** $\varphi(n)$ dont le terme est dans $[a_{n+1}\,; b_{n+1}]$. Il en existe un, car ce tronçon contient les termes d'une infinité de rangs. $\varphi$ est strictement croissante.
4. **Conclure.** Pour tout $n \geq 1$, $a_n \leq u_{\varphi(n)} \leq b_n$. Les deux bouts tendent vers $\ell$, donc, par le théorème des gendarmes, $u_{\varphi(n)}$ tend vers $\ell$.
:::

La preuve ne fabrique pas de formule pour $\varphi$. Elle montre qu'à chaque étape, un choix est possible. L'extraite obtenue n'est pas unique, et la suite de départ n'a aucune raison de converger.

:::exemple titre="Choisir les signaux à la main"
Les premiers signaux sont $14 ; 5 ; 3 ; 13 ; 7 ; 6{,}5 ; 2 ; 6{,}8$. Les tronçons gardés sont $[0\,; 8]$, $[4\,; 8]$, $[6\,; 8]$ et $[6\,; 7]$. Quels rangs la règle de la preuve choisit-elle, en commençant par le plus petit possible ?

--- solution ---

1. Dans $[0\,; 8]$ : $u_1 = 14$ est dehors, $u_2 = 5$ convient.
2. Dans $[4\,; 8]$, après le rang $2$ : $u_5 = 7$.
3. Dans $[6\,; 8]$, après le rang $5$ : $u_6 = 6{,}5$.
4. Dans $[6\,; 7]$, après le rang $6$ : $u_8 = 6{,}8$. Les rangs sont $2 ; 5 ; 6 ; 8$.
:::

« Bornée » suffit, sans être indispensable. $u_n = n$ n'a aucune extraite convergente : toutes tendent vers $+\infty$. Mais $1 ; 0 ; 2 ; 0 ; 3 ; 0 ; \dots$, qui n'est pas bornée, en a une.

Avec un nombre fini de mesures, on garde un résultat plus modeste : si $800$ signaux se répartissent dans $64$ tronçons, l'un d'eux en contient au moins $13$, car $64 \times 12 = 768 < 800$.

:::point id=P2 type=nombre reponse="5"
Une crête de $20\,000$ m. Cette fois, on la coupe à chaque étape en **trois** parts égales, et l'on garde une part qui contient une infinité de signaux. Combien de coupes faut-il pour tenir un tronçon d'au plus $100$ m ?
:::

## Des pas minuscules {#S4}

Un loup fatigué avance vers l'est, sur une crête sans fin : $1$ km le premier jour, puis $\dfrac{1}{2}$, puis $\dfrac{1}{3}$ : le jour $n$, $\dfrac{1}{n}$ km. Au bout de mille ans, il a fait moins de $14$ km. S'approche-t-il d'un point ?

:::propriete id=prop-harmonique titre="La somme des inverses dépasse tout nombre"
Soit $S_n = 1 + \dfrac{1}{2} + \dots + \dfrac{1}{n}$. Pour tout $n \geq 1$, $S_{2n} - S_n \geq \dfrac{1}{2}$. La suite $(S_n)$ tend vers $+\infty$.
:::

:::demonstration de=prop-harmonique
1. Du rang $n + 1$ au rang $2n$, il y a $n$ termes. Le plus petit est le dernier, $\dfrac{1}{2n}$. Leur somme vaut au moins $n \times \dfrac{1}{2n} = \dfrac{1}{2}$.
2. En partant de $S_1 = 1$ et en doublant $k$ fois, on obtient $S_{2^k} \geq 1 + \dfrac{k}{2}$. La suite $(S_n)$ n'est donc pas majorée.
3. Elle est croissante et non majorée : elle tend vers $+\infty$.
:::

La garantie est généreuse. Pour dépasser $10$ km, elle demande $18$ doublements, soit $262\,144$ jours. En vrai, le loup y arrive le $12\,367$e jour. Une garantie n'est pas une prévision : elle est sûre, pas précise.

:::python
```python
somme = 0
n = 1
while 1 / n >= 0.001:
    somme = somme + 1 / n
    n = n + 1
print(n, round(somme, 3))
```
```sortie
1001 7.485
```
:::

Ce programme s'arrête quand le terme devient plus petit que $0{,}001$. Le nombre affiché n'est pas la somme : il n'y a pas de somme. Et une machine qui garde environ sept chiffres par nombre finit par se figer, à $15{,}4037$, parce que le terme ajouté se perd dans l'arrondi.

Et si le loup est enfermé ? Prenons les mêmes étapes, $\dfrac{1}{n}$ km le jour $n$, entre deux clôtures aux km $4$ et $5$. Le loup marche vers l'est jusqu'à la clôture, revient jusqu'à l'autre, et recommence. Le total de ses étapes dépasse tout nombre : chaque traversée finit par s'achever, et il y en a une infinité. Une extraite de ses positions tend vers $5$, une autre vers $4$.

:::attention
**Bornée et des écarts $u_{n+1} - u_n$ qui tendent vers $0$ : cela ne suffit pas pour converger.** Deux termes voisins très proches ne disent rien de ce qui arrivera mille rangs plus loin.
:::

:::point id=P3 type=fraction reponse="2/3"
Du rang $n + 1$ au rang $3n$, on additionne les inverses : $\dfrac{1}{n + 1} + \dots + \dfrac{1}{3n}$. En remplaçant chaque terme par le plus petit d'entre eux, quel total garantit-on, quel que soit $n$ ?
:::

## Proches entre eux {#S5}

On cherche une phrase qui dise « ça se stabilise » sans nommer la limite, et qui recale le loup fatigué. Comparer deux jours voisins ne suffit pas. Il faut comparer **tous** les jours à venir.

:::definition id=def-cauchy titre="Suite de Cauchy"
$(u_n)$ est une **suite de Cauchy** si, pour tout $\varepsilon > 0$, il existe un rang $N$ tel que, pour tous $p \geq N$ et $q \geq N$, $\lvert u_p - u_q \rvert \leq \varepsilon$.
:::

Pour prouver qu'une suite n'est **pas** de Cauchy, on nie la phrase : il existe $\varepsilon > 0$ tel que, pour tout $N$, on trouve $p, q \geq N$ avec $\lvert u_p - u_q \rvert > \varepsilon$. Le loup fatigué échoue avec $\varepsilon = 0{,}4$ : pour tout $N$, $S_{2N} - S_N \geq 0{,}5$.

:::propriete id=thm-cauchy titre="Critère de Cauchy"
Une suite de réels converge **exactement quand** elle est de Cauchy.
:::

:::demonstration de=thm-cauchy
**Si elle converge, elle est de Cauchy.** Soit $\varepsilon > 0$. Il existe $N$ tel que, pour tout $n \geq N$, $\lvert u_n - \ell \rvert \leq \dfrac{\varepsilon}{2}$. Pour $p, q \geq N$, l'inégalité triangulaire donne $\lvert u_p - u_q \rvert \leq \lvert u_p - \ell \rvert + \lvert \ell - u_q \rvert \leq \varepsilon$.

**Si elle est de Cauchy, elle converge.**

1. **Elle est bornée.** Avec $\varepsilon = 1$, il existe $N$ tel que, pour tout $n \geq N$, $\lvert u_n - u_N \rvert \leq 1$. Les termes à partir du rang $N$ sont dans $[u_N - 1\,; u_N + 1]$. Les précédents sont en nombre fini.
2. **Un candidat.** D'après le théorème de Bolzano-Weierstrass, une extraite $(u_{\varphi(m)})$ tend vers un nombre $\ell$.
3. **Toute la suite suit.** Soit $\varepsilon > 0$. Il existe $N$ tel que $\lvert u_p - u_q \rvert \leq \dfrac{\varepsilon}{2}$ pour $p, q \geq N$. Il existe $m \geq N$ tel que $\lvert u_{\varphi(m)} - \ell \rvert \leq \dfrac{\varepsilon}{2}$ ; on a alors $\varphi(m) \geq m \geq N$.
4. Soit $n \geq N$. $\lvert u_n - \ell \rvert \leq \lvert u_n - u_{\varphi(m)} \rvert + \lvert u_{\varphi(m)} - \ell \rvert \leq \dfrac{\varepsilon}{2} + \dfrac{\varepsilon}{2} = \varepsilon$.
:::

:::exemple titre="Un plafond pour une suite de Cauchy"
À partir du rang $4$, deux termes quelconques sont à $1$ au plus l'un de l'autre. On connaît $u_1 = 3$, $u_2 = 5$, $u_3 = 2$ et $u_4 = 7$. Donne un majorant de toute la suite.

--- solution ---

1. À partir du rang $4$ : $u_n \leq u_4 + 1 = 8$.
2. Avant : $3$, $5$ et $2$, tous sous $8$.
3. $8$ est un majorant. Si $u_2$ valait $15$, il faudrait prendre $15$ : les premiers termes comptent aussi.
:::

« De réels » n'est pas une politesse. Dans $\mathbb{Q}$, la suite $1 ; 1{,}4 ; 1{,}41 ; 1{,}414 ; \dots$ est de Cauchy, et n'a pas de limite parmi les fractions : $\sqrt{2}$ n'en est pas une. On dit que $\mathbb{R}$ est **complet**, et que $\mathbb{Q}$ ne l'est pas.

Le critère devient un outil dès que l'on sait additionner tous les écarts à venir.

:::propriete id=prop-geometrique titre="Des écarts qui fondent assez vite"
Soit $C \geq 0$ et $0 \leq q < 1$. Si $\lvert u_{n+1} - u_n \rvert \leq C q^n$ pour tout $n$, alors $(u_n)$ converge vers un nombre $\ell$, et $\lvert u_n - \ell \rvert \leq \dfrac{C q^n}{1 - q}$ pour tout $n$.
:::

:::demonstration de=prop-geometrique
1. Soit $p > n$. En passant par tous les termes entre $u_n$ et $u_p$ : $\lvert u_p - u_n \rvert \leq C q^n + C q^{n+1} + \dots + C q^{p-1} = C q^n \times \dfrac{1 - q^{p-n}}{1 - q} \leq \dfrac{C q^n}{1 - q}$.
2. $\dfrac{C q^n}{1 - q}$ tend vers $0$ et décroît. Soit $\varepsilon > 0$ : il existe $N$ tel que $\dfrac{C q^N}{1 - q} \leq \varepsilon$. Pour $p > n \geq N$, $\lvert u_p - u_n \rvert \leq \varepsilon$ : la suite est de Cauchy, donc elle converge.
3. On fixe $n$ et l'on fait tendre $p$ vers $+\infty$. Les inégalités larges passent à la limite : $\lvert \ell - u_n \rvert \leq \dfrac{C q^n}{1 - q}$.
:::

:::exemple titre="Le loup économe"
Le jour $n$, un loup se déplace d'au plus $\dfrac{8}{2^n}$ km. Le soir du jour $10$, de combien peut-il encore s'éloigner de sa position ?

--- solution ---

1. Il reste au plus $\dfrac{8}{2^{11}} + \dfrac{8}{2^{12}} + \dots = \dfrac{8}{2^{11}} \times 2 = \dfrac{8}{2^{10}}$ km.
2. C'est $0{,}0078$ km, environ $7{,}8$ m. Il a un gîte, et l'on sait à $7{,}8$ m près où il est, sans l'avoir vu.
:::

:::finance sans_donnees="exemple fictif : un programme de prix lancé avec 100, 200, 400 et 800 étapes"
Un programme affiche $4{,}20$ ; $4{,}12$ ; $4{,}08$ ; $4{,}06$ € quand on double le nombre d'étapes. Les écarts sont divisés par $2$ à chaque fois. **Si** cela continue, il reste au plus $0{,}01 + 0{,}005 + \dots = 0{,}02$ €, et le prix va vers $4{,}04$ €. Un autre programme affiche des écarts qui ne diminuent pas à ce rythme : le dernier écart, même petit, ne garantit rien.
:::

:::point id=P4 type=fraction reponse="3/16"
On sait que $\lvert u_{n+1} - u_n \rvert \leq \dfrac{3}{2^n}$ pour tout $n$. À quelle distance de $u_5$ la limite se trouve-t-elle, au plus ? Donne une fraction.
:::

## Comme un quant {#S6}

Un quant, c'est quelqu'un qui utilise les maths pour décider sur les marchés. On lui demande rarement un théorème. On lui demande si un résultat est juste, et à combien près, quand personne ne connaît la réponse.

:::exemple titre="À un cheveu d'un entier"
Soit $d_n$ la distance de $\sqrt{n}$ à l'entier le plus proche. L'écart entre $d_n$ et $d_{n+1}$ tend vers $0$. La suite converge-t-elle ?

--- solution ---

**Y penser.** Elle est bornée et ses pas fondent : c'est le loup enfermé. On cherche deux extraites. Aux carrés, $d_{k^2} = 0$. À mi-chemin, $\sqrt{k^2 + k} - k = \dfrac{k}{\sqrt{k^2 + k} + k}$ tend vers $\dfrac{1}{2}$.

**Le dire.** « Aux carrés, elle vaut $0$ ; à mi-chemin, elle tend vers un demi. Deux extraites, deux limites : elle ne converge pas. »
:::

:::exemple titre="Vos deux derniers calculs diffèrent d'un millième"
« C'est donc juste à un millième ? »

--- solution ---

**Y penser.** Un petit écart ne borne pas ce qui reste. Avec des écarts en $\dfrac{1}{n}$, le total à venir dépasse tout nombre. Avec des écarts au moins divisés par $2$ à chaque fois, il est au plus égal au dernier écart.

**Le dire.** « Deux résultats voisins proches ne prouvent rien. Montre-moi à quelle vitesse les écarts diminuent, et je te dirai l'erreur garantie. »
:::

:::resume
- **Une infinité de fois** : après n'importe quel rang, il en reste un. **À partir d'un rang** : après, il n'y a plus que cela.
- Une **suite extraite** garde des rangs strictement croissants, sans s'arrêter. $\varphi(n) \geq n$.
- Une extraite d'une suite convergente a la même limite. Deux extraites de limites différentes : pas de limite.
- **Bolzano-Weierstrass** : toute suite bornée a une extraite convergente. On coupe en deux, on garde une infinité de termes, on recommence.
- Des écarts qui tendent vers $0$ ne suffisent pas, même pour une suite bornée.
- **Cauchy** : deux termes quelconques, après un certain rang, sont à $\varepsilon$ au plus l'un de l'autre. Dans $\mathbb{R}$, cela équivaut à converger.
- Si $\lvert u_{n+1} - u_n \rvert \leq C q^n$ avec $0 \leq q < 1$, il reste au plus $\dfrac{C q^n}{1 - q}$ jusqu'à la limite.
:::

:::references
- [exo7-analyse] couvre : suites, limites, suites adjacentes, théorème de Bolzano-Weierstrass, en français. Ce livre dit « sous-suite » ou « suite extraite ».
:::
