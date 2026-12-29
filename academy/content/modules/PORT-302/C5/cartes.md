## Ce que la VaR ne voit pas {#S1}

:::mission ref=K01 kp=PORT-302.C5:rejouer retour=S6 figure=loin titre="La question du chef"
Deux années sans tempête, une VaR bien sage.
--- apres ---
Une VaR parle des jours qu'elle a vus. Un **stress test** pose la question des autres : « et si ? »
:::

:::predire ref=K02/1 kp=PORT-302.C5:rejouer titre="Un choc, une perte"
Une seule ligne, pour commencer.
--- apres ---
Tout stress test commence ainsi : une position, un choc, une perte.
:::

## Rejouer une crise {#S2}

:::exemple ref=K03/1 kp=PORT-302.C5:rejouer pourquoi_apres=1 titre="Deux lignes, deux chocs"
Tu possèdes 400 k€ d'actions et 200 k€ d'obligations. Scénario : actions −10 %, obligations +3 %.
--- etape but="Les actions" ---
Elles perdent $400 \times 0{,}1 = 40$ k€.
--- etape but="Les obligations" ---
Elles gagnent $200 \times 0{,}03 = 6$ k€.
--- etape but="Le total" ---
$40 - 6 = 34$ k€ de perte.
:::

:::carte ref=K04 kp=PORT-302.C5:rejouer lire=def-stress titre="Hier ou aujourd'hui ?"
Une vieille crise, un portefeuille récent.
:::

:::classer ref=K06 kp=PORT-302.C5:rejouer titre="Trois façons de demander"
Le passé, l'imagination, ou le résultat.
:::

:::piege ref=K05 kp=PORT-302.C5:rejouer confiance=oui titre="Pas de prix pour cette ligne"
La case du tableau reste vide.
--- apres ---
Une absence de donnée n'est pas une absence de risque.
:::

:::recap refs=P1,K07/1 kp=PORT-302.C5:rejouer titre="Dans les deux sens"
:::

## Imaginer un scénario {#S3}

:::predire ref=K08 kp=PORT-302.C5:imaginer titre="Une histoire qui se tient"
Une seule chose change dans ton scénario.
--- apres ---
Un scénario **cohérent** part d'une cause, et fait bouger tout ce qu'elle touche.
:::

:::estompe ref=K09 kp=PORT-302.C5:imaginer montrer=0 titre="Du marché au fonds"
**L'idée** : traduire le choc du marché en choc sur chaque ligne.
--- etape but="Le choc de la ligne" ---
Le bêta, fois la baisse du marché.
--- etape but="La perte de la ligne" ---
Ce choc, appliqué au montant.
--- etape but="Le total" ---
Pertes et gains ensemble.
:::

:::piege ref=K11 kp=PORT-302.C5:imaginer confiance=oui titre="Attaquer sa protection"
Tes obligations t'ont sauvé à chaque fois.
--- apres ---
Teste d'abord ce sur quoi tu comptes le plus.
:::

:::carte ref=K10/1 kp=PORT-302.C5:imaginer lire=def-coherent titre="Un fonds nerveux"
Une sensibilité, un choc.
:::

:::recap refs=P2,K12/1 kp=PORT-302.C5:imaginer titre="Tout baisse"
:::

## Le test à l'envers {#S4}

:::predire ref=K14/1 kp=PORT-302.C5:inverse titre="Jusqu'à zéro"
Tu as emprunté pour acheter plus.
--- apres ---
On part de la ruine, et l'on remonte à sa cause : c'est le **stress test inverse**.
:::

:::manipuler modele=fonction famille=affine m=4 p=0 x=0 x_min=0 x_max=40 x_pas=1 y_min=0 y_max=160 niveau=100 sans=racines masquer=antecedent nom_x="baisse (%)" nom_y="perte (k€)" ref=K13 kp=PORT-302.C5:inverse titre="Où est la limite ?"
La droite donne ta perte pour chaque baisse du marché.
:::

:::estompe ref=K16 kp=PORT-302.C5:inverse montrer=0 titre="La spirale du levier"
**L'idée** : suivre le capital, pas seulement la perte.
--- etape but="La perte" ---
Elle porte sur toutes les actions.
--- etape but="Le capital" ---
Il absorbe tout.
--- etape but="Le levier" ---
Des actions en baisse, un capital qui fond.
:::

:::piege ref=K15 kp=PORT-302.C5:inverse confiance=oui titre="Trois contre douze"
Le gérant sort sa VaR.
--- apres ---
Avant de comparer deux risques, vérifie qu'ils parlent de la même durée.
:::

:::recap refs=P3,K17/1 kp=PORT-302.C5:inverse titre="La baisse fatale"
:::

## Décider {#S5}

:::classer ref=K18 kp=PORT-302.C5:decider titre="Bon ou mauvais scénario ?"
Grave, possible, et utile pour décider.
:::

:::predire ref=K19/1 kp=PORT-302.C5:decider titre="La porte de sortie"
Ta position est grosse, le marché est petit.
--- apres ---
Le risque de **liquidité** : ne pas pouvoir vendre assez vite, ou seulement à bas prix.
:::

:::piege ref=K21 kp=PORT-302.C5:decider confiance=oui titre="Cent plus huit cents"
Un collègue veut un seul nombre.
--- apres ---
La VaR : les mauvais jours ordinaires. Le stress test : ce qui peut te tuer.
:::

:::carte ref=K20 kp=PORT-302.C5:decider lire=met-decider titre="« On l'oublie »"
Le directeur est pressé.
:::

:::recap refs=P4,K22/1 kp=PORT-302.C5:decider titre="Sortir, ou s'assurer"
:::

## Comme un quant {#S6}

:::carte ref=K23 kp=PORT-302.C5:decider titre="Le test du trimestre"
Cinq gestes, du portefeuille à la décision.
:::

:::piege ref=K24 kp=PORT-302.C5:imaginer confiance=oui titre="Une règle de trois ?"
Tu as vendu des options.
--- apres ---
Pour les grands chocs, on ne prolonge pas une droite : on recalcule.
:::

:::carte ref=K27/1 kp=PORT-302.C5:rejouer titre="Neutre en euros"
Autant d'achats que de ventes.
:::

:::carte ref=K28 kp=PORT-302.C5:decider titre="Vendre au prix affiché"
Une hypothèse cachée dans le calcul.
:::

:::carte ref=K26 kp=PORT-302.C5:rejouer titre="Dix ans de tests réussis"
Les mêmes scénarios, un autre fonds.
:::

:::recap refs=K25/1,K29/1,K30/1 kp=PORT-302.C5:decider titre="Accélérer, enchaîner, remonter"
:::
