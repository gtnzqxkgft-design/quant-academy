## Fin août, chez le glacier {#S1}

:::mission ref=K01 kp=LOG-201.C1:saison retour=S4 titre="Le bon de commande"
Le fournisseur attend un nombre avant midi. Trop de bacs, et ils fondent en perte. Pas assez, et la vitrine est vide.
--- apres ---
**Les mêmes ventes donnent trois prévisions différentes selon la méthode.** Prolonger la hausse, faire la moyenne ou regarder l'an dernier : ici, seule la dernière voit la fin de l'été.
:::

:::predire ref=K02 kp=LOG-201.C1:choisir titre="Deux courbes sur l'écran"
Un collègue te montre ses graphiques. La première courbe épouse chaque bosse.
--- apres ---
**Bien raconter le passé n'est pas prévoir.** Une méthode peut retenir des hasards qui ne reviendront pas. On la juge sur des mois qu'elle n'a pas vus.
:::

## La moyenne qui avance {#S2}

:::predire ref=K04 kp=LOG-201.C1:moyenne titre="L'hôtel a tout acheté"
Le vendeur est ravi. Toi, tu dois prévoir la suite.
--- apres ---
**Une fenêtre longue calme le hasard.** La fenêtre, c'est le nombre de mois que l'on met dans la moyenne.
:::

:::exemple ref=K05/3 kp=LOG-201.C1:moyenne pourquoi_apres=1 titre="200, 230, 185"
La **moyenne mobile** prévoit le mois suivant par la moyenne des derniers mois.
--- etape but="Le total" ---
$200 + 230 + 185 = 615$.
--- etape but="Le partage en trois" ---
$615 \div 3 = 205$ : c'est la prévision du mois suivant.
:::

:::estompe ref=K03 kp=LOG-201.C1:moyenne montrer=0 titre="Des casques de vélo"
**L'idée** : la fenêtre glisse d'un mois à chaque fois.
--- etape but="La première prévision" ---
Les trois mois connus.
--- etape but="La fenêtre glisse" ---
Un mois entre. Que fait le plus ancien ?
--- etape but="Au tableur" ---
Regarde les deux bouts de la plage.
:::

:::piege ref=K06 kp=LOG-201.C1:moyenne confiance=oui titre="Un escalier régulier"
Rien d'étrange dans ces ventes. Elles montent, marche après marche.
--- apres ---
**Une moyenne ne dépasse pas le plus grand de ses mois.** Quand les ventes ont une tendance, c'est-à-dire une direction durable, la moyenne mobile reste derrière.
:::

:::carte ref=K07 kp=LOG-201.C1:moyenne titre="Combien de marches de retard ?"
Tu sais dans quel sens elle se trompe. Mesure-le.
:::

:::carte ref=K08 kp=LOG-201.C1:moyenne titre="La nouvelle adresse"
Le carnet de ventes remonte à plusieurs années. Tout n'y est pas utile.
:::

:::recap refs=P1,K05/1 kp=LOG-201.C1:moyenne titre="Trois mois, une prévision"
:::

## Corriger une part de l'erreur {#S3}

:::predire ref=K09 kp=LOG-201.C1:lissage titre="Quarante de plus que prévu"
Hasard, ou vrai changement ? Tu ne le sais pas encore.
--- apres ---
**Le lissage exponentiel corrige une part de l'erreur.** Cette part se note $\alpha$ (« alpha »), entre 0 et 1.
:::

:::exemple ref=K11/3 kp=LOG-201.C1:lissage pourquoi_apres=1 titre="Prévu 500, vendu 600"
Ici, $\alpha = 0{,}1$ : on corrige un dixième de l'écart.
--- etape but="L'écart, vendu moins prévu" ---
$600 - 500 = 100$.
--- etape but="La correction" ---
$0{,}1 \times 100 = 10$.
--- etape but="La nouvelle prévision" ---
$500 + 10 = 510$.
:::

:::estompe ref=K10 kp=LOG-201.C1:lissage montrer=0 titre="Les cahiers de la rentrée"
**L'idée** : la même règle, mois après mois.
--- etape but="L'écart" ---
Garde son signe.
--- etape but="La nouvelle prévision" ---
Une part de l'écart rejoint l'ancienne prévision.
--- etape but="Un mois plus tard" ---
Repars de ta dernière prévision.
:::

:::manipuler ref=K13 kp=LOG-201.C1:lissage modele=fonction famille=exponentielle u0=100 taux=-0.5 x=0 x_min=0 x_max=8 x_pas=1 y_min=0 y_max=100 niveau=12.5 nom_x="mois écoulés" nom_y="influence, en %" sans=formule masquer=antecedent titre="Le passé s'efface"
Une vieille prévision continue de compter, de moins en moins. Déplace le curseur jusqu'au trait.
:::

:::piege ref=K12 kp=LOG-201.C1:lissage confiance=oui titre="Le curseur tout à droite"
Tu pousses le réglage au maximum, pour voir.
--- apres ---
**Le lissage contient la méthode la plus simple.** Recopier le dernier mois s'appelle la méthode naïve. Elle servira de point de comparaison.
:::

:::carte ref=K14 kp=LOG-201.C1:lissage titre="Le rayon du sel"
Un mois à 98, un mois à 103, un mois à 99.
:::

:::recap refs=P2,K11/1 kp=LOG-201.C1:lissage titre="Un pas vers la vente"
:::

