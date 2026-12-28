## Une somme qui dépend de x {#S1}

:::mission ref=K01 kp=MATH-106.C5:rayon retour=S6 titre="Deux programmes, deux résultats faux"
Studio fictif, ce matin. Le stagiaire a deux programmes, deux résultats faux, et une seule manette : « ajouter des termes ». Fais ton pari. (Rappel : $4!$, « factorielle 4 », vaut $4 \times 3 \times 2 \times 1$, et $0! = 1$.)
--- apres ---
A se trompe de plus de $9\,000$, B de $66$ seulement. Cela ne dit peut-être pas lequel guérira. Garde ton pari : tu le rejoueras à la fin.
:::

:::predire ref=K02 kp=MATH-106.C5:somme-en-x titre="Un clap dans le couloir"
Avant les machines, un couloir vide et tes deux mains. Le son revient, encore et encore. Une infinité d'échos : le total est-il infini ?
--- apres ---
Un réglage $x$, un total : tu viens de fabriquer une **fonction** avec une addition sans fin. Peut-on pousser $x$ aussi loin qu'on veut ?
:::

:::manipuler modele=fonction famille=exponentielle u0=100 taux=-0.3 taux_min=-0.5 taux_max=0.3 taux_pas=0.1 x=10 x_min=0 x_max=10 nom_x="numéro de l'écho" nom_y="volume de l'écho" unite_y=% y_min=0 y_max=300 trace=complet ref=K03 kp=MATH-106.C5:somme-en-x titre="Le micro trop près du haut-parleur"
Le micro reprend le son du haut-parleur, qui le rejoue, et ainsi de suite. Sur la figure, $x$ compte les échos, et le taux « −30 % » veut dire : multiplier par $0{,}7$ à chaque tour. Règle le taux, et surveille le dixième écho.
--- apres ---
En dessous de ce gain, chaque écho s'éteint et le total existe. À partir de là, plus rien ne s'éteint : c'est le sifflement d'une sono mal réglée, l'**effet Larsen**.
:::

:::carte ref=K04 kp=MATH-106.C5:somme-en-x lire=def-serie-entiere titre="Le mot : série entière"
Une **série entière** est une addition sans fin de puissances de $x$ :
$$a_0 + a_1 x + a_2 x^2 + \dots = \sum_{n=0}^{+\infty} a_n x^n.$$
Les **coefficients** $a_n$ sont fixés une fois pour toutes. $x$ est la manette. Dans l'écho, tous les coefficients valaient $1$.
:::

:::pont ref=K05 kp=MATH-106.C5:somme-en-x domaine=physique titre="Régler le micro"
L'ingénieure du son veut de la présence, sans sifflement. Elle te donne le total qu'elle cherche. À toi de trouver le réglage.
--- apres ---
Vers $0{,}95$, trois centièmes de plus font passer le total de $20$ à $50$. Près de la frontière, tout devient nerveux : voilà pourquoi un micro se met à siffler d'un coup.
:::

:::piege ref=K06 kp=MATH-106.C5:somme-en-x confiance=oui titre="Le volume négatif"
--- apres ---
La fonction $\dfrac{1}{1-x}$ existe partout, sauf en $1$. La série, elle, n'a de total que pour $-1 < x < 1$. Une fonction peut donc exister là où sa série n'a pas de somme.
:::

## Le rayon {#S2}

:::predire ref=K07 kp=MATH-106.C5:rayon titre="La manette qui fait saturer"
L'ingénieure te tend une manette du synthétiseur. « Doucement. Un peu plus loin, et toute la table sature. » Un peu plus loin, c'est où, exactement ?
--- apres ---
Avant cette position, la puissance écrase le facteur $n$ ; après, elle s'emballe. Pas de zone grise entre les deux. Une telle frontière porte un nom.
:::

