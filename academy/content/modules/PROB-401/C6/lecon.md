## Huit mois de calme {#S1}

:::presentation
Le brownien bouge sans arrêt, par tout petits mouvements. Le processus de Poisson fait l'inverse : il attend, puis il saute. C'est le modèle des événements rares et sans lien : défauts, sinistres, pannes, ordres de bourse. Ajouté au brownien, il permet les chutes brutales que le chapitre 5 ne savait pas produire.
:::

:::objectifs
- Calculer la probabilité de voir zéro, un ou plusieurs événements.
- Calculer une attente, et expliquer l'absence de mémoire.
- Réunir deux flux, et trier un flux.
- Donner la moyenne et la variance d'un total de montants au hasard.
- Rendre équitable un cours qui a des sauts.
:::

## Compter {#S2}

:::definition id=def-poisson titre="Processus de Poisson"
$N$ compte les événements depuis le temps 0. C'est un processus de Poisson de rythme $\lambda$ si $N_0 = 0$, si les comptes sur des périodes séparées sont indépendants, si les événements arrivent un par un, et si leur nombre moyen sur une durée $t$ est $\lambda t$, quel que soit le début.
:::

:::propriete id=prop-loi titre="Loi du nombre d'événements"
$P(N_t = n) = \frac{(\lambda t)^n}{n!}\,e^{-\lambda t}$. La moyenne et la variance valent toutes les deux $\lambda t$.
:::

:::demonstration de=prop-loi
Voici l'idée. On coupe la durée en $k$ petits morceaux. Dans chacun, il y a un événement avec une probabilité proche de $\frac{\lambda t}{k}$, et presque jamais deux. Le nombre total suit donc à peu près une loi binomiale. La probabilité de zéro est $\left(1 - \frac{\lambda t}{k}\right)^k$, qui tend vers $e^{-\lambda t}$. La moyenne vaut $\lambda t$, et la variance $\lambda t\left(1 - \frac{\lambda t}{k}\right)$ tend vers $\lambda t$.
:::

:::point id=P1 type=nombre reponse="12"
Un standard reçoit 4 appels par heure. Combien en attend-on en 3 heures ?
:::

## Attendre {#S3}

:::propriete id=prop-exp titre="Attente exponentielle, sans mémoire"
L'attente $T$ du premier événement vérifie $P(T > t) = e^{-\lambda t}$. Sa moyenne est $\frac{1}{\lambda}$. De plus, $P(T > s + t \mid T > s) = P(T > t)$.
:::

:::demonstration de=prop-exp
Attendre plus de $t$, c'est ne voir aucun événement avant $t$ : $P(T > t) = P(N_t = 0) = e^{-\lambda t}$. Sa moyenne est $\int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t = \frac{1}{\lambda}$. Enfin, $P(T > s + t \mid T > s) = \frac{e^{-\lambda(s+t)}}{e^{-\lambda s}} = e^{-\lambda t}$ : le temps $s$ a disparu.
:::

:::point id=P2 type=nombre reponse="5"
Il passe 12 clients par heure, au hasard. Combien de **minutes** sépare en moyenne deux clients ?
:::

## Réunir et trier {#S4}

:::propriete id=prop-flux titre="Réunion et tri"
La réunion de deux processus de Poisson indépendants, de rythmes $a$ et $b$, est un processus de Poisson de rythme $a + b$. Si l'on garde chaque événement avec une probabilité $p$, indépendamment, il reste un processus de Poisson de rythme $p\lambda$.
:::

Dans la réunion, chaque événement vient du premier flux avec une probabilité $\frac{a}{a + b}$.

:::point id=P3 type=nombre reponse="5"
On reçoit 20 messages par heure, et un quart sont importants. Combien de messages importants par heure ?
:::

## Additionner des montants {#S5}

:::propriete id=prop-compose titre="Poisson composé"
Chaque événement porte un montant $Y$, indépendant du reste. Le total $C_t$ a pour moyenne $\lambda t\,E(Y)$ et pour variance $\lambda t\,E(Y^2)$.
:::

:::demonstration de=prop-compose
Si l'on connaît le nombre $n$ d'événements, le total a pour moyenne $nE(Y)$ et pour variance $n\mathrm{Var}(Y)$. On remplace $n$ par sa moyenne : la moyenne du total est $\lambda tE(Y)$. Pour la variance, il y a deux parts. La première est la moyenne de $N\mathrm{Var}(Y)$, soit $\lambda t\mathrm{Var}(Y)$. La seconde est la variance de $NE(Y)$, soit $\lambda tE(Y)^2$. Leur somme est $\lambda tE(Y^2)$.
:::

:::point id=P4 type=nombre reponse="18" unite="M€"
Un assureur compte 6 sinistres par an, de 3 M€ en moyenne. Quel est son coût annuel moyen ?
:::

## Des sauts dans un cours {#S6}

:::propriete id=prop-comp titre="Compteur compensé"
$N_t - \lambda t$ est une martingale.
:::

:::demonstration de=prop-comp
Entre $s$ et $t$, il arrive en moyenne $\lambda(t - s)$ événements, quel que soit le passé. La moyenne de $N_t - \lambda t$, vue de $s$, est donc $N_s + \lambda(t - s) - \lambda t = N_s - \lambda s$.
:::

On ajoute parfois ce processus au brownien géométrique : c'est le modèle à sauts de Merton. Entre les sauts, la dérive doit rendre ce que les sauts retirent en moyenne.

:::point id=P5 type=nombre reponse="12" unite="%"
Un cours subit 3 sauts par an, de −4 % en moyenne. Quelle dérive annuelle le garde équitable ?
:::

## Comme un quant {#S7}

:::exemple titre="Un portefeuille de prêts, sur un exemple fictif"
Une banque a 400 prêts de 1 M€. Chacun a 2 % de chances de faire défaut dans l'année, et une perte de 60 % dans ce cas. Que mettre de côté ?

--- solution ---

1. **Nombre moyen de défauts** : $400 \times 0{,}02 = 8$.
2. **Perte moyenne** : $8 \times 0{,}6 = 4{,}8$ M€.
3. **Écart-type** : $0{,}6 \times \sqrt{8} \approx 1{,}7$ M€.
4. **Mauvaise année**, à trois écarts-types : $4{,}8 + 3 \times 1{,}7 = 9{,}9$ M€.
5. **Limite** : si les défauts sont liés par une récession, la vraie mauvaise année est bien pire.
:::

**Ton tour.** Note pendant une heure l'arrivée de tes messages. Calcule la moyenne et la variance du nombre par tranche de dix minutes. Sont-elles proches ? Sinon, qu'est-ce qui les regroupe ?

## Récapitulatif {#S8}

:::resume
- Compter : une loi de Poisson, variance égale à la moyenne.
- Attendre : une loi exponentielle, sans mémoire.
- Réunir : les rythmes s'additionnent. Trier : on garde une part.
- Total de montants : la variance utilise la moyenne des carrés.
- Un cours avec sauts : la dérive rend ce que les sauts retirent.
:::

:::references
- [bertsekas-tsitsiklis] couvre : le processus de Poisson, les attentes, la réunion et le tri des flux ; en anglais.
- [mit-6-041] couvre : le processus de Poisson et l'absence de mémoire ; en anglais.
:::
