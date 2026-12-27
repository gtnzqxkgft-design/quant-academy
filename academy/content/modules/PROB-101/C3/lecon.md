## Favorables sur possibles {#S1}

:::presentation
Tu sais décrire un événement et compter des issues. Il reste à réunir les deux : transformer un comptage en probabilité. Ce chapitre répond à des questions que tout quant croise un jour. Un contrôle par sondage a-t-il des chances de trouver l'erreur ? Si je teste vingt idées sans valeur, combien paraîtront bonnes par hasard ? Pourquoi deux personnes d'un petit groupe ont-elles si souvent le même anniversaire ? Une même méthode revient partout : choisir des issues qui se valent, compter les favorables, et passer par « aucun » dès qu'on lit « au moins un ».
:::

:::objectifs
- Calculer une probabilité comme « favorables sur possibles », en choisissant des issues de même probabilité.
- Calculer la probabilité d'un tirage avec ou sans remise, à l'aide des combinaisons.
- Calculer « au moins un » en passant par « aucun ».
- Estimer la probabilité d'une coïncidence dans un groupe.
- Calculer quand les issues n'ont pas toutes la même probabilité.
:::

La roulette et la règle du Loto sont réelles. Pour les anniversaires, on suppose $365$ jours équiprobables, sans 29 février. Toutes les autres situations sont fictives, avec des valeurs plausibles.

:::propriete id=prop-equiproba titre="Équiprobabilité"
Quand toutes les issues d'un univers fini ont la même probabilité, on parle d'**équiprobabilité**, et pour tout événement $A$ :
$$P(A) = \dfrac{\text{nombre d'issues favorables}}{\text{nombre d'issues possibles}}.$$
:::

:::demonstration de=prop-equiproba
**Idée.** Partager le total $1$ en parts égales. S'il y a $n$ issues de même probabilité, chacune vaut $\dfrac{1}{n}$, puisque leur somme est $1$. Un événement qui contient $f$ issues a donc pour probabilité $f \times \dfrac{1}{n} = \dfrac{f}{n}$.
:::

Cette formule a une condition, et presque toutes les erreurs viennent de là : les issues doivent avoir la **même** probabilité. Quand on lance deux pièces, « deux piles », « deux faces » et « un de chaque » sont trois résultats possibles, mais « un de chaque » se produit de deux façons. Sa probabilité est $\dfrac{2}{4} = \dfrac{1}{2}$, pas $\dfrac{1}{3}$.

:::exemple titre="Un écart de 1 entre deux dés"
On lance deux dés équilibrés. Quelle est la probabilité que leurs résultats diffèrent de $1$ ?

--- solution ---

1. Issues équiprobables : les $36$ couples (premier dé ; second dé). Les six écarts possibles, de $0$ à $5$, n'ont pas la même probabilité.
2. Favorables : $(1 ; 2)$, $(2 ; 3)$, $(3 ; 4)$, $(4 ; 5)$, $(5 ; 6)$ et les cinq couples inversés, soit $10$.
3. $\dfrac{10}{36} = \dfrac{5}{18} \approx 0{,}28$.
:::

:::attention
« Soit l'action double, soit elle ne double pas : une chance sur deux. » Non. Ranger l'avenir en deux cas ne dit rien de leurs probabilités.
:::

:::finance faits="roulette_proba_rouge_pct"
Une roulette à un seul zéro compte $37$ cases : $18$ rouges, $18$ noires et le zéro, vert. La probabilité de rouge est $\dfrac{18}{37} \approx 48{,}65$ %, et non $50$ %. Personne ne sent cet écart en jouant une soirée ; répété sur des milliers de tours, il devient un revenu régulier pour la table. Un teneur de marché (*market maker*), qui achète et revend toute la journée avec un tout petit avantage, vit de la même idée : un avantage minuscule, répété très souvent.
:::

:::point id=P1 type=nombre reponse="0.6" forme=probabilite
On tire au hasard un entier de $1$ à $100$. Quelle est la probabilité qu'il soit divisible par $2$ **ou** par $5$ ?
:::

## Compter des tirages {#S2}

:::definition id=def-tirage titre="Tirage avec remise, sans remise"
Dans un tirage **avec remise**, l'objet tiré est remis avant le tirage suivant : la situation redevient la même. Dans un tirage **sans remise**, il ne revient pas : la situation change. Tirer plusieurs objets **ensemble** revient à tirer sans remise, sans tenir compte de l'ordre.
:::