:::carte ref=K08 kp=MATH-106.C5:rayon lire=def-rayon figure=rayon titre="La frontière : le rayon"
Toute série entière a un **rayon de convergence** $R$ (résultat admis). Pour $\lvert x \rvert < R$, elle converge ; pour $\lvert x \rvert > R$, elle diverge ; pour $\lvert x \rvert = R$, rien n'est décidé d'avance. $R$ peut être $0$, un nombre positif, ou $+\infty$.
:::

:::exemple ref=K09 kp=MATH-106.C5:rayon pourquoi_apres=2 titre="Trouver le rayon, preuve en main"
Rappel, critère de d'Alembert : si $\left\lvert \dfrac{\text{terme suivant}}{\text{terme}} \right\rvert$ tend vers $L$, la série converge quand $L < 1$, diverge quand $L > 1$. Appliquons-le à $\sum n\,2^n x^n$, avec $x \neq 0$ fixé.
--- etape but="Écrire le quotient" ---
$\left\lvert \dfrac{(n+1)\,2^{n+1} x^{n+1}}{n\,2^n x^n} \right\rvert = 2\lvert x \rvert \times \dfrac{n+1}{n}$.
--- etape but="Chercher sa limite" ---
$\dfrac{n+1}{n}$ tend vers $1$ : le quotient tend vers $2\lvert x \rvert$.
--- etape but="Comparer à 1" ---
$2\lvert x \rvert < 1$ équivaut à $\lvert x \rvert < \dfrac12$. Donc $R = \dfrac12$.
:::

:::estompe ref=K10 kp=MATH-106.C5:rayon montrer=1 titre="Un rayon, avec un peu d'aide"
**L'idée** : $x$ ne bouge pas, c'est $n$ qui grandit. Le premier pas est fait.
--- etape but="Écrire le quotient" ---
$\left\lvert \dfrac{x^{n+1}}{(n+1)^2\,3^{n+1}} \times \dfrac{n^2\,3^n}{x^n} \right\rvert = \dfrac{\lvert x \rvert}{3} \times \left(\dfrac{n}{n+1}\right)^2$.
--- etape but="Chercher sa limite" ---
$\left(\dfrac{n}{n+1}\right)^2$ tend vers $1$ : il reste $\dfrac{\lvert x \rvert}{3}$.
--- etape but="Comparer à 1" ---
$\dfrac{\lvert x \rvert}{3} < 1$ équivaut à $\lvert x \rvert < 3$ : $R = 3$.
:::

:::carte ref=K11 kp=MATH-106.C5:rayon titre="À toi, sans aide : un autre rayon"
Quotient, limite, comparaison à $1$. Fais les trois pas sur ton brouillon, même si tu crois voir la réponse.
:::

:::classer ref=K12 kp=MATH-106.C5:rayon titre="Quatre séries, quatre frontières"
Écris seulement le quotient de deux termes voisins, puis laisse grandir $n$. Deux de ces séries sont extrêmes.
:::

:::piege ref=K13 kp=MATH-106.C5:rayon confiance=oui titre="Un terme sur deux"
--- apres ---
D'un terme au suivant, la puissance avance ici de **deux** crans : le quotient contient $x^2$. Applique d'Alembert au terme entier, puissance de $x$ comprise, et cette erreur disparaît.
:::

:::piege ref=K14 kp=MATH-106.C5:rayon confiance=oui figure=cloche titre="Une courbe sans aucun défaut"
--- apres ---
La courbe est lisse partout, et sa série s'arrête quand même. Le rayon ne se voit pas sur la courbe : il se calcule. Le vrai coupable se cache dans les nombres complexes, que tu verras dans un autre module.
:::

:::recap refs=P1,P2,K05/2 titre="Sans regarder"
:::

## Au bord {#S3}

:::classer ref=K15 kp=MATH-106.C5:bord titre="Trois jumelles au bord"
Même rayon, même endroit, et d'Alembert trouve $1$ : il se tait. Pourtant, tu connais déjà ces trois additions sans fin. Retrouve leur verdict.
:::

