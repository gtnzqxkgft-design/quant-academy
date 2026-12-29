## Une journée étrange {#S1}

:::presentation
Ta stratégie est neutre, diversifiée, testée. Un matin, elle perd plus que jamais, et le marché n'a pas bougé. Ce chapitre explique comment des fonds qui se ressemblent se font tomber les uns les autres, comment reconnaître l'épisode, et comment écrire un plan avant qu'il n'arrive.
:::

:::objectifs
- Mesurer une position en jours de sortie.
- Calculer la réduction qu'impose une perte avec du levier.
- Distinguer une fermeture en masse d'une chute du marché.
- Régler un levier et une règle de réduction à l'avance.
:::

## Trop de monde {#S2}

:::definition id=def-foule titre="Encombrement"
Beaucoup de capital placé sur les mêmes positions. Les positions des autres sont cachées : on cherche des indices indirects.
- Des actions vendues devenues chères à emprunter.
- Des stratégies proches qui gagnent et perdent les mêmes jours.
- Un gain qui diminue d'année en année.
:::

:::exemple titre="Compter en jours"
Position : 24 M€. Volume : 80 M€ par jour, dont 5 % pour toi. Combien de jours ?

--- solution ---

$80 \times 5\,\% = 4$ M€ par jour. $24 \div 4 = 6$ jours, si personne d'autre ne sort.
:::

:::point id=P1 type=nombre reponse="4"
Position : 40 M€. Volume : 100 M€ par jour. Tu prends au plus 10 % du volume. Combien de jours pour sortir ?
:::

## La spirale {#S3}

:::definition id=def-spirale titre="Spirale de réduction"
1. Une perte réduit le capital.
2. Le levier dépasse la limite.
3. Le fonds ferme des positions, vite.
4. Les prix bougent contre tous ceux qui ont les mêmes.
5. Ils perdent, et le cycle recommence chez eux.
:::

:::propriete id=prop-reduction titre="Combien fermer"
Avec un levier $L$, une perte $p$ oblige à fermer $L \times p$ pour revenir au même levier.
:::

:::demonstration de=prop-reduction
Avant : brute $LC$. Après la perte, le capital vaut $C - p$, donc la brute permise vaut $L(C - p) = LC - Lp$. La différence est $Lp$.
:::

:::point id=P2 type=nombre reponse="120"
Capital 100 M€, exposition brute 600 M€. Une perte de 20 M€ survient, la brute ne change presque pas. Combien de M€ faut-il fermer pour revenir au levier de départ ?
:::

## Reconnaître l'épisode {#S4}

:::definition id=def-episode titre="Trois mauvais jours, trois causes"
- Une seule action chute : une nouvelle propre.
- Achats et ventes baissent ensemble : le marché.
- Achats en baisse, ventes en hausse, partout et sans nouvelle : une fermeture en masse.

Les prix reviennent parfois ensuite. Ceux qu'on a forcés à fermer n'en profitent pas.
:::

:::exemple titre="Août 2007"
Pendant la semaine du 6 août 2007, des fonds d'actions quantitatifs ont subi de très fortes pertes. Quelle explication proposent Khandani et Lo ?

--- solution ---

La fermeture rapide d'un ou de plusieurs gros portefeuilles neutres, puis des réductions en chaîne. Ils notent aussi un rebond marqué le 10 août. C'est une **hypothèse**, appuyée sur des simulations : les positions réelles des fonds ne sont pas publiques.
:::

:::point id=P3 type=nombre reponse="4"
Un portefeuille perd 6 % en un jour. Son agitation habituelle est de 1,5 % par jour. Combien d'écarts-types représente la perte ?
:::

## Un plan, à froid {#S5}

:::methode titre="Écrire le plan"
1. Choisir la perte maximale acceptée, en % du capital.
2. Écrire des scénarios, dont une fermeture en masse.
3. Régler le levier sur le **pire** d'entre eux.
4. Garder un coussin de capital libre.
5. Écrire combien fermer, à quelle perte, dans quel ordre.
:::

:::definition id=met-plan titre="Règle de réduction"
Une règle décidée à l'avance : « après telle perte, je ramène l'exposition à tel niveau ». Elle coûte de l'argent si les prix rebondissent, et sauve le fonds s'ils continuent.
:::

:::attention
Un historique sans crise ne prouve pas qu'une stratégie est sûre. Il prouve qu'elle n'a pas encore été mise à l'épreuve.
:::

:::point id=P4 type=nombre reponse="5"
Le pire scénario coûte 3 % de l'exposition brute. Tu acceptes de perdre 15 % du capital. Quel est le levier brut maximal ?
:::

## Comme un quant {#S6}

:::exemple titre="Quand le prêteur change la règle"
Capital 60 M€, brute 300 M€, garantie de 20 %. Elle passe à 25 %. Que faut-il faire ?

--- solution ---

Brute permise : $60 \div 0{,}25 = 240$ M€. Il faut fermer 60 M€, sans avoir rien perdu. C'est pourquoi on ne vit jamais au maximum de ce que le prêteur autorise.
:::

## Récapitulatif {#S7}

:::resume
- Des données communes mènent à des positions communes.
- Perdre fait monter le levier, qui oblige à fermer.
- Achats en baisse et ventes en hausse, partout : fermeture en masse.
- Le levier se règle sur le pire scénario.
- Le plan s'écrit avant.
:::

:::references
- [khandani-lo-2011] couvre : l'épisode d'août 2007 et l'hypothèse des fermetures en chaîne ; notices et résumés lus, article non ouvert.
- [avellaneda-lee-2010] couvre : une stratégie d'arbitrage statistique étudiée aussi pendant l'été 2007 ; notice et résumé lus, article non ouvert.
- [python-tutoriel-fr] couvre : les boucles et les conditions utilisées dans les programmes.
:::