Une urne contient $5$ boules, dont $2$ gagnantes. Avec remise, la probabilité de tirer deux gagnantes de suite est $\dfrac{2 \times 2}{5 \times 5} = 0{,}16$. Sans remise, il ne reste qu'une gagnante sur quatre au second tirage : $\dfrac{2 \times 1}{5 \times 4} = 0{,}1$.

:::propriete id=prop-tirages titre="Tirage de plusieurs objets ensemble"
On tire $n$ objets ensemble parmi $N$, dont $G$ sont d'un certain type. La probabilité d'en obtenir exactement $k$ de ce type est
$$\dfrac{\binom{G}{k} \times \binom{N-G}{n-k}}{\binom{N}{n}}.$$
:::

:::demonstration de=prop-tirages
**Idée.** Compter les groupes, en haut comme en bas. Il y a $\binom{N}{n}$ groupes de $n$ objets, tous de même probabilité. Un groupe favorable se construit en deux étapes : $k$ objets parmi les $G$ du bon type, puis $n-k$ parmi les $N-G$ autres. On multiplie les deux nombres de choix, puis on divise.
:::

:::exemple titre="Exactement un défaut"
Sur $12$ obligations, $3$ vont faire défaut. On en tire $4$ au hasard. Quelle est la probabilité qu'exactement une fasse défaut ?

--- solution ---

1. Tirages : $\binom{12}{4} = 495$.
2. Favorables : $\binom{3}{1} \times \binom{9}{3} = 3 \times 84 = 252$.
3. $\dfrac{252}{495} = \dfrac{28}{55} \approx 0{,}51$.
:::

:::attention
Le même compte en haut et en bas. Pour trois rouges parmi $7$ boules dont $4$ rouges, on peut écrire $\dfrac{4 \times 3 \times 2}{7 \times 6 \times 5}$, tout avec ordre, ou $\dfrac{\binom{4}{3}}{\binom{7}{3}}$, tout sans ordre : les deux valent $\dfrac{4}{35}$. Mais $\dfrac{4 \times 3 \times 2}{\binom{7}{3}} = \dfrac{24}{35}$ mélange les deux et donne un résultat six fois trop grand.
:::

:::point id=P2 type=nombre reponse="3/8" forme=probabilite tolerance="0.005"
On tire au hasard $3$ lettres différentes parmi les huit lettres A, B, C, D, E, F, G et H. Quelle est la probabilité que A soit l'une des trois ?
:::

## Au moins un {#S3}

On lance un dé quatre fois. Quelle est la probabilité d'obtenir au moins un six ? Additionner $4 \times \dfrac{1}{6}$ est tentant, mais faux : avec sept lancers, on dépasserait $1$. L'addition compte plusieurs fois les parties où plusieurs six sortent. Le contraire, lui, est un seul cas : aucun six.

:::propriete id=prop-au-moins-un titre="Au moins un, par le contraire"
Une expérience réussit avec une probabilité $p$. On la répète $n$ fois, et aucune répétition ne dépend des autres. Alors
$$P(\text{au moins une réussite}) = 1 - (1 - p)^n.$$
:::

:::demonstration de=prop-au-moins-un
**Idée.** Le contraire de « au moins une réussite » est « $n$ échecs ». Chaque échec a pour probabilité $1 - p$. Comme aucune répétition ne dépend des autres, la proportion $1 - p$ s'applique à chaque étape : $n$ échecs de suite ont pour probabilité $(1-p) \times (1-p) \times \dots = (1-p)^n$. On retire ce nombre de $1$. La multiplication sera justifiée en détail au chapitre suivant, avec l'indépendance.
:::

Pour les quatre lancers : $1 - \left(\dfrac{5}{6}\right)^4 \approx 0{,}518$. Un pari à une chance sur deux là-dessus serait très légèrement gagnant.

:::exemple titre="Un contrôle par sondage"
Un lot de $40$ dossiers contient $4$ erreurs. On en vérifie $5$, tirés au hasard. Quelle est la probabilité de trouver au moins une erreur ?

--- solution ---

