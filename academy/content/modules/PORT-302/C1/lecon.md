## Un seul nombre pour le risque ? {#S1}

:::presentation
Combien peut-on perdre ? Un gérant, une banque et un investisseur posent la même question, et chacun voudrait un seul nombre. Ce chapitre compare les trois réponses les plus utilisées. Aucune n'est complète, et savoir ce que chacune cache fait partie du métier.
:::

:::objectifs
- Dire ce que la volatilité mesure, et ce qu'elle cache.
- Lire et calculer une VaR, avec sa durée et son niveau.
- Calculer la perte moyenne au-delà de la VaR.
- Reconnaître une mesure cohérente, et montrer que la VaR ne l'est pas.
:::

Dans tout le module, une **perte** est comptée positivement : perdre 10 €, c'est une perte de 10. Les fonds, les prêts et les montants sont inventés.

## Ce que la volatilité cache {#S2}

La volatilité est l'écart-type des gains. Elle mélange les hausses et les baisses, les petits écarts fréquents et les accidents rares.

:::exemple titre="Même volatilité, risques différents"
Le pari A gagne ou perd 30 €, à pile ou face. Le pari B perd 90 € dans 10 % des cas, et gagne 10 € sinon. Compare-les.

--- solution ---

Les deux ont une moyenne nulle. La variance de A vaut $30^2 = 900$. Celle de B vaut $0{,}1 \times 90^2 + 0{,}9 \times 10^2 = 810 + 90 = 900$.

Les deux volatilités valent 30 €. Pourtant la pire perte de B est trois fois celle de A.
:::

:::point id=P1 type=nombre reponse="25" unite="€"
Un pari gagne ou perd 25 €, à pile ou face. Quelle est sa volatilité, en € ?
:::

## La VaR {#S3}

:::definition id=def-var titre="VaR"
La **VaR** de niveau 95 %, sur une durée donnée, est la plus petite perte que l'on dépasse dans **au plus** 5 % des cas. Une VaR s'annonce avec trois nombres : un montant, une durée, un niveau.
:::

:::propriete id=prop-normale titre="Pour des pertes normales"
Si la perte suit une loi normale de moyenne $\mu$ et d'écart-type $\sigma$ :

| Niveau | VaR | Moyenne au-delà |
|---|---|---|
| 95 % | $\mu + 1{,}645\,\sigma$ | $\mu + 2{,}063\,\sigma$ |
| 97,5 % | $\mu + 1{,}960\,\sigma$ | $\mu + 2{,}338\,\sigma$ |
| 99 % | $\mu + 2{,}326\,\sigma$ | $\mu + 2{,}665\,\sigma$ |

Un gain moyen compte ici comme une perte moyenne négative.
:::

:::demonstration de=prop-normale
La perte s'écrit $\mu + \sigma Z$, où $Z$ suit une loi normale centrée réduite. Dépasser $\mu + \sigma z$ revient à avoir $Z > z$. Le seuil de 5 % est $z = 1{,}645$.

Pour la moyenne au-delà, notons $f(z) = \frac{1}{\sqrt{2\pi}}\,e^{-z^2/2}$ la densité de $Z$. Comme la dérivée de $f$ vaut $-z f(z)$, on a $\int_{z}^{\infty} u f(u)\,\mathrm{d}u = f(z)$. La moyenne de $Z$ au-delà de $z$ vaut donc $f(z)$ divisé par la probabilité d'y être : $0{,}1031 \div 0{,}05 \approx 2{,}063$.
:::

:::attention
La VaR n'est pas une perte maximale. À 95 % sur un jour, on la dépasse environ un jour sur vingt.
:::

:::point id=P2 type=nombre reponse="11"
On range 200 pertes simulées, de la pire à la plus faible. Quel est le rang de celle qui donne la VaR à 95 % ?
:::

## La perte moyenne au-delà {#S4}

:::definition id=def-es titre="Perte moyenne au-delà (ES)"
L'**ES** de niveau 95 %, de l'anglais *expected shortfall*, est la perte moyenne dans les 5 % pires cas. Elle est toujours au moins égale à la VaR de même niveau.
:::

La VaR dit où commence la zone des pires cas. L'ES dit ce qu'on y perd en moyenne. En échange, elle est plus difficile à estimer, car elle repose sur quelques valeurs extrêmes.

:::finance faits="bale_perte_moyenne_niveau"
Le Comité de Bâle fixe des règles communes pour les banques. Pour le risque de marché, il a remplacé la VaR à 99 % par l'ES à 97,5 %. Pour une loi normale, les deux montants sont presque égaux. Pour des pertes extrêmes, l'ES réagit et la VaR non.
:::

:::point id=P3 type=nombre reponse="100" unite="€"
Dans les 5 % pires cas, 1 % perdent 300 € et 4 % perdent 50 €. Combien vaut l'ES à 95 %, en € ?
:::

## Une mesure cohérente {#S5}

:::definition id=def-coherente titre="Mesure cohérente"
Une mesure de risque est **cohérente** si elle suit quatre règles.

1. **Ordre** : si un portefeuille perd toujours plus qu'un autre, il est plus risqué.
2. **Taille** : doubler les positions double le risque.
3. **Argent de côté** : ajouter 10 € sûrs réduit le risque de 10 €.
4. **Mélange** (sous-additivité) : le risque d'un tout ne dépasse pas la somme des risques.
:::

:::exemple titre="La VaR échoue à la quatrième règle"
Deux prêts indépendants de 100 k€ font chacun défaut dans 4 % des cas. Compare leurs VaR à 95 %, puis leurs ES.

--- solution ---

Un prêt perd dans 4 % des cas, moins de 5 % : sa VaR est nulle. Les deux ensemble perdent au moins 100 k€ dans $1 - 0{,}96^2 = 7{,}84$ % des cas : la VaR passe à 100 k€. Or $0 + 0 < 100$.

L'ES d'un prêt vaut $4 \times 100 \div 5 = 80$ k€. Celle des deux vaut $(0{,}16 \times 200 + 4{,}84 \times 100) \div 5 = 103{,}2$ k€. Et $103{,}2 < 80 + 80$ : la règle est respectée.
:::

:::point id=P4 type=nombre reponse="9" unite="k€"
La VaR d'un fonds vaut 12 k€. On ajoute 3 k€ d'argent sûr au fonds. Combien vaut-elle maintenant, en k€ ?
:::

## Comme un quant {#S6}

:::methode titre="Lire un nombre de risque"
1. Demande la durée et le niveau.
2. Demande la VaR **et** l'ES. Compare leur rapport à 1,25, la valeur d'une cloche.
3. Cherche les pertes plus rares que le niveau choisi : elles sont invisibles dans la VaR.
4. Demande-toi si la limite peut être contournée.
:::

**Ton tour.** Invente un portefeuille dont la VaR à 95 % est nulle et qui peut perdre un million d'euros. Calcule son ES.

## Récapitulatif {#S7}

:::resume
- Volatilité : des écarts, dans les deux sens.
- VaR : un seuil, avec une durée et un niveau.
- ES : la perte moyenne au-delà du seuil.
- Une VaR peut rater un accident rare.
- L'ES est cohérente, la VaR non.
:::

:::references
- [bale-note-risque-marche] couvre : le remplacement de la VaR par l'ES dans les règles bancaires ; en anglais.
- [hull-options] couvre : la VaR et l'ES ; ouvrage non vérifié en ligne.
:::
