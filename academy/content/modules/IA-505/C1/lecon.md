## Deux duos {#S1}

:::presentation
Pour apprendre à un modèle ce qui est « mieux », on demande à des personnes de choisir. Avant d'utiliser leurs choix, il faut savoir s'ils sont partagés, ce qu'ils disent de chaque réponse, et de qui ils viennent. Les exemples sont inventés, sauf ceux qui citent une étude.
:::

:::objectifs
- Calculer l'accord entre deux personnes au-delà du hasard.
- Dire quand cette mesure trompe, et quoi regarder à côté.
- Estimer deux forces à partir de comparaisons, avec leur erreur.
- Choisir des juges et redonner son poids à chaque groupe.
:::

## L'accord au-delà du hasard {#S2}

:::definition id=def-kappa titre="Le kappa de Cohen"
Soit $p$ la part d'accord observée. Soit $h$ l'accord attendu si chaque juge gardait ses proportions, mais choisissait sans lire. Si $h < 1$, le kappa, noté ici $K$, vaut $K = \frac{p - h}{1 - h}$. Il vaut alors $1$ pour un accord total, $0$ au niveau du hasard, et il est négatif au-dessous.

Si les deux juges donnent la même réponse à toutes les paires, $p = h = 1$ : le kappa n'est pas défini. Un tel lot ne permet pas de mesurer l'accord au-delà du hasard.
:::

:::methode titre="Du tableau au kappa"
1. Remplis les quatre cas : deux fois A, deux fois B, et les deux sortes de désaccord.
2. Calcule $p$ : les accords, sur le total.
3. Calcule la part de A chez chaque juge, $a_1$ et $a_2$.
4. Calcule $h = a_1 a_2 + (1 - a_1)(1 - a_2)$.
5. Si $h = 1$, arrête-toi : le kappa n'est pas défini. Sinon, calcule $K$.
:::

Dans l'article d'InstructGPT, les juges de l'entraînement font le même choix dans 72,6 % des cas. Si le hasard seul donnait 50 % d'accord, une hypothèse d'exercice, l'accord corrigé vaudrait environ 0,45.

:::attention
Un désaccord n'est pas une erreur. Sur une question de goût, deux personnes attentives peuvent choisir différemment.
:::

:::point id=P1 type=nombre reponse="0.8"
Accord brut : 94 %. Accord attendu par hasard : 70 %. Combien vaut le kappa ?
:::

## Quand le kappa trompe {#S3}

:::propriete id=prop-desaccord titre="Le kappa compare des désaccords"
Si $h < 1$, $1 - K$ est le rapport entre les désaccords observés et les désaccords attendus par hasard : $1 - K = \frac{1 - p}{1 - h}$.
:::

:::demonstration de=prop-desaccord
Comme $h < 1$, on peut diviser par $1 - h$. On part de $1 - \frac{p - h}{1 - h}$. On met au même dénominateur : $\frac{(1 - h) - (p - h)}{1 - h}$. Les deux $h$ du numérateur se simplifient, et il reste $\frac{1 - p}{1 - h}$.
:::

Une étude compare l'œil humain et une machine sur des échantillons biologiques : 94,2 % d'accord brut, mais un kappa de 0,555. Les désaccords attendus valent $5{,}8 / 0{,}445 \approx 13$ %. Le hasard donnait donc déjà environ 87 % d'accord.

:::exemple titre="90 % d'accord, et un kappa négatif"
Sur 100 réponses, les deux juges en acceptent 90 ensemble. Chacun en rejette 5 que l'autre accepte. Calcule le kappa, puis dis ce qu'il montre.

--- solution ---

Chaque juge accepte 95 % des réponses. Le hasard donne $0{,}95^2 + 0{,}05^2 = 0{,}905$. Le kappa vaut $(0{,}9 - 0{,}905) / 0{,}095 \approx -0{,}05$. Aucun rejet n'est commun. Mais avec si peu de rejets, on ne sait pas encore si les juges sont mauvais : il faut un lot qui contienne davantage de mauvaises réponses.
:::

Les chercheurs ne sont pas d'accord entre eux. Cohen reproche à l'accord brut d'ignorer le hasard. Pour McHugh, cet accord peut suffire quand les juges sont bien formés et devinent peu. Gwet juge le kappa biaisé, surtout quand l'accord est élevé. En pratique, on montre l'accord brut, le kappa et le tableau des quatre cas.

:::point id=P2 type=nombre reponse="20" unite="%"
Une réponse est rejetée par les deux juges, huit par un seul. Quelle part des fiches de rejet est confirmée par l'autre juge, en % ?
:::

## Estimer des forces {#S4}

:::definition id=def-bt titre="Le modèle de Bradley-Terry"
Chaque réponse a une force positive. La chance que A batte B est la force de A, divisée par la somme des deux. L'écart de score est le logarithme du rapport des forces.
:::

:::propriete id=prop-rapport titre="Le rapport le plus vraisemblable"
Si A gagne $g$ duels et en perd $q$, avec $g$ et $q$ non nuls, la chance de gagner qui rend ces résultats les plus probables est $p = \frac{g}{g + q}$. Le rapport des forces vaut alors $\frac{g}{q}$, et l'écart de score $\ln\frac{g}{q}$.
:::

