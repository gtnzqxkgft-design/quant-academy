## Quatre bâtiments, un camion {#S1}

:::mission ref=K01 kp=LOG-201.C5:racine retour=S2 titre="La réunion de neuf heures"
Sur la carte du pays, quatre punaises rouges. Il en retire trois, puis te regarde.
--- apres ---
**Le stock de sécurité couvre des surprises, et des surprises sans lien se compensent en partie.** Réunir réduit donc la sécurité. Reste à payer le trajet plus long et à garder les clients éloignés.
:::

:::predire ref=K02 kp=LOG-201.C5:racine titre="Combien en garder ?"
Donne ton idée avant tout calcul.
--- apres ---
**La sécurité suit la racine du nombre de dépôts**, s'ils sont semblables, indépendants et livrés dans un délai fixe. Pour quatre dépôts, la racine vaut 2 : on garde deux fois la sécurité d'un seul.
:::

## Réunir, c'est partager l'imprévu {#S2}

:::estompe ref=K03 kp=LOG-201.C5:racine montrer=0 titre="D'où vient la racine"
**L'idée** : passe par la variance, qui s'ajoute quand les demandes sont sans lien.
--- etape but="Les ventes moyennes" ---
Tous les clients sont encore là.
--- etape but="La variance réunie" ---
Le carré d'un écart-type, puis les quatre dépôts.
--- etape but="Le retour en pièces" ---
Quelle opération défait un carré ?
:::

:::carte ref=K04 kp=LOG-201.C5:racine titre="Une semaine ordinaire"
Lille vend trop. Marseille vend trop peu. Imagine leurs pièces sur la même étagère.
:::

:::exemple ref=K05/3 kp=LOG-201.C5:racine pourquoi_apres=1 titre="Neuf dépôts, 80 pièces chacun"
Aujourd'hui, le réseau garde 720 pièces de sécurité.
--- etape but="La racine" ---
$\sqrt{9} = 3$.
--- etape but="La sécurité au centre" ---
$3 \times 80 = 240$ pièces : trois fois moins qu'avant.
:::

:::piege ref=K06 kp=LOG-201.C5:racine confiance=oui titre="95 % de quoi ?"
Le même nombre est écrit dans deux rapports. Il n'y mesure pas la même chose.
--- apres ---
**Deux taux portent le même nom.** L'un compte les cycles sans manque, l'autre les pièces servies. Compare deux réseaux avec le même taux, sinon la comparaison ne vaut rien.
:::

:::carte ref=K07 kp=LOG-201.C5:racine titre="Une pièce au fond du rayon"
De la poussière sur le carton. Quelqu'un en demandera une, un jour.
:::

:::recap refs=P1,K05/1 kp=LOG-201.C5:racine titre="Retrouver la racine"
:::

## Quand les demandes bougent ensemble {#S3}

:::predire ref=K10 kp=LOG-201.C5:lien titre="Trente-huit degrés"
Les volets sont fermés, dans les deux villes.
--- apres ---
**Une cause commune crée un lien.** Météo, fête, promotion : cherche ce qui pousse les deux demandes en même temps.
:::

:::estompe ref=K08 kp=LOG-201.C5:lien montrer=0 titre="Trois façons de bouger"
**L'idée** : imagine une semaine où le premier dépôt vend trop, et regarde le second.
--- etape but="Exactement ensemble" ---
Les deux surprises vont dans le même sens.
--- etape but="Exactement en sens contraire" ---
Fais le total des deux surprises.
--- etape but="Entre les deux" ---
Sans aucun lien, on trouve environ 141.
:::

:::carte ref=K09 kp=LOG-201.C5:lien titre="Un grand et un petit"
Les dépôts n'ont plus la même taille. La racine du nombre de dépôts ne suffit plus.
:::

:::exemple ref=K11/3 kp=LOG-201.C5:lien pourquoi_apres=1 titre="Quand l'un monte, l'autre baisse un peu"
Écart-type de 200 pièces par dépôt, corrélation de −0,28.
--- etape but="Le multiplicateur" ---
$2 \times (1 - 0{,}28) = 1{,}44$, dont la racine est $1{,}2$.
--- etape but="L'écart-type réuni" ---
$200 \times 1{,}2 = 240$. Sans lien, on aurait environ 283.
:::

:::piege ref=K12 kp=LOG-201.C5:lien confiance=oui titre="La moitié promise"
On attendait bien plus. Le déménagement est déjà payé.
--- apres ---
**La règle de la racine demande des demandes sans lien et un délai de fournisseur fixe.** Mesure la corrélation et regarde les retards avant de promettre une économie : si le délai varie aussi, le gain est plus faible.
:::

:::carte ref=K13 kp=LOG-201.C5:lien titre="Deux colonnes de chiffres"
Un an de ventes, dépôt par dépôt, et les prévisions à côté.
:::

:::recap refs=P2,K11/1 kp=LOG-201.C5:lien titre="Avec et sans compensation"
:::

## Le transport et l'attente {#S4}

:::predire ref=K14 kp=LOG-201.C5:trajet titre="Suivre un colis"
Pose le doigt sur la carte, au départ de la pièce.
--- apres ---
**On gagne sur le stock, on paie sur la route.** Les deux montants se comparent en euros par an.
:::

