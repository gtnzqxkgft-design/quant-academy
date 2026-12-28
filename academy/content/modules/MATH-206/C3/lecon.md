## Signer pour toute tolérance {#S1}

:::presentation
« Tendre vers » : tu connais les mots, le jeu de la marge et du rang, les règles de calcul. Ici, tu passes de l'autre côté : tu écris la preuve. Une preuve de limite est un contrat. L'adversaire annonce une marge, tu réponds par un rang, et ta réponse doit être prête avant qu'il parle. Tu apprendras à la trouver au brouillon, à la rédiger à l'endroit, à remplacer un écart pénible par un plus simple. Puis tu changeras de camp, pour prouver qu'une suite n'a aucune limite. À la fin, tu sauras si l'on peut garantir un bras robot sans connaître la tolérance du client.
:::

:::objectifs
- Écrire une preuve complète qu'une suite tend vers un nombre, avec $\varepsilon$ et $N$.
- Majorer un écart pour obtenir un rang sans résoudre d'inéquation difficile.
- Démontrer qu'une limite est unique, et qu'une suite convergente est bornée.
- Écrire la négation de « $(u_n)$ converge », et prouver qu'une suite diverge.
- Prouver qu'une suite tend vers $+\infty$ en la minorant.
:::

L'atelier, ses bras robots et son client sont des exemples fictifs.

Un client veut un bras dont la pointe se pose à $5$ mm. Il ne connaît pas encore sa tolérance, et demande une garantie valable pour **toute** tolérance qu'il écrira. L'essayer à $0{,}01$ mm ne suffit donc pas. Il faut une réponse écrite d'avance.

:::definition id=def-limite titre="Limite, convergence, divergence"
La suite $(u_n)$ **tend vers** le réel $\ell$ si, pour tout $\varepsilon > 0$, il existe un rang $N$ tel que, pour tout $n \geq N$, on a $\lvert u_n - \ell \rvert \leq \varepsilon$.

Une suite **converge** si elle tend vers un réel. Sinon, elle **diverge**.
:::

Trois lettres, trois rôles, dans cet ordre. $\varepsilon$ est la marge : l'adversaire la choisit. $N$ est ta réponse : il dépend de $\varepsilon$. $n$ est un rang quelconque après $N$ : personne ne le choisit, la suite doit tenir pour tous. « Diverger » ne veut donc pas dire « partir à l'infini » : $(-1)^n$ diverge aussi, sans aller nulle part.

:::exemple titre="Une réponse pour toute marge"
Un bras d'entraînement vise $2$ mm et se trouve à $\dfrac{2n + 1}{n + 3}$ mm après $n$ corrections. Quel rang répondre à la marge $\varepsilon$ ?

--- solution ---

1. L'écart vaut $\left\lvert \dfrac{2n + 1 - 2(n + 3)}{n + 3} \right\rvert = \dfrac{5}{n + 3}$.
2. $\dfrac{5}{n + 3} \leq \varepsilon$ équivaut à $n \geq \dfrac{5}{\varepsilon} - 3$.
3. À $0{,}1$ mm, cela donne $n \geq 47$. À $0{,}02$ mm, $n \geq 247$. La formule répond à tout le monde.
:::

:::point id=P1 type=nombre reponse="79"
Quel est le plus petit rang à partir duquel **tous** les termes de $u_n = 3 + \dfrac{4}{n + 1}$ sont à au plus $0{,}05$ de $3$ ?
:::

## Le brouillon et la copie {#S2}

:::methode titre="Deux feuilles, deux sens"
1. **Brouillon**, à l'envers. Calcule l'écart $\lvert u_n - \ell \rvert$. Demande-toi à partir de quel $n$ il passe sous $\varepsilon$. Tu obtiens une formule pour $N$.
2. **Copie**, à l'endroit. « Soit $\varepsilon > 0$. On choisit un entier $N \geq \dots$ Soit $n \geq N$. Alors $\lvert u_n - \ell \rvert \leq \dots \leq \varepsilon$. »
3. Conclus : $\varepsilon$ était quelconque, donc $(u_n)$ tend vers $\ell$.
:::

