## Qui bouge en premier ? {#S1}

:::presentation
Un indice bouge, une action suit. Un taux monte, une monnaie réagit. Pour étudier plusieurs séries à la fois, on écrit une équation par série, où chacune peut dépendre du passé de toutes. Ce chapitre apprend à lire ce modèle, à tester si une série en annonce une autre, et à ne pas confondre annoncer et provoquer.
:::

:::objectifs
- Écrire un VAR(1) à deux séries et l'utiliser pour prévoir.
- Dire ce que signifie la causalité au sens de Granger.
- Conduire le test et lire la statistique $F$.
- Suivre un choc d'une série à l'autre.
- Repérer un modèle trop gros et une conclusion trop rapide.
:::

## Deux séries à la fois {#S2}

:::definition id=def-var titre="Modèle VAR(1)"
$\begin{pmatrix} x_t \\ y_t \end{pmatrix} = A \begin{pmatrix} x_{t-1} \\ y_{t-1} \end{pmatrix} + e_t$, avec une matrice $A$ à deux lignes et deux colonnes, et parfois une constante. Chaque ligne est l'équation d'une série. Avec $p$ jours de passé, on parle de VAR(p).
:::

Un VAR à $k$ séries et $p$ retards contient $k^2 p + k$ coefficients. Chaque équation s'estime par moindres carrés, séparément.

:::point id=P1 type=nombre reponse="7"
$x_t = 0{,}5\,x_{t-1} + 0{,}25\,y_{t-1} + e_t$. Hier, $x$ valait 8 et $y$ valait 12. Quelle prévision pour $x$ ?
:::

## Aider à prévoir {#S3}

:::definition id=def-granger titre="Causalité au sens de Granger"
$x$ cause $y$ au sens de Granger si le passé de $x$ améliore la prévision de $y$, quand on utilise déjà le passé de $y$. C'est une affirmation sur la prévision, pas sur l'effet d'une action.
:::

:::attention
Une troisième variable peut mener les deux. Un simple retard d'affichage peut aussi créer une avance apparente.
:::

:::point id=P2 type=nombre reponse="0.1"
Sans le passé de $x$, l'erreur quadratique est de 2. Avec lui, elle est de 1,8. Quelle part de l'erreur a-t-on gagnée ?
:::

## Le test {#S4}

:::propriete id=met-granger titre="Test de Granger"
Rendre les séries stationnaires et choisir $q$ retards. Estimer $y$ sur son seul passé : somme des carrés $S_0$. Ajouter $q$ retards de $x$ : somme $S_1$, avec $d$ degrés de liberté. Calculer $F = \frac{(S_0 - S_1) \div q}{S_1 \div d}$. Si $F$ dépasse le seuil, le passé de $x$ aide à prévoir $y$.
:::

On choisit le nombre de retards avec un critère comme l'AIC, vu au chapitre 2. On refait le test dans l'autre sens. Et l'on vérifie toujours le gain sur des données neuves.

:::point id=P3 type=nombre reponse="5"
Sans $x$, la somme des carrés est de 130. Avec 3 retards de $x$, elle est de 100, et il reste 50 degrés de liberté. Que vaut $F$ ?
:::

## Suivre un choc {#S5}

:::propriete id=prop-choc titre="Réponse à un choc"
Dans un VAR(1), l'effet d'un choc après $n$ jours s'obtient en le multipliant $n$ fois par $A$. Il s'éteint si toutes les valeurs propres de $A$ sont plus petites que 1 en taille. Pour une seule série de coefficient $f$, l'effet cumulé d'un choc $c$ vaut $\frac{c}{1 - f}$.
:::

:::demonstration de=prop-choc
Sans nouveau hasard, chaque jour multiplie le vecteur par $A$. Après $n$ jours, on l'a multiplié $n$ fois. Le long d'un vecteur propre, cela revient à multiplier par la valeur propre à la puissance $n$, qui tend vers 0 si elle est entre −1 et 1. Pour une seule série, les effets successifs sont $c$, $cf$, $cf^2$, et leur somme géométrique vaut $\frac{c}{1 - f}$.
:::

:::point id=P4 type=nombre reponse="10"
Un choc de 6 frappe un AR(1) de coefficient 0,4. Que vaut la somme de tous ses effets ?
:::

## Rester prudent {#S6}

:::methode titre="Cinq questions avant de conclure"
1. Les séries sont-elles stationnaires ?
2. Le modèle a-t-il beaucoup moins de coefficients que de jours ?
3. Combien de tests ai-je faits en tout ?
4. Une troisième variable, ou un retard d'affichage, explique-t-il l'avance ?
5. Le gain tient-il sur des données neuves, frais compris ?
:::

:::point id=P5 type=nombre reponse="2"
Cinq séries sans lien. On teste toutes les directions au seuil de 10 %. Combien de fausses alertes, en moyenne ?
:::

## Comme un quant {#S7}

:::exemple titre="Une étude, sur un exemple fictif"
Rendements d'un indice $x$ et d'une action $y$, 400 jours, un seul retard. Sans $x$, la somme des carrés des erreurs de $y$ vaut 416. Avec $x$, elle vaut 397, et il reste 397 degrés de liberté. Coefficient de $x$ : 0,12.

--- solution ---

1. **Statistique** : $\frac{(416 - 397) \div 1}{397 \div 397} = 19$. C'est très au-dessus du seuil, proche de 3,9.
2. **Taille** : si l'indice gagne 1 %, on prévoit 0,12 % de plus pour l'action le lendemain.
3. **Gain de prévision** : $1 - \frac{397}{416} \approx 4{,}6$ % de l'erreur. C'est peu, comme presque toujours en finance.
4. **Conclusion** : l'effet est net dans ces données. Il faut encore le vérifier sur des jours neufs, et le comparer aux frais.
:::

**Ton tour.** Note pendant dix jours ton heure de coucher et ton énergie du lendemain, de 1 à 10. L'une annonce-t-elle l'autre ? Quelle troisième variable pourrait mener les deux ?

## Récapitulatif {#S8}

:::resume
- VAR : une équation par série, tous les passés.
- Granger : aider à prévoir, pas provoquer.
- Test : gain par coefficient sur bruit restant.
- Un choc s'éteint si les valeurs propres sont sous 1.
- Trop de coefficients : on apprend du bruit.
- Vérifier sur des données neuves.
:::

:::references
- [mit-18-s096] couvre : les séries à plusieurs dimensions et les modèles VAR ; en anglais.
- [hyndman-prevision] couvre : les autorégressions vectorielles et le choix des retards ; en anglais.
:::
