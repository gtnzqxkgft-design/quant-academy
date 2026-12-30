## Deux archers {#S1}

:::mission ref=K01 kp=IA-301.C4:compromis retour=S2 titre="Deux archers"
Dix flèches chacun. Pas une seule au centre.
--- apres ---
**Une erreur a deux sources : on se trompe toujours pareil, ou l'on change d'avis à chaque fois.** Les remèdes sont opposés. Avant de soigner un modèle, il faut savoir de quoi il souffre.
:::

:::predire ref=K02 kp=IA-301.C4:ridge titre="Quatre mille"
Des poids gigantesques qui s'annulent presque.
--- apres ---
D'où l'idée d'un **frein** : chaque poids coûte quelque chose. Le modèle ne prend un grand poids que s'il en a vraiment besoin.
:::

## Biais et variance {#S2}

:::exemple ref=K03/3 kp=IA-301.C4:compromis figure=cibles pourquoi_apres=1 titre="Trois morceaux"
Biais 3, variance 12, bruit 2.
--- etape but="Le biais" ---
$3^2 = 9$ : ce que l'on rate toujours du même côté.
--- etape but="Le total" ---
$9 + 12 + 2 = 23$. La variance pèse le plus lourd ici : on calmera ce modèle, on ne le rendra pas plus souple. Le bruit, lui, ne partira pas.
:::

:::classer ref=K04 kp=IA-301.C4:compromis titre="Quatre entraînements"
Regarde la moyenne, puis l'éparpillement.
:::

:::carte ref=K05 kp=IA-301.C4:compromis titre="De plus en plus souple"
Une droite, une courbe, puis un serpent.
:::

:::carte ref=K06 kp=IA-301.C4:compromis titre="Les deux, en Python"
Quatre réponses, une vérité.
:::

:::piege ref=K07 kp=IA-301.C4:compromis confiance=oui titre="« Zéro erreur »"
Il veut plus de serveurs, plus de données, plus de temps.
--- apres ---
Comment estimer ce plancher ? **Fais faire le travail à deux experts, chacun de son côté.** Leur désaccord donne une idée du bruit.
:::

:::recap refs=P1,K03/1 kp=IA-301.C4:compromis titre="Les deux défauts"
:::

## Freiner les poids {#S3}

:::exemple ref=K08/3 kp=IA-301.C4:ridge pourquoi_apres=1 titre="La perte avec frein"
Erreur 20, frein 3, poids 2.
--- etape but="Le prix du poids" ---
$3 \times 2^2 = 12$.
--- etape but="Le total" ---
$20 + 12 = 32$. Le modèle cherche maintenant un compromis : se tromper un peu plus, avec des poids plus petits. À un poids de 4, le frein coûterait quatre fois plus.
:::

:::manipuler modele=fonction famille=trinome ref=K09 kp=IA-301.C4:ridge titre="Le nouveau creux" a=2 b=-12 c=36 x=6 x_min=0 x_max=8 x_pas=0.5 y_min=0 y_max=70 nom_x="poids" nom_y="erreur + frein" sans=racines,delta,formule masquer=sommet
Tu pars de 6, le meilleur poids sans frein. Fais glisser le poids jusqu'au nouveau creux.
--- apres ---
Le frein a tiré le creux vers zéro, à mi-chemin. **Un frein plus fort le tirerait plus près encore.**
:::

:::estompe ref=K10 kp=IA-301.C4:ridge montrer=0 titre="Serrer le frein"
**L'idée** : le même poids, divisé par un nombre de plus en plus grand.
--- etape but="Un frein léger" ---
Calcule un plus k.
--- etape but="Un frein plus fort" ---
Le même calcul, avec un autre k.
--- etape but="Un frein énorme" ---
Peut-on atteindre zéro en divisant ?
:::

:::carte ref=K11 kp=IA-301.C4:ridge titre="Le prix du frein"
On serre d'un cran. Que dit la première courbe ?
:::

:::carte ref=K12 kp=IA-301.C4:ridge lire=prop-ridge titre="Un nombre sur la diagonale"
Une seule ligne change, par rapport à la formule que tu connais.
:::

:::piege ref=K13 kp=IA-301.C4:ridge confiance=oui titre="« Aucun problème »"
Des euros d'un côté, des années de l'autre.
--- apres ---
Et la constante, faut-il la freiner aussi ? **Non : elle dit seulement à quelle hauteur on part.** On la laisse libre.
:::

:::recap refs=P2,K08/1 kp=IA-301.C4:ridge titre="Ridge"
:::

## Choisir les colonnes {#S4}

