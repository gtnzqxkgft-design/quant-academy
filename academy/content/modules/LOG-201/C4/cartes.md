## Un seul soir {#S1}

:::mission ref=K01 kp=LOG-201.C4:prix retour=S2 titre="La fête du quartier"
Une seule soirée. Demain, il n'y aura plus personne à nourrir. La cuisine attend ton nombre.
--- apres ---
**Une prévision n'est pas une commande.** La prévision dit ce qui peut arriver. La commande tient compte aussi du prix de chaque erreur.
:::

:::predire ref=K02 kp=LOG-201.C4:unite titre="Des gâteaux très chers à faire"
Même rue, autre stand. Les ingrédients coûtent presque le prix de vente.
--- apres ---
**La même prévision peut mener à deux commandes opposées.** Pour trancher, regarde le dernier gâteau : a-t-il assez de chances de partir pour payer son risque ?
:::

## Deux erreurs, deux prix {#S2}

:::estompe ref=K03 kp=LOG-201.C4:prix montrer=0 titre="Des parts de tarte"
**L'idée** : une unité absente a un **coût de manque**, une unité en trop a un **coût de surplus**.
--- etape but="Il en manque une" ---
Qu'aurais-tu gagné, une fois la part payée ?
--- etape but="Il en reste une" ---
Qu'as-tu payé, et que te rend-on ?
--- etape but="Comparer" ---
Pose tes deux résultats côte à côte.
:::

:::carte ref=K04 kp=LOG-201.C4:prix titre="Le client déçu"
Il a fait la queue dix minutes. Il s'en va sans un mot.
:::

:::exemple ref=K05/3 kp=LOG-201.C4:prix pourquoi_apres=1 titre="Un reste qui coûte encore"
Acheté 10 €, vendu 25 €, détruit pour 3 €.
--- etape but="Ce qui est déjà payé" ---
L'achat : 10 €.
--- etape but="Ce qu'il faut payer en plus" ---
La destruction : $10 + 3 = 13$ € par calendrier en trop.
:::

:::piege ref=K06 kp=LOG-201.C4:prix confiance=oui titre="Le calcul du pâtissier"
Il est sûr de lui : c'est écrit sur l'étiquette.
--- apres ---
**Un produit absent n'a rien coûté à faire.** Demande-toi ce qu'il y aurait en plus dans la caisse, une fois tout payé.
:::

:::carte ref=K07 kp=LOG-201.C4:prix titre="Un carton de bougies"
La fête est finie. Le carton est encore à moitié plein.
:::

:::recap refs=P1,K05/1 kp=LOG-201.C4:prix titre="Le prix d'un reste"
:::

## Une unité de plus {#S3}

:::predire ref=K09 kp=LOG-201.C4:unite titre="Le dernier de la pile"
Les repas partent dans l'ordre : le premier, le deuxième, et ainsi de suite.
--- apres ---
**Le dernier ajouté est le plus risqué.** C'est donc lui qu'il faut regarder pour savoir si l'on continue.
:::

:::estompe ref=K08 kp=LOG-201.C4:unite montrer=0 titre="Un repas de plus ?"
**L'idée** : le repas ajouté est un petit pari. Multiplie chaque somme par sa chance.
--- etape but="S'il est vendu" ---
Sa chance, fois ce qu'il évite de perdre.
--- etape but="S'il reste" ---
L'autre chance, fois ce qu'il coûte.
--- etape but="Décider" ---
Laquelle des deux sommes est la plus grande ?
:::

:::carte ref=K10 kp=LOG-201.C4:unite titre="Où s'arrêter ?"
Le cuisinier demande : « Encore un ? » Il le demandera jusqu'à ce que tu dises stop.
:::

:::exemple ref=K11/3 kp=LOG-201.C4:unite pourquoi_apres=1 titre="Une chance sur deux"
Manque : 8 €. Surplus : 2 €. Chance de vendre : 50 %.
--- etape but="Le gain attendu" ---
$0{,}5 \times 8 = 4$ €.
--- etape but="Moins la perte attendue" ---
$0{,}5 \times 2 = 1$ €. L'unité rapporte $4 - 1 = 3$ € en moyenne.
:::

:::piege ref=K12 kp=LOG-201.C4:unite confiance=oui titre="Le cent unième repas"
La moyenne est belle. Elle donne envie de continuer.
--- apres ---
**La moyenne parle du passé de la pile, pas de sa prochaine unité.** Pour décider d'en ajouter une, regarde seulement celle-là.
:::

:::carte ref=K13 kp=LOG-201.C4:unite titre="Le point d'équilibre"
Manquer coûte très cher. Garder ne coûte presque rien.
:::

:::recap refs=P2,K11/1 kp=LOG-201.C4:unite titre="Le petit pari"
:::

## La quantité au bon centile {#S4}

:::predire ref=K14 kp=LOG-201.C4:centile titre="Suffire, mais combien de fois ?"
Tu ne peux pas ajouter les repas un par un toute la nuit. Il faut un raccourci.
--- apres ---
**Niveau à viser = manque ÷ (manque + surplus).** La quantité qui suffit 75 fois sur 100 s'appelle le 75e **centile** des demandes possibles.
:::

