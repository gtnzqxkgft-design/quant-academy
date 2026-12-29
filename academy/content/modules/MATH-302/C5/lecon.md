## Un centième de trop {#S1}

:::presentation
Un calcul peut être juste à chaque étape, et donner un résultat inutilisable. La faute vient alors du problème lui-même, qui grossit les petites erreurs. Ce chapitre apprend à le voir d'avance, à le mesurer, et à le réparer.
:::

:::objectifs
- Reconnaître un système fragile, et calculer son conditionnement.
- Prévoir combien de chiffres justes il restera.
- Choisir une méthode de résolution stable, et réparer une matrice trop fragile.
:::

**L'exemple de départ.** $x + y = 2$ et $x + 1{,}01y = 2{,}01$ donnent $(1 \,; 1)$. Avec 2,02 au lieu de 2,01, on trouve $(0 \,; 2)$.

## L'erreur qui grossit {#S2}

En soustrayant les deux équations, il reste $0{,}01y = b - 2$. Diviser par 0,01, c'est multiplier par 100 : l'erreur sur $b$ est multipliée par 100, elle aussi. Les deux équations se ressemblent trop.

:::point id=P1 type=nombre reponse="3"
$x + y = 2$ et $x + 1{,}01y = b$. On se trompe de 0,03 sur $b$. De combien se trompe-t-on sur $y$ ?
:::

## Un nombre pour le dire {#S3}

:::definition id=def-cond titre="Conditionnement"
Le conditionnement d'une matrice qui a un inverse est sa plus grande valeur singulière, divisée par la plus petite : $K = \frac{\sigma_1}{\sigma_n}$. Il vaut toujours au moins 1.
:::

Pour une matrice symétrique, les valeurs singulières sont les valeurs propres sans leur signe.

:::propriete id=prop-erreur titre="Ce qu'il annonce"
Si $Ax = b$, l'erreur relative sur $x$ est au plus $K$ fois l'erreur relative sur $b$.
:::

:::demonstration de=prop-erreur
Une erreur $e$ sur $b$ crée une erreur $h$ sur $x$, avec $Ah = e$. La matrice étire $h$ d'au moins $\sigma_n$ : la longueur de $h$ vaut au plus celle de $e$ divisée par $\sigma_n$. Elle étire $x$ d'au plus $\sigma_1$ : la longueur de $x$ vaut au moins celle de $b$ divisée par $\sigma_1$. En divisant, on obtient le facteur $\sigma_1 \div \sigma_n$.
:::

:::attention
Un déterminant minuscule ne prouve rien. La matrice qui multiplie tout par 0,001 a un conditionnement de 1.
:::

:::point id=P2 type=nombre reponse="8"
Les valeurs singulières d'une matrice sont 40 et 5. Quel est son conditionnement ?
:::

## Compter les chiffres justes {#S4}

Un ordinateur garde environ 16 chiffres. Voilà pourquoi `0.1 + 0.2` donne `0.30000000000000004` en Python.

:::propriete id=prop-chiffres titre="Un zéro, un chiffre"
Si le conditionnement est un 1 suivi de $k$ zéros, on peut perdre jusqu'à $k$ chiffres justes.
:::

La soustraction de deux nombres presque égaux est le geste le plus risqué : les chiffres sûrs s'annulent, il ne reste que les derniers.

:::point id=P3 type=nombre reponse="7"
L'ordinateur a 16 chiffres. Le conditionnement est un 1 suivi de 9 zéros. Combien de chiffres justes reste-t-il, au pire ?
:::

## Choisir la bonne méthode {#S5}

:::propriete id=prop-carre titre="Le prix du carré"
Le conditionnement de $A^{T}A$ est le carré de celui de $A$.
:::

:::demonstration de=prop-carre
Les valeurs propres de $A^{T}A$ sont les carrés des valeurs singulières de $A$. Le rapport de deux carrés est le carré du rapport.
:::

- On résout $Ax = b$ directement, sans calculer l'inverse.
- Dans une régression, on travaille sur la table $X$ avec une décomposition, plutôt que sur $X^{T}X$.
- Un petit écart entre $Ax$ et $b$ ne prouve pas que $x$ est bon, si le conditionnement est grand.

:::point id=P4 type=nombre reponse="40000"
Le conditionnement de $A$ vaut 200. Combien vaut celui de $A^{T}A$ ?
:::

## Réparer {#S6}

**D'abord les unités.** Une colonne en euros et une autre en millions d'euros suffisent à rendre une matrice fragile. On met les colonnes à la même échelle.

:::propriete id=prop-diagonale titre="Épaissir la diagonale"
Si $A$ est symétrique, ajouter $\lambda$ à chaque case de la diagonale ajoute $\lambda$ à chaque valeur propre.
:::

:::demonstration de=prop-diagonale
Si $Av = \mu v$, alors $(A + \lambda I)v = \mu v + \lambda v = (\mu + \lambda)v$.
:::

Quand les valeurs propres sont positives, la plus petite grandit beaucoup, la plus grande presque pas : le conditionnement chute. On accepte une petite erreur connue, contre une grande erreur invisible.

:::point id=P5 type=nombre reponse="10"
Une matrice symétrique a pour valeurs propres 18 et 0. On ajoute 2 à chaque case de sa diagonale. Quel est le nouveau conditionnement ?
:::

## Comme un quant {#S7}

:::exemple titre="La question d'entretien"
« Ton programme de portefeuille propose d'acheter 40 fois le capital d'une action, et d'en vendre 39 fois une autre. Que fais-tu ? » (exemple fictif)

--- solution ---

1. **Reconnaître.** Deux positions énormes qui s'annulent presque : c'est la signature d'une matrice de covariance mal conditionnée.
2. **Mesurer.** Je calcule le conditionnement, et je regarde la direction de la plus petite valeur propre.
3. **Expliquer.** Le programme croit avoir trouvé une direction presque sans risque. Elle vient surtout du bruit des données.
4. **Réparer.** Mêmes échelles, puis un petit nombre sur la diagonale, ou des limites sur les positions.
5. **Vérifier.** Je change un peu les données : si le portefeuille ne bouge presque plus, il devient utilisable.
:::

**Ton tour.** Ferme cette page et explique à voix haute, en trente secondes, pourquoi deux équations presque identiques sont dangereuses.

## Récapitulatif {#S8}

:::resume
- Conditionnement : le plus grand étirement, divisé par le plus petit.
- Il multiplie l'erreur relative, au pire.
- Un zéro de plus : un chiffre juste de moins.
- Former $A^{T}A$ met le conditionnement au carré.
- On résout sans calculer l'inverse.
- Mêmes échelles, puis un peu de diagonale.
:::

:::references
- [mit-18-06] couvre : les systèmes linéaires et les valeurs singulières ; en anglais.
- [strang-linear-algebra] couvre : le conditionnement et le calcul numérique ; en anglais.
:::
