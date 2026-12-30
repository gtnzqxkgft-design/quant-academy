## Une idée, ou cinq cents {#S1}

:::mission ref=K01 kp=QUANT-407.C2:famille retour=S2 titre="Une idée, ou cinq cents"
Deux analystes, deux résultats, un seul budget.
--- apres ---
**Une p-valeur se lit avec le nombre d'essais.** On protège toute la liste quand une erreur coûte cher. On accepte quelques faux quand on cherche des pistes.
:::

:::predire ref=K02 kp=QUANT-407.C2:decouvertes titre="Trois sûrs, ou soixante"
Deux listes sur ton bureau, et une semaine devant toi.
--- apres ---
**Se tromper un peu peut rapporter beaucoup.** Tout dépend du prix d'une erreur, et de celui d'un oubli.
:::

## Le risque d'une liste {#S2}

:::exemple ref=K03/3 kp=QUANT-407.C2:famille pourquoi_apres=1 titre="0,02 %, sur 150 essais"
La meilleure p-valeur vaut 0,02 %. Il y a eu 150 essais.
--- etape but="Multiplier" ---
$0{,}02 \times 150 = 3$ %.
--- etape but="Comparer" ---
3 % est sous 5 % : l'idée survit. Avec 300 essais, la même p-valeur aurait donné 6 %, et l'idée serait tombée.
:::

:::carte ref=K04 kp=QUANT-407.C2:famille titre="Une promesse précise"
La phrase est courte. Chaque mot compte.
:::

:::carte ref=K05 kp=QUANT-407.C2:famille titre="La correction, en Python"
Une condition à écrire. Elle est très sévère.
:::

:::carte ref=K08 kp=QUANT-407.C2:famille titre="Toute l'équipe a cherché"
Tu n'as fait que douze essais. Promis.
:::

:::carte ref=K06 kp=QUANT-407.C2:famille titre="Le prix en années"
Chaque essai de plus demande une preuve plus forte.
:::

:::piege ref=K07 kp=QUANT-407.C2:famille confiance=oui titre="« C'est injuste ! »"
Cent courbes, et l'on dirait une seule ligne épaisse.
--- apres ---
Comment compter, alors ? **On cherche le nombre d'essais vraiment différents**, ou l'on simule. Le prochain chapitre le fait pour le ratio de Sharpe.
:::

:::recap refs=P1,K03/1 kp=QUANT-407.C2:famille titre="La famille"
:::

## Descendre la liste {#S3}

:::exemple ref=K09/3 kp=QUANT-407.C2:holm pourquoi_apres=1 titre="Le cinquième sur huit"
Huit p-valeurs rangées, un risque de famille de 10 %. Les quatre premières sont acceptées.
--- etape but="Ce qui reste" ---
$8 - 5 + 1 = 4$ idées à juger, celle-ci comprise.
--- etape but="Le seuil" ---
$10 / 4 = 2{,}5$ %. Bonferroni demanderait encore 1,25 %.
:::

:::carte ref=K13 kp=QUANT-407.C2:holm titre="Cinq gestes"
La méthode tient sur une carte de visite.
:::

:::carte ref=K10 kp=QUANT-407.C2:holm titre="Pourquoi a-t-on le droit ?"
Le risque est le même. Le seuil, lui, monte.
:::

:::estompe ref=K12 kp=QUANT-407.C2:holm montrer=0 titre="Cinq p-valeurs"
**L'idée** : à chaque idée acceptée, on partage le risque entre moins de monde.
--- etape but="La première" ---
Cinq idées à juger.
--- etape but="La deuxième" ---
Il en reste une de moins.
--- etape but="L'arrêt" ---
Où tombe le premier échec ?
:::

:::carte ref=K11 kp=QUANT-407.C2:holm titre="Holm, en Python"
Une boucle qui sait s'arrêter.
:::

:::piege ref=K14 kp=QUANT-407.C2:holm confiance=oui titre="« Holm ne sert à rien »"
Il a comparé les deux listes. Elles sont identiques.
--- apres ---
Alors pourquoi parle-t-on encore de Bonferroni ? **Parce qu'il se calcule de tête.** Garde-le pour une réunion, et Holm pour le rapport.
:::

:::recap refs=P2,K09/1 kp=QUANT-407.C2:holm titre="Holm"
:::

## Accepter quelques erreurs {#S4}

:::exemple ref=K15/3 kp=QUANT-407.C2:decouvertes pourquoi_apres=1 titre="Le sixième sur quarante"
Quarante signaux. On accepte 20 % de fausses découvertes.
--- etape but="La part du rang" ---
$6 / 40 = 0{,}15$.
--- etape but="Le seuil" ---
$0{,}15 \times 20 = 3$ %. Avec Bonferroni et le même nombre, ce serait 0,5 %, à tous les rangs.
:::