1. Contraire : les $5$ dossiers sont tous corrects, donc pris parmi les $36$ dossiers sans erreur.
2. $P(\text{aucune}) = \dfrac{\binom{36}{5}}{\binom{40}{5}} = \dfrac{376\,992}{658\,008} \approx 0{,}57$.
3. $P(\text{au moins une}) \approx 1 - 0{,}57 = 0{,}43$. Plus d'une fois sur deux, le contrôle ne trouve rien, alors qu'un dossier sur dix est faux.
:::

:::finance sans_donnees="exemple fictif : vingt stratégies sans valeur, chacune avec 5 % de chances de paraître bonne"
Exemple fictif. Une équipe teste $20$ stratégies qui ne valent rien. Chacune a $5$ % de chances de paraître bonne sur le passé, par pur hasard, sans lien avec les autres. La probabilité qu'au moins une paraisse bonne est $1 - 0{,}95^{20} \approx 0{,}64$. Presque deux fois sur trois, l'équipe présentera donc une « découverte » qui n'en est pas une. C'est pour cela qu'un quant demande toujours combien d'idées ont été essayées avant celle qu'on lui montre.
:::

La même méthode explique les coïncidences. Dans un groupe, **chaque paire** est une occasion de coïncider, et le nombre de paires grandit comme le carré du groupe.

:::propriete id=prop-collisions titre="Coïncidence dans un groupe"
$n$ personnes choisissent chacune une valeur parmi $N$ valeurs équiprobables, sans se concerter. La probabilité que deux au moins choisissent la même est
$$1 - \dfrac{N}{N} \times \dfrac{N-1}{N} \times \dots \times \dfrac{N-n+1}{N}.$$
:::

:::demonstration de=prop-collisions
**Idée.** Passer par le contraire : tous les choix sont différents. Il y a $N^n$ listes de choix, toutes de même probabilité. Les listes sans répétition sont au nombre de $N \times (N-1) \times \dots \times (N-n+1)$. On divise l'un par l'autre, facteur par facteur, puis on retire de $1$.
:::

La probabilité monte très vite avec la taille du groupe : environ $12\ \%$ pour $10$ personnes, $71\ \%$ pour $30$, $99\ \%$ pour $57$. Pour $23$ personnes, le produit vaut environ $0{,}493$ : la probabilité d'un anniversaire commun est d'environ $51\ \%$. Un groupe de $23$ personnes contient $\binom{23}{2} = 253$ paires, c'est-à-dire $253$ occasions.

:::python
```python
p = 1
for k in range(3):
    p = p * (10 - k) / 10
print(round(1 - p, 2))
```
```sortie
0.28
```
:::

Ce programme calcule la probabilité que deux personnes au moins, sur trois, choisissent le même chiffre de $0$ à $9$. En remplaçant $10$ par $365$ et $3$ par $40$, on trouve $0{,}89$ pour les anniversaires de quarante personnes.

Pour de grands nombres, une règle approchée, donnée ici sans démonstration, suffit : une première coïncidence devient plus probable qu'improbable après environ $1{,}18\sqrt{N}$ choix. Avec $4{,}3$ milliards de numéros possibles, un doublon devient probable dès $77\,000$ fichiers environ.

:::point id=P3 type=nombre reponse="0.4013" forme=probabilite tolerance="0.005"
Exemple fictif. Chaque jour, une plateforme a $5\ \%$ de chances de connaître un incident, sans dépendre des jours précédents. Quelle est la probabilité d'au moins un incident en $10$ jours ? Arrondis au centième.
:::

## Des issues inégales {#S4}

Un dé pipé, une roue aux secteurs inégaux, une décision de banque centrale : les issues n'ont pas toutes la même probabilité. « Favorables sur possibles » ne s'applique plus, mais la définition, elle, tient toujours.

:::propriete id=prop-issues titre="Additionner les probabilités des issues"
Sur un univers fini, la probabilité d'un événement est la somme des probabilités de ses issues, et le total sur tout l'univers vaut $1$. En particulier, si des issues ont des **poids** $w_1$, $w_2$, …, chacune a pour probabilité son poids divisé par la somme des poids.
:::

:::demonstration de=prop-issues
**Idée.** La première phrase est la définition d'une probabilité. Pour les poids, on cherche des probabilités proportionnelles aux poids : $p_i = c \times w_i$. Leur somme doit valoir $1$, donc $c \times (w_1 + w_2 + \dots) = 1$, et $c$ est l'inverse de la somme des poids.
:::

