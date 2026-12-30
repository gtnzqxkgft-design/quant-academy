## Soixante mille euros d'économie {#S1}

:::mission ref=K01 kp=LOG-101.C2:rendu retour=S2 titre="Quarante ou quarante-six"
Deux devis sur la table. Le stylo est déjà ouvert.
--- apres ---
**Le prix d'achat est le seul coût que tout le monde voit.** Quatre autres arrivent après : le transport et les droits, l'argent en route, les manques, les invendus. Le moins cher peut finir le plus cher.
:::

:::predire ref=K02 kp=LOG-101.C2:erreur titre="Commander en juin"
Même veste, deux calendriers.
--- apres ---
**Un délai long oblige à deviner.** Deviner se paie en vestes soldées et en clients repartis.
:::

## Le prix rendu {#S2}

:::estompe ref=K03 kp=LOG-101.C2:rendu montrer=0 titre="Jusqu'à ta porte"
**L'idée** : amener la veste chez toi, sur le papier.
--- etape but="Sa place dans le conteneur" ---
Un prix, partagé par 2 400.
--- etape but="La douane" ---
Un pourcentage du prix d'achat.
--- etape but="Arrivée" ---
Trois nombres à additionner.
:::

:::exemple ref=K04/3 kp=LOG-101.C2:rendu pourquoi_apres=1 titre="Une pièce à 80 €"
80 €, 15 % de droits, un conteneur à 4 000 € pour 1 000 pièces.
--- etape but="Avec les droits" ---
$80 \times 1.15 = 92$ €.
--- etape but="Avec le transport" ---
$92 + 4000 \div 1000 = 96$ €. La pièce à 80 € en coûte 96 avant d'avoir servi.
:::

:::carte ref=K05 kp=LOG-101.C2:rendu titre="Un conteneur à moitié vide"
Le bateau facture la boîte, pas ce qu'il y a dedans.
:::

:::carte ref=K06 kp=LOG-101.C2:rendu titre="Quand le fret s'envole"
Même hausse pour tout le monde, pas la même douleur.
:::

:::piege ref=K07 kp=LOG-101.C2:rendu confiance=oui titre="« Transport compris »"
C'est écrit en gras sur le devis.
--- apres ---
Quelle est la première question à poser à un devis ? **« Où s'arrête-t-il ? »** Des règles internationales donnent un nom à chaque point d'arrêt ; tu les verras au module sur les achats.
:::

:::recap refs=P1,K04/1 kp=LOG-101.C2:rendu titre="Rendu chez toi"
:::

## Le stock en route {#S3}

:::carte ref=K09 kp=LOG-101.C2:route titre="De l'argent qui flotte"
Payé hier, vendu dans deux mois.
:::

:::exemple ref=K08/3 kp=LOG-101.C2:route pourquoi_apres=1 titre="Cent quarante-six jours"
Une pièce de 60 €. L'argent et la garde coûtent 20 % par an.
--- etape but="Une année" ---
$60 \times 0.20 = 12$ €.
--- etape but="Le voyage" ---
$12 \times 146 \div 365 = 4.80$ €. Autant que bien des tarifs de fret, et personne ne l'a facturé.
:::

:::carte ref=K10 kp=LOG-101.C2:route titre="Qui prend l'avion ?"
Trois marchandises attendent sur le quai.
:::

:::carte ref=K11 kp=LOG-101.C2:route titre="L'avion se rembourse"
Compte ce que la puce aurait perdu en mer.
:::

:::carte ref=K12 kp=LOG-101.C2:route titre="Trente-cinq jours, sauf exception"
L'exception tombe toujours un mauvais jour.
:::

:::piege ref=K13 kp=LOG-101.C2:route confiance=oui titre="Dix fois moins cher"
Le chiffre est juste.
--- apres ---
Quand le bateau reste-t-il le bon choix ? **Presque toujours, quand le produit est stable, lourd ou peu cher.** Le calcul sert à trouver les exceptions.
:::

:::recap refs=P2,K09/2 kp=LOG-101.C2:route titre="En route"
:::

## Trop, ou pas assez {#S4}

:::estompe ref=K15 kp=LOG-101.C2:erreur montrer=0 titre="Deux erreurs, deux prix"
**L'idée** : mesurer chaque erreur avant de choisir la quantité.
--- etape but="Il en manque une" ---
Ce que ce client t'aurait laissé.
--- etape but="Il en reste une" ---
Ce que les soldes ne rendent pas.
--- etape but="De quel côté pencher ?" ---
Vers l'erreur la moins chère.
:::

