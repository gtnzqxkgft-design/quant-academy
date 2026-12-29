## Un jour impossible {#S1}

:::mission ref=K01 kp=QUANT-301.C6:hypotheses retour=S6 titre="Le 19 octobre 1987"
Une seule séance, et une question au modèle.
--- apres ---
Le modèle suppose des mouvements petits et réguliers. Le marché, lui, connaît des **sauts** et des tempêtes.
:::

:::predire ref=K02 kp=QUANT-301.C6:couverture titre="La nuit où le cours a sauté"
Ta couverture était exacte, hier soir.
--- apres ---
Copier une option demande d'ajuster **en chemin**. Un saut supprime le chemin.
:::

## Ce que le modèle suppose {#S2}

:::exemple ref=K03/1 kp=QUANT-301.C6:hypotheses pourquoi_apres=1 titre="Un jour en écarts-types"
Volatilité de 48 % par an. Hier, l'action a bougé de 12 %.
--- etape but="Un jour ordinaire" ---
$48 \div 16 = 3$ %.
--- etape but="Le mouvement d'hier" ---
$12 \div 3 = 4$ écarts-types.
:::

:::classer ref=K04 kp=QUANT-301.C6:hypotheses titre="Quel fait contredit quoi ?"
Trois observations de tous les jours.
:::

:::carte ref=K06/2 kp=QUANT-301.C6:hypotheses lire=def-hypotheses titre="Rare, mais à quel point ?"
Un mouvement de quatre écarts-types vers le bas, selon la loi normale.
:::

:::piege ref=K05 kp=QUANT-301.C6:hypotheses confiance=oui titre="Faux, donc inutile ?"
Un raisonnement souvent entendu.
--- apres ---
Un modèle se juge à ce qu'il permet de faire, et à la connaissance de ses **erreurs**.
:::

:::recap refs=P1,K26 kp=QUANT-301.C6:hypotheses titre="Les hypothèses"
:::

## Quand le cours saute {#S3}

:::predire ref=K07 kp=QUANT-301.C6:sauts titre="Un verdict cette nuit"
Une option sans espoir, ou presque.
--- apres ---
Un saut rare suffit à donner de la valeur à une option que la formule croit **morte**.
:::

:::estompe ref=K08 kp=QUANT-301.C6:sauts montrer=0 titre="Le poids d'un cas rare"
**L'idée** : la moyenne risque-neutre, avec un cas de plus.
--- etape but="Le prix" ---
Chaque valeur, fois sa probabilité.
--- etape but="La part du saut" ---
Ce que l'effondrement apporte, divisé par le prix.
--- etape but="L'effet" ---
Avec saut, et sans saut.
:::

:::piege ref=K09 kp=QUANT-301.C6:sauts confiance=oui titre="Copier malgré les sauts ?"
Deux instruments, et des mouvements de toutes tailles.
--- apres ---
Avec des sauts, la copie exacte n'existe plus. Le prix contient une **prime** pour ce risque.
:::

:::carte ref=K11 kp=QUANT-301.C6:sauts lire=prop-sauts titre="Du saut au sourire"
La peur d'une chute, lue dans les prix.
:::

:::recap refs=P2,K10/1 kp=QUANT-301.C6:sauts titre="Un put qui attend un krach"
:::

## Quand la volatilité change {#S4}

:::predire ref=K13 kp=QUANT-301.C6:variable titre="10 % ou 30 % ?"
Une année calme, ou une année agitée.
--- apres ---
À la monnaie, l'incertitude sur la volatilité ne change presque rien au prix.
:::

:::manipuler ref=K14 kp=QUANT-301.C6:variable modele=fonction famille=trinome a=70.876 b=-16.774 c=0.97 x=0.2 x_min=0.1 x_max=0.35 x_pas=0.05 y_min=0 y_max=4 nom_x="volatilité" nom_y="prix du call" unite_y=€ sans=formule,racines,delta,sommet titre="Loin de la monnaie"
Lis deux prix sur la courbe. Regarde bien sa forme.
:::

:::piege ref=K15 kp=QUANT-301.C6:variable confiance=oui titre="Entrer la moyenne ?"
Un raccourci qui paraît sans danger.
--- apres ---
Quand la courbe se creuse, la moyenne des prix **dépasse** le prix de la moyenne.
:::

:::carte ref=K16 kp=QUANT-301.C6:variable lire=prop-variable titre="Un deuxième sourire"
Pas de saut, cette fois.
:::

:::recap refs=P3,K17/1 kp=QUANT-301.C6:variable titre="Un prix entre deux régimes"
:::

## Se couvrir pour de vrai {#S5}

:::predire ref=K19 kp=QUANT-301.C6:couverture titre="Ajuster plus souvent"
Une fois par jour, puis quatre.
--- apres ---
L'erreur de couverture diminue comme la **racine** du nombre d'ajustements.
:::

:::estompe ref=K20 kp=QUANT-301.C6:couverture montrer=0 titre="Le bilan d'une journée"
**L'idée** : ce que rapportent les actions, moins ce que coûte l'option vendue.
--- etape but="Les actions" ---
Quantité détenue, fois variation du cours.
--- etape but="L'option vendue" ---
Si elle monte, tu dois plus.
--- etape but="Le résultat" ---
La différence des deux.
:::

:::carte ref=K21/1 kp=QUANT-301.C6:couverture lire=prop-frais titre="La facture"
Chaque ajustement coûte un peu.
:::

:::piege ref=K22 kp=QUANT-301.C6:couverture confiance=oui titre="Toutes les minutes ?"
La perfection semble à portée de main.
--- apres ---
Entre erreur et frais, on cherche un **compromis**.
:::

:::recap refs=P4,K23/1 kp=QUANT-301.C6:couverture titre="L'erreur qui diminue"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=QUANT-301.C6:sauts titre="Des petits gains, puis…"
Vendre sans se couvrir.
:::

:::carte ref=K18/1 kp=QUANT-301.C6:variable titre="Une année en deux saisons"
Sept mois calmes, cinq mois agités.
:::

:::classer ref=K27 kp=QUANT-301.C6:couverture titre="Quel remède ?"
Trois limites, trois réponses.
:::

:::carte ref=K30 kp=QUANT-301.C6:couverture titre="D'où vient la perte ?"
Aucun saut, aucune erreur, et pourtant.
:::

:::recap refs=K29,K24 kp=QUANT-301.C6:couverture titre="Avant de continuer"
:::
