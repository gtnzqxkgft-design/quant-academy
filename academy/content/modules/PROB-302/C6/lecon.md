## Trop beau pour être vrai {#S1}

:::presentation
Avant de croire un modèle, on l'interroge : un seul point le porte-t-il ? les extrêmes sont-ils bien décrits ? a-t-il compris, ou appris par cœur ? Ce chapitre donne les outils pour répondre, et pour choisir entre plusieurs modèles.
:::

:::objectifs
- Repérer un point qui pèse trop sur la droite.
- Lire un graphique des quantiles.
- Comparer des modèles par AIC et BIC.
- Reconnaître un sur-ajustement, et tester sur des données jamais vues.
:::

Les stratégies et les études de ce chapitre sont inventées.

## Les points qui pèsent {#S2}

:::definition id=def-levier titre="Levier"
Avec une seule variable, le levier du point $i$ est
$$h_i = \frac{1}{n} + \frac{(x_i - \bar{x})^2}{S}$$
En général, les leviers sont les nombres de la diagonale de $X(X^{T}X)^{-1}X^{T}$. Leur moyenne est le nombre de coefficients divisé par $n$.
:::

:::propriete id=prop-standard titre="Résidu standardisé"
$$\frac{e_i}{s\sqrt{1 - h_i}}$$
où $s$ est l'estimation de $\sigma$. La variance d'un résidu vaut $\sigma^2(1 - h_i)$ : un point à fort levier a un résidu plus petit que son erreur.
:::

La **distance de Cook** combine le levier et le résidu : elle mesure de combien toutes les prévisions bougent quand on retire le point.

:::point id=P1 type=nombre reponse="0.08"
Un modèle a 4 coefficients et 50 observations. Quel est le levier moyen ?
:::

## Les extrêmes {#S3}

:::definition id=def-qq titre="Graphique des quantiles"
On range les résidus standardisés du plus petit au plus grand, et on les place en face des valeurs qu'une loi normale donnerait. Sur la diagonale : conforme. Au-delà de la diagonale aux deux bouts : des **queues épaisses**, donc plus d'extrêmes.
:::

| Forme des résidus | Premier geste |
|---|---|
| Éventail | erreurs robustes, ou logarithme |
| Vague dans le temps | Newey-West, ou un modèle avec mémoire |
| Bol | ajouter une courbe |
| Queues épaisses | ne pas calculer un risque avec une loi normale |

:::point id=P2 type=nombre reponse="20"
Avec une loi normale, environ 5 % des résidus standardisés dépassent 2 en valeur absolue. Combien en attend-on sur 400 ?
:::

## Le prix de la complexité {#S4}

:::definition id=def-aic titre="AIC et BIC"
Avec $p$ coefficients et la somme des carrés des résidus $SCR$, et des erreurs supposées normales :
$$\text{AIC} = n \ln\left(\frac{SCR}{n}\right) + 2p$$
$$\text{BIC} = n \ln\left(\frac{SCR}{n}\right) + p \ln(n)$$
Le plus petit gagne. On ne compare que des modèles qui expliquent la même variable, sur les mêmes observations.
:::

:::point id=P3 type=nombre reponse="100"
La partie d'erreur vaut 90, et le modèle a 5 coefficients. Que vaut l'AIC ?
:::

## Apprendre par cœur {#S5}

:::definition id=def-surajust titre="Sur-ajustement"
Un modèle est **sur-ajusté** quand il a appris le bruit de l'échantillon en plus du signal. Il est très bon sur les données apprises, et nettement moins bon sur des données nouvelles.
:::

:::point id=P4 type=nombre reponse="5"
Erreur sur les données apprises : 3. Erreur sur des données nouvelles : 8. Quel est l'écart ?
:::

## Jamais vu {#S6}

:::definition id=def-glissant titre="Validation croisée, test glissant"
**Validation croisée** : on met de côté un bloc après l'autre, et l'on fait la moyenne des erreurs. **Test glissant**, pour des données dans le temps : on apprend sur une période, on teste sur la suivante, puis on avance.
:::

:::attention
Un bloc qui a servi à choisir n'est plus un bloc jamais vu. On garde un dernier bloc, ouvert une seule fois.
:::

:::point id=P5 type=nombre reponse="2"
60 mois de données. Apprentissage sur 36 mois, test sur les 12 suivants, puis décalage de 12. Combien de tests ?
:::

## Comme un quant {#S7}

:::exemple titre="La question d'entretien"
« J'ai une stratégie avec un ratio de Sharpe de 3 sur dix ans. Que me demandez-vous ? »

--- solution ---

1. **Combien d'idées avez-vous essayées ?** Le meilleur de 500 essais est surtout chanceux.
2. **Sur quelles données ?** Construites, choisies et testées sur la même période : le chiffre ne vaut rien.
3. **Et sans les cinq meilleurs jours ?** Si tout s'effondre, quelques points portent le résultat.
4. **Et les frais ?** Un modèle qui change d'avis chaque jour coûte cher.
:::

**Ton tour.** Cherche une publicité qui montre une performance passée. Écris les trois questions que tu poserais.

## Récapitulatif {#S8}

:::resume
- Influence : loin en $x$, et loin de la droite.
- Quantiles : les bouts parlent des extrêmes.
- AIC, BIC : erreur, plus un prix par coefficient.
- Sur-ajustement : bon sur le passé seulement.
- La vraie note : des données jamais vues.
:::

:::references
- [mit-18-s096] couvre : la régression, ses diagnostics et ses applications en finance ; en anglais.
- [cfa-programme] couvre : le choix de modèle et le sur-ajustement ; en anglais.
:::