:::predire ref=K16 kp=MATH-106.C5:bord titre="Un pas en avant, un plus petit en arrière"
Passe de l'autre côté, en $x = -1$. La série $\sum \dfrac{x^n}{n}$ y devient $-1 + \dfrac12 - \dfrac13 + \dots$ Change tous les signes : c'est plus confortable, et le verdict est le même.
--- apres ---
Chaque pas est plus court que le précédent et repart dans l'autre sens. Les sommes se resserrent autour d'un nombre. Lequel ? Tu l'as déjà croisé.
:::

:::estompe ref=K17 kp=MATH-106.C5:bord montrer=1 figure=zigzag titre="Le nombre caché"
**L'idée** : cette somme est un développement de Taylor que tu connais, lu tout au bord.
--- etape but="Reconnaître la fonction" ---
$\ln(1+x) = x - \dfrac{x^2}{2} + \dfrac{x^3}{3} - \dots$ jusqu'au rang $n$, plus ce qui manque. En $x = 1$, on lit exactement notre somme.
--- etape but="Borner ce qui manque" ---
En $x = 1$, la borne $\dfrac{x^{n+1}}{n+1}$ devient $\dfrac{1}{n+1}$.
--- etape but="Passer à la limite" ---
$\dfrac{1}{n+1}$ tend vers $0$ : la somme est $\ln 2 \approx 0{,}693$.
:::

:::piege ref=K18 kp=MATH-106.C5:bord confiance=oui titre="Et de l'autre côté ?"
--- apres ---
En $-1$, la fonction $\ln(1+x)$ lirait $\ln 0$, qui n'existe pas. Un bout tient, l'autre casse : on étudie **chaque** extrémité, séparément.
:::

:::carte ref=K19 kp=MATH-106.C5:bord lire=def-intervalle titre="Le verdict complet"
L'**intervalle de convergence** réunit tous les $x$ où la série converge : $]{-R} \,; R[$, plus un bout, les deux, ou aucun. Un bout gardé prend un crochet fermé. Pour la série ci-dessous, tu as déjà jugé les deux bouts.
:::

:::carte ref=K20 kp=MATH-106.C5:bord titre="À toi, sans aide : les deux bouts"
Le rayon d'abord. Puis remplace $x$ par chaque extrémité, et juge la série de nombres obtenue.
:::

## L'exponentielle est une série {#S4}

:::predire ref=K21 kp=MATH-106.C5:exponentielle titre="Le programme A, en plus petit"
Le stagiaire remplace $10$ par $3$. Les sommes grimpent, puis se calment. Vers quel nombre ?
--- apres ---
Au chapitre *Formule de Taylor*, tu gardais quelques termes et tu acceptais une erreur. Ici, on les garde **tous**. L'erreur disparaît-elle, même pour $x = 10$, même pour $x = 1\,000$ ?
:::

:::piege ref=K22 kp=MATH-106.C5:exponentielle confiance=oui titre="Elle converge. Et alors ?"
--- apres ---
« Elle converge » dit qu'il y a un total. « Elle vaut $e^x$ » dit **lequel**. La seconde phrase demande une preuve de plus : la voici.
:::

:::estompe ref=K23 kp=MATH-106.C5:exponentielle montrer=1 titre="Tous les termes, zéro erreur : la preuve"
**L'idée** : $x$ est fixé. On regarde ce qui manque, et on le compare au terme d'une série qui converge.
--- etape but="Écrire ce qui manque" ---
Après le rang $n$, il manque au plus $e^{\lvert x \rvert}\,\dfrac{\lvert x \rvert^{n+1}}{(n+1)!}$ (borne du chapitre *Formule de Taylor*).
--- etape but="Regarder la fraction" ---
Elle est un terme de $\sum \dfrac{\lvert x \rvert^n}{n!}$, qui converge : le quotient $\dfrac{\lvert x \rvert}{n+1}$ tend vers $0$. Le terme d'une série qui converge tend vers $0$.
--- etape but="Conclure" ---
$e^{\lvert x \rvert}$ ne bouge pas, la fraction fond : ce qui manque tend vers $0$, pour **chaque** $x$.
:::

