## Le panneau sur la route {#S1}

:::presentation
L'équation de Bellman demande les chances de passage et les gains moyens. Souvent, personne ne les connaît. Tu apprends ici à t'en passer : agir, comparer ce qui arrive à ce que tu prévoyais, corriger une case, recommencer. Puis tu apprends à dire quand cette méthode arrive à bon port, et quand elle se bloque.
:::

:::objectifs
- Calculer une cible, une surprise et une correction.
- Faire cinq mises à jour d'une table de valeurs.
- Choisir un pas, et prévoir ce qu'il fait de l'erreur et du bruit.
- Dire quand l'apprentissage converge, et citer un cas où il échoue.
:::

## Se corriger par la surprise {#S2}

:::definition id=def-surprise titre="Cible, surprise, pas"
Tu prévoyais $V$. Tu reçois un gain $x$, et la suite est estimée à $V'$. Avec le facteur d'actualisation $\gamma$, la **cible** vaut $x + \gamma V'$. La **surprise** vaut $\delta = x + \gamma V' - V$. La correction remplace $V$ par $V + \alpha\,\delta$, où $\alpha$, entre 0 et 1, est le **pas**.
:::

La surprise porte un nom plus savant : l'erreur de **différence temporelle**. C'est l'écart entre deux prévisions faites à deux moments.

Chez le singe, des neurones à dopamine réagissent d'une façon qui ressemble à $\delta$. Une friandise imprévue les active. Une friandise prévue les laisse calmes. Si elle manque, leur activité baisse au moment où elle aurait dû arriver. Cette ressemblance ne suffit pas à prouver qu'ils causent l'apprentissage.

:::attention
La surprise n'est pas le gain. On peut recevoir un gain positif et avoir une surprise négative, si l'on attendait mieux.
:::

:::point id=P1 type=nombre reponse="6"
Tu prévoyais 5. Tu reçois 2, la suite est estimée à 10, et le facteur d'actualisation vaut 0,9. Combien vaut la surprise ?
:::

## Une valeur par action {#S3}

