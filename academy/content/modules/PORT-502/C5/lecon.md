## Vingt équipes, une règle {#S1}

:::presentation
Certains fonds confient leur argent à des dizaines d'équipes. Chacune a sa stratégie. Le métier de celui qui répartit le capital tient en quatre gestes : combiner, doser, limiter, et prévoir le jour où tout se lie.
:::

:::objectifs
- Calculer le ratio de Sharpe d'un mélange de stratégies.
- Donner à chaque équipe un capital tiré de son budget de risque.
- Écrire des seuils de perte qui réduisent, puis ferment.
- Mesurer le risque total quand les liens montent en crise.
:::

:::attention
Tous les nombres de ce chapitre sont fictifs.
:::

## Combiner des stratégies {#S2}

:::propriete id=prop-sharpe titre="Ratio de Sharpe d'un mélange"
$N$ stratégies ont le même ratio de Sharpe $S$, le même écart type et la même corrélation $\rho$ deux à deux. À parts égales, le ratio du mélange vaut $S \sqrt{\dfrac{N}{1 + (N - 1) \rho}}$.
:::

:::demonstration de=prop-sharpe
Chaque stratégie a un gain moyen $m$ et un écart type $s$. Le mélange garde le gain moyen $m$. Sa variance contient $N$ termes $\dfrac{s^2}{N^2}$ et $N(N - 1)$ termes $\dfrac{\rho\, s^2}{N^2}$, soit $\dfrac{s^2}{N} (1 + (N - 1) \rho)$. On divise $m$ par la racine de cette variance, avec $S = \dfrac{m}{s}$.
:::

Sans lien, $\rho = 0$, le ratio est multiplié par $\sqrt{N}$. Avec un lien positif, il ne dépasse jamais $\dfrac{S}{\sqrt{\rho}}$, quel que soit le nombre de stratégies.

:::point id=P1 type=nombre reponse="1.5"
Neuf stratégies indépendantes, ratio de Sharpe 0,5 chacune, à risque égal. Ratio du mélange ?
:::

## Donner un budget de risque {#S3}

:::definition id=def-budget titre="Budget de risque"
Le risque, en euros, qu'une équipe a le droit d'apporter. Il vaut son capital multiplié par l'écart type de ses résultats. On fixe le budget, et le capital en découle.
:::

On garde des budgets proches les uns des autres. Les gains d'une seule année contiennent trop de hasard pour justifier un doublement. On ajuste lentement, sur plusieurs années de résultats.

:::point id=P2 type=nombre reponse="30" unite=M€
Une équipe a un écart type de 10 %. Elle doit apporter 3 M€ de risque. Capital à lui donner, en M€ ?
:::

## Écrire les limites {#S4}

:::definition id=def-regle titre="Règle d'allocation et de retrait"
Un texte court, signé avant de commencer. Il fixe le budget de risque, les seuils de perte mesurés **depuis le sommet**, ce que l'on fait à chaque seuil, et les fautes qui entraînent un retrait immédiat.
:::

| Situation | Action |
|---|---|
| perte ordinaire, moins d'un écart type | garder |
| premier seuil touché | réduire de moitié |
| second seuil touché | fermer |
| méthode changée sans prévenir | fermer |

Un seuil se choisit par rapport à l'écart type de l'équipe. Trop serré, il arrête de bonnes équipes par hasard. Trop large, il ne protège plus personne.

:::point id=P3 type=nombre reponse="15" unite=%
Sommet : 40 M€. Valeur actuelle : 34 M€. Perte depuis le sommet, en % ?
:::

## Quand tout se lie {#S5}

:::exemple titre="Neuf équipes, deux météos"
Chacune apporte 3 M€ de risque.

--- solution ---

Temps calme, sans lien : $3 \times \sqrt{9} = 9$ M€. Crise, comme une seule équipe : $9 \times 3 = 27$ M€. Le fonds garde de quoi tenir avec un nombre proche du second.
:::

Deux coûts se cachent aussi entre les équipes. Deux ordres opposés sur le même titre paient des frais pour rien. Et les primes se calculent équipe par équipe : le fonds peut en verser une année où il ne gagne rien.

:::point id=P4 type=nombre reponse="12" unite=M€
Quatre équipes apportent 3 M€ de risque chacune. En crise, elles bougent comme une seule. Risque total, en M€ ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment répartissez-vous le capital entre dix équipes ? »"
Une question de fonds à plusieurs stratégies.

--- solution ---

Je pars d'un budget de risque presque égal, pas d'un capital égal. Je corrige un peu selon les liens : une équipe différente des autres mérite plus. J'écris deux seuils de perte par équipe, en écarts types. Chaque soir, j'additionne les positions de tous. Et je teste le fonds avec des liens de crise, pas seulement ceux de l'an dernier.
:::

## Récapitulatif {#S7}

:::resume
- Sans lien, le ratio de Sharpe grandit comme la racine du nombre de stratégies.
- Capital = budget de risque divisé par l'écart type.
- Deux seuils : réduire, puis fermer.
- En crise, les risques s'additionnent.
:::

:::references
- [bkm-investments] couvre : gestion active et combinaison de portefeuilles ; ouvrage non ouvert.
- [cfa-programme] couvre : place de l'allocation dans la gestion de portefeuille ; en anglais.
- [openstax-finance] couvre : ratio de Sharpe et diversification ; en anglais.
:::
