## Une action, deux époques {#S1}

:::mission ref=K01 kp=INFO-201.C5:periodes retour=S4 titre="Une action, deux époques"
Un seul nombre pour dix ans.
--- apres ---
Un bêta **change** avec le temps. On le suit avec une fenêtre qui avance.
:::

:::predire ref=K02 kp=INFO-201.C5:fenetre figure=fenetre titre="Quatre mois qui avancent"
Chaque fenêtre donne un bêta.
--- apres ---
**Bêta glissant** : le même calcul, refait sur les derniers mois à chaque date.
:::

## Faire glisser la fenêtre {#S2}

:::estompe ref=K03 kp=INFO-201.C5:fenetre montrer=0 titre="Du premier au dernier bêta"
**L'idée** : le même calcul, deux morceaux.
--- etape but="Au début" ---
Les quatre premiers mois.
--- etape but="À la fin" ---
Produits en haut, carrés en bas.
--- etape but="Entre les deux" ---
Compte les départs possibles.
:::

:::carte ref=K04 kp=INFO-201.C5:fenetre titre="Une boucle sur les départs"
Où commence la dernière fenêtre ?
:::

:::carte ref=K05 kp=INFO-201.C5:fenetre titre="Avec pandas, en deux lignes"
Covariance glissante, variance glissante.
:::

:::exemple ref=K06/2 kp=INFO-201.C5:fenetre pourquoi_apres=1 titre="Compter les fenêtres"
80 mois, fenêtre de 24 mois.
--- etape but="La première" ---
Elle finit au mois 24.
--- etape but="Les suivantes" ---
Une par mois, de 25 à 80 : 56.
--- etape but="Le total" ---
$56 + 1 = 57$.
:::

:::piege ref=K07 kp=INFO-201.C5:fenetre confiance=oui titre="Une courbe bien lisse"
Que partagent deux fenêtres voisines ?
--- apres ---
D'où vient le calme de la courbe ? Des mois en commun. Compare plutôt des fenêtres qui ne se touchent pas.
:::

:::recap refs=P1,K06/1 kp=INFO-201.C5:fenetre titre="Combien de bêtas ?"
:::

## Courte ou longue ? {#S3}

:::predire ref=K09 kp=INFO-201.C5:largeur figure=courbes titre="L'agitée et la calme"
Combien de points par bêta ?
--- apres ---
Fenêtre **courte** : elle tremble. Fenêtre **longue** : elle retarde.
:::

:::estompe ref=K10 kp=INFO-201.C5:largeur montrer=0 titre="Voir le changement, en retard"
**L'idée** : quelle part de la fenêtre est nouvelle ?
--- etape but="À mi-chemin" ---
30 mois sur 60.
--- etape but="Au quart" ---
15 mois sur 60.
--- etape but="Enfin à jour" ---
Plus un seul ancien mois.
:::

:::manipuler ref=K11 kp=INFO-201.C5:largeur modele=fonction famille=affine m=0.02 p=1 x=5 x_min=0 x_max=50 x_pas=5 niveau=1.8 y_min=0.8 y_max=2.2 nom_x="mois après le saut" nom_y="bêta mesuré" sans=formule,racines masquer=antecedent titre="Attendre la fenêtre"
Le vrai bêta vaut déjà 2.
:::

:::classer ref=K13 kp=INFO-201.C5:largeur titre="Quelle fenêtre pour qui ?"
Que sais-tu de son histoire ?
:::

:::piege ref=K14 kp=INFO-201.C5:largeur confiance=oui titre="37 mois, la meilleure"
Combien de fenêtres as-tu essayées ?
--- apres ---
Peut-on choisir une largeur après avoir vu le résultat ? On la choisit avant, et on vérifie ses voisines.
:::

:::recap refs=P2,K12/1 kp=INFO-201.C5:largeur titre="Le prix de la précision"
:::

## Avant et après {#S4}

:::predire ref=K15 kp=INFO-201.C5:periodes titre="La fusion"
De combien a-t-il bougé ?
--- apres ---
Une différence se juge face à son **erreur type**, qui combine celles des deux périodes.
:::

:::estompe ref=K16 kp=INFO-201.C5:periodes montrer=0 titre="Un vrai changement ?"
**L'idée** : la différence, mesurée en erreurs types.
--- etape but="L'erreur type" ---
Au carré, somme, racine.
--- etape but="La différence" ---
Après moins avant.
--- etape but="Le rapport" ---
Combien de fois ?
:::

:::carte ref=K17 kp=INFO-201.C5:periodes titre="Couper en deux"
Deux morceaux, un seul outil.
:::

:::piege ref=K19 kp=INFO-201.C5:periodes confiance=oui titre="La meilleure date sur cent"
Qui a choisi la date ?
--- apres ---
Un seuil de 2 suffit-il après cent essais ? Non : il a été pensé pour un seul.
:::

:::recap refs=P3,K18/1 kp=INFO-201.C5:periodes titre="En erreurs types"
:::

## Ce que cela coûte {#S5}

:::predire ref=K20 kp=INFO-201.C5:couverture titre="Couvert, vraiment ?"
Tu as vendu l'indice pour te protéger.
--- apres ---
Une erreur sur le bêta laisse une **exposition**. Elle se paie le jour de la chute.
:::

:::estompe ref=K21 kp=INFO-201.C5:couverture montrer=0 titre="Ce qui reste à découvert"
**L'idée** : vrai bêta moins bêta utilisé.
--- etape but="La vente" ---
Avec le bêta estimé.
--- etape but="Le reste" ---
Avec le vrai bêta.
--- etape but="La facture" ---
Un cinquième de ce reste.
:::

:::carte ref=K22 kp=INFO-201.C5:couverture titre="Couvrir sans voir l'avenir"
Quels mois connais-tu au début du mois i ?
:::

:::piege ref=K24 kp=INFO-201.C5:couverture confiance=oui titre="Ajuster tous les jours"
Que suis-tu, au juste ?
--- apres ---
Faut-il réagir à chaque frémissement ? Non : seulement quand l'erreur coûte plus que les frais.
:::

:::recap refs=P4,K23/1 kp=INFO-201.C5:couverture titre="L'exposition qui reste"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=INFO-201.C5:fenetre lire=def-glissant titre="L'étude complète"
Où la courbe arrive-t-elle ?
:::

:::carte ref=K27 kp=INFO-201.C5:largeur titre="Deux fenêtres, un graphique"
Même fonction, deux largeurs.
:::

:::carte ref=K08 kp=INFO-201.C5:couverture titre="De 0,7 à 1,6"
Une moyenne, ou un plan ?
:::

:::carte ref=K28 kp=INFO-201.C5:largeur titre="Ramener vers 1"
Deux tiers et un tiers.
:::

:::piege ref=K29 kp=INFO-201.C5:periodes confiance=oui titre="Un succès sur mesure"
Les mêmes années, deux fois.
--- apres ---
Où vérifie-t-on une couverture ? Sur des mois que le calcul n'a pas vus.
:::

:::carte ref=K26 kp=INFO-201.C5:periodes titre="« Est-il stable ? »"
Que peux-tu montrer ?
:::

:::recap refs=K30/1,K30/2 kp=INFO-201.C5:couverture titre="Les contrats à ajouter"
:::