:::exemple ref=K14/3 kp=IA-301.C4:lasso pourquoi_apres=1 titre="Un montant fixe"
Poids 9. Lasso enlève 3.
--- etape but="Vers zéro" ---
$9 - 3 = 6$.
--- etape but="Et les petits ?" ---
Un poids de 2 tomberait à zéro : sa colonne sort du modèle. Ridge divise tout le monde, lasso fait payer à chacun le même prix. Les petits ne peuvent pas payer.
:::

:::estompe ref=K15 kp=IA-301.C4:lasso montrer=2 titre="S'arrêter à zéro"
**L'idée** : se rapprocher de zéro, sans le franchir.
--- etape but="Un poids positif" ---
On enlève le montant.
--- etape but="Un poids négatif" ---
Il faut remonter vers zéro.
--- etape but="Un petit poids" ---
Il ne reste rien.
:::

:::carte ref=K16 kp=IA-301.C4:lasso titre="Cinq cents colonnes"
Dix utiles, et l'on ne sait pas lesquelles.
:::

:::estompe ref=K17 kp=IA-301.C4:lasso montrer=0 titre="Qui reste ?"
**L'idée** : le même montant pour tous.
--- etape but="Le poids négatif" ---
Il monte vers zéro.
--- etape but="Le petit poids" ---
Il n'a pas de quoi payer.
--- etape but="Et ridge ?" ---
Divise au lieu d'enlever.
:::

:::carte ref=K18 kp=IA-301.C4:lasso titre="Deux colonnes sœurs"
Il en garde une. Pourquoi celle-là ?
:::

:::piege ref=K19 kp=IA-301.C4:lasso confiance=oui titre="« Les sept causes »"
La diapositive est déjà prête.
--- apres ---
Comment parler de cause, alors ? **Il faut un essai où l'on change une chose à la fois**, avec un groupe qui ne change rien.
:::

:::recap refs=P3,K14/1 kp=IA-301.C4:lasso titre="Lasso"
:::

## Lire les courbes {#S5}

:::exemple ref=K20/3 kp=IA-301.C4:courbes figure=creux pourquoi_apres=1 titre="Le bon cran"
Validation : 19, 14, 12, puis 17.
--- etape but="Le plus bas" ---
12, pour un frein de 1.
--- etape but="Le gain" ---
$19 - 12 = 7$. À gauche, le modèle est trop libre. À droite, trop freiné. On essaie des freins de dix en dix, car c'est l'ordre de grandeur qui compte.
:::

:::classer ref=K21 kp=IA-301.C4:courbes titre="Que lui donner ?"
Des exemples, de la souplesse, ou rien ?
:::

:::carte ref=K22 kp=IA-301.C4:courbes titre="Et entre les deux ?"
Trois essais, un creux.
:::

:::carte ref=K23 kp=IA-301.C4:courbes titre="Presque à égalité"
15 et 15,2. Lequel des deux choisir ?
:::

:::carte ref=K24 kp=IA-301.C4:courbes titre="Un frein caché"
Tu l'as déjà croisé, deux chapitres plus tôt.
:::

:::carte ref=K25 kp=IA-301.C4:courbes titre="Le bruit des marchés"
Un murmure, au milieu d'un stade.
:::

:::piege ref=K26 kp=IA-301.C4:courbes confiance=oui titre="« Sur le test »"
Un tout petit réglage. Qui le verra ?
--- apres ---
Et si l'on n'a pas assez d'exemples pour trois paquets ? **On fait tourner la validation** : c'est le chapitre suivant.
:::

:::recap refs=P4,K20/1 kp=IA-301.C4:courbes titre="Les courbes"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-301.C4:compromis titre="« Pour un débutant »"
Il teste ta façon d'expliquer.
--- apres ---
Enchaîne avec le remède : **« Au premier, je donne un meilleur viseur. Au second, je demande plus de calme. »**
:::

:::predire ref=K28 kp=IA-301.C4:ridge titre="« Pourquoi les punir ? »"
Il attend une raison, pas une recette.
--- apres ---
Un exemple suffit : **deux colonnes presque identiques, avec +4 000 et −3 990.** Un rien les déséquilibre.
:::

:::carte ref=K29 kp=IA-301.C4:lasso titre="« L'un ou l'autre ? »"
Aucun des deux n'est meilleur partout.
:::

:::carte ref=K30 kp=IA-301.C4:courbes titre="« Un pour cent, puis vingt »"
Le client n'est pas content. Tu respires.
:::

:::recap refs=K08/2,K14/2 kp=IA-301.C4:ridge titre="Avant de partir"
:::
