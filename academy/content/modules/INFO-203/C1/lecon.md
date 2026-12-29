## Un hasard qui obéit {#S1}

:::presentation
Une simulation demande des millions de tirages au hasard, et un ordinateur ne fait que des calculs. Ce chapitre montre comment il fabrique une suite qui ressemble au hasard, comment la retrouver, et comment transformer un nombre entre 0 et 1 en n'importe quelle loi.
:::

:::objectifs
- Expliquer ce que fixe une graine, et ce qu'elle ne fixe pas.
- Transformer un tirage entre 0 et 1 en événement, en dé ou en rendement.
- Simuler une loi en lisant sa fonction de répartition à l'envers.
- Dire si un écart est ordinaire ou suspect.
:::

Les exemples de ce chapitre sont inventés.

## La graine {#S2}

:::definition id=def-generateur titre="Générateur pseudo-aléatoire"
Un **générateur pseudo-aléatoire** calcule chaque nombre à partir du précédent. La **graine** fixe le point de départ : la même graine redonne la même suite.

`rng = np.random.default_rng(7)` crée un générateur. Chaque appel, comme `rng.random(5)`, avance dans la suite.
:::

:::attention
Crée le générateur une seule fois, au début du programme. Recréé à chaque appel avec la même graine, il redonne le même premier tirage.
:::

:::point id=P1 type=nombre reponse="7"
Que vaut `(5 * 4 + 3) % 16` ?
:::

## De 0 à 1 vers le reste {#S3}

:::definition id=def-uniforme titre="Tirage uniforme"
`rng.random()` donne un nombre $u$ entre 0 compris et 1 non compris. La probabilité de tomber dans un intervalle est sa **longueur**.

- Un événement de probabilité $p$ : `u < p`.
- Un nombre entre $a$ et $b$ : $a + (b - a)u$.
:::

:::point id=P2 type=nombre reponse="20"
`u` vaut 0,5. Que vaut `10 + (30 - 10) * u` ?
:::

## Lire la courbe à l'envers {#S4}

La fonction de répartition $F(x)$ donne la probabilité d'obtenir au plus $x$. Elle part de 0 et monte jusqu'à 1. Le hasard choisit une hauteur $u$, et on cherche le $x$ qui se trouve dessous.

:::propriete id=prop-inversion titre="Méthode d'inversion"
Si $U$ est uniforme entre 0 et 1, et si $F$ est une fonction de répartition continue et strictement croissante, alors $X = F^{-1}(U)$ a pour fonction de répartition $F$.
:::

:::demonstration de=prop-inversion
$F$ est croissante, donc $F^{-1}(U) \leq x$ revient à $U \leq F(x)$. Or $U$ est uniforme : la probabilité que $U \leq F(x)$ est la longueur de l'intervalle, soit $F(x)$. La probabilité que $X \leq x$ vaut donc $F(x)$.
:::

:::exemple titre="Des temps d'attente"
On veut des temps qui suivent $F(x) = 1 - e^{-2x}$, pour $x \geq 0$.

--- solution ---

On écrit $u = 1 - e^{-2x}$, donc $e^{-2x} = 1 - u$, puis $x = -\ln(1 - u) \div 2$.

Avec $u = 0{,}5$, on trouve $x \approx 0{,}35$ : une attente sur deux est plus courte.
:::

Pour une loi à quelques valeurs, on met les probabilités bout à bout avec `np.cumsum`, et `np.searchsorted` trouve le morceau. Pour la loi normale, il n'existe pas de formule simple : `rng.normal` s'en charge.

:::point id=P3 type=nombre reponse="0.5"
$F(x) = x^2$ entre 0 et 1, et le hasard donne $u = 0{,}25$. Quel est le tirage ?
:::

## Vérifier ses tirages {#S5}

:::propriete id=met-verifier titre="Noter une moyenne"
La moyenne de $n$ tirages d'écart-type $s$ a une erreur habituelle de $s \div \sqrt{n}$. On compte l'écart observé en erreurs habituelles :

- entre $-2$ et $2$ : ordinaire ;
- au-delà de 4 : on cherche une erreur dans la formule, pas une autre graine.
:::

La moyenne ne suffit pas. On compare aussi l'écart-type, les extrêmes et la part des tirages dans quelques boîtes.

:::point id=P4 type=nombre reponse="0.1"
L'écart-type d'un tirage vaut 1. Quelle est l'erreur habituelle de la moyenne de 100 tirages ?
:::

## Comme un quant {#S6}

:::methode titre="Une simulation qu'on peut refaire"
1. Un seul générateur, créé au début, avec sa graine écrite dans le programme.
2. Un tableau de hasard par source de risque.
3. Un contrôle sur un cas dont on connaît la réponse exacte.
4. La graine et la version de NumPy, notées à côté du résultat.
:::

**Ton tour.** Simule 10 000 temps d'attente avec $F(x) = 1 - e^{-2x}$. Leur moyenne doit être proche de 0,5. Donne-lui une note.

## Récapitulatif {#S7}

:::resume
- Le hasard d'un ordinateur est une suite calculée.
- La graine fixe le départ, pas la loi.
- `u < p` : un événement de probabilité $p$.
- $X = F^{-1}(U)$ : lire la répartition à l'envers.
- Erreur d'une moyenne : $s \div \sqrt{n}$.
:::

:::references
- [mit-6-041] couvre : la loi uniforme, les fonctions de répartition et la loi des grands nombres ; en anglais.
:::
