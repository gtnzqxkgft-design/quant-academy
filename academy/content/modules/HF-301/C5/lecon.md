## Une pièce à peine truquée {#S1}

:::presentation
Un fonds quantitatif n'a pas de grande idée. Il cherche un petit avantage, le répète des milliers de fois et surveille chaque centime de frais. Ce chapitre suit le chemin complet : le signal, les petits paris, la neutralité, les coûts, puis le test honnête.
:::

:::objectifs
- Distinguer une idée, un signal et une position.
- Calculer le ratio d'une série de paris indépendants.
- Vérifier qu'un portefeuille est neutre au marché.
- Retirer les coûts, et estimer la capacité d'une stratégie.
- Repérer trois failles dans un test sur le passé.
:::

Les actions, les fonds et les chiffres de ce chapitre sont inventés.

## Trouver un signal {#S2}

:::definition id=def-signal titre="Signal"
Un nombre calculé de la même façon pour chaque action, à une date fixe, avec les seules informations connues ce jour-là. On le centre et on le réduit pour comparer : $z = \frac{x - m}{s}$.
:::

L'**arbitrage statistique** suit l'écart entre deux actions qui se ressemblent. Il parie sur son retour vers sa moyenne. Ce retour n'est pas garanti.

:::point id=P1 type=nombre reponse="2"
Le signal d'une action vaut 14. La moyenne est 10, l'écart-type 2. Quel est son score ?
:::

## Beaucoup de petits paris {#S3}

:::propriete id=prop-paris titre="Ratio de n paris indépendants"
Un pari a un gain moyen $m$ et un écart-type $s$. Avec $n$ paris indépendants, le rapport entre le gain moyen total et son écart-type vaut $\frac{m}{s} \sqrt{n}$.
:::

:::demonstration de=prop-paris
Les gains moyens s'ajoutent : le total vaut $n m$. Pour des paris indépendants, les variances s'ajoutent : la variance totale vaut $n s^2$, et l'écart-type $s \sqrt{n}$. Le rapport vaut $\frac{n m}{s \sqrt{n}} = \frac{m}{s} \sqrt{n}$.
:::

:::attention
Des paris corrélés comptent beaucoup moins. Avec une corrélation $\rho$ entre eux, $n$ paris n'en valent que $\frac{n}{1 + (n-1)\rho}$.
:::

:::point id=P2 type=nombre reponse="1"
Gain moyen d'un pari : 0,1 %. Écart-type : 1 %. On fait 100 paris indépendants. Quel est le ratio ?
:::

## Ne pas parier sur le marché {#S4}

:::definition id=def-neutre titre="Neutre au marché"
On achète le haut du classement, on vend le bas, et l'on ajuste pour que la somme des bêtas soit nulle. Le résultat ne dépend plus que de l'écart entre les deux groupes.
:::

Un bêta nul n'efface pas tout. Un secteur, une taille d'entreprise ou un pays peuvent se glisser dans le classement.

:::point id=P3 type=nombre reponse="0.4" unite="M€"
Le fonds achète 10 M€ d'actions qui gagnent 3 %, et vend 10 M€ d'actions qui perdent 1 %. Quel est son résultat ?
:::

## Payer chaque échange {#S5}

:::propriete id=prop-couts titre="Gain après frais"
Avec un gain avant frais $g$, $r$ renouvellements par an et un coût $c$ par renouvellement, il reste $g - r c$.
:::

:::demonstration de=prop-couts
Chaque renouvellement échange tout le portefeuille et coûte $c$. Après $r$ renouvellements, on a payé $r c$, que l'on retire du gain.
:::

La **capacité** est la somme au-delà de laquelle les ordres du fonds font bouger les cours et mangent son gain.

:::point id=P4 type=nombre reponse="3" unite="%"
Gain avant frais : 9 %. Le portefeuille est renouvelé 30 fois, à 0,2 % chaque fois. Quel est le gain après frais ?
:::

## Tester sans se mentir {#S6}

:::definition id=def-hors-echantillon titre="Hors échantillon"
Des données gardées à part, que le modèle n'a pas vues pendant son réglage. On ne les utilise qu'une fois.
:::

Trois failles reviennent sans cesse. Lire le futur : utiliser une information qui n'était pas encore publiée. Trop essayer : garder le meilleur de centaines de réglages. Oublier les coûts.

:::point id=P5 type=nombre reponse="3"
On teste 60 idées sans valeur. Chacune a 5 chances sur 100 de paraître bonne. Combien paraîtront bonnes, en moyenne ?
:::

## Comme un quant {#S7}

:::exemple titre="La fiche d'une stratégie"
Écris la fiche d'une stratégie avant tout calcul.

--- solution ---

1. **Idée** : les actions vendues en panique rebondissent souvent dans la semaine.
2. **Signal** : variation du cours sur cinq jours, multipliée par −1, centrée et réduite dans chaque secteur.
3. **Position** : achat du dixième le plus haut, vente du dixième le plus bas, bêtas compensés.
4. **Coûts** : portefeuille renouvelé chaque semaine, soit 52 fois. À 0,1 % chaque fois, 5,2 % par an.
5. **Test** : réglage sur dix ans, puis une seule lecture des cinq années suivantes.
6. **Arrêt** : si le ratio observé reste sous 0 pendant deux ans.
:::

**Ton tour.** Choisis un comportement que tu as déjà vu, dans un magasin ou en ligne. Écris les six lignes.

## Récapitulatif {#S8}

:::resume
- Idée, puis signal, puis position.
- Ratio de $n$ paris indépendants : $\frac{m}{s}\sqrt{n}$.
- Neutre : les bêtas se compensent, pas seulement les montants.
- Après frais : $g - r c$.
- Test : pas de futur, peu d'essais, coûts comptés, données gardées à part.
:::

:::references
- [cfa-programme] couvre : les stratégies quantitatives et les tests sur données passées ; en anglais.
- [bkm-investments] couvre : la neutralité au marché et l'évaluation des performances ; en anglais.
:::