:::carte ref=K24 kp=MATH-106.C5:exponentielle lire=prop-exp titre="Une fonction faite d'additions"
Pour **tout** nombre $x$ :
$$e^x = \sum_{n=0}^{+\infty} \frac{x^n}{n!} = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \dots$$
Le rayon est infini : aucune position de la manette ne fait saturer. À reconnaître : une puissance en haut, la factorielle du **même** rang en bas.
:::

:::classer ref=K25 kp=MATH-106.C5:exponentielle titre="Reconnais-tu e ?"
Cherche la puissance cachée, puis regarde **où la somme commence**.
:::

:::python kp=MATH-106.C5:exponentielle titre="Un petit nombre, de gros termes"
```python
# les termes de exp(-20)
x = -20
terme = 1
for n in range(1, 4):
    terme = terme * x / n
    print(round(terme))
```
```sortie
-20
200
-1333
```
--- apres ---
Les termes grossissent encore jusqu'au vingtième, puis s'éteignent. Le total, lui, doit valoir $e^{-20}$, environ $2$ milliardièmes. La série converge, d'accord. Mais la machine va-t-elle s'en sortir ?
:::

:::pont ref=K26 kp=MATH-106.C5:exponentielle domaine=info titre="Qui a mangé les chiffres ?"
Le stagiaire laisse tourner la boucle jusqu'au centième terme. Résultat : presque trois fois trop. Il relit chaque ligne, sans rien trouver. Alors, qui ment ?
--- apres ---
Le remède : calculer $e^{20}$, où tout s'ajoute et rien ne se retranche, puis prendre l'inverse. Le même programme affiche alors `2.1e-09`. Une série qui converge peut rester un mauvais outil de calcul.
:::

:::exemple ref=K27 kp=MATH-106.C5:exponentielle pourquoi_apres=2 titre="Un facteur de trop, en haut"
Combien vaut $\sum_{n=1}^{+\infty} \dfrac{n}{n!}$ ? Ce n'est pas la série de $e$ : il y a un $n$ en trop. Faisons-le disparaître.
--- etape but="Simplifier" ---
$n! = n \times (n-1)!$, donc $\dfrac{n}{n!} = \dfrac{1}{(n-1)!}$.
--- etape but="Renuméroter" ---
On pose $k = n - 1$ : on ajoute maintenant les $\dfrac{1}{k!}$.
--- etape but="Reconnaître" ---
$\dfrac{1}{0!} + \dfrac{1}{1!} + \dfrac{1}{2!} + \dots = e^1$ : la somme vaut $e$.
:::

:::recap refs=P3,K20/2,P4 titre="Sans regarder"
:::

## Des intérêts à chaque instant {#S5}

:::predire ref=K28 kp=MATH-106.C5:capitalisation titre="La banque qui paie chaque seconde"
Une publicité fictive : « Vos intérêts, versés à chaque seconde ! » Ta banque, elle, les verse chaque jour. Avant de changer, estime ce que vaut le cadeau.
--- apres ---
Couper l'année toujours plus fin finit par ne presque plus rien rapporter. Il y a donc un plafond. Combien de coupes suffisent pour le toucher presque ?
:::

:::manipuler modele=limite u="1000*(1 + 0.06/n)^n" limite=1061.84 epsilon=1 epsilon_crans=0.1,0.5,1 rang=1 rang_min=1 rang_max=40 rang_pas=1 n_max=60 y_min=1059 y_max=1063 unite_y=€ ref=K29 kp=MATH-106.C5:capitalisation titre="Combien de versements suffisent ?"
$1\,000$ € à $6$ % pendant un an ; $n$ est le nombre de versements d'intérêts dans l'année. Règle la marge sur $0{,}1$ €, puis monte $N$ jusqu'à ce que plus aucun point ne sorte.
--- apres ---
Une vingtaine de versements, et l'on est déjà à dix centimes du plafond. Reste à prouver que ce plafond existe, et à dire d'où il vient.
:::