:::definition id=def-table titre="La table Q"
La case $Q(s, a)$ estime ce que rapporte l'action $a$ dans l'état $s$, si l'on joue ensuite au mieux. Après une action qui donne le gain $x$ et mène en $s'$, la surprise vaut $\delta = x + \gamma \max_{b} Q(s',b) - Q(s,a)$. On corrige cette seule case : $Q(s,a) \leftarrow Q(s,a) + \alpha\,\delta$. Si l'action termine la partie, la suite vaut 0.
:::

Pourquoi une valeur par action ? Avec une seule valeur par état, il faudrait savoir où mène chaque action pour choisir. La table évite cette question.

La cible utilise la **meilleure** action à l'arrivée, même si le robot en fait une autre par hasard. Il peut donc essayer des actions médiocres tout en apprenant la valeur de la bonne conduite.

:::exemple titre="Cinq mises à jour dans un couloir"
Avancer de A mène en B, sans gain. Avancer de B fait sortir, avec un gain de 8. Attendre reste noté 0. Le facteur et le pas valent 0,5. La table part de 0. Le robot fait A, B, A, B, A.

--- solution ---

1. A : la cible vaut $0{,}5 \times 0 = 0$. La case reste à 0.
2. B : la cible vaut 8. La case passe de 0 à 4.
3. A : la cible vaut $0{,}5 \times 4 = 2$. La case passe de 0 à 1.
4. B : la cible vaut 8. La case passe de 4 à 6.
5. A : la cible vaut $0{,}5 \times 6 = 3$. La case passe de 1 à 2.

Les bonnes valeurs sont 8 pour B et $0{,}5 \times 8 = 4$ pour A. Le gain remonte d'une case par trajet.
:::

La table a une limite : sa taille. Un plateau de 20 cases à trois états a jusqu'à $3^{20}$ situations, soit environ 3,5 milliards de lignes. La plupart resteraient vides.

:::point id=P2 type=nombre reponse="5"
Une case vaut 4. L'action rapporte 1. À l'arrivée, les deux actions valent 6 et 10. Le facteur et le pas valent 0,5. Que contient la case ensuite ?
:::

## De combien corriger {#S4}

Si la cible reste fixe, chaque correction laisse une part $1 - \alpha$ de l'erreur. Après $n$ corrections, il en reste $(1 - \alpha)^n$. Un grand pas va donc vite. Mais quand les gains varient au hasard, il suit aussi le bruit.

:::propriete id=prop-moyenne titre="Le pas 1/n calcule une moyenne"
Une action termine la partie et donne les gains $x_1, x_2, \dots$. Si la $n$-ième correction a le pas $1/n$, la case contient après $n$ essais la moyenne $\frac{x_1 + \dots + x_n}{n}$.
:::

:::demonstration de=prop-moyenne
Au premier essai, le pas vaut 1 : la case contient $x_1$. Supposons qu'après $n - 1$ essais elle contienne la moyenne $m$ des gains, donc que leur somme soit $(n-1)\,m$. La correction donne $m + \frac{x_n - m}{n} = \frac{(n-1)\,m + x_n}{n}$. Le haut est la somme des $n$ gains : c'est bien leur moyenne.
:::

:::propriete id=prop-contraction titre="La pire erreur rétrécit"
Les règles sont fixes et sans hasard, et le pas vaut 1. Si chaque tour corrige toutes les cases, la pire erreur de la table est multipliée par $\gamma$ au plus à chaque tour.
:::

:::demonstration de=prop-contraction
Soit $E$ la pire erreur avant le tour. À l'arrivée, chaque valeur est à une distance $E$ au plus de la bonne. Leur maximum aussi : si aucune valeur ne bouge de plus de $E$, la plus grande ne bouge pas de plus de $E$. Le gain observé est exact. La cible se trompe donc de $\gamma E$ au plus, et la case prend la valeur de la cible. Après $n$ tours, l'erreur est de $\gamma^n E$ au plus. Avec $\gamma < 1$, elle tend vers 0.
:::

:::propriete id=prop-convergence titre="Quand l'apprentissage Q converge"
On admet le cas général, avec du hasard. La table tend vers les bonnes valeurs, avec probabilité 1, si :

- la table est finie, les gains sont bornés et $\gamma < 1$ ;
- l'état contient tout ce qui compte pour la suite, et les règles ne changent pas ;
- chaque action est essayée sans fin dans chaque état ;
- pour chaque case, la somme des pas est infinie, et la somme de leurs carrés est finie.
:::

La dernière condition a deux moitiés. Des pas trop petits s'épuisent avant l'arrivée. Des pas qui ne diminuent pas laissent la case trembler. Voici les deux échecs, à côté d'un pas qui convient. Les gains alternent entre 0 et 10, donc leur moyenne est 5.

:::python
```python
def finit(pas):
    q = 0
    for n in range(1, 1001):
        gain = 10 * (n % 2 == 0)
        q += pas(n) * (gain - q)
    return round(q, 2)

print(finit(lambda n: 0.5))
print(finit(lambda n: 1 / n))
print(finit(lambda n: 0.5**n))
```
:::

Le pas constant finit à 6,67, et serait à 3,33 un tour plus tôt : la case saute sans fin entre ces deux valeurs. Le pas $1/n$ donne 5. Les pas divisés par deux s'arrêtent à 2,72 : les premiers gains ont presque tout décidé.

:::attention
La convergence suppose un monde fixe. Si les règles dérivent, un petit pas constant est souvent un meilleur choix : il tremble un peu, mais il reste à jour.
:::

:::point id=P3 type=nombre reponse="7"
Une case part de 0. Sa cible reste à 8, et le pas vaut 0,5. Que contient la case après trois corrections ?
:::

## Continuer d'essayer {#S5}

Une case ne change que si l'on fait son action. Un robot qui suit seulement la meilleure note peut donc garder une erreur aussi longtemps qu'il tourne. Une part de hasard évite ce blocage.

:::methode titre="Avant de croire une table"
1. Compte les visites de chaque case. Une case peu visitée n'est pas une mesure.
2. Regarde si les valeurs bougent encore, et avec quel pas.
3. Relance depuis d'autres valeurs de départ. Les tables doivent se ressembler.
4. Juge la conduite à part, sans le hasard des essais.
:::

Le maximum de la cible pose un autre problème. Deux actions valent 0 en vrai, et leurs notes valent $+1$ ou $-1$ à pile ou face. La plus grande des deux vaut en moyenne $0{,}75 - 0{,}25 = 0{,}5$. Chaque note est juste en moyenne, mais la meilleure est trop belle. Ce défaut s'efface quand les notes deviennent précises. Avec peu d'essais, il rend la table trop optimiste.

TD-Gammon a appris le backgammon en jouant contre lui-même. Après 300 000 parties, il perdait 13 points en 51 parties contre des experts, soit environ 0,25 par partie. Après 1,5 million, il perdait 1 point en 40 parties contre Bill Robertie, soit 0,025. C'est un très bon niveau. Ce n'est ni une victoire, ni une preuve de convergence.

:::point id=P4 type=nombre reponse="20"
Un robot suit la meilleure note, avec une part de hasard de 0,2. Le hasard tire à égalité parmi 4 actions. Sur 400 passages, combien d'essais attendre pour une action qui n'est pas la mieux notée ?
:::

## Comme en entretien {#S6}

:::exemple titre="« La courbe est plate, on arrête ? »"
Un robot apprend à choisir ses trajets dans un entrepôt. Sa récompense moyenne ne monte plus depuis une journée. L'équipe veut arrêter l'apprentissage. Que réponds-tu ?

--- solution ---

On cherche d'abord ce qui peut aplatir une courbe sans que la table soit juste : un robot qui n'essaie plus, des pas devenus trop petits, ou un état incomplet. Chacun se vérifie. On compte les visites par case, on regarde les pas, on compare les gains d'une même case à différentes heures.

Puis on le dit en deux phrases : « Une courbe plate montre que la conduite ne change plus, pas qu'elle est la meilleure. Je relance depuis d'autres valeurs de départ, avec plus d'essais, et j'arrête si les tables se rejoignent. »
:::

## Récapitulatif {#S7}

:::resume
- La surprise : gain, plus suite actualisée, moins prévision.
- On corrige une seule case, d'une part de la surprise.
- La cible prend la meilleure action à l'arrivée.
- Un pas constant tremble. Des pas trop vite réduits s'arrêtent en route.
- Sans essais répétés partout, rien n'assure la convergence.
:::

:::references
- [schultz-1997] couvre : le lien entre l'activité de neurones à dopamine et l'erreur de prévision. En anglais.
- [brainfacts-2021] couvre : l'expérience de la porte et de la friandise. En anglais.
- [dopamine-causalite-pmc] couvre : la différence entre corrélation et cause pour ces neurones. En anglais.
- [tesauro-bkgm] couvre : les parties d'entraînement et les matchs de TD-Gammon. En anglais.
- [stanford-cs229] couvre : un cours avancé d'apprentissage automatique, pour aller plus loin. En anglais.
:::