:::estompe ref=K15 kp=LOG-201.C4:centile montrer=0 titre="Vingt soirées dans un cahier"
**L'idée** : les coûts donnent un niveau, le cahier donne la quantité.
--- etape but="Le niveau" ---
Le manque, sur la somme des deux coûts.
--- etape but="Le rang" ---
Prends cette part des vingt soirées.
--- etape but="Les soirs de rupture" ---
Qu'aurait coûté le fait de les éviter ?
:::

:::manipuler ref=K16 kp=LOG-201.C4:centile modele=fonction famille=affine m=0.5 p=0 x=40 x_min=0 x_max=200 x_pas=10 y_min=0 y_max=100 niveau=75 nom_x="glaces commandées" nom_y="chance de suffire, %" sans=formule masquer=antecedent titre="De plus en plus de glaces"
Plus tu commandes, plus tu as de chances d'en avoir assez. Déplace la quantité.
:::

:::piege ref=K17 kp=LOG-201.C4:centile confiance=oui titre="Le niveau du collègue"
Il a bien fait une division. Il a même vérifié à la calculatrice.
--- apres ---
**Vérifie le sens avant le nombre.** Un manque cher pousse vers le haut, un reste cher pousse vers le bas. Si ton niveau dit l'inverse, la fraction est retournée.
:::

:::exemple ref=K18/3 kp=LOG-201.C4:centile pourquoi_apres=1 titre="Entre 50 et 150"
Manque : 9 €. Surplus : 1 €.
--- etape but="Le niveau" ---
$9 \div (9 + 1) = 90$ %.
--- etape but="La quantité" ---
On part de 50 et on avance de 90 % de l'écart : $50 + 0{,}9 \times 100 = 140$.
:::

:::carte ref=K19 kp=LOG-201.C4:centile titre="Du prix à la commande"
Le bon de commande est vide. Par quoi commences-tu ?
:::

:::recap refs=P3,K18/1 kp=LOG-201.C4:centile titre="Niveau, puis quantité"
:::

## Des repas, des affiches, un vaccin {#S5}

:::predire ref=K20 kp=LOG-201.C4:terrain titre="Le devis de l'imprimeur"
Le concert est dans trois semaines. Après, les affiches ne serviront plus.
--- apres ---
**Compte ce que coûte la prochaine, pas la moyenne.** Le réglage de la machine se paie une fois. Il ne doit pas entrer dans le coût d'une affiche en trop.
:::

:::estompe ref=K21 kp=LOG-201.C4:terrain montrer=0 titre="Une journée de vaccination"
**L'idée** : la même règle marche quand le manque se paie plus tard, et par quelqu'un d'autre.
--- etape but="Une dose absente" ---
Quels soins faut-il payer, et quelle dépense a-t-on évitée ?
--- etape but="Le niveau" ---
Une dose jetée coûte son prix d'achat.
--- etape but="Les limites" ---
Qu'est-ce qui n'a pas de facture ?
:::

:::piege ref=K22 kp=LOG-201.C4:terrain confiance=oui titre="Tout est parti"
Le cahier est net : 100 repas, 100 ventes, aucun reste.
--- apres ---
**Les ventes s'arrêtent au stock, la demande non.** Si tu prends les ventes pour la demande, tu commanderas trop peu, et tu ne le verras pas dans le cahier.
:::

:::carte ref=K23 kp=LOG-201.C4:terrain titre="Le cahier de l'an prochain"
Celui qui te remplacera n'aura que tes notes.
:::

:::exemple ref=K24/3 kp=LOG-201.C4:terrain pourquoi_apres=1 titre="Un euro par reste"
Manque : 12 €. Surplus : 4 €. L'association paie 1 € par reste.
--- etape but="Le nouveau surplus" ---
$4 - 1 = 3$ €.
--- etape but="Le nouveau niveau" ---
$12 \div (12 + 3) = 80$ %.
:::

:::carte ref=K25 kp=LOG-201.C4:terrain titre="Une cuisine à côté"
Tu croyais devoir tout décider avant l'ouverture des portes.
:::

:::carte ref=K26 kp=LOG-201.C4:terrain titre="Que rapporte une affiche ?"
Personne ne le sait vraiment. Il faut pourtant donner un nombre à l'imprimeur.
:::

:::recap refs=P4,K24/1 kp=LOG-201.C4:terrain titre="Les suivants, les restes"
:::

## Comme en entretien {#S6}

:::predire ref=K28 kp=LOG-201.C4:centile titre="« Vous avez jeté dix repas »"
Le directeur pose la photo de la poubelle sur la table.
--- apres ---
**Sépare la décision et le résultat.** Une bonne règle donne parfois une mauvaise soirée. On la juge sur une série, et on dit comment on la vérifie.
:::

:::carte ref=K27 kp=LOG-201.C4:prix titre="« Combien coûte un manque ? »"
On hoche la tête, puis on attend la suite.
:::

:::carte ref=K30 kp=LOG-201.C4:unite titre="« Pourquoi pas la moyenne ? »"
La question paraît naïve. Elle vérifie si tu as compris la règle.
:::

:::predire ref=K29 kp=LOG-201.C4:terrain titre="« Combien de doses pour samedi ? »"
Autour de la table : un médecin, une comptable, un élu.
--- apres ---
**Donne le calcul, puis ses limites.** Ceux qui décident doivent savoir ce qui est compté et ce qui ne l'est pas. Le choix de valeurs leur revient, en pleine lumière.
:::

:::recap refs=K18/2 kp=LOG-201.C4:centile titre="Une dernière commande"
:::
