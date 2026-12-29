## Un gain qui s'évapore {#S1}

:::mission ref=K01 kp=QUANT-402.C3:pointmort retour=S6 titre="0,05 % par jour"
Le graphique avant frais monte tout droit.
--- apres ---
Une stratégie ne vaut que par ce qui reste après les frais. Le coût d'un échange se multiplie par le nombre d'échanges.
:::

:::predire ref=K02 kp=QUANT-402.C3:fourchette titre="Acheter, puis revendre"
Deux prix à l'écran, au même instant.
--- apres ---
Le cours affiché au milieu n'est à vendre nulle part. Un backtest qui achète au milieu gagne de l'argent qui n'existe pas.
:::

## La fourchette {#S2}

:::exemple ref=K03/1 kp=QUANT-402.C3:fourchette pourquoi_apres=1 titre="La moitié de l'écart"
Achat à 30,08 €, vente à 30,02 €.
--- etape but="Trouver la fourchette" ---
$30{,}08 - 30{,}02 = 0{,}06$ €.
--- etape but="Prendre la moitié" ---
Un ordre s'écarte du milieu de 0,03 €.
:::

:::carte ref=K04/1 kp=QUANT-402.C3:fourchette lire=def-fourchette titre="Aller et retour"
Compte les ordres.
:::

:::carte ref=K05 kp=QUANT-402.C3:fourchette titre="Le bon prix, dans le code"
Acheteur ou vendeur : le prix n'est pas le même.
:::

:::estompe ref=K06 kp=QUANT-402.C3:fourchette montrer=0 titre="Mille titres, aussitôt revendus"
**L'idée** : additionner tout ce que tu laisses en route.
--- etape but="Payer les titres" ---
Prends le prix de l'acheteur.
--- etape but="Payer la commission" ---
Un petit pourcentage de ce montant.
--- etape but="Faire le total" ---
La fourchette, plus les deux commissions.
:::

:::piege ref=K07 kp=QUANT-402.C3:fourchette confiance=oui titre="500 titres au meilleur prix"
Lis aussi les quantités.
--- apres ---
Combien de titres au meilleur prix ? Souvent très peu. Un gros ordre monte dans le carnet, prix après prix.
:::

:::recap refs=P1,K08/1 kp=QUANT-402.C3:fourchette titre="Demi-fourchette et prix moyen"
:::

## L'impact {#S3}

:::predire ref=K09 kp=QUANT-402.C3:impact titre="La moitié du marché, c'est toi"
Les vendeurs voient arriver ta demande.
--- apres ---
Plus ton ordre est gros par rapport au volume du jour, plus tu paies cher.
:::

:::carte ref=K10/1 kp=QUANT-402.C3:impact figure=impact lire=prop-impact titre="Une courbe qui s'aplatit"
L'impact suit la **racine** de la part du volume.
:::

:::estompe ref=K11 kp=QUANT-402.C3:impact montrer=0 titre="Quatre fois plus gros"
**L'idée** : un pourcentage plus élevé, sur un montant plus grand.
--- etape but="L'impact en %" ---
Prends une racine.
--- etape but="Le montant" ---
Il suit la taille.
--- etape but="Le coût en euros" ---
Combine les deux effets.
:::

:::carte ref=K12 kp=QUANT-402.C3:impact titre="Le modèle en une ligne"
Une racine, écrite en Python.
:::

:::piege ref=K13 kp=QUANT-402.C3:impact confiance=oui titre="Découper sur dix jours"
Que peut-il arriver pendant ces dix jours ?
--- apres ---
Que gagne-t-on à attendre ? Moins d'impact. Que risque-t-on ? Un cours qui part sans toi.
:::

:::recap refs=P2,K14/1 kp=QUANT-402.C3:impact titre="Combien peux-tu acheter ?"
:::

## La rotation {#S4}

:::predire ref=K15 kp=QUANT-402.C3:rotation titre="Une fois par an, ou par semaine"
Même gain brut, pas le même nombre d'échanges.
--- apres ---
Les frais annuels sont un coût unitaire **fois** un nombre de rotations.
:::

:::carte ref=K17/1 kp=QUANT-402.C3:rotation lire=def-rotation titre="Mesurer ce qui bouge"
Ce que tu vends paie ce que tu achètes.
:::

:::carte ref=K18 kp=QUANT-402.C3:rotation titre="La rotation en Python"
Un achat et une vente sont deux échanges.
:::

:::carte ref=K16/1 kp=QUANT-402.C3:rotation titre="La facture de l'année"
Multiplie.
:::

:::piege ref=K19 kp=QUANT-402.C3:rotation confiance=oui titre="Un point de gain en moins"
Regarde les deux colonnes : le gain et les frais.
--- apres ---
Quel gain compte à la fin ? Le **net**. Échanger moins baisse souvent le brut, et monte le net.
:::

:::recap refs=P3,K20/1 kp=QUANT-402.C3:rotation titre="Du brut au net"
:::

## Le point mort {#S5}

:::predire ref=K21 kp=QUANT-402.C3:pointmort titre="Le coût de trop"
Trente petits coûts, et plus rien.
--- apres ---
Ce coût s'appelle le **point mort**. On le compare au coût réel du marché.
:::

:::manipuler ref=K31 kp=QUANT-402.C3:pointmort modele=fonction famille=affine m=-40 p=10 x=0.05 x_min=0 x_max=0.4 x_pas=0.05 y_min=-8 y_max=12 nom_x="coût par rotation" nom_y="gain net" unite_x=% unite_y=% sans=formule masquer=racines nom_zero="plus aucun gain" titre="Jusqu'où le coût peut-il monter ?"
Fais glisser le coût jusqu'à ce que le gain disparaisse.
:::

:::carte ref=K22/1 kp=QUANT-402.C3:pointmort lire=prop-pointmort titre="Le coût supportable"
Partage le gain entre les rotations.
:::

:::carte ref=K23 kp=QUANT-402.C3:pointmort titre="Louer ce que l'on vend"
Vendre à découvert, c'est vendre un titre emprunté. L'emprunt se paie.
:::

:::piege ref=K24 kp=QUANT-402.C3:pointmort confiance=oui titre="Vendre les entreprises en difficulté"
Avant de vendre, il faut emprunter.
--- apres ---
Combien coûte l'emprunt d'un titre rare ? Parfois plus que le gain espéré. Un backtest doit porter ce coût, titre par titre.
:::

:::recap refs=P4,K25/1 kp=QUANT-402.C3:pointmort titre="Point mort et emprunt"
:::

## Comme un quant {#S6}

:::carte ref=K26/1 kp=QUANT-402.C3:fourchette titre="La facture complète"
Trois coûts, deux ordres.
:::

:::carte ref=K27 kp=QUANT-402.C3:impact titre="Grandir coûte cher"
La même stratégie, avec de plus en plus d'argent.
:::

:::carte ref=K28 kp=QUANT-402.C3:rotation titre="Le moteur, avec ses frais"
Seuls les changements se paient.
:::

:::carte ref=K29 kp=QUANT-402.C3:impact titre="De 1 million à 1 milliard"
Pense au volume échangé chaque jour.
:::

:::carte ref=K30/1 kp=QUANT-402.C3:pointmort titre="La capacité"
À cette taille, tout le gain part en frais.
:::

:::recap refs=K22/2,K25/2 kp=QUANT-402.C3:pointmort titre="Deux derniers contrôles"
:::
