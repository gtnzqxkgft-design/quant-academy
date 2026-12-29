## Huit heures du matin {#S1}

:::mission ref=K01 kp=QUANT-405.C5:evenement retour=S4 figure=offre titre="Huit heures du matin"
Tu avais tout bien fait. Puis la nouvelle tombe.
--- apres ---
Un écart revient tant que sa **raison** existe. Quand elle disparaît, on sort.
:::

:::predire ref=K02 kp=QUANT-405.C5:evenement titre="1 000 titres vendus"
Il va falloir les racheter.
--- apres ---
Un achat perd au plus sa mise. Une **vente** peut perdre davantage.
:::

## Pourquoi a-t-il bougé ? {#S2}

:::estompe ref=K03 kp=QUANT-405.C5:evenement montrer=0 titre="Le bilan du matin"
**L'idée** : les deux côtés, chacun avec son signe.
--- etape but="Ce que tu possèdes" ---
2 € de plus.
--- etape but="Ce que tu dois" ---
20 € de plus.
--- etape but="Le total" ---
Un petit plus, un gros moins.
:::

:::classer ref=K04 kp=QUANT-405.C5:evenement titre="Trois matins agités"
L'entreprise a-t-elle changé, ou seulement son prix ?
:::

:::carte ref=K05 kp=QUANT-405.C5:evenement titre="Un détecteur de sauts"
D'hier à aujourd'hui, seulement.
:::

:::piege ref=K06 kp=QUANT-405.C5:evenement confiance=oui titre="« Doublons ! »"
De quoi dépend le retour ?
--- apres ---
Un plus grand écart est-il une meilleure affaire ? Seulement si sa raison de revenir est intacte.
:::

:::recap refs=P1,K07/1 kp=QUANT-405.C5:evenement titre="Le prix d'une offre"
:::

## La dérive silencieuse {#S3}

:::predire ref=K08 kp=QUANT-405.C5:detection titre="Trente semaines du même côté"
Aucun jour ne fait peur.
--- apres ---
Une rupture peut être **lente**. On additionne alors les petits signes.
:::

:::estompe ref=K09 kp=QUANT-405.C5:detection montrer=0 titre="Additionner les doutes"
**L'idée** : un total qui grimpe, une alarme.
--- etape but="Trois jours" ---
Additionne.
--- etape but="Un jour de plus" ---
On garde ce qui précède.
--- etape but="L'alarme" ---
Quand dépasse-t-on 6 ?
:::

:::manipuler ref=K11 kp=QUANT-405.C5:detection modele=fonction famille=affine m=0.75 p=0 x=2 x_min=0 x_max=12 x_pas=1 niveau=6 y_min=0 y_max=9 nom_x="jours" nom_y="total" sans=formule,racines masquer=antecedent titre="Attendre l'alarme"
La paire est déjà cassée. Personne ne le sait encore.
:::

:::carte ref=K10 kp=QUANT-405.C5:detection titre="Un total qui ne descend pas"
Une marge en moins, un plancher à zéro.
:::

:::piege ref=K12 kp=QUANT-405.C5:detection confiance=oui titre="Une alarme très sensible"
Que se passe-t-il les jours ordinaires ?
--- apres ---
Existe-t-il une alarme sans défaut ? Non : rapide et nerveuse, ou lente et sûre.
:::

:::recap refs=P2,K13/1 kp=QUANT-405.C5:detection titre="Le délai de détection"
:::

## Sortir, mais à quel prix ? {#S4}

:::predire ref=K14 kp=QUANT-405.C5:sortie titre="Le cas facile"
Le score passe tranquillement par 4.
--- apres ---
Un arrêt limite la perte **si** le prix passe par lui.
:::

:::estompe ref=K15 kp=QUANT-405.C5:sortie montrer=0 titre="Avec et sans arrêt"
**L'idée** : la même histoire, deux fins.
--- etape but="Sans" ---
De 2 à 9.
--- etape but="Avec" ---
De 2 à 4.
--- etape but="La différence" ---
Ce que la règle a sauvé.
:::

:::piege ref=K17 kp=QUANT-405.C5:sortie confiance=oui figure=saut titre="Un trou dans la nuit"
À quel prix a-t-on échangé entre hier et ce matin ?
--- apres ---
L'arrêt garantit-il son prix ? Non : il déclenche un ordre, exécuté au prochain prix possible.
:::

:::carte ref=K16 kp=QUANT-405.C5:sortie titre="Mesurer la vraie perte"
Au prix de ce jour-là.
:::

:::exemple ref=K18/2 kp=QUANT-405.C5:sortie pourquoi_apres=1 titre="Un saut, chiffré"
300 unités, entrée à 2, arrêt à 4, saut à 6. Un écart type vaut 2 €.
--- etape but="Prévu" ---
$300 \times 2 \times 2 = 1\,200$ €.
--- etape but="Réel" ---
$300 \times 4 \times 2 = 2\,400$ €.
:::

:::recap refs=P3,K18/1 kp=QUANT-405.C5:sortie titre="La perte réelle"
:::

## Ne pas tout perdre à la fois {#S5}

:::predire ref=K20 kp=QUANT-405.C5:dispersion titre="Une paire sur vingt"
La même rupture, dans un fonds mieux réparti.
--- apres ---
On ne choisit pas quelle paire se cassera. On choisit **combien elle pèse**.
:::

:::estompe ref=K21 kp=QUANT-405.C5:dispersion montrer=0 titre="Le budget des ruptures"
**L'idée** : combien, et combien chacune.
--- etape but="Leur nombre" ---
Une sur dix.
--- etape but="Leur coût" ---
30 % d'une part de 5 %.
--- etape but="Par an" ---
Multiplie.
:::

:::carte ref=K22 kp=QUANT-405.C5:dispersion titre="Au moins une"
Pense à l'événement contraire.
:::

:::piege ref=K23 kp=QUANT-405.C5:dispersion confiance=oui titre="Vingt paires de banques"
Compte les paris, pas les paires.
--- apres ---
Le nombre de paires suffit-il ? Non : il faut des métiers différents.
:::

:::recap refs=P4,K24/1 kp=QUANT-405.C5:dispersion titre="Un coût à prévoir"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=QUANT-405.C5:sortie lire=def-rupture titre="Les gestes du matin"
Lire, décider, sortir : dans quel ordre ?
:::

:::carte ref=K26 kp=QUANT-405.C5:detection titre="Avant et après"
Une différence, jugée à son incertitude.
:::

:::carte ref=K19 kp=QUANT-405.C5:sortie titre="Contre un saut"
Que peux-tu encore décider avant la nuit ?
:::

:::carte ref=K29 kp=QUANT-405.C5:evenement titre="Une bonne surprise ?"
Regarde de quel côté tu es.
:::

:::piege ref=K28 kp=QUANT-405.C5:dispersion confiance=oui titre="Aucune rupture en dix ans"
Où sont les entreprises rachetées ?
--- apres ---
Un test sans accident est-il rassurant ? Il dit surtout que la base est incomplète.
:::

:::carte ref=K27 kp=QUANT-405.C5:dispersion titre="« Une paire ratée ? »"
Une question sur toi, pas sur la paire.
:::

:::recap refs=K30/1,K30/2 kp=QUANT-405.C5:dispersion titre="Au moins une rupture"
:::