Un entier plus grand que $\dfrac{5}{\varepsilon}$ existe toujours, parce que $\mathbb{R}$ est archimédien, comme tu l'as démontré au chapitre *Le trou à la place de racine de 2*. La copie n'a pas à raconter comment la formule a été trouvée. Elle doit seulement vérifier qu'elle convient.

:::exemple titre="La copie du bras d'entraînement"
Démontrer que $u_n = \dfrac{2n + 1}{n + 3}$ tend vers $2$.

--- solution ---

1. Soit $\varepsilon > 0$.
2. On choisit un entier $N \geq \dfrac{5}{\varepsilon}$.
3. Soit $n \geq N$. Alors $\lvert u_n - 2 \rvert = \dfrac{5}{n + 3} \leq \dfrac{5}{n} \leq \dfrac{5}{N} \leq \varepsilon$.
4. $\varepsilon$ était quelconque : $(u_n)$ tend vers $2$.
:::

Pour $\varepsilon = 0{,}01$, cette copie répond $500$, alors que $497$ suffisait. Ce n'est pas une faute : la définition demande **un** rang, pas le plus petit.

:::attention
« Prenons $\varepsilon = 0{,}01$ » n'est pas le début d'une preuve : c'est un exemple. Et « il existe un rang $N$ qui marche pour toutes les marges à la fois » est une autre phrase, vraie seulement pour les suites qui finissent constantes.
:::

:::point id=P2 type=expression variables=m reponse="7/(2*m)"
Au brouillon, tu as trouvé que l'écart est au plus $\dfrac{7}{2n}$ pour $n \geq 1$. La marge s'appelle $m$. À partir de quelle valeur de $n$, écrite avec $m$, a-t-on $\dfrac{7}{2n} \leq m$ ?
:::

## Remplacer l'écart par plus grand et plus simple {#S3}

$u_n = \dfrac{4n^2 + n}{n^2 + 5}$ vaut exactement $4$ au rang $20$, puis repart. Son écart est $\dfrac{\lvert n - 20 \rvert}{n^2 + 5}$. Il passe sous $0{,}01$ au rang $18$, en ressort au rang $28$, et n'y revient pour de bon qu'au rang $73$. Entrer dans le couloir n'est pas y rester. Et résoudre exactement l'inéquation serait pénible.

:::propriete id=prop-majorer titre="Majorer suffit"
Si, à partir d'un certain rang, $\lvert u_n - \ell \rvert \leq v_n$, et si $(v_n)$ tend vers $0$, alors $(u_n)$ tend vers $\ell$.
:::

:::demonstration de=prop-majorer
**Idée.** Quand le grand est sous la marge, le petit y est aussi. Soit $\varepsilon > 0$.

1. La majoration est vraie à partir d'un rang $N_1$.
2. Comme $(v_n)$ tend vers $0$, il existe $N_2$ tel que $v_n \leq \varepsilon$ dès que $n \geq N_2$.
3. Soit $N = \max(N_1, N_2)$, le plus grand des deux. Pour tout $n \geq N$, $\lvert u_n - \ell \rvert \leq v_n \leq \varepsilon$.
:::

:::exemple titre="Le bras qui ressort"
Démontrer que $u_n = \dfrac{4n^2 + n}{n^2 + 5}$ tend vers $4$.

--- solution ---

