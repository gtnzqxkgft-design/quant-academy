## Vendre avant ce soir {#S1}

:::mission ref=K01 kp=PORT-501.C3:cout retour=S6 titre="Une voiture à vendre"
Même voiture, même jour. Seul le temps change.
--- apres ---
Un actif est **liquide** quand il se vend vite sans faire baisser son prix. Un prix affiché n'est pas une promesse d'achat.
:::

:::predire ref=K02 kp=PORT-501.C3:sortie titre="Deux millions de titres"
Compte ce que tu peux vendre chaque jour.
--- apres ---
Durée de vente = position ÷ (volume quotidien × part que l'on s'autorise).
:::

## Combien de jours ? {#S2}

:::estompe ref=K03 kp=PORT-501.C3:sortie montrer=0 titre="Trois semaines pour sortir"
**L'idée** : ce que l'on vend par jour décide de tout.
--- etape but="Par jour" ---
Une part du volume.
--- etape but="La durée" ---
Position, divisée par ce rythme.
--- etape but="Après trois jours" ---
Compare avec la position entière.
:::

:::piege ref=K06 kp=PORT-501.C3:sortie confiance=oui titre="Tout, aujourd'hui"
Qui achète, en face ?
--- apres ---
Le volume du jour t'est-il réservé ? Non : il a déjà ses vendeurs.
:::

:::carte ref=K07 kp=PORT-501.C3:sortie lire=def-duree titre="La durée, en Python"
Un jour commencé est un jour.
:::

:::estompe ref=K05 kp=PORT-501.C3:sortie montrer=0 titre="Deux vitesses dans un fonds"
**L'idée** : traiter chaque ligne à part.
--- etape but="L'action A" ---
Cinq jours de vente.
--- etape but="L'action B" ---
Même calcul, autre rythme.
--- etape but="Le fonds" ---
Vendu, sur total.
:::

:::recap refs=P1,K04/1 kp=PORT-501.C3:sortie titre="Deux durées"
:::

## Ce que coûte une vente {#S3}

:::predire ref=K08 kp=PORT-501.C3:cout titre="Acheter et revendre"
Deux prix, au même instant.
--- apres ---
L'écart s'appelle la **fourchette**. Une vente seule en coûte la moitié.
:::

:::carte ref=K10 kp=PORT-501.C3:cout titre="Quatre fois plus gros"
Le premier million est le plus facile à absorber.
:::

:::estompe ref=K11 kp=PORT-501.C3:cout montrer=0 titre="Chiffrer un impact"
**L'idée** : une agitation, fois une racine.
--- etape but="La racine" ---
La part du volume, d'abord en décimal.
--- etape but="L'impact" ---
En % du prix.
--- etape but="Le coût" ---
Sur 8 M€.
:::

:::manipuler ref=K13 kp=PORT-501.C3:cout modele=fonction famille=trinome a=1 b=-10 c=30 x=1 x_min=1 x_max=9 x_pas=1 y_min=0 y_max=24 nom_x="jours de vente" nom_y="coût total" sans=racines,delta,sommet,formule titre="Ni trop vite, ni trop lentement"
Pars d'une vente en un jour.
:::

:::exemple ref=K09/1 kp=PORT-501.C3:cout pourquoi_apres=1 titre="Le coût d'une demi-fourchette"
Vente de 25 M€. Fourchette : 0,16 % du prix.
--- etape but="La moitié" ---
$0{,}16 \div 2 = 0{,}08$ %.
--- etape but="Le montant" ---
$25\,000\,000 \times 0{,}0008 = 20\,000$ €.
--- etape but="Le constat" ---
Sur une vente de cette taille, l'impact coûte souvent bien plus.
:::

:::recap refs=P2,K12/1 kp=PORT-501.C3:cout titre="Deux impacts"
:::

## La promesse faite aux clients {#S4}

:::predire ref=K14 kp=PORT-501.C3:fonds titre="Des immeubles, un remboursement par jour"
Compare deux vitesses.
--- apres ---
Un fonds doit accorder deux durées : celle de ses **ventes** et celle de ses **rachats**.
:::

:::estompe ref=K15 kp=PORT-501.C3:fonds montrer=0 figure=poches titre="Trois tiroirs"
**L'idée** : on vide d'abord le tiroir le plus facile.
--- etape but="En un mois" ---
Deux tiroirs.
--- etape but="Après les retraits" ---
La taille du fonds.
--- etape but="Ce qu'il en reste" ---
Le troisième tiroir n'a pas bougé.
:::

:::piege ref=K16 kp=PORT-501.C3:fonds confiance=oui titre="Rembourser avec le plus facile"
Regarde ce que contient le fonds, après.
--- apres ---
Rembourser vite est-il juste pour tous ? Non : chacun a intérêt à partir avant les autres.
:::

:::classer ref=K17 kp=PORT-501.C3:fonds titre="Trois protections"
Une limite, un délai, ou une mise à part ?
:::

:::carte ref=K19 kp=PORT-501.C3:fonds titre="Choisir la bonne promesse"
De combien de temps le gérant a-t-il besoin ?
:::

:::recap refs=P3,K18/1 kp=PORT-501.C3:fonds titre="Deux files d'attente"
:::

## Quand tout le monde vend {#S5}

:::predire ref=K20 kp=PORT-501.C3:crise titre="Trois fois moins d'acheteurs"
Garde la même part du volume.
--- apres ---
On mesure la liquidité par temps calme. On en a besoin par gros temps.
:::

:::estompe ref=K21 kp=PORT-501.C3:crise montrer=0 titre="Avant et pendant la crise"
**L'idée** : refaire les mêmes calculs, avec de mauvais chiffres.
--- etape but="Temps normal" ---
Combien par jour ?
--- etape but="En crise" ---
Le volume a changé.
--- etape but="Le prix de la sortie" ---
Sur toute la position.
:::

:::piege ref=K22 kp=PORT-501.C3:crise confiance=oui titre="Cinq pour cent, c'est peu"
Pense aux vingt autres.
--- apres ---
Une petite position est-elle toujours liquide ? Pas si elle est partagée par tous.
:::

:::carte ref=K23 kp=PORT-501.C3:crise titre="La ruée"
De quelques départs à une sortie générale.
:::

:::carte ref=K25 kp=PORT-501.C3:fonds titre="Un fonds qui change de nature"
Que devient la part des actifs difficiles ?
:::

:::recap refs=P4,K24/1 kp=PORT-501.C3:crise titre="Durée et couverture"
:::

## Comme un quant {#S6}

:::carte ref=K26/1 kp=PORT-501.C3:sortie titre="Partir de la sortie"
La durée fixe la taille.
:::

:::carte ref=K29/1 kp=PORT-501.C3:cout titre="La facture complète"
Fourchette et impact.
:::

:::carte ref=K27 kp=PORT-501.C3:cout titre="Trop gros pour sa stratégie"
Le coût par euro reste-t-il le même ?
:::

:::carte ref=K28 kp=PORT-501.C3:fonds titre="Un prix immobile"
Quand a-t-on vraiment vendu cet actif ?
:::

:::carte ref=K30 kp=PORT-501.C3:crise titre="La baisse des innocents"
Que ferais-tu avec une facture à payer demain ?
:::

:::recap refs=K04/2,K04/3 kp=PORT-501.C3:sortie titre="Deux dernières durées"
:::
