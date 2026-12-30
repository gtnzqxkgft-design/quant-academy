## Des pâtes et des manteaux {#S1}

:::mission ref=K01 kp=LOG-101.C3:accord retour=S4 titre="Une chaîne pour tout"
Un seul entrepôt, un seul transporteur, deux produits.
--- apres ---
**Il n'existe pas de bonne chaîne dans l'absolu.** Un produit régulier veut des camions pleins. Un produit imprévisible veut du temps gagné.
:::

:::predire ref=K02 kp=LOG-101.C3:erreur titre="Un an à l'avance"
Trois produits, trois nombres à écrire.
--- apres ---
**Certains produits se prévoient, d'autres se découvrent.** C'est la première question à poser, avant le prix du camion.
:::

## Ce que coûte un manque {#S2}

:::estompe ref=K03 kp=LOG-101.C3:marge montrer=0 titre="Deux clients repartent"
**L'idée** : un manque coûte ce que la vente aurait laissé.
--- etape but="Le manteau" ---
Prix de vente, moins ce qu'il a coûté.
--- etape but="Les pâtes" ---
Même calcul, autre échelle.
--- etape but="Face à face" ---
Combien de l'un pour un de l'autre ?
:::

:::carte ref=K04 kp=LOG-101.C3:marge titre="Ce qui reste d'une vente"
En pourcentage du prix de vente.
:::

:::exemple ref=K05/3 kp=LOG-101.C3:marge pourquoi_apres=1 titre="Ceux qui prennent autre chose"
500 clients devant une étagère vide. 70 % changent de produit. Une vente laisse 4 €.
--- etape but="Les vrais départs" ---
30 % de 500, soit 150 clients.
--- etape but="Le coût" ---
$150 \times 4 = 600$ €. Compter les 500 aurait donné plus du triple.
:::

:::carte ref=K06 kp=LOG-101.C3:marge titre="La bouteille de lait"
L'étagère du lait est vide. Le caddie est plein.
:::

:::piege ref=K07 kp=LOG-101.C3:marge confiance=oui titre="« Jamais »"
La marge est belle, l'ordre est clair.
--- apres ---
Quand s'arrête-t-on ? **Quand la pièce de plus a plus de chances de coûter que de rapporter.** Ce point se calcule ; il aura son module.
:::

:::recap refs=P1,K05/1 kp=LOG-101.C3:marge titre="Le prix d'une absence"
:::

## Peut-on prévoir ? {#S3}

:::carte ref=K08 kp=LOG-101.C3:erreur titre="De combien t'es-tu trompé ?"
On compare toujours à ce qui s'est passé.
:::

:::exemple ref=K09/3 kp=LOG-101.C3:erreur pourquoi_apres=1 titre="Le total trompe"
200 pièces dans chaque taille. Ventes possibles : 260, 230, 170, 150.
--- etape but="Le total" ---
810 clients pour 800 pièces : dix d'écart, presque rien.
--- etape but="Taille par taille" ---
Il en manque 60 et 30 dans les deux premières. 90 clients n'ont pas leur taille, et 80 pièces restent.
:::

:::carte ref=K10 kp=LOG-101.C3:erreur titre="Combien, puis lesquels"
Deux questions. On ne sait répondre qu'à une seule.
:::

:::carte ref=K11 kp=LOG-101.C3:erreur titre="Chaque mois ajoute une erreur"
Plus la commande est loin, plus le nombre est flou.
:::

:::classer ref=K12 kp=LOG-101.C3:erreur titre="Prévisible ou pas"
Demande-toi ce que l'on sait du passé.
:::

:::piege ref=K13 kp=LOG-101.C3:erreur confiance=oui titre="Un meilleur logiciel"
Le vendeur promet dix points d'erreur en moins.
--- apres ---
Prévoir mieux ou décider plus tard : lequel d'abord ? **Regarde le délai avant de regarder le logiciel.**
:::

:::recap refs=P2,K09/1 kp=LOG-101.C3:erreur titre="L'erreur"
:::

## La bonne chaîne {#S4}

:::estompe ref=K14 kp=LOG-101.C3:accord montrer=0 titre="Deux chaînes, un manteau"
**L'idée** : le coût qui se voit, plus le coût des erreurs.
--- etape but="L'économe" ---
Deux nombres.
--- etape but="La rapide" ---
Deux nombres, l'autre équilibre.
--- etape but="Change de produit" ---
Que reste-t-il à la vitesse quand il n'y a pas d'erreur ?
:::