:::demonstration de=prop-rapport
Les duels sont supposés indépendants. La chance de la suite observée est $p^g (1 - p)^q$. Son logarithme vaut $g \ln p + q \ln(1 - p)$, et sa pente $\frac{g}{p} - \frac{q}{1 - p}$. Elle est nulle quand $g(1 - p) = qp$, donc quand $p = \frac{g}{g + q}$. La pente est positive avant et négative après : c'est bien un maximum. Enfin, $\frac{p}{1 - p} = \frac{g}{q}$.
:::

:::propriete id=prop-erreur titre="L'erreur sur l'écart de score"
Quand les duels sont assez nombreux, l'erreur type de l'écart de score vaut à peu près $\sqrt{\frac{1}{g} + \frac{1}{q}}$.
:::

:::demonstration de=prop-erreur
Écrivons le logarithme de la vraisemblance selon l'écart de score $d$, avec $n = g + q$ duels. Sa pente vaut $g - np$. Sa courbure vaut $-np(1 - p)$, car la pente de $p$ par rapport à $d$ est $p(1 - p)$. Quand $n$ est grand, la variance de l'estimation est proche de l'inverse de cette courbure, sans le signe : $\frac{1}{np(1 - p)}$. Avec $p = \frac{g}{n}$, on obtient $\frac{n}{gq} = \frac{1}{g} + \frac{1}{q}$.
:::

Avec plusieurs réponses, on part de forces égales. On multiplie chaque force par ses victoires obtenues, divisées par ses victoires attendues, et on recommence.

:::python
```python
def forces(g, tours):
    f = [1, 1, 1]
    for t in range(tours):
        h = []
        for i in range(3):
            att = 0                       # victoires attendues
            for j in range(3):
                if j != i:
                    n = g[i][j] + g[j][i]
                    att += n * f[i] / (f[i] + f[j])
            h.append(f[i] * sum(g[i]) / att)
        f = h
    return [round(x / f[2], 2) for x in f]

# g[i][j] : victoires de i contre j
print(forces([[0, 20, 24], [10, 0, 20], [6, 10, 0]], 200))
print(forces([[0, 20, 10], [10, 0, 20], [20, 10, 0]], 200))
```
:::

Le premier tableau donne des forces de 4, 2 et 1. Elles reproduisent les trois résultats : 20, 20 et 24 victoires sur 30. Le second est un cycle : A bat B, B bat C, C bat A, chaque fois 20 fois sur 30. Les trois forces sont égales, et le modèle attend 15 victoires partout. Il manque ce que les juges ont dit.

:::attention
Sans aucune défaite, l'écart le plus vraisemblable n'existe pas : il part à l'infini. On peut ajouter une victoire et une défaite fictives, et le dire.
:::

:::point id=P3 type=nombre reponse="2.5"
A gagne 35 duels contre B et en perd 14. Combien vaut la force de A, divisée par celle de B ?
:::

## Choisir les juges {#S5}

:::definition id=def-panel titre="Un panel"
Un panel est un groupe de juges choisi pour représenter un public. Si ses proportions diffèrent de celles du public, on calcule la préférence de chaque groupe, puis on lui donne son poids réel.
:::

:::methode titre="Lire un accord avant d'agir"
1. Accord bas partout : relis la consigne. Chacun répond peut-être à une autre question.
2. Accord haut dans chaque groupe, bas entre les groupes : garde deux résultats séparés.
3. Accord haut partout : demande si les juges partagent la même erreur, et vérifie avec une source.
:::

Dans l'article d'InstructGPT, des juges qui n'ont pas produit les données d'entraînement s'accordent à 77,3 %, contre 72,6 % pour les autres. Cela montre que l'accord ne se limite pas aux premiers juges. Cela ne montre pas que tous les publics choisiraient pareil.

:::point id=P4 type=nombre reponse="65" unite="%"
Les experts préfèrent A à 80 %, les débutants à 60 %. Un quart des utilisateurs sont experts. Quelle part des utilisateurs préférerait A, en % ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Peut-on entraîner le modèle sur ces choix ? »"
On te montre 2 000 comparaisons, 81 % d'accord sur les paires doublées, et un panel recruté dans une seule entreprise. Que réponds-tu ?

--- solution ---

Le raisonnement suit trois questions. Que donnerait le hasard ? S'il donne 50 %, le kappa vaut 0,62. S'il donne 75 %, il ne vaut plus que 0,24. Le modèle des forces colle-t-il ? On compare les victoires prévues et observées, pour repérer les cycles. Qui manque ? Une seule entreprise ne représente sans doute pas tous les utilisateurs.

En deux phrases : « Je calcule d'abord l'accord au-delà du hasard, et je cherche les duels que les forces expliquent mal. Puis je complète le panel avec les publics absents, avant d'entraîner. »
:::

## Récapitulatif {#S7}

:::resume
- Le kappa mesure le chemin parcouru entre le hasard et l'accord total.
- Quand un cas est rare, regarde les quatre cas.
- Rapport des forces : victoires sur défaites.
- Un cycle, ou zéro défaite, met le modèle en échec.
- Un accord ne prouve ni la vérité, ni l'avis des absents.
:::

:::references
- [ouyang-2022] couvre : les taux d'accord entre les juges d'InstructGPT. En anglais.
- [mchugh-2012] couvre : le kappa de Cohen, son intérêt et ses limites. En anglais.
- [kappa-binaire-2024] couvre : la formule du kappa et le cas à 94,2 % d'accord. En anglais.
- [gwet-vraisemblance] couvre : la critique du kappa par Gwet et sa mesure de remplacement. En anglais.
:::
