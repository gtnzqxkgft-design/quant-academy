## Une journée étrange {#S1}

:::mission ref=K01 kp=QUANT-404.C6:foule retour=S6 figure=jour titre="Tout va à l'envers"
À gauche tes achats, à droite tes ventes.
--- apres ---
Une stratégie neutre peut perdre sans que le marché bouge : il suffit que d'autres fonds, avec les mêmes positions, sortent en même temps.
:::

:::predire ref=K02 kp=QUANT-404.C6:plan titre="Quatre ans sans un nuage"
Que t'apprennent des mois tranquilles ?
--- apres ---
Le vrai risque d'une stratégie est souvent absent de son historique.
:::

## Trop de monde {#S2}

:::predire ref=K03 kp=QUANT-404.C6:foule titre="Dix fonds, une même idée"
Ils ne se connaissent pas.
--- apres ---
**Encombrement** : beaucoup de capital sur les mêmes positions. On ne le voit pas directement.
:::

:::estompe ref=K04 kp=QUANT-404.C6:foule montrer=0 titre="Le temps de sortir"
**L'idée** : une position se mesure aussi en jours.
--- etape but="Un jour de vente" ---
Une petite part du volume.
--- etape but="Seul" ---
Position divisée par vente du jour.
--- etape but="À dix" ---
Dix positions, la même porte.
:::

:::carte ref=K05 kp=QUANT-404.C6:foule titre="La position la plus lente"
Le maximum d'une liste de durées.
:::

:::carte ref=K06 kp=QUANT-404.C6:foule lire=def-foule titre="Un indice indirect"
Qui a besoin d'emprunter les mêmes titres ?
:::

:::piege ref=K07 kp=QUANT-404.C6:foule confiance=oui titre="Ma formule est secrète"
D'où viennent tes données ?
--- apres ---
Qui d'autre regarde les mêmes prix ? Tout le monde. Le secret protège la formule, pas les positions.
:::

:::recap refs=P1,K08/1 kp=QUANT-404.C6:foule titre="Deux sorties"
:::

## La spirale {#S3}

:::predire ref=K09 kp=QUANT-404.C6:spirale titre="Perdre sans rien toucher"
Positions divisées par capital.
--- apres ---
C'est le piège du levier : il monte **pendant** les pertes, au pire moment.
:::

:::estompe ref=K10 kp=QUANT-404.C6:spirale montrer=0 titre="20 perdus, combien à fermer ?"
**L'idée** : le capital baisse, la limite aussi.
--- etape but="Le capital" ---
Il encaisse toute la perte.
--- etape but="Le levier" ---
Mêmes positions, moins de capital.
--- etape but="La réduction" ---
Permis : levier fois capital.
:::

:::carte ref=K11 kp=QUANT-404.C6:spirale lire=def-spirale titre="Du premier fonds aux suivants"
Chaque étape force la suivante.
:::

:::carte ref=K12 kp=QUANT-404.C6:spirale titre="Trois tours de spirale"
Chaque vente coûte, et abaisse la limite.
:::

:::manipuler ref=K32 kp=QUANT-404.C6:spirale modele=fonction famille=affine m=-6 p=100 x=0 x_min=0 x_max=16 x_pas=1 niveau=40 y_min=0 y_max=110 nom_x="perte des positions" nom_y="capital restant" unite_x=% unite_y=% sans=formule,racines masquer=antecedent titre="La pente du levier"
Avance d'un pour cent à la fois.
:::

:::piege ref=K13 kp=QUANT-404.C6:spirale confiance=oui figure=boucle titre="La prudence de chacun"
Suis les flèches jusqu'au bout.
--- apres ---
Qui achète quand tous vendent ? Presque personne, sauf à un prix bien plus bas. La prudence de chacun crée le danger de tous.
:::

:::recap refs=P2,K14/1 kp=QUANT-404.C6:spirale titre="Deux réductions"
:::

## Reconnaître l'épisode {#S4}

:::predire ref=K15 kp=QUANT-404.C6:signes titre="Lundi, ou mardi ?"
À quoi sert un portefeuille neutre ?
--- apres ---
Une grosse perte **sans** mouvement du marché est un signal en soi.
:::

:::classer ref=K16 kp=QUANT-404.C6:signes titre="Trois mauvais jours"
Regarde qui bouge, et dans quel sens.
:::

:::carte ref=K17 kp=QUANT-404.C6:signes titre="Compter les perdantes"
Le signe d'un produit suffit.
:::

:::piege ref=K18 kp=QUANT-404.C6:signes confiance=oui titre="Une fois en dix mille ans"
Compare deux explications.
--- apres ---
Laquelle est la plus plausible : un hasard inouï, ou un modèle qui a oublié les autres fonds ? Une perte « impossible » accuse d'abord le modèle.
:::

:::carte ref=K19 kp=QUANT-404.C6:signes lire=def-episode titre="Le rebond n'est pas pour tous"
Qui est encore là le quatrième jour ?
:::

:::recap refs=P3,K20/1 kp=QUANT-404.C6:signes titre="Deux pertes à mesurer"
:::

## Un plan, à froid {#S5}

:::exemple ref=K21/1 kp=QUANT-404.C6:plan pourquoi_apres=1 titre="Le levier que tu peux tenir"
Pire scénario : 2 % de l'exposition. Perte acceptée : 12 % du capital. Quel levier ?
--- etape but="Une unité de levier" ---
Elle coûte 2 % du capital ce jour-là.
--- etape but="Combien d'unités ?" ---
$12 \div 2 = 6$.
:::

:::estompe ref=K22 kp=QUANT-404.C6:plan montrer=0 titre="Une règle, deux chocs"
**L'idée** : moins d'exposition avant le second choc.
--- etape but="Appliquer la règle" ---
Coupe en deux.
--- etape but="Le second choc" ---
4 % de ce qui reste exposé.
--- etape but="Le bilan" ---
Retire les deux pertes.
:::

:::carte ref=K23 kp=QUANT-404.C6:plan titre="Le pire de la liste"
Une seule fonction règle le levier.
:::

:::piege ref=K24 kp=QUANT-404.C6:plan confiance=oui titre="Le pire jour connu"
Quatre ans, est-ce assez ?
--- apres ---
Que manque-t-il dans ces données ? Un jour où tout le monde sort. Il faut l'inventer, puis vérifier qu'on y survit.
:::

:::carte ref=K31 kp=QUANT-404.C6:plan lire=met-plan titre="La date de la règle"
Quand réfléchis-tu le mieux ?
:::

:::recap refs=P4,K25/1 kp=QUANT-404.C6:plan titre="Levier et coussin"
:::

## Comme un quant {#S6}

:::carte ref=K26/1 kp=QUANT-404.C6:foule titre="Un voisin très gros"
Sa sortie devient ton problème.
:::

:::carte ref=K27/1 kp=QUANT-404.C6:spirale titre="La spirale jusqu'au bout"
Une somme qui n'en finit pas, mais qui a une limite.
:::

:::carte ref=K28 kp=QUANT-404.C6:signes titre="Août 2007"
Un épisode réel, une explication proposée.
:::

:::carte ref=K29/1 kp=QUANT-404.C6:plan titre="La garantie change dans la nuit"
Le prêteur a le droit de changer d'avis.
:::

:::carte ref=K30 kp=QUANT-404.C6:plan titre="Vendre le plus facile d'abord"
Pense au tour suivant.
:::

:::recap refs=K25/2,K29/2 kp=QUANT-404.C6:plan titre="Deux derniers calculs"
:::
