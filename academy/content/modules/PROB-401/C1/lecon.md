## Doubler jusqu'à gagner {#S1}

:::presentation
Un joueur double sa mise à chaque perte. Un gérant vend dès que le cours a gagné 5 %. Un autre attend le plus haut du mois. Ces règles changent-elles le gain moyen ? Ce chapitre donne les trois mots pour répondre : filtration, martingale et temps d'arrêt. Il finit par un théorème simple, qui sert ensuite à calculer des probabilités de ruine et le prix des options.
:::

:::objectifs
- Dire ce qui est connu à une date, et ce qui ne l'est pas encore.
- Vérifier qu'un processus est une martingale.
- Rendre équitable un jeu qui penche.
- Reconnaître un temps d'arrêt, et une règle qui triche avec le futur.
- Appliquer le théorème d'arrêt, dans sa version bornée.
:::

## Ce que l'on sait {#S2}

:::definition id=def-filtration titre="Filtration"
Une filtration est une suite d'informations $\Lambda_0, \Lambda_1, \Lambda_2, \dots$ qui grandit avec le temps : $\Lambda_n$ contient tout ce que l'on sait au jour $n$. Un processus $M$ est adapté si $M_n$ se calcule avec $\Lambda_n$.
:::

On note $E(X \mid \Lambda_n)$ la moyenne de $X$ compte tenu de $\Lambda_n$. Une moyenne corrigée garde la même moyenne : $E(E(X \mid \Lambda_n)) = E(X)$.

:::point id=P1 type=nombre reponse="15.5"
On lance quatre dés à six faces. Le premier a donné 5. Quelle est la moyenne de la somme des quatre ?
:::

## Un jeu équitable {#S3}

:::definition id=def-martingale titre="Martingale"
$M$ est une martingale si, à chaque date, $E(M_{n+1} \mid \Lambda_n) = M_n$. Si la moyenne de demain est plus grande, on parle de sous-martingale. Si elle est plus petite, de sur-martingale.
:::

De proche en proche, $E(M_m \mid \Lambda_n) = M_n$ pour toute date $m$ après $n$.

:::attention
Une moyenne $E(M_n)$ constante ne suffit pas. La condition porte sur la moyenne compte tenu du passé.
:::

:::point id=P2 type=nombre reponse="40.5"
Tu as 40 €. Demain, tu gagnes 8 € avec une probabilité de 0,25, sinon tu perds 2 €. Quelle est la moyenne de ta fortune demain ?
:::

## Rendre un jeu équitable {#S4}

:::methode titre="Retirer ce qui est prévisible"
1. Calculer l'avance moyenne d'un pas, compte tenu du passé.
2. La retirer à chaque pas. Pour une marche de pente $m$ : $S_n - mn$.
3. Pour une marche équitable de pas ±1 : $S_n^2 - n$.
4. Pour un prix qui se multiplie, diviser par le facteur moyen à chaque pas.
:::

:::point id=P3 type=nombre reponse="-2"
Une marche fait +1 avec une probabilité de 0,8, et −1 sinon. Au pas 10, elle vaut 4. Que vaut la martingale obtenue en retirant la pente ?
:::

## Décider quand s'arrêter {#S5}

:::definition id=def-arret titre="Temps d'arrêt"
Une date aléatoire $\tau$ est un temps d'arrêt si, à chaque date $n$, on sait avec $\Lambda_n$ si $\tau = n$. « La première fois que le cours dépasse 110 » en est un. « Le plus haut du mois » n'en est pas un.
:::

:::point id=P4 type=nombre reponse="49"
Cours : 50, 52, 49, 47, 53. Règle : vendre dès que le cours passe sous 50. À quel cours vend-on ?
:::

## On ne bat pas un jeu équitable {#S6}

:::propriete id=prop-arret titre="Théorème d'arrêt, version bornée"
Soit $M$ une martingale et $\tau$ un temps d'arrêt. Si $\tau$ ne dépasse pas une durée fixée, alors $E(M_\tau) = E(M_0)$. La conclusion reste vraie si $\tau$ est fini et si $M$ reste entre deux bornes jusqu'à $\tau$.
:::

:::demonstration de=prop-arret
On regarde la fortune arrêtée : elle suit $M$ jusqu'à $\tau$, puis ne bouge plus. Au pas $n + 1$, elle change de $M_{n+1} - M_n$ si l'on n'est pas encore arrêté, et de zéro sinon. Or, au jour $n$, on sait déjà si l'on est arrêté. Compte tenu de $\Lambda_n$, le changement moyen vaut donc zéro dans les deux cas. La moyenne de la fortune arrêtée reste $E(M_0)$ à chaque pas, et au bout de la durée fixée, cette fortune vaut $M_\tau$. Quand $M$ reste entre deux bornes, on applique ce résultat à une durée de plus en plus longue, et l'on passe à la limite.
:::

Pour un joueur parti de $a$, qui s'arrête à $b$ ou à 0 dans un jeu équitable, la probabilité $p$ d'atteindre $b$ vérifie $pb = a$, donc $p = \frac{a}{b}$.

:::point id=P5 type=nombre reponse="0.2" forme=probabilite
Tu as 12 €, dans un jeu équitable par pas de 1. Tu t'arrêtes à 60 € ou à 0. Quelle est la probabilité d'atteindre 60 € ?
:::

## Comme un quant {#S7}

:::exemple titre="Une règle à deux limites, sur un exemple fictif"
Un cours part de 100 et suit des pas équitables de 1. Règle : vendre à 102, ou à 92 en cas de perte. Un collègue annonce : « Ma règle gagne quatre fois sur cinq. »

--- solution ---

1. **Il a raison** : $\frac{100 - 92}{102 - 92} = 0{,}8$.
2. **Mais** les gains sont de 2, et les pertes de 8.
3. **Gain moyen** : $0{,}8 \times 2 - 0{,}2 \times 8 = 0$.
4. **Conclusion** : un taux de réussite élevé ne dit rien, tant que l'on ne connaît pas la taille des gains et des pertes.
:::

**Ton tour.** Lance une pièce vingt fois. Pars de 5 points, et arrête-toi à 8 ou à 0. Recommence dix fois. Combien de fois atteins-tu 8 ? Compare à $\frac{5}{8}$.

## Récapitulatif {#S8}

:::resume
- L'information grandit, sans rien oublier.
- Martingale : demain vaut aujourd'hui, en moyenne.
- On retire la pente pour rendre un jeu équitable.
- Temps d'arrêt : on le sait le jour même.
- Aucune règle ne bat un jeu équitable, si le temps ou l'argent est limité.
:::

:::references
- [mit-6-041] couvre : la moyenne conditionnelle et ses propriétés ; en anglais.
- [mit-18-s096] couvre : les martingales, les temps d'arrêt et la marche au hasard ; en anglais.
:::