:::carte ref=K15 kp=LOG-101.C3:accord titre="Les fraises"
Elles brouillent les cases. Prends les deux questions l'une après l'autre.
:::

:::manipuler ref=K16 kp=LOG-101.C3:accord modele=fonction famille=affine m=0.4 p=0 x=0 x_min=0 x_max=40 x_pas=2 y_min=0 y_max=16 nom_x="points d'erreur évités" nom_y="gain (€ par pièce)" niveau=8 sans=formule,racines masquer=antecedent titre="Payer pour se tromper moins"
Le trait marque le prix de la vitesse. Évite de plus en plus d'erreurs.
:::

:::classer ref=K17 kp=LOG-101.C3:accord titre="Une chaîne pour chacun"
Deux critères : la marge, et l'erreur de prévision.
:::

:::carte ref=K18 kp=LOG-101.C3:accord figure=carte titre="Sur cent pièces"
La vitesse se paie sur toutes. Elle rapporte sur quelques-unes.
:::

:::piege ref=K19 kp=LOG-101.C3:accord confiance=oui titre="Le meilleur des deux"
La phrase est sur l'affiche, dans l'entrée.
--- apres ---
Que répondre à « on veut tout » ? **Demande ce que l'on accepte de perdre.** Une stratégie se reconnaît à ce qu'elle refuse.
:::

:::recap refs=P3,K18/2 kp=LOG-101.C3:accord titre="Choisir"
:::

## Payer la vitesse {#S5}

:::carte ref=K20 kp=LOG-101.C3:vitesse titre="La place gardée libre"
Des machines à l'arrêt, exprès.
:::

:::exemple ref=K21/3 kp=LOG-101.C3:vitesse pourquoi_apres=1 titre="Le prix de l'assurance"
90 000 € par an de machines libres. 1 000 ventes sauvées à 120 €, 900 invendus évités à 50 €.
--- etape but="Ce que l'on évite" ---
$1000 \times 120 + 900 \times 50 = 165000$ €.
--- etape but="Ce qui reste" ---
$165000 - 90000 = 75000$ €. Une machine arrêtée peut être la mieux payée de l'usine.
:::

:::manipuler ref=K22 kp=LOG-101.C3:vitesse modele=fonction famille=affine m=12 p=-60 x=0 x_min=0 x_max=10 x_pas=1 y_min=-70 y_max=70 nom_x="ventes sauvées (×100)" nom_y="gain (k€)" nom_zero="machines payées" sans=formule masquer=racines titre="À partir de quand ?"
Sauve des ventes, cent par cent.
:::

:::carte ref=K23 kp=LOG-101.C3:vitesse titre="Cent pour cent"
Le tableau de bord est au vert.
:::

:::carte ref=K24 kp=LOG-101.C3:vitesse titre="Peu, puis encore"
La première série est minuscule. C'est voulu.
:::

:::carte ref=K25 kp=LOG-101.C3:vitesse titre="Quand relancer ?"
Le stock fond à vue d'œil. L'usine a besoin de temps.
:::

:::piege ref=K26 kp=LOG-101.C3:vitesse confiance=oui titre="Relancer le premier du classement"
Le classement est imprimé. L'usine attend l'ordre.
--- apres ---
Que regarder à côté des ventes ? **Les jours où le produit était là.** Ventes par jour de présence : c'est le vrai classement.
:::

:::recap refs=P4,K25/2 kp=LOG-101.C3:vitesse titre="La vitesse a un prix"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=LOG-101.C3:marge titre="« Que coûte un manque ? »"
Commence par le plus petit montant, puis élargis.
--- apres ---
**La marge, le panier, le client** : trois cercles, du plus sûr au plus grave.
:::

:::predire ref=K28 kp=LOG-101.C3:erreur titre="« Difficile à prévoir ? »"
Regarde le produit, pas le logiciel.
--- apres ---
Trois indices : **nouveau, court, varié**. Un seul suffit à te méfier.
:::

:::carte ref=K29 kp=LOG-101.C3:accord titre="« Économe ou rapide ? »"
Ta réponse doit marcher pour les pâtes et pour les manteaux.
:::

:::carte ref=K30 kp=LOG-101.C3:vitesse titre="« Une usine à moitié vide ? »"
Défends une idée qui choque.
:::

:::recap refs=K11/2,K21/2 kp=LOG-101.C3:accord titre="Avant de partir"
:::
