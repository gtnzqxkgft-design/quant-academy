## Tout expliquer {#S1}

:::presentation
Une famille de modèles contient souvent une infinité de réglages. Pourtant, sur un nombre fixé de points, elle ne produit qu'un nombre fini de réponses. Tu apprends à les compter, à résumer ce compte par une dimension, puis à en tirer une garantie sur l'erreur vraie.
:::

:::objectifs
- Dire si une famille sépare des points de toutes les façons.
- Démontrer que la dimension des droites du plan vaut 3.
- Calculer le plafond de Sauer.
- Lire une borne qui dépend de la dimension, et voir quand elle est vide.
:::

## Toutes les étiquettes {#S2}

:::definition id=def-separer titre="Séparer de toutes les façons"
Un étiquetage donne « + » ou « − » à chaque point. Il y en a $2^n$ sur $n$ points. Une famille **sépare** ces points de toutes les façons si, pour chacun des $2^n$ étiquetages, elle contient un modèle qui le réalise. On dit aussi qu'elle **pulvérise** ces points.
:::

Le modèle peut changer d'un étiquetage à l'autre. Les points, eux, ne bougent pas.

:::point id=P1 type=nombre reponse="16"
Combien d'étiquetages différents existe-t-il sur 4 points ?
:::

## La dimension d'une famille {#S3}

:::definition id=def-dimension titre="Dimension de Vapnik-Tchervonenkis"
C'est le plus grand nombre $d$ tel qu'il existe un groupe de $d$ points que la famille sépare de toutes les façons. Si ce nombre n'a pas de maximum, la dimension est infinie.
:::

:::propriete id=prop-droites titre="Les séparateurs linéaires"
Les droites du plan ont une dimension de 3. Avec $d$ mesures, les séparateurs linéaires, nombre fixe compris, ont une dimension de $d + 1$.
:::

:::demonstration de=prop-droites
**Au moins 3.** Prends A(0 ; 0), B(1 ; 0), C(0 ; 1), et le score $s = ax + by + c$. Choisis les trois scores voulus. Alors $c = s(A)$, $a = s(B) - c$ et $b = s(C) - c$. Les huit étiquetages sont donc réalisés.

**Pas plus de 3.** Prends quatre points quelconques $P_1, \dots, P_4$. On cherche quatre nombres $\lambda_i$, non tous nuls, avec $\sum \lambda_i = 0$ et $\sum \lambda_i P_i = 0$. Cela fait trois équations (une pour la somme, deux pour les coordonnées) et quatre inconnues : il existe une solution non nulle.

Donne « + » aux points où $\lambda_i > 0$, et « − » aux autres. Suppose qu'une droite réalise cet étiquetage. Les deux conditions entraînent $\sum \lambda_i s(P_i) = 0$. Pourtant, chaque terme est positif ou nul : $\lambda_i$ et $s(P_i)$ ne sont jamais de signes contraires. De plus, l'un des $\lambda_i$ est strictement positif, avec un score strictement positif. La somme est donc strictement positive. C'est une contradiction.

**Avec $d$ mesures, au moins $d + 1$.** Prends l'origine et les $d$ points dont une coordonnée vaut 1 et les autres 0. Le score voulu à l'origine fixe le nombre fixe $c$. Puis chaque autre point fixe un poids : son score voulu, moins $c$. Tous les étiquetages de ces $d + 1$ points sont donc réalisés.

**Avec $d$ mesures, pas plus de $d + 1$.** Prends $d + 2$ points quelconques. On a $d + 1$ équations (une pour la somme, $d$ pour les coordonnées) et $d + 2$ inconnues $\lambda_i$. Il existe encore une solution non nulle, et la même contradiction.
:::

:::attention
Le nombre de réglages n'est pas la dimension. Prends un seul réglage $w$, et la réponse 1 quand la partie entière de $w \times x$ est impaire. Aux points $1, 1/2, 1/4, \dots$, les réponses sont les chiffres de $w$ écrit en base 2. Tous les étiquetages sortent, pour autant de points que l'on veut : la dimension est infinie.
:::

:::point id=P2 type=nombre reponse="6"
Un séparateur linéaire sur 5 mesures, avec un nombre fixe. Quelle est sa dimension ?
:::

## Compter les étiquetages {#S4}

:::propriete id=prop-sauer titre="Lemme de Sauer"
Une famille de dimension $d$ réalise, sur $n$ points, au plus $S(n, d) = \binom{n}{0} + \binom{n}{1} + \dots + \binom{n}{d}$ étiquetages.
:::

:::demonstration de=prop-sauer
On raisonne par récurrence sur $n$. Sans point, il y a un seul étiquetage, vide. En dimension 0, aucun point ne reçoit les deux signes : il y a au plus un étiquetage.

Sinon, efface le dernier point. Soit $G$ l'ensemble des étiquetages raccourcis, sans doubles. Soit $H$ ceux qui venaient de deux étiquetages à la fois. Le total vaut $|G| + |H|$.

$G$ a une dimension d'au plus $d$, donc $|G| \le S(n-1, d)$. Dans $H$, le dernier point est libre. Si $H$ séparait $k$ points, la famille séparerait ces $k$ points et le dernier, soit $k + 1$. Donc $k \le d - 1$, et $|H| \le S(n-1, d-1)$.

