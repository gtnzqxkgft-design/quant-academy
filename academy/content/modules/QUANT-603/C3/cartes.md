## La machine à fabriquer un marché {#S1}

:::mission ref=K01 kp=QUANT-603.C3:machine retour=S2 figure=faux titre="Six nombres, un marché"
Même un trader s'y laisserait prendre.
--- apres ---
Deux **lois** pour les rendements, deux **chances** de rester : voilà tout le modèle.
:::

:::predire ref=K02 kp=QUANT-603.C3:machine titre="Le dé du soir"
Un seul lancer par jour.
--- apres ---
Le régime de demain dépend seulement de celui d'aujourd'hui : c'est une **chaîne de Markov**.
:::

## Deux lois et une porte {#S2}

:::estompe ref=K03 kp=QUANT-603.C3:machine montrer=0 figure=porte titre="Rester, ou partir"
**L'idée** : chaque soir, deux possibilités qui font 100 %.
--- etape but="Quitter le calme" ---
Ce qui manque à 95.
--- etape but="Quitter la tempête" ---
Ce qui manque à 90.
--- etape but="Sur 200 soirs" ---
Une part de 200.
:::

:::carte ref=K04 kp=QUANT-603.C3:machine titre="Les régimes en code"
Un hasard par soir, une décision.
:::

:::carte ref=K05 kp=QUANT-603.C3:machine titre="Puis les rendements"
Le même hasard, étiré ou non.
:::

:::exemple ref=K26/3 kp=QUANT-603.C3:machine pourquoi_apres=1 titre="80 % ce soir, et demain ?"
Ce soir : 80 % agité. Rester agité : 90 %. S'agiter : 5 %.
--- etape but="Rester agité" ---
$0{,}9 \times 80 = 72$.
--- etape but="Le devenir" ---
$0{,}05 \times 20 = 1$.
--- etape but="En tout" ---
$72 + 1 = 73$ %.
:::

:::classer ref=K24 kp=QUANT-603.C3:machine titre="Le bon bouton"
Violence, longueur, fréquence.
:::

:::carte ref=K28 kp=QUANT-603.C3:machine titre="Pourquoi en grappes ?"
Un gros mouvement en appelle un autre.
:::

:::recap refs=P1,K26/1 kp=QUANT-603.C3:machine titre="Du soir au lendemain"
:::

## Combien de temps cela dure ? {#S3}

:::predire ref=K06 kp=QUANT-603.C3:duree titre="Une chance sur huit"
Combien de soirs avant qu'elle sorte ?
--- apres ---
Une chance sur $n$ d'en sortir : le régime dure $n$ jours en **moyenne**.
:::

:::carte ref=K09 kp=QUANT-603.C3:duree titre="Compter pour estimer"
Pars des jours agités seulement.
:::

:::manipuler ref=K08 kp=QUANT-603.C3:duree modele=fonction famille=exponentielle u0=100 taux=-0.1 x=0 x_min=0 x_max=30 x_pas=1 niveau=50 y_min=0 y_max=110 nom_x="jours" nom_y="tempêtes" lettre=t sans=formule masquer=antecedent titre="Cent tempêtes"
Chaque nuit, une sur dix s'éteint.
:::

:::piege ref=K10 kp=QUANT-603.C3:duree confiance=oui titre="Elle devrait finir"
Dix jours de tempête, dix jours de moyenne.
--- apres ---
Une tempête vieille est-elle près de finir ? Dans ce modèle, non : il n'a **pas de mémoire**.
:::

:::recap refs=P2,K07/1 kp=QUANT-603.C3:duree titre="De la chance à la durée"
:::

## La part du temps {#S4}

:::predire ref=K11 kp=QUANT-603.C3:equilibre titre="Trente jours, dix jours"
Un cycle, puis un autre.
--- apres ---
À la longue, chaque régime occupe une **part fixe** du temps.
:::

:::estompe ref=K13 kp=QUANT-603.C3:equilibre montrer=0 titre="Mille marchés à la fois"
**L'idée** : compter ceux qui partent, et ceux qui arrivent.
--- etape but="Ils s'agitent" ---
Une petite part d'un grand groupe.
--- etape but="Ils se calment" ---
Une grande part d'un petit groupe.
--- etape but="Demain" ---
Entrées, sorties.
:::

:::carte ref=K14 kp=QUANT-603.C3:equilibre titre="Laisser tourner"
Cent soirs, et le départ s'oublie.
:::

:::piege ref=K15 kp=QUANT-603.C3:equilibre confiance=oui titre="45 % au lieu de 20 %"
Une année bien agitée.
--- apres ---
Une moyenne de long terme se vérifie-t-elle sur un an ? Rarement : il faut beaucoup de tempêtes.
:::

:::recap refs=P3,K12/1 kp=QUANT-603.C3:equilibre titre="Deux portes, une part"
:::

## Retrouver la recette {#S5}

:::predire ref=K16 kp=QUANT-603.C3:estimer titre="Qui a fait ce jour ?"
Un mouvement, deux suspects.
--- apres ---
On cherche la recette qui rend l'historique le plus **vraisemblable**.
:::

:::estompe ref=K17 kp=QUANT-603.C3:estimer montrer=0 titre="A contre B"
**L'idée** : une bonne recette doit expliquer **tous** les jours.
--- etape but="A" ---
Un beau départ.
--- etape but="B" ---
Plus régulière.
--- etape but="Le choix" ---
Compare les produits.
:::

:::carte ref=K18 kp=QUANT-603.C3:estimer titre="Le score en logarithmes"
Un produit devient une somme.
:::

:::carte ref=K19 kp=QUANT-603.C3:estimer lire=def-em titre="Deviner, corriger, recommencer"
On ne connaît ni les régimes, ni la recette.
:::

:::carte ref=K27 kp=QUANT-603.C3:estimer titre="L'étape de correction"
Chaque jour vote selon sa chance.
:::

:::piege ref=K21 kp=QUANT-603.C3:estimer confiance=oui titre="Arrivé en haut"
Le score est stable depuis cent tours.
--- apres ---
Un sommet est-il toujours le plus haut ? Non : on relance depuis plusieurs départs.
:::

:::recap refs=P4,K20/1 kp=QUANT-603.C3:estimer titre="Une moyenne pondérée"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=QUANT-603.C3:equilibre titre="« Racontez-moi ce marché »"
Deux nombres, une histoire.
:::

:::carte ref=K29 kp=QUANT-603.C3:estimer titre="Combien de réglages ?"
Chaque nombre de plus coûte des données.
:::

:::carte ref=K22 kp=QUANT-603.C3:estimer titre="Pourquoi pas six ?"
Le score a encore monté.
:::

:::carte ref=K23 kp=QUANT-603.C3:duree titre="Encore là demain ?"
Une nuit, puis une autre.
:::

:::recap refs=K30/1,K30/2 kp=QUANT-603.C3:equilibre titre="Des durées à la part"
:::
