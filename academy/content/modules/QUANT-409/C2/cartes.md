## Mille avenirs {#S1}

:::mission ref=K01 kp=QUANT-409.C2:tirage retour=S2 figure=eventail titre="Mille avenirs"
Personne ne sait. Et pourtant, il faut un prix.
--- apres ---
On remplace un avenir inconnu par **des milliers d'avenirs possibles**.
:::

:::predire ref=K02 kp=QUANT-409.C2:prix titre="Quatre avenirs"
Que fais-tu de ton droit quand l'action vaut 80 ?
--- apres ---
D'abord les **gains**, ensuite la moyenne. L'ordre change tout.
:::

## Fabriquer un avenir {#S2}

:::estompe ref=K03 kp=QUANT-409.C2:tirage montrer=0 titre="Un seul avenir, à la main"
**L'idée** : une tendance, plus un coup de hasard.
--- etape but="Le hasard" ---
Il grandit avec la racine du temps.
--- etape but="La tendance" ---
Le taux, moins une correction.
--- etape but="Les deux" ---
Additionne.
:::

:::carte ref=K04 kp=QUANT-409.C2:tirage titre="Brique 1 : les prix finaux"
Un tableau entier d'un coup.
:::

:::piege ref=K05 kp=QUANT-409.C2:tirage confiance=oui titre="Ton opinion"
Tu es sûr de la hausse. Et alors ?
--- apres ---
Le prix d'une option dépend-il de ton avis ? Non : celui qui la vend se couvre, quoi qu'il arrive.
:::

:::carte ref=K21 kp=QUANT-409.C2:erreur titre="Le miroir"
Un tirage, puis son contraire.
:::

:::carte ref=K22 kp=QUANT-409.C2:tirage titre="Le miroir en une ligne"
Deux tableaux, collés bout à bout.
:::

:::recap refs=P1,E03/1 kp=QUANT-409.C2:tirage titre="Des avenirs crédibles"
:::

## Du gain au prix {#S3}

:::predire ref=K06 kp=QUANT-409.C2:prix titre="Dans un an, ou ce matin ?"
Combien placer aujourd'hui ?
--- apres ---
Le prix : la moyenne des gains, **ramenée à aujourd'hui**.
:::

:::estompe ref=K08 kp=QUANT-409.C2:prix montrer=0 titre="Cinq avenirs, deux droits"
**L'idée** : un avenir sans gain compte aussi.
--- etape but="Un gain" ---
118, moins 100.
--- etape but="L'achat" ---
Cinq gains, dont deux nuls.
--- etape but="La vente" ---
Qui gagne quand l'action baisse ?
:::

:::carte ref=K09 kp=QUANT-409.C2:prix titre="Brique 2 : le prix"
Jamais sous zéro.
:::

:::manipuler ref=K15 kp=QUANT-409.C2:prix modele=fonction famille=affine m=1 p=-110 x=100 x_min=100 x_max=130 x_pas=1 y_min=-14 y_max=22 nom_x="prix final (€)" nom_y="résultat (€)" nom_zero="équilibre" sans=formule masquer=racines titre="Rentrer dans ses frais"
Au-dessus de 100, le droit sert. Rapporte-t-il déjà ?
:::

:::piege ref=K10 kp=QUANT-409.C2:prix confiance=oui titre="100 − 100 = 0 ?"
Pense à l'avenir à 130, puis à celui à 70.
--- apres ---
Le gain moyen est-il le gain du prix moyen ? Non, dès que les pertes sont coupées.
:::

:::recap refs=P2,K07/1 kp=QUANT-409.C2:prix titre="Moyenner, actualiser"
:::

## À combien près ? {#S4}

:::predire ref=K11 kp=QUANT-409.C2:erreur titre="Deux fois plus précis"
Combien de tirages de plus ?
--- apres ---
**Erreur type** : l'écart type des gains, divisé par la racine du nombre de tirages.
:::

:::estompe ref=K13 kp=QUANT-409.C2:erreur montrer=0 titre="10,30 contre 10,45"
**L'idée** : un écart se juge à sa marge.
--- etape but="En erreurs types" ---
0,15 comparé à 0,10.
--- etape but="La fourchette" ---
Deux marges au-dessus.
--- etape but="Le verdict" ---
Que prouve un petit écart ?
:::

:::carte ref=K14 kp=QUANT-409.C2:erreur titre="Brique 3 : la marge"
Deux nombres, jamais un seul.
:::

:::piege ref=K26 kp=QUANT-409.C2:erreur confiance=oui titre="La bonne graine"
Que montres-tu vraiment ?
--- apres ---
Un résultat choisi est-il un résultat ? Non. Une graine se fixe avant, et l'on n'y touche plus.
:::

:::recap refs=P3,K12/1 kp=QUANT-409.C2:erreur titre="Mesurer la marge"
:::

## Le chemin compte aussi {#S5}

:::predire ref=K16 kp=QUANT-409.C2:chemin titre="Une montagne russe"
Partie de 100, revenue à 100.
--- apres ---
Certaines options regardent **tout le voyage**, pas seulement l'arrivée.
:::

:::estompe ref=K17 kp=QUANT-409.C2:chemin montrer=0 figure=barriere titre="La ligne interdite"
**L'idée** : un seul contact, et tout s'annule.
--- etape but="Premier chemin" ---
S'approche-t-il assez ?
--- etape but="Second chemin" ---
Regarde le milieu.
--- etape but="Son prix" ---
Paie-t-il souvent ?
:::

:::classer ref=K28 kp=QUANT-409.C2:chemin titre="Que faut-il garder ?"
Un nombre par avenir, ou tout le trajet ?
:::

:::carte ref=K18 kp=QUANT-409.C2:chemin titre="Brique 4 : la moyenne du chemin"
Une boucle sur les avenirs.
:::

:::piege ref=K19 kp=QUANT-409.C2:chemin confiance=oui titre="Une photo par mois"
Que se passe-t-il entre deux photos ?
--- apres ---
Douze dates suffisent-elles ? Pas pour une ligne qui se touche en un instant.
:::

:::recap refs=P4,K20/1 kp=QUANT-409.C2:chemin titre="Payer la moyenne"
:::

## Comme un quant {#S6}

:::carte ref=K24 kp=QUANT-409.C2:erreur lire=def-prix titre="Le projet, dans l'ordre"
Où gagnes-tu ta confiance ?
:::

:::carte ref=K23 kp=QUANT-409.C2:prix titre="Le cas évident"
Avant les cas difficiles, celui que l'on fait de tête.
:::

:::exemple ref=K27/2 kp=QUANT-409.C2:prix pourquoi_apres=1 titre="Un arbitre gratuit"
Achat 6 €, action 80 €, exercice 95 €, taux nul.
--- etape but="La parité" ---
Vente = achat − action + exercice.
--- etape but="Le calcul" ---
$6 - 80 + 95 = 21$ €.
:::

:::piege ref=K29 kp=QUANT-409.C2:erreur confiance=oui titre="Un million d'avenirs"
Que corrigent-ils ?
--- apres ---
La puissance de calcul remplace-t-elle une bonne hypothèse ? Jamais.
:::

:::carte ref=K25 kp=QUANT-409.C2:erreur titre="« La formule existe ! »"
Une objection classique.
:::

:::recap refs=K30/1,K30/2 kp=QUANT-409.C2:erreur titre="Le coût de la précision"
:::
