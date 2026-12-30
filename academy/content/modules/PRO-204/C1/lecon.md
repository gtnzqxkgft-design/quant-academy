## Une vis mal serrée {#S1}

:::presentation
Un défaut a un prix, et ce prix dépend de l'endroit où on le voit. Ce chapitre apprend à le compter, à suivre une pièce à travers plusieurs étapes, puis à décider où un contrôle vaut son prix. Il finit sur sa limite : un contrôle trouve des défauts, il n'en empêche pas. Les ateliers et les montants sont des exemples fictifs.
:::

:::objectifs
- Calculer le coût des défauts selon l'étape où ils sont vus.
- Calculer la part de pièces réussies du premier coup.
- Dire à partir de quel taux de défauts un contrôle est rentable.
- Compter ce qu'un contrôle laisse passer, et choisir de supprimer la cause.
:::

## Où le défaut est vu {#S2}

:::definition id=def-cout-defaut titre="Coût des défauts"
On sépare les défauts selon l'endroit où ils sont découverts. À chaque endroit $i$, il y a $n_i$ défauts, à $c_i$ euros l'un :

$$\text{coût total} = n_1 c_1 + n_2 c_2 + n_3 c_3$$

Le coût grandit en route : à la pièce s'ajoutent le travail, le tri, le transport, l'arrêt chez le client.
:::

:::attention
On entend souvent « 1, 10, 100 » : dix fois plus cher à chaque étape. C'est une image, pas une loi mesurée. Dans un atelier, on demande les vrais montants.
:::

:::point id=P1 type=nombre reponse="580" unite="€"
100 défauts : 90 vus au poste à 2 €, 10 vus en fin de ligne à 40 €. Combien coûtent-ils en tout ?
:::

## Réussir du premier coup {#S3}

:::propriete id=prop-rendement titre="Plusieurs étapes à la suite"
Si chaque étape réussit une part $p_1, p_2, \dots, p_k$ des pièces qu'elle reçoit, la part qui passe toutes les étapes sans défaut est le produit

$$p_1 \times p_2 \times \dots \times p_k$$
:::

:::demonstration de=prop-rendement
On part de $N$ pièces. Après la première étape, il en reste $N p_1$. La deuxième travaille sur ce reste : elle en laisse passer $N p_1 \times p_2$. On continue ainsi jusqu'à la dernière, puis on divise par $N$.
:::

:::definition id=def-premier-coup titre="Réussie du premier coup"
Une pièce conforme, sans retouche. Une pièce retouchée peut être bonne à la sortie : elle a quand même coûté deux fois du travail.
:::

:::point id=P2 type=nombre reponse="81" unite="%"
Deux étapes se suivent. Chacune réussit 90 % des pièces. Quelle part passe les deux sans défaut, en % ?
:::

## Où placer un contrôle {#S4}

:::propriete id=prop-seuil titre="À partir de quel taux contrôler"
Contrôler une pièce coûte $c$. Un défaut manqué coûte $k$. Si le contrôle voit tous les défauts, contrôler chaque pièce est rentable quand le taux de défauts dépasse

$$\frac{c}{k}$$
:::

:::demonstration de=prop-seuil
Pour $N$ pièces et un taux $t$, contrôler coûte $N c$. Ne pas contrôler coûte $N t k$. Contrôler est moins cher quand $N c < N t k$, donc quand $t > c / k$.
:::

:::methode titre="Choisir la place d'un contrôle"
1. Avant une étape chère, ou qu'on ne peut pas défaire.
2. Juste après l'étape qui rate le plus.
3. Si un défaut peut blesser quelqu'un, on contrôle, quel que soit ce calcul.
:::

:::point id=P3 type=nombre reponse="2" unite="%"
Contrôler une pièce coûte 1 €. Un défaut manqué coûte 50 €. À partir de quel taux de défauts, en %, contrôler chaque pièce est-il rentable ?
:::

## Ce qui passe quand même {#S5}

:::propriete id=prop-filtre titre="Un contrôle est un filtre"
Un contrôle qui arrête une part $a$ des défauts en laisse passer une part $1 - a$. Deux contrôles à la suite, s'ils travaillent chacun pour soi, en laissent passer

$$(1 - a)(1 - b)$$
:::

:::attention
Ce calcul suppose que le second contrôle ne compte pas sur le premier. Dans un atelier, ce n'est pas garanti. Un contrôle rejette aussi des pièces bonnes : quand les défauts sont rares, elles peuvent remplir le bac des rejets.
:::

:::methode titre="Trouver, puis empêcher"
1. Protéger le client : trier, tant que le défaut existe.
2. Prévenir le poste où le défaut est né.
3. Supprimer la cause. Le mieux : rendre l'erreur impossible.
4. Vérifier pendant plusieurs semaines, puis arrêter le tri.
:::

:::point id=P4 type=nombre reponse="20" unite="défauts"
Un contrôle arrête 90 % des défauts. 200 défauts y arrivent. Combien passent quand même ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Faut-il ajouter un contrôle à la fin de la ligne ? »"
On montre le calcul, puis ce qu'il ne dit pas.

--- solution ---

« Je demande trois nombres : le prix d'un contrôle, le taux de défauts, le coût d'un défaut chez le client. À 0,50 € le contrôle et 40 € le défaut, il est rentable au-dessus de 1,25 % de défauts. Ensuite, je regarde sa place : avant une étape chère, il évite du travail perdu. Ma limite : il ne supprime aucun défaut, et il en laisse passer. Je le garderais donc le temps de trouver la cause. Et si le défaut peut blesser, je contrôle sans attendre ce calcul. »
:::

## Récapitulatif {#S7}

:::resume
- Un même défaut coûte plus cher quand il est vu plus loin.
- Les réussites de plusieurs étapes se multiplient.
- Bonne à la sortie ne veut pas dire réussie du premier coup.
- Un contrôle est rentable au-dessus de son prix divisé par celui d'un défaut manqué.
- Un contrôle laisse passer des défauts : on cherche la cause.
:::

:::references
- [openclassrooms-amelioration] couvre : les méthodes d'amélioration continue. En français.
- [mit-16-660j] couvre : l'amélioration d'un système de production ou de service. En anglais.
- [toyota-systeme-production] couvre : arrêter le travail pour ne pas transmettre un défaut. En anglais.
:::