:::exemple titre="Un dé qui préfère les impairs"
Chaque face impaire d'un dé est deux fois plus probable que chaque face paire. Quelle est la probabilité d'obtenir au moins $5$ ?

--- solution ---

1. Poids : $2$ pour $1$, $3$ et $5$ ; $1$ pour $2$, $4$ et $6$. Total : $9$.
2. $P(5) = \dfrac{2}{9}$ et $P(6) = \dfrac{1}{9}$.
3. $P(\text{au moins } 5) = \dfrac{2}{9} + \dfrac{1}{9} = \dfrac{1}{3}$.
:::

:::attention
Le hasard n'a pas de mémoire. Après dix noirs de suite à la roulette, rouge garde exactement la même probabilité, $\dfrac{18}{37}$. « Il est dû » est un sentiment, pas un calcul. Et « le cours est bien descendu, il va forcément remonter » est la même erreur, sauf si des données montrent le contraire.
:::

:::attention
Ne confonds pas une issue et un **type** d'issue. Au Loto, la grille $1$, $2$, $3$, $4$, $5$ a exactement les mêmes chances que $7$, $19$, $23$, $31$, $44$. Elle paraît spéciale parce que les suites régulières sont peu nombreuses, pas parce que chacune est plus rare.
:::

:::point id=P4 type=nombre reponse="0.58" forme=probabilite
Un dé est pipé : le $6$ sort avec une probabilité de $0{,}3$, et les cinq autres faces ont toutes la même probabilité. Quelle est la probabilité d'obtenir un nombre **pair** ?
:::

## Comme en entretien {#S5}

Trois habitudes servent dans presque toutes les questions.

**Reformuler.** « Le plus grand de trois dés vaut $6$ » veut dire « il y a au moins un $6$ ». La probabilité est donc $1 - \left(\dfrac{5}{6}\right)^3 = \dfrac{91}{216}$.

**Essayer petit.** Quatre lettres dans quatre enveloppes, au hasard : quelle est la probabilité qu'aucune ne soit à sa place ? Avec trois lettres, deux rangements sur six conviennent. Avec quatre, neuf sur vingt-quatre : $\dfrac{3}{8}$.

**Chercher ce que le premier événement change.** On tire deux cartes d'un jeu de $52$. Sont-elles de la même couleur, rouge ou noire, une fois sur deux ? Non : la première carte manque dans sa propre couleur, et il reste $25$ cartes sur $51$. $\dfrac{25}{51} \approx 0{,}49$.

:::exemple titre="Cent passagers"
Le premier passager d'un avion de $100$ places a perdu son billet et s'assoit au hasard. Chacun des suivants prend sa place si elle est libre, sinon une place au hasard. Quelle est la probabilité que le dernier trouve sa place libre ?

--- solution ---

1. Avec $2$ places, une chance sur deux. Avec $3$ places, encore une chance sur deux.
2. Quand le dernier monte, il reste une seule place. Ce ne peut pas être celle du passager $37$ : à son arrivée, elle était déjà prise, ou il l'a prise. Il reste donc celle du premier ou celle du dernier.
3. Chaque fois qu'un passager choisit au hasard, ces deux places ont les mêmes chances d'être prises. Par symétrie, la réponse est $\dfrac{1}{2}$.
:::

:::resume
- Issues de même probabilité : $P(A)$ = favorables sur possibles. Vérifie toujours la condition.
- Tirage de plusieurs objets ensemble : des combinaisons en haut **et** en bas.
- « Au moins un » : $1 - P(\text{aucun})$. Sur $n$ répétitions qui ne dépendent pas les unes des autres : $1 - (1-p)^n$.
- Une coïncidence demande une paire, et les paires sont bien plus nombreuses que les personnes.
- Issues inégales : on additionne les probabilités des issues ; le total vaut $1$.
- Le hasard n'a pas de mémoire.
:::

:::references
- [mit-18-05] couvre : équiprobabilité, dénombrement et problème des anniversaires.
- [mit-6-041] couvre : lois de probabilité uniformes et dénombrement.
- [bertsekas-tsitsiklis] couvre : probabilités par dénombrement, avec exercices.
- [universalis-roulette] couvre : composition d'une roulette à un seul zéro.
- [fdj-loto-chances] couvre : règle du Loto utilisée dans un exercice.
- [jane-street-guide] couvre : questions de probabilités posées à voix haute.
:::
