## Trois grammes de trop {#S1}

:::mission ref=K01 kp=PRO-204.C3:agir retour=S5 titre="La balance dit 503"
Le tournevis est dans ta poche. Le bouton de réglage est à portée de main.
--- apres ---
**Parfois, le bon geste est de ne rien toucher.** On règle quand la carte donne un signal, pas quand un nombre déplaît.
:::

:::predire ref=K02 kp=PRO-204.C3:lecture titre="Huit fois du même côté"
Aucune alarme n'a sonné. La ligne, elle, reste en haut.
--- apres ---
**Un point peut être sage, et la série étrange.** Une carte se lit des deux façons.
:::

## Ce qui varie toujours {#S2}

:::estompe ref=K03 kp=PRO-204.C3:variation montrer=0 titre="Cinq paquets"
**L'idée** : mesurer la variation ordinaire, puis juger un paquet.
--- etape but="Le centre" ---
La somme, partagée en cinq.
--- etape but="La variation" ---
Écarts au carré, moyenne, racine.
--- etape but="Un paquet de plus" ---
Combien de fois 2 g dans son écart ?
:::

:::exemple ref=K04/3 kp=PRO-204.C3:variation pourquoi_apres=1 titre="De 40 à 52"
Moyenne 40, écart-type 5. Un relevé à 52.
--- etape but="L'écart" ---
$52 - 40 = 12$.
--- etape but="En écarts-types" ---
$12 \div 5 = 2{,}4$.
:::

:::carte ref=K05 kp=PRO-204.C3:variation titre="Le trajet du matin"
Tu connais déjà cette idée. Tu l'utilises tous les jours.
:::

:::carte ref=K06 kp=PRO-204.C3:variation titre="Sans aucune raison"
Même une machine saine s'éloigne un peu, de temps en temps.
:::

:::piege ref=K07 kp=PRO-204.C3:variation confiance=oui titre="Aucun paquet pareil"
C'est vrai : la liste ne contient pas deux fois le même nombre.
--- apres ---
Pèse deux fois le même paquet : la balance aussi varie un peu. **La variation est la règle.** Ce qui compte, c'est sa taille habituelle.
:::

:::recap refs=P1,K04/1 kp=PRO-204.C3:variation titre="Compter en écarts-types"
:::

## Tracer les limites {#S3}

:::estompe ref=K08 kp=PRO-204.C3:limites montrer=0 titre="La première carte"
**L'idée** : une ligne au centre, deux limites autour.
--- etape but="En haut" ---
Trois écarts-types au-dessus.
--- etape but="En bas" ---
Trois écarts-types en dessous.
--- etape but="Un paquet" ---
Dedans, ou dehors ?
:::

:::exemple ref=K09/3 kp=PRO-204.C3:limites pourquoi_apres=1 titre="Moyenne 40, écart-type 3"
On cherche la limite basse.
--- etape but="Trois écarts-types" ---
$3 \times 3 = 9$.
--- etape but="La limite" ---
$40 - 9 = 31$.
:::

:::manipuler ref=K16 kp=PRO-204.C3:limites modele=fonction famille=affine m=3 p=500 niveau=512 x=1 x_min=0 x_max=8 x_pas=0.5 y_min=495 y_max=525 nom_x="écart-type (g)" nom_y="limite haute (g)" sans=formule,racines masquer=antecedent titre="Quand la machine varie plus"
Plus elle varie, plus la limite monte. Le trait, c'est le refus du client.
:::

:::carte ref=K10 kp=PRO-204.C3:limites titre="Une moyenne bouge moins"
Un très lourd et un très léger se compensent.
:::

:::carte ref=K11 kp=PRO-204.C3:limites titre="Une carte pour des défauts"
On peut suivre un poids. On peut aussi suivre un taux.
:::

:::classer ref=K12 kp=PRO-204.C3:limites titre="Qui a écrit ce nombre ?"
La machine, ou le client.
:::

:::piege ref=K13 kp=PRO-204.C3:limites confiance=oui titre="Les limites du client"
Deux nombres sont déjà écrits sur le plan. Pourquoi en chercher d'autres ?
--- apres ---
Imagine une machine qui passe de 500 à 504. Le client accepte encore. **Pourtant, quelque chose a changé, et cela peut continuer.** Seule une limite tirée de la machine te prévient à temps.
:::

:::recap refs=P2,K09/1 kp=PRO-204.C3:limites titre="La voix de la machine"
:::

## Lire la carte {#S4}