:::carte ref=K16 kp=QUANT-407.C2:decouvertes titre="Une autre promesse"
Un seul mot change, et tout le sens avec lui.
:::

:::manipuler modele=fonction famille=affine ref=K18 kp=QUANT-407.C2:decouvertes m=0.2 p=0 x=0 x_min=0 x_max=50 x_pas=5 y_min=0 y_max=10 niveau=3 nom_x="rang du signal" nom_y="seuil, en %" sans=formule,racines masquer=antecedent titre="Un seuil qui monte"
Avance dans la liste. Quand le seuil atteint-il 3 % ?
--- apres ---
**Plus la liste est riche, plus on fait confiance aux suivants.** Si beaucoup de signaux sont très forts, il y a sans doute quelque chose à trouver.
:::

:::carte ref=K19 kp=QUANT-407.C2:decouvertes figure=rangs titre="Huit croix et une droite"
La ligne en pointillés est celle de Bonferroni.
:::

:::carte ref=K17 kp=QUANT-407.C2:decouvertes titre="Le dernier qui passe"
Ici, un échec n'arrête personne.
:::

:::piege ref=K20 kp=QUANT-407.C2:decouvertes confiance=oui titre="« 90 % de chances, chacun »"
Trente signaux, et la même confiance pour tous.
--- apres ---
Que montrer à la place ? **La liste rangée, avec la p-valeur de chacun.** Puis propose de vérifier d'abord les dix derniers : c'est là que se cachent les faux.
:::

:::recap refs=P3,K15/1 kp=QUANT-407.C2:decouvertes titre="Les fausses découvertes"
:::

## La bonne question {#S5}

:::exemple ref=K21/3 kp=QUANT-407.C2:choisir pourquoi_apres=1 titre="Cinquante signaux, 20 %"
Une liste de 50 signaux, avec un taux de fausses découvertes de 20 %.
--- etape but="Les faux attendus" ---
$50 \times 20 / 100 = 10$.
--- etape but="Le coût" ---
Dix vérifications pour rien, et quarante vraies pistes. À une heure par vérification, c'est une bonne affaire. À un million, non.
:::

:::classer ref=K22 kp=QUANT-407.C2:choisir titre="Quelle correction ?"
Pense au prix d'une erreur.
:::

:::estompe ref=K23 kp=QUANT-407.C2:choisir montrer=0 titre="Sans rien corriger"
**L'idée** : on compte les vrais et les faux qui passent, puis on compare.
--- etape but="Les vrais" ---
Une part des cent.
--- etape but="Les faux" ---
Une part de tous les autres.
--- etape but="La part" ---
Les faux, sur tout ce que l'on garde.
:::

:::carte ref=K24 kp=QUANT-407.C2:choisir titre="Un second regard"
Les nouvelles années n'ont vu aucun de tes essais.
:::

:::carte ref=K25 kp=QUANT-407.C2:choisir titre="Douze sur trente"
Le téléphone sonne : les résultats sont arrivés.
:::

:::piege ref=K26 kp=QUANT-407.C2:choisir confiance=oui titre="« Je corrige par trois »"
Trois calculs, pas un de plus. Il peut le prouver.
--- apres ---
Comment éviter ce piège ? **Écris tes idées avant d'ouvrir les graphiques.** Tu peux aussi regarder librement la première moitié des données, et ne tester que sur la seconde.
:::

:::recap refs=P4,K21/1 kp=QUANT-407.C2:choisir titre="Le choix"
:::

## Comme un quant {#S6}

:::predire ref=K27 kp=QUANT-407.C2:famille titre="« 1 %, c'est bon ? »"
Une question en forme de cadeau. Méfie-toi.
--- apres ---
Prends l'habitude de dire **le nombre d'essais dans la même phrase que la p-valeur**. Un recruteur qui connaît le métier attend exactement cela.
:::

:::predire ref=K30 kp=QUANT-407.C2:choisir titre="« Laquelle ? »"
Deux noms de méthodes, et un silence.
--- apres ---
Ajoute toujours **ta règle de décision** : que coûte une erreur, que coûte un oubli ? Elle te servira bien au-delà des statistiques.
:::

:::carte ref=K28 kp=QUANT-407.C2:holm titre="« Combien en gardez-vous ? »"
De tête, ou sur un coin de feuille.
:::

:::carte ref=K29 kp=QUANT-407.C2:decouvertes titre="« Qu'est-ce que j'en fais ? »"
Le gérant a la liste en main, et le téléphone dans l'autre.
:::

:::recap refs=K03/2,K15/2 kp=QUANT-407.C2:famille titre="Avant de partir"
:::