1. Soit $\varepsilon > 0$. On choisit un entier $N$ tel que $N \geq 20$ et $N \geq \dfrac{1}{\varepsilon}$.
2. Soit $n \geq N$. Comme $n \geq 20$, l'écart vaut $\dfrac{n - 20}{n^2 + 5}$.
3. On grandit le haut et on rétrécit le bas : $\dfrac{n - 20}{n^2 + 5} \leq \dfrac{n}{n^2} = \dfrac{1}{n} \leq \dfrac{1}{N} \leq \varepsilon$.
4. $\varepsilon$ était quelconque : $(u_n)$ tend vers $4$. Pour $0{,}01$, la copie répond $100$ ; le plus petit rang était $73$.
:::

:::attention
Une majoration peut être vraie et inutile : $\dfrac{n}{n + 5} \leq 1$ ne passera jamais sous $0{,}01$. Une autre peut être commode et fausse : $\dfrac{5}{n - 3}$ est plus **grand** que $\dfrac{5}{n}$. On répare avec $n - 3 \geq \dfrac{n}{2}$, vrai dès $n = 6$ : l'écart est au plus $\dfrac{10}{n}$.
:::

Un programme peut-il éviter tout cela ? Celui-ci cherche le premier rang où l'écart passe sous $0{,}01$.

:::python
```python
# distance à la cible
def ecart(n):
    u = (4*n*n + n) / (n*n + 5)
    return abs(u - 4)

n = 1
# tant qu'on est trop loin
while ecart(n) > 0.01:
    n = n + 1
print(n)
```
```sortie
18
```
:::

Il trouve la première entrée, pas le dernier retour. Et même en testant un milliard de rangs, il ne dirait rien des suivants.

En physique, on majore sans cesse. En supposant la pesanteur constante jusqu'à l'altitude $h$, on se trompe de $\dfrac{h(2R + h)}{(R + h)^2}$, en proportion de sa valeur au sol, où $R \approx 6\,400$ km est le rayon de la Terre. On remplace cette fraction par $\dfrac{2h}{R}$, plus grande et plus simple : en dessous de $32$ km, l'erreur est d'au plus $1\,\%$.

:::point id=P3 type=nombre reponse="3"
Pour $n \geq 9$, on peut majorer $\dfrac{2n + 9}{n^2}$ par $\dfrac{c}{n}$, où $c$ est un entier. Quel est le plus petit $c$ que l'on obtient en remplaçant le $9$ du haut par $n$ ?
:::

## Une seule arrivée, et des termes rangés {#S4}

Jusqu'ici, $\varepsilon$ était imposé. Quand la limite est **déjà connue**, elle répond à toutes les marges : c'est alors toi qui choisis celle qui t'arrange.

:::propriete id=prop-unicite titre="Unicité de la limite"
Une suite a **au plus une** limite.
:::

:::demonstration de=prop-unicite
**Idée.** Deux couloirs assez étroits, autour de deux nombres différents, ne se touchent pas. Supposons que $(u_n)$ tende vers $\ell$ et vers $\ell'$, avec $d = \lvert \ell - \ell' \rvert > 0$.

1. On choisit $\varepsilon = \dfrac{d}{3}$. Il existe $N_1$ pour $\ell$ et $N_2$ pour $\ell'$.
2. Au rang $n = \max(N_1, N_2)$, les deux promesses tiennent. Par l'inégalité triangulaire, $d \leq \lvert \ell - u_n \rvert + \lvert u_n - \ell' \rvert \leq \dfrac{2d}{3}$.
3. C'est impossible pour $d > 0$. Donc $\ell = \ell'$.
:::

Avec $\varepsilon = d$, on aurait obtenu $d \leq 2d$ : vrai, et sans intérêt. Une marge trop large ne réfute rien.

:::definition id=def-bornee titre="Suite bornée"
$(u_n)$ est **bornée** s'il existe un nombre $M$ tel que $\lvert u_n \rvert \leq M$ pour tout $n$.
:::

:::propriete id=prop-bornee titre="Convergente, donc bornée"
Toute suite convergente est bornée.
:::

:::demonstration de=prop-bornee
**Idée.** Ranger le début à part : il est fini. Soit $\ell$ la limite.