:::exemple ref=K15/3 kp=LOG-201.C5:trajet pourquoi_apres=1 titre="250 pièces de moins"
Une pièce vaut 120 €. La garder un an coûte 20 % de sa valeur : argent immobilisé, place, assurance.
--- etape but="La valeur retirée" ---
$250 \times 120 = 30\,000$ €.
--- etape but="L'économie par an" ---
20 % de 30 000 € : 6 000 € par an.
:::

:::manipuler ref=K16 kp=LOG-201.C5:trajet modele=fonction famille=affine m=1.5 p=0 x=1000 x_min=0 x_max=8000 x_pas=500 y_min=0 y_max=12000 niveau=6000 nom_x="colis par an" nom_y="transport en plus (€)" sans=formule masquer=antecedent titre="La droite qui mange l'économie"
Ajoute des colis, et regarde la dépense monter vers le trait.
:::

:::estompe ref=K17 kp=LOG-201.C5:trajet montrer=0 titre="Le tableau complet"
**L'idée** : ne compte que ce qui change d'un réseau à l'autre.
--- etape but="Ce que la route ajoute" ---
La différence par colis, puis tous les colis.
--- etape but="Le solde" ---
Deux économies, une dépense.
--- etape but="La ligne absente" ---
Aucune facture ne la montre.
:::

:::piege ref=K18 kp=LOG-201.C5:trajet confiance=oui titre="Deux délais"
Le mot est le même. Les deux trajets, non.
--- apres ---
**Fournisseur vers dépôt : ce délai règle la sécurité. Dépôt vers client : ce délai règle la patience.** Nomme les deux bouts du trajet chaque fois que tu dis « délai ».
:::

:::carte ref=K19 kp=LOG-201.C5:trajet titre="En moyenne, tout va bien"
Le rapport ne donne qu'un seul nombre. Un client a déjà appelé deux fois.
:::

:::recap refs=P3,K15/1 kp=LOG-201.C5:trajet titre="Stock d'un côté, route de l'autre"
:::

## Un, quatre, ou un mélange {#S5}

:::predire ref=K20 kp=LOG-201.C5:choix titre="Les clients du bout de la carte"
Ils sont peu nombreux, et ils commandent depuis longtemps.
--- apres ---
**Avant de trancher, cherche le nombre qui manque.** Souvent, un appel téléphonique le donne mieux qu'un tableur.
:::

:::estompe ref=K21 kp=LOG-201.C5:choix montrer=0 titre="Jusqu'où peut-on perdre ?"
**L'idée** : calcule d'abord le point où l'on ne gagne plus rien.
--- etape but="Le seuil" ---
Quelle part de la marge égale l'économie ?
--- etape but="Ton estimation" ---
La marge perdue, puis ce qui reste.
--- etape but="Le doute" ---
Comment apprendre sans tout déménager ?
:::

:::piege ref=K22 kp=LOG-201.C5:choix confiance=oui titre="Cinq mille articles"
Une seule ligne dans le rapport : « réseau central, rentable ».
--- apres ---
**Une moyenne ne décide pas pour chaque article.** Beaucoup de réseaux mélangent : un centre pour certains articles, de petits stocks proches pour d'autres.
:::

:::classer ref=K23 kp=LOG-201.C5:choix titre="Trois cartons"
Demande-toi ce que coûte la garde, ce que coûte la route, et ce que coûte l'attente.
:::

:::exemple ref=K24/3 kp=LOG-201.C5:choix pourquoi_apres=1 titre="9 000 € face à 20 000 €"
L'économie d'un côté, la marge des clients éloignés de l'autre.
--- etape but="Le seuil" ---
$9\,000 \div 20\,000 = 45$ %.
--- etape but="Ce que cela veut dire" ---
Si moins de 45 % de ces clients partent, réunir rapporte encore quelque chose.
:::

:::carte ref=K25 kp=LOG-201.C5:choix titre="Quatre dépôts, un seul écran"
Personne ne déménage. On branche seulement les ordinateurs entre eux.
:::

:::carte ref=K26 kp=LOG-201.C5:choix titre="Le chemin d'une décision"
Cinq étiquettes sont tombées du tableau.
:::

:::recap refs=P4,K24/1 kp=LOG-201.C5:choix titre="Centre ou proximité"
:::

## Comme en entretien {#S6}

:::carte ref=K27 kp=LOG-201.C5:racine titre="Vingt-cinq dépôts"
On te tend une feuille et un crayon. Donne le nombre, puis ses conditions.
:::

:::predire ref=K30 kp=LOG-201.C5:lien titre="Le jour de la promotion"
Le ton est un peu amer. L'étagère vide est encore en photo sur son bureau.
--- apres ---
**Cherche d'abord si le pic était commun.** Une surprise partagée par tous ne se compense pas : elle se prévoit, ou elle se paie.
:::

:::carte ref=K28 kp=LOG-201.C5:trajet titre="Le seuil, de tête"
Dis ton raisonnement à voix haute avant de donner le résultat.
:::

:::predire ref=K29 kp=LOG-201.C5:choix titre="Deux minutes"
La montre est posée sur la table.
--- apres ---
**Nomme ce qui décide, donne ta règle, puis tranche.** « Cela dépend » ne suffit pas : dis de quoi, et ce qui te ferait changer d'avis.
:::

:::recap refs=K24/2 kp=LOG-201.C5:choix titre="Avant de partir"
:::