:::exemple ref=K14/3 kp=LOG-101.C2:erreur pourquoi_apres=1 titre="Cinquante de trop"
500 vestes à 40 €. 450 vendues à 80 €, 50 soldées à 10 €.
--- etape but="Ce qui entre" ---
$450 \times 80 + 50 \times 10 = 36500$ €.
--- etape but="Ce que tu as payé" ---
$500 \times 40 = 20000$ €. Il reste 16 500 €. Les 50 invendues ont coûté 1 500 € : 30 € chacune.
:::

:::manipuler ref=K16 kp=LOG-101.C2:erreur modele=fonction famille=affine m=30 p=0 x=0 x_min=0 x_max=400 x_pas=20 y_min=0 y_max=12000 nom_x="invendus" nom_y="perte (€)" niveau=6000 sans=formule,racines masquer=antecedent titre="La saison mangée"
Le trait marque ce que la saison a rapporté. Ajoute des invendus.
:::

:::carte ref=K17 kp=LOG-101.C2:erreur titre="Six mois ou trois semaines"
Deux prévisions, faites avec le même soin.
:::

:::carte ref=K18 kp=LOG-101.C2:erreur titre="Qui paie les invendus ?"
Celles que tu vends portent celles qui restent.
:::

:::piege ref=K19 kp=LOG-101.C2:erreur confiance=oui titre="Zéro invendu"
On applaudit l'acheteur.
--- apres ---
Comment voir une vente perdue ? **Compte les jours où l'étagère était vide**, et ce que l'on vendait les autres jours.
:::

:::recap refs=P3,K14/1 kp=LOG-101.C2:erreur titre="Les deux erreurs"
:::

## Le coût total {#S5}

:::classer ref=K20 kp=LOG-101.C2:choix titre="Où est-ce écrit ?"
Cherche le papier. Parfois, il n'y en a pas.
:::

:::estompe ref=K21 kp=LOG-101.C2:choix figure=deux montrer=0 titre="Les deux devis, au complet"
**L'idée** : une ligne par coût, une colonne par fournisseur.
--- etape but="Le lointain" ---
Trois nombres.
--- etape but="Le voisin" ---
Trois nombres, dont deux tout petits.
--- etape but="Ce qui a tout changé" ---
Compare ligne par ligne.
:::

:::manipuler ref=K22 kp=LOG-101.C2:choix modele=fonction famille=affine m=2 p=-12 x=0 x_min=0 x_max=12 x_pas=1 y_min=-14 y_max=14 nom_x="milliers de pièces" nom_y="gain (k€)" nom_zero="moules payés" sans=formule masquer=racines titre="Les moules d'abord"
Ajoute des pièces, mille par mille.
:::

:::carte ref=K23 kp=LOG-101.C2:choix titre="Jusqu'où suivre le voisin ?"
Il propose d'augmenter un peu son prix.
:::

:::carte ref=K24 kp=LOG-101.C2:choix titre="Prendre les deux"
Un modèle classique en noir, et un modèle orange dont on ne sait rien.
:::

:::carte ref=K25 kp=LOG-101.C2:choix titre="Le prix du mélange"
Un peu de l'un, beaucoup de l'autre.
:::

:::piege ref=K26 kp=LOG-101.C2:choix confiance=oui titre="La prime de l'acheteur"
Objectif clair, chiffre facile à suivre.
--- apres ---
Comment écrire un bon objectif ? **Demande-toi comment on pourrait l'atteindre en faisant du mal à l'entreprise.** Si tu trouves, change-le.
:::

:::recap refs=P4,K23/2 kp=LOG-101.C2:choix titre="Le total"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=LOG-101.C2:rendu titre="« Prix rendu ? »"
Trois mots suffisent après les deux points.
--- apres ---
Nomme les morceaux : **achat, transport, droits**. Puis dis où le prix s'arrête.
:::

:::predire ref=K28 kp=LOG-101.C2:route titre="« Pourquoi l'avion ? »"
La réponse est une comparaison.
--- apres ---
**Mets les deux coûts face à face** : ce que l'avion prend, ce que la mer aurait pris.
:::

:::carte ref=K29 kp=LOG-101.C2:erreur titre="« Combien en commander ? »"
Ne donne pas un nombre : donne ta méthode.
:::

:::carte ref=K30 kp=LOG-101.C2:choix titre="« Un cas où le plus cher gagne »"
Tu en as un tout prêt.
:::

:::recap refs=K11/2,K18/2 kp=LOG-101.C2:choix titre="Avant de partir"
:::