:::estompe ref=K14 kp=PRO-204.C3:lecture montrer=0 titre="Dix relevés"
**L'idée** : chercher ce qui sort, puis compter les côtés.
--- etape but="Le point dehors" ---
Compare chacun aux deux limites.
--- etape but="Les côtés" ---
Combien au-dessus du centre ?
--- etape but="Le geste" ---
Que perds-tu si tu attends demain ?
:::

:::exemple ref=K15/3 kp=PRO-204.C3:lecture pourquoi_apres=1 titre="Quatre de suite"
Quatre relevés de suite au-dessus de la moyenne.
--- etape but="Deux de suite" ---
La moitié de la moitié : 25 %.
--- etape but="Quatre de suite" ---
$0{,}5^4 = 0{,}0625$, soit 6,25 %. Cela arrive.
:::

:::carte ref=K17 kp=PRO-204.C3:lecture figure=derive titre="Tout est dans les limites"
Les deux traits du haut et du bas sont les limites. Lis de gauche à droite.
:::

:::carte ref=K18 kp=PRO-204.C3:lecture titre="Les alertes pour rien"
Même bien réglée, une alarme sonne parfois sans raison.
:::

:::piege ref=K19 kp=PRO-204.C3:lecture confiance=oui titre="Plus strict, donc mieux"
Cela sonne comme une bonne résolution.
--- apres ---
Une alarme de voiture qui hurle chaque nuit : qui descend encore voir ? **Trois écarts-types, c'est un compromis** entre rater un vrai problème et réveiller tout le monde pour rien.
:::

:::recap refs=P3,K15/1 kp=PRO-204.C3:lecture titre="Un point, puis la ligne"
:::

## Agir, ou ne pas toucher {#S5}

:::estompe ref=K20 kp=PRO-204.C3:agir montrer=0 titre="Hugo corrige"
**L'idée** : suivre le réglage et le hasard, l'un après l'autre.
--- etape but="Le réglage" ---
Il retire ce qu'il a vu en trop.
--- etape but="Le hasard suivant" ---
Il s'ajoute au nouveau réglage.
--- etape but="Sans Hugo" ---
Même hasard, réglage d'origine.
:::

:::exemple ref=K21/3 kp=PRO-204.C3:agir pourquoi_apres=1 titre="Deux hasards au lieu d'un"
Écart-type de départ : 10. On corrige après chaque relevé.
--- etape but="Les carrés" ---
$10^2 + 10^2 = 200$.
--- etape but="La racine" ---
$\sqrt{200} \approx 14{,}1$ : presque une fois et demie plus.
:::

:::carte ref=K22 kp=PRO-204.C3:agir titre="Le point est dehors"
L'horloge tourne. Les souvenirs s'effacent.
:::

:::carte ref=K23 kp=PRO-204.C3:agir titre="Entre deux relevés"
La carte ne voit que ce que tu mesures.
:::

:::carte ref=K24 kp=PRO-204.C3:agir titre="Un mois sans alerte"
Le chef d'équipe est fier. Le client, beaucoup moins.
:::

:::carte ref=K25 kp=PRO-204.C3:agir titre="Déplacer les limites"
C'est facile : deux traits à redessiner.
:::

:::piege ref=K26 kp=PRO-204.C3:agir confiance=oui titre="Douze contre dix"
La réunion est à 14 h. Les visages sont graves.
--- apres ---
Regarde les vingt-quatre derniers mois avant d'ouvrir la bouche. **Demander une cause à un hasard oblige les gens à en inventer une.** Le mois suivant, on agit sur une histoire.
:::

:::recap refs=P4,K21/2 kp=PRO-204.C3:agir titre="Un signal, puis un geste"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=PRO-204.C3:variation titre="« Moins 3 % cette semaine »"
On regarde si tu cours, ou si tu comptes.
--- apres ---
Une seule question change la réunion : **de combien cela bouge-t-il d'habitude ?**
:::

:::predire ref=K28 kp=PRO-204.C3:limites titre="« D'où sortent vos limites ? »"
Deux traits rouges sur un graphique. Quelqu'un les a mis là.
--- apres ---
Ajoute : **la tolérance du client est ailleurs, sur le plan.** Beaucoup de gens confondent les deux.
:::

:::carte ref=K29 kp=PRO-204.C3:lecture titre="« Vous levez la main quand ? »"
Pas trop souvent. Pas trop tard.
:::

:::carte ref=K30 kp=PRO-204.C3:agir titre="« Pourquoi attendre ? »"
Ne rien faire, cela se défend aussi.
:::

:::recap refs=K18/2,K23/2 kp=PRO-204.C3:agir titre="Avant de partir"
:::