Enfin, $\binom{n-1}{i} + \binom{n-1}{i-1} = \binom{n}{i}$. En additionnant, $S(n-1, d) + S(n-1, d-1) = S(n, d)$.
:::

Ce résultat a plusieurs auteurs. Vapnik et Tchervonenkis l'énoncent en 1968 sans démonstration, puis publient la preuve en 1971. Sauer et Shelah y arrivent chacun de leur côté en 1972.

:::propriete id=prop-puissance titre="Une puissance, plus un doublement"
Si $n \ge d \ge 1$, alors $S(n, d) \le \left(\frac{en}{d}\right)^d$.
:::

:::demonstration de=prop-puissance
Comme $d/n \le 1$, on a $(d/n)^d \le (d/n)^i$ pour $i \le d$. Donc $(d/n)^d\, S(n, d) \le \sum_{i=0}^{n} \binom{n}{i} (d/n)^i = (1 + d/n)^n \le e^d$. On divise par $(d/n)^d$.
:::

:::point id=P3 type=nombre reponse="21"
Une famille de dimension 1, et 20 points. Quel est le plafond de Sauer ?
:::

## Une borne tirée du comptage {#S5}

:::propriete id=prop-borne titre="Borne par la dimension"
La famille est fixée avant de voir les données, et les $n \ge d$ exemples sont tirés indépendamment, de la même façon. Avec une probabilité d'au moins $1 - \delta$, pour **tous** les modèles de la famille à la fois :

erreur vraie $\le$ erreur mesurée $+ \sqrt{\frac{2L}{n}} + \sqrt{\frac{\ln(1/\delta)}{2n}}$, avec $L = d\left(1 + \ln\frac{n}{d}\right)$.
:::

On admet cette borne. Son idée : une famille infinie ne donne qu'un nombre fini d'étiquetages sur $n$ points. $L$ majore le logarithme de ce nombre, et joue le rôle qu'avait le logarithme du nombre de modèles pour une famille finie.

Pour les droites du plan et $\delta = 0{,}05$, la marge vaut environ 0,64 avec 100 exemples, 0,24 avec 1 000, et 0,09 avec 10 000.

:::attention
Avoir plus d'exemples que la dimension ne suffit pas. La partie principale dépasse déjà 1 quand $n$ est inférieur à environ $5{,}4 \times d$. Pour $d = 100$ et $n = 200$, elle vaut environ 1,30.

Quand la dimension atteint ou dépasse le nombre d'exemples, le comptage laisse même les $2^n$ étiquetages possibles. En prenant directement le logarithme de $2^n$ pour $L$, la partie principale vaut $\sqrt{2 \ln 2} \approx 1{,}18$. Dans tous ces cas, la borne reste vraie, mais elle n'apprend rien, car une erreur ne dépasse pas 1.
:::

:::methode titre="Lire une borne"
1. Vérifier que la famille était fixée avant de voir les données.
2. Comparer le nombre d'exemples à la dimension : à moins de cinq fois environ, la borne est vide.
3. Ajouter la marge à l'erreur mesurée.
4. Si le total approche ou dépasse 1, conclure que la borne ne dit rien, et mesurer sur un test neuf.
:::

:::point id=P4 type=nombre reponse="0.3"
$L = 4{,}5$ et $n = 100$. Combien vaut $\sqrt{2L/n}$ ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Que pouvez-vous promettre au client ? »"
Un cas inventé : famille de dimension 40, 2 000 exemples, 3 % d'erreur mesurée, $\delta = 0{,}05$.

--- solution ---

On calcule $L = 40 \times (1 + \ln 50) \approx 196{,}5$. La partie principale vaut $\sqrt{393/2\,000} \approx 0{,}44$, et la confiance ajoute environ $0{,}03$. L'erreur vraie est donc d'au plus 50 % environ.

En deux phrases : « La borne garantit au plus 50 % d'erreur, ce qui ne rassure personne sur une question à deux réponses. Elle vaut pour le pire cas, donc je promets plutôt un chiffre mesuré sur un test neuf, avec sa marge. »
:::

## Récapitulatif {#S7}

:::resume
- Séparer des points, c'est réaliser tous leurs étiquetages.
- La dimension demande un bon groupe de points, pas tous.
- Pour les droites du plan, elle vaut 3. Avec $d$ mesures, $d + 1$.
- Un seul réglage peut donner une dimension infinie.
- Au-delà de $d$ points, le compte suit une puissance.
- La marge baisse avec $n$, monte avec $d$, et peut être vide.
:::

:::references
- [stanford-cs229] couvre : un cours avancé d'apprentissage automatique. En anglais.
- [ng-cs229-2019] couvre : le passage de Hoeffding à une famille finie, point de départ de ce chapitre. En anglais.
- [arxiv-2601-00528] couvre : les dates du lemme de Sauer et l'indépendance des travaux de Sauer et de Shelah. En anglais.
- [dwork-2015] couvre : les garanties usuelles supposent une analyse fixée avant de voir les données. En anglais.
:::
