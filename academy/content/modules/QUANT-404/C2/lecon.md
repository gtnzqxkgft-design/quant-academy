## Deux courbes qui montent {#S1}

:::presentation
Une stratégie de paires parie que l'écart entre deux prix va se refermer. Encore faut-il que cet écart revienne vraiment. Ce chapitre construit le test pas à pas, montre pourquoi une belle corrélation trompe, et compte les fausses découvertes quand on trie des milliers de paires. La théorie complète est dans le module *Séries temporelles*.
:::

:::objectifs
- Calculer et lire un test de Dickey-Fuller.
- Expliquer une régression fallacieuse.
- Tester une paire avec la méthode d'Engle-Granger.
- Limiter les fausses découvertes dans un tri de paires.
:::

## L'écart revient-il ? {#S2}

:::definition id=met-df titre="Test de Dickey-Fuller"
On explique le changement du jour par le niveau de la veille :
$$x_t - x_{t-1} = a + c \, x_{t-1} + \varepsilon_t.$$
Si $c = 0$, la série erre. Si $c < 0$, elle revient. La statistique $\dfrac{c}{\text{erreur type}}$ se compare à un seuil spécial : environ $-2{,}86$ à 5 %, avec une constante. La version **augmentée** ajoute les changements des jours précédents.
:::

:::exemple titre="Lire un résultat"
$c = -0{,}03$, erreur type 0,015. L'écart revient-il ?

--- solution ---

Statistique : $-2$. Elle n'est pas sous $-2{,}86$ : on ne rejette pas la marche au hasard. On n'a pas prouvé pour autant que l'écart ne revient jamais.
:::

:::point id=P1 type=nombre reponse="-3"
Le test donne un coefficient de −0,15 et une erreur type de 0,05. Quelle est la statistique ?
:::

## La fausse ressemblance {#S3}

:::definition id=def-fallacieuse titre="Régression fallacieuse"
Régresser une série errante sur une autre, sans lien avec elle, donne souvent un $R^2$ élevé et un coefficient « significatif ». Le signe qui ne trompe pas : le **résidu** erre lui aussi.
:::

Corréler les variations évite ce piège, mais répond à une autre question : « bougent-elles les mêmes jours ? », et non « leur écart revient-il ? ».

:::point id=P2 type=nombre reponse="20"
Tu testes 400 paires sans aucun lien réel, au seuil de 5 %. Combien passent le test par hasard, en moyenne ?
:::

## Tester une paire {#S4}

:::definition id=met-eg titre="Méthode d'Engle-Granger"
1. Vérifier que chaque prix, seul, erre.
2. Régresser : prix de B $= c + h \times$ prix de A.
3. Calculer l'écart $e = B - c - hA$.
4. Tester si $e$ revient, avec un seuil plus sévère : environ $-3{,}34$ à 5 % pour deux séries.
:::

:::exemple titre="Lire une relation"
Prix de B $= 4 + 1{,}5 \times$ prix de A. A vaut 30, B vaut 45. Que dit l'écart ?

--- solution ---

Attendu : $4 + 45 = 49$. Écart : $45 - 49 = -4$. B paraît bon marché par rapport à A : la stratégie achète 1 action B et vend 1,5 action A.
:::

:::attention
Le nombre $h$ compte des **actions**. Une paire construite ainsi n'est pas forcément neutre en euros, ni en bêta.
:::

:::point id=P3 type=nombre reponse="5"
On étudie l'écart « prix de B − 2 × prix de A ». A vaut 30 et B vaut 65. Combien vaut l'écart ?
:::

## Des milliers de paires {#S5}

:::propriete id=prop-paires titre="Nombre de paires"
Avec $n$ actions, il y a $\dfrac{n(n-1)}{2}$ paires. Au seuil de 5 %, une paire sans lien sur vingt passe le test.
:::

:::definition id=met-distance titre="Méthode des distances"
On ramène chaque prix à 1 au début d'une année. On garde les paires dont les courbes sont restées les plus proches. On les utilise pendant les six mois **suivants**, puis on recommence.
:::

:::exemple titre="Trois filtres avant le test"
Comment réduire les fausses découvertes ?

--- solution ---

1. Une raison économique : même métier, mêmes clients, mêmes matières premières.
2. Des titres faciles à acheter et à emprunter.
3. Une période pour choisir, une autre pour mesurer.
:::

:::point id=P4 type=nombre reponse="1225"
Combien de paires différentes peut-on former avec 50 actions ?
:::

## Comme un quant {#S6}

:::exemple titre="Une paire qui se casse"
Une des deux entreprises change de métier. L'écart s'élargit. Faut-il augmenter la mise ?

--- solution ---

Non. L'écart revenait parce que les deux entreprises se ressemblaient. Sans cette raison, un écart plus grand n'est plus une meilleure affaire. On sort, et on note la perte.
:::

## Récapitulatif {#S7}

:::resume
- Un écart revient si un niveau élevé annonce une baisse.
- Deux séries errantes se ressemblent souvent par hasard.
- La corrélation ne dit pas si l'écart revient.
- Relation estimée : seuil plus sévère.
- Beaucoup de paires : beaucoup de fausses découvertes.
:::

:::references
- [gatev-2006] couvre : la méthode des distances et la mesure sur la période suivante ; notice et résumé lus, article non ouvert.
- [mit-18-s096] couvre : les séries temporelles, la stationnarité et la cointégration ; en anglais.
- [numpy-debutants] couvre : les tableaux utilisés dans les programmes ; en anglais.
:::