1. On choisit $\varepsilon = 1$ : il existe $N$ tel que $\lvert u_n - \ell \rvert \leq 1$ pour tout $n \geq N$.
2. Pour ces rangs, $\lvert u_n \rvert \leq \lvert u_n - \ell \rvert + \lvert \ell \rvert \leq \lvert \ell \rvert + 1$.
3. Avant $N$, il n'y a que $\lvert u_0 \rvert, \dots, \lvert u_{N-1} \rvert$. Soit $M$ le plus grand nombre de cette liste, complétée par $\lvert \ell \rvert + 1$. Alors $\lvert u_n \rvert \leq M$ pour tout $n$.
:::

Un terme à un milliard n'empêche donc rien : il est au début, et le début est fini. Par contraposée, une suite qui n'est pas bornée diverge. La réciproque est fausse : $(-1)^n$ est bornée, et diverge.

:::point id=P4 type=nombre reponse="0.6"
$(u_n)$ tend vers $8$. Tu veux en tirer que $u_n \geq 7{,}4$ à partir d'un certain rang. Quelle est la **plus grande** marge $\varepsilon$ qui suffit ?
:::

## Prouver qu'il n'y a pas de limite {#S5}

:::definition id=def-negation titre="Ne tendre vers aucun réel"
$(u_n)$ diverge si, pour tout réel $\ell$, il existe $\varepsilon > 0$ tel que, pour tout rang $N$, il existe $n \geq N$ avec $\lvert u_n - \ell \rvert > \varepsilon$.
:::

Chaque « pour tout » est devenu « il existe », chaque « il existe » est devenu « pour tout », et l'inégalité s'est retournée. L'ordre des lettres n'a pas bougé. En pratique, il est plus court de raisonner par l'absurde : on suppose qu'il y a une limite, on ne lui demande pas son nom, et on choisit la marge.

:::exemple titre="Tous les candidats d'un seul coup"
Démontrer que $u_n = (-1)^n$ diverge.

--- solution ---

1. Supposons que $(u_n)$ tende vers un réel $\ell$. On choisit $\varepsilon = \dfrac{1}{2}$ : il existe $N$ tel que $\lvert u_n - \ell \rvert \leq \dfrac{1}{2}$ pour tout $n \geq N$.
2. Pour $n \geq N$, deux voisins vérifient $\lvert u_{n+1} - u_n \rvert \leq \lvert u_{n+1} - \ell \rvert + \lvert \ell - u_n \rvert \leq 1$.
3. Or $\lvert u_{n+1} - u_n \rvert = 2$. Contradiction : aucun réel ne convient.
:::

:::attention
« Presque tous » n'est pas « tous, à partir d'un rang ». Soit $u_n = 1$ si $n$ est une puissance de $2$, et $0$ sinon. Parmi le premier million de termes, $20$ seulement valent $1$. Mais une autre puissance de $2$ attend toujours plus loin : la suite n'a pas de limite.
:::

:::finance sans_donnees="exemple fictif : un solde qui alterne entre deux montants"
Un solde vaut $100$ € les jours pairs et $0$ € les jours impairs. Sa moyenne est $50$ €, et pourtant il ne tend pas vers $50$ € : à $49$ € près, aucun jour ne convient. Dire d'une grandeur qu'elle est « stable en moyenne » ne dit pas qu'elle se stabilise.
:::

:::point id=P5 type=nombre reponse="0.1"
Une suite vaut $3$ aux rangs pairs et $3{,}4$ aux rangs impairs. Tu supposes qu'elle a une limite, et tu compares deux voisins. Quelle est la plus grande marge, **avec une seule décimale**, qui donne une contradiction ?
:::

## Plus haut que tout plancher {#S6}

:::definition id=def-infini titre="Tendre vers plus l'infini"
$(u_n)$ **tend vers $+\infty$** si, pour tout réel $A$, il existe un rang $N$ tel que, pour tout $n \geq N$, on a $u_n \geq A$.
:::