## Retirer la saison, puis la remettre {#S4}

:::predire ref=K15 kp=LOG-201.C1:saison titre="Janvier fait peur"
Le magasin est calme. Le gérant refait ses comptes.
--- apres ---
**Une saison revient au même moment chaque année.** On compare donc un mois à son jumeau de l'an dernier avant de parler de chute.
:::

:::estompe ref=K16 kp=LOG-201.C1:saison montrer=0 titre="Le mois des ventilateurs"
**L'idée** : mesurer un mois en « mois moyens ».
--- etape but="Le mois moyen" ---
Une année, douze mois.
--- etape but="Le coefficient saisonnier" ---
Combien de mois moyens dans juillet ?
--- etape but="Le niveau qui monte" ---
Avance mois par mois, sans la saison.
--- etape but="La prévision" ---
Pars de ce niveau, puis remets la saison.
:::

:::exemple ref=K17/3 kp=LOG-201.C1:saison pourquoi_apres=1 titre="260 ventes dans un mois fort"
Le coefficient vaut 1,3. Que vaudrait un mois ordinaire ?
--- etape but="Défaire la multiplication" ---
$260 \div 1{,}3 = 200$.
--- etape but="Vérifier" ---
$200 \times 1{,}3 = 260$ : on retombe sur les ventes.
:::

:::piege ref=K18 kp=LOG-201.C1:saison confiance=oui titre="Soixante articles de moins"
Le gérant a déjà écrit « baisse » dans son rapport.
--- apres ---
**Compare des niveaux sans saison.** Un mois brut mélange deux choses : la santé du commerce et le moment de l'année.
:::

:::carte ref=K19 kp=LOG-201.C1:saison titre="Prolonger la pente"
La saison est retirée : il reste une direction. Tu la prolonges, puis tu remettras le coefficient du mois visé.
:::

:::carte ref=K20 kp=LOG-201.C1:saison titre="Une seule bougie"
La boutique fête son premier anniversaire.
:::

:::recap refs=P3,K17/1 kp=LOG-201.C1:saison titre="Mettre et retirer"
:::

## Garder des mois de côté {#S5}

:::predire ref=K21 kp=LOG-201.C1:choisir titre="Trente mois dans un fichier"
Trois méthodes, un seul commerce. Il faut en choisir une.
--- apres ---
**Règle sur les anciens mois, juge sur les récents.** Six mois cachés jouent le rôle de l'avenir. Si l'article a une saison, ils ne montrent qu'une moitié de l'année : caches-en douze quand tu le peux.
:::

:::exemple ref=K23/3 kp=LOG-201.C1:choisir pourquoi_apres=1 titre="+4, −15, +17"
Trois erreurs, vers le haut ou vers le bas. On veut leur taille habituelle.
--- etape but="Sans les signes" ---
4, 15 et 17.
--- etape but="La moyenne" ---
$(4 + 15 + 17) \div 3 = 36 \div 3 = 12$.
:::

:::estompe ref=K22 kp=LOG-201.C1:choisir montrer=0 titre="A contre B"
**L'idée** : le même examen pour les deux.
--- etape but="La méthode A" ---
Un écart par mois, puis la moyenne.
--- etape but="La méthode B" ---
Le même calcul, sans oublier un mois.
--- etape but="Le choix" ---
Compare les deux écarts moyens.
--- etape but="Au tableur" ---
Essaie chaque formule avec un mois où l'on a prévu trop peu.
:::

:::carte ref=K24 kp=LOG-201.C1:choisir titre="Douze contre onze"
Tu as passé trois jours sur ta méthode. L'autre tient en une formule : `=B7`.
:::

:::piege ref=K25 kp=LOG-201.C1:choisir confiance=oui titre="Le quarantième essai"
Il est tard. Le dernier réglage donne un très joli chiffre.
--- apres ---
**Un examen passé quarante fois n'est plus un examen.** Compare peu de méthodes, décide avant de regarder, et méfie-toi du gagnant d'une longue série.
:::

:::classer ref=K26 kp=LOG-201.C1:choisir titre="Trois articles, trois allures"
Tu regardes seulement la forme des ventes. Le test viendra ensuite.
:::

:::recap refs=P4,K23/1 kp=LOG-201.C1:choisir titre="La taille des erreurs"
:::

## Comme en entretien {#S6}

:::carte ref=K27 kp=LOG-201.C1:moyenne titre="« De combien sommes-nous trop bas ? »"
On te tend une feuille et un crayon. Dessine les douze derniers mois.
:::

:::predire ref=K28 kp=LOG-201.C1:lissage titre="« En une phrase, s'il vous plaît »"
Il regarde déjà sa montre. Pas de formule.
--- apres ---
**Dis ce que la méthode fait, avant de dire son nom.** Ajoute ensuite l'effet du réglage : une grande part réagit vite, une petite reste calme.
:::

:::carte ref=K29 kp=LOG-201.C1:saison titre="« La campagne marche »"
Le graphique est grand, la flèche est verte.
:::

:::predire ref=K30 kp=LOG-201.C1:choisir titre="« Donnez-moi un chiffre »"
Le directeur veut un nombre. Tu en as deux.
--- apres ---
**Une prévision se donne avec sa marge.** Celui qui commande doit savoir de combien tu te trompes d'habitude, et que certains mois feront pire.
:::

:::recap refs=K11/2 kp=LOG-201.C1:lissage titre="Avant de partir"
:::