:::estompe ref=K30 kp=MATH-106.C5:capitalisation montrer=1 titre="D'où vient le plafond ? La preuve"
Tu as **vu** ce plafond avec les logarithmes ; maintenant, tu peux le prouver. **L'idée** : l'exposant bouge, donc on passe au logarithme.
--- etape but="Prendre le logarithme" ---
$\ln\left(1 + \dfrac rn\right)^n = n \ln\left(1 + \dfrac rn\right)$, et $u = \dfrac rn$ tend vers $0$.
--- etape but="Développer" ---
$n\left(\dfrac rn - \dfrac{r^2}{2n^2}\right) = r - \dfrac{r^2}{2n}$, plus des termes encore plus petits.
--- etape but="Passer à la limite" ---
Le logarithme tend vers $r$. L'exponentielle est continue : $\left(1 + \dfrac rn\right)^n$ tend vers $e^r$.
:::

:::carte ref=K31 kp=MATH-106.C5:capitalisation lire=prop-continu titre="La capitalisation continue"
Au **taux continu** $r$, un capital $C$ vaut $C\,e^{rt}$ après $t$ années : les intérêts s'ajoutent à chaque instant. Avec $n$ versements par an, on finit un peu plus bas ; en un an, l'écart vaut environ $C\,\dfrac{r^2 e^r}{2n}$.
:::

:::piege ref=K32 kp=MATH-106.C5:capitalisation confiance=oui titre="Le mot « continu » fait vendre"
--- apres ---
« En continu » est une façon de compter, pas un cadeau. Pour comparer deux offres, ramène-les à la même question : que devient $1$ € en un an ?
:::

:::pont ref=K33 kp=MATH-106.C5:capitalisation domaine=finance titre="Sur un vrai taux"
Refais le calcul avec le taux du Livret A. La banque « en continu » est imaginaire : c'est une expérience de pensée.
--- apres ---
Presque rien. Si la finance aime les taux continus, c'est pour une raison que tu as vue avec les logarithmes : ils s'additionnent. $e^{0{,}02} \times e^{0{,}03} = e^{0{,}05}$ : deux années, deux taux, une somme.
:::

:::recap refs=K24/2,P5,K11/2 titre="Sans regarder"
:::

## Comme un quant {#S6}

:::carte ref=K34 kp=MATH-106.C5:exponentielle titre="Le vestiaire"
Cent invités, cent manteaux, un vestiaire en désordre. À ton avis, avant le calcul : presque impossible, ou presque sûr ?
:::

:::carte ref=K35 kp=MATH-106.C5:exponentielle titre="Un carré en trop"
Tu sais effacer un facteur $n$. Cette fois, il y en a deux, et la factorielle n'en efface qu'un.
:::

:::pont ref=K36 kp=MATH-106.C5:rayon domaine=finance titre="Un versement qui grandit toujours"
Un vendeur te propose un titre dont chaque versement est plus gros que le précédent, pour toujours. « Il n'a pas de prix ! » Vraiment ?
:::

:::carte ref=K37 kp=MATH-106.C5:rayon titre="Changer d'écriture"
Calculer $\ln 3$ avec trois additions, vite et bien. Tout est dans le choix de la série, et du nombre $x$ qu'on lui donne.
:::

:::carte ref=K38 kp=MATH-106.C5:exponentielle titre="e n'est pas une fraction"
La série de $e$ converge si vite qu'elle permet de prouver cela en quelques lignes. Suppose le contraire, et cherche l'absurdité.
:::