$A$ est un plancher, que l'adversaire monte autant qu'il veut. $+\infty$ n'est pas un nombre : une suite qui tend vers $+\infty$ diverge. Pour majorer un écart, on le remplaçait par plus grand ; ici, on **minore** la suite par plus petit et plus simple.

:::exemple titre="Éponger le terme qui gêne"
Démontrer que $u_n = n^2 - 10n$ tend vers $+\infty$.

--- solution ---

1. Soit $A$ un réel. On choisit un entier $N$ tel que $N \geq 20$ et $\dfrac{N^2}{2} \geq A$.
2. Soit $n \geq N$. Comme $n \geq 20$, $10n \leq \dfrac{n^2}{2}$.
3. Donc $u_n \geq n^2 - \dfrac{n^2}{2} = \dfrac{n^2}{2} \geq \dfrac{N^2}{2} \geq A$.
4. Pour $A = 1\,000$, la copie répond $45$. Le plus petit rang est $38$ : au rang $37$, la suite vaut $999$.
:::

:::attention
« Non majorée » et « tend vers $+\infty$ » sont deux phrases différentes. La suite qui vaut $n$ si $n$ est pair, et $1$ sinon, dépasse tout nombre, mais retombe sans cesse sous le plancher $2$. Dépasser n'est pas rester au-dessus.
:::

:::point id=P6 type=nombre reponse="12"
À partir de quel rang $n \geq 1$ a-t-on $n^2 - 6n \geq \dfrac{n^2}{2}$ ?
:::

## Comme un quant {#S7}

Une question sur les limites se traite avec trois réflexes.

:::methode titre="Trois réflexes"
1. **Qui choisit la marge ?** L'adversaire, si tu dois démontrer une limite. Toi, si la limite est connue, ou si tu veux la réfuter.
2. **Entrer ou rester ?** Une entrée dans le couloir, un maximum atteint, un essai réussi ne disent rien de la suite.
3. **Combien d'intrus ?** Converger, c'est n'avoir qu'un nombre **fini** de termes hors de chaque couloir.
:::

:::exemple titre="Un paquet de cartes infini"
On mélange les termes d'une suite convergente, sans en perdre ni en ajouter. La limite change-t-elle ?

--- solution ---

1. Prends un couloir quelconque autour de la limite. Hors de lui, il n'y avait qu'un nombre fini de termes, disons $12$.
2. Après le mélange, ce sont les mêmes termes, à d'autres places : il y en a encore $12$ dehors, donc l'un d'eux est le dernier.
3. Après lui, tous les termes sont dans le couloir. La limite n'a pas changé.
4. En deux phrases : « Converger, c'est n'avoir qu'un nombre fini de termes hors de chaque couloir. Mélanger ne change pas ce nombre. »
:::

:::resume
- Limite : pour tout $\varepsilon > 0$, il existe $N$ tel que, pour tout $n \geq N$, $\lvert u_n - \ell \rvert \leq \varepsilon$.
- Brouillon à l'envers, copie à l'endroit. La première ligne de la copie est « Soit $\varepsilon > 0$ ».
- Un rang suffit, pas le plus petit : majore l'écart par plus grand et plus simple.
- Limite unique : $\varepsilon = \dfrac{\lvert \ell - \ell' \rvert}{3}$. Convergente, donc bornée : $\varepsilon = 1$. La réciproque est fausse.
- Divergence : une seule marge bien choisie élimine tous les candidats.
- $+\infty$ : pour tout plancher $A$, il existe $N$ tel que $u_n \geq A$ pour tout $n \geq N$.
:::

:::references
- [exo7-analyse] couvre : suites, limites, théorème de convergence ; en français.
- [lehman-mcs] couvre : conseils pour rédiger une preuve, très progressif ; en anglais.
:::
