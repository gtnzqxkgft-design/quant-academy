## La lampe {#S1}

:::mission ref=K01 kp=IA-401.C6:verifier retour=S3 titre="La lampe"
Il fait nuit. Tu appuies. Rien.
--- apres ---
**On vérifie d'abord ce qui prend dix secondes.** Une perte de départ, vingt images regardées à l'œil, dix images récitées : trois gestes qui évitent la plupart des nuits perdues.
:::

:::predire ref=K02 kp=IA-401.C6:courbes titre="La même note"
Le professeur hésite : même conseil pour les deux ?
--- apres ---
**Un résultat ne dit rien sans un second.** On compare toujours ce qui a été appris et ce qui est neuf. C'est de là que part tout diagnostic.
:::

## Lire les courbes {#S2}

:::exemple ref=K03/3 kp=IA-401.C6:courbes pourquoi_apres=1 titre="Deux chiffres, un écart"
1 % d'erreurs sur l'appris, 30 % sur le neuf.
--- etape but="L'écart" ---
$30 - 1 = 29$ points.
--- etape but="Ce qu'il dit" ---
Le réseau réussit presque tout ce qu'il a vu, et rate près d'un tiers du reste. Il a récité. Avec 20 % et 22 %, l'écart serait de 2 points : le mal serait ailleurs.
:::

:::carte ref=K04 kp=IA-401.C6:courbes titre="Et par rapport à nous ?"
Un but se fixe avant de juger.
:::

:::classer ref=K05 kp=IA-401.C6:courbes figure=trois titre="Trois dessins"
De gauche à droite, le temps passe.
:::

:::carte ref=K06 kp=IA-401.C6:courbes titre="Le médecin en cinq lignes"
Deux questions, posées dans le bon ordre.
:::

:::carte ref=K07 kp=IA-401.C6:courbes titre="Une pente trop sage"
Trois heures de calcul. Elle descend toujours.
:::

:::carte ref=K09 kp=IA-401.C6:courbes titre="L'histoire d'une récitation"
Elle commence bien.
:::

:::piege ref=K08 kp=IA-401.C6:courbes confiance=oui titre="« C'est impossible »"
Le collègue cherche déjà l'erreur dans le code.
--- apres ---
Comment vérifier ? **Remesure la perte sur l'appris avec l'abandon coupé.** Si elle repasse sous l'autre, tout va bien. Sinon, regarde si les images neuves ne seraient pas plus faciles, ou déjà vues.
:::

:::recap refs=P1,K03/1 kp=IA-401.C6:courbes titre="Les courbes"
:::

## Vérifier avant d'entraîner {#S3}

:::exemple ref=K10/3 kp=IA-401.C6:verifier pourquoi_apres=1 titre="La perte de départ"
Six catégories, c'est 3 × 2. On donne ln 3 = 1,1 et ln 2 = 0,69.
--- etape but="Un produit devient une somme" ---
$1{,}1 + 0{,}69 = 1{,}79$.
--- etape but="À quoi cela sert" ---
Avant le premier pas, la perte doit valoir environ 1,79. Beaucoup plus : il est sûr de lui sans raison. Beaucoup moins : il connaît déjà les réponses, et c'est suspect.
:::

:::carte ref=K11 kp=IA-401.C6:verifier titre="La bonne taille"
Une couche attend un nombre précis d'entrées.
:::

:::carte ref=K13 kp=IA-401.C6:verifier titre="8,2 au lieu de 2,3"
L'entraînement n'a pas encore commencé.
:::

:::estompe ref=K12 kp=IA-401.C6:verifier montrer=2 titre="La chasse aux fuites"
**L'idée** : deux listes de numéros, et ce qu'elles ont en commun.
--- etape but="Deux ensembles" ---
On retire les répétitions de chaque liste.
--- etape but="Ranger" ---
Le résultat est trié, pour se lire facilement.
--- etape but="En commun" ---
Comment garder seulement ce qui est des deux côtés ?
:::

:::carte ref=K14 kp=IA-401.C6:verifier titre="Du plus court au plus long"
Chaque étape doit réussir avant la suivante.
:::

:::piege ref=K15 kp=IA-401.C6:verifier confiance=oui titre="« Il lui faut plus de données »"
Dix images. Dix réponses. Il en rate quatre.
--- apres ---
Où chercher ? **Les étiquettes mélangées, une perte mal écrite, des pentes jamais remises à zéro.** Trois erreurs classiques, invisibles sur la courbe d'un gros entraînement.
:::

:::recap refs=P2,K11/2 kp=IA-401.C6:verifier titre="Les vérifications"
:::

## Choisir le bon remède {#S4}

:::exemple ref=K16/3 kp=IA-401.C6:soigner pourquoi_apres=1 titre="Le remède a-t-il agi ?"
Avant : 0 % et 25 %. Après : 6 % et 20 %.
--- etape but="Les deux écarts" ---
25 points avant, 14 après.
--- etape but="Le bilan" ---
L'écart a baissé de 11 points. Il apprend un peu moins bien, et il se trompe moins sur le neuf : 20 % au lieu de 25 %. C'est ce second chiffre qui compte à la fin.
:::

:::classer ref=K18 kp=IA-401.C6:soigner titre="Trois patients"
Un seul des trois va bien.
:::

:::estompe ref=K17 kp=IA-401.C6:soigner montrer=2 titre="S'arrêter à temps"
**L'idée** : retenir le meilleur passage, et compter depuis.
--- etape but="Le meilleur" ---
Quand la perte est plus basse, on retient ce passage.
--- etape but="Compter" ---
On compare le passage actuel au meilleur.
--- etape but="S'arrêter" ---
Quelle condition dit que l'on a assez attendu ?
:::

:::carte ref=K20 kp=IA-401.C6:soigner titre="Lequel garder ?"
Quatre passages, un seul réseau à livrer.
:::

:::piege ref=K21 kp=IA-401.C6:soigner confiance=oui titre="« Zéro partout »"
L'écran affiche 0,000. L'équipe sort les verres.
--- apres ---
Un grand réseau peut-il réciter et comprendre à la fois ? **Oui, cela arrive souvent.** C'est pour cela que l'on juge sur le neuf, jamais sur la perte apprise.
:::

:::recap refs=P3,K16/1 kp=IA-401.C6:soigner titre="Les remèdes"
:::

## Chercher les réglages {#S5}

:::exemple ref=K23/3 kp=IA-401.C6:chercher pourquoi_apres=1 titre="Le prix d'une recherche"
4 pas, 4 tailles, 3 graines, 5 minutes chacun.
--- etape but="Les entraînements" ---
$4 \times 4 \times 3 = 48$.
--- etape but="Les heures" ---
$48 \times 5 / 60 = 4$ heures. On compte avant de lancer. Un réglage de plus à trois valeurs, et il en faudrait douze.
:::

:::manipuler modele=fonction famille=affine ref=K19 kp=IA-401.C6:chercher titre="Une nuit d'essais" m=0.4 p=2 x=5 x_min=0 x_max=40 x_pas=1 y_min=0 y_max=18 nom_x="nombre d'essais" nom_y="heures" niveau=12 sans=formule,racines masquer=antecedent
Ajoute des essais. Quand la nuit est-elle pleine ?
--- apres ---
**Un budget fixe oblige à choisir.** On commence par le pas, le réglage qui change le plus de choses. Les autres attendront.
:::

:::carte ref=K25 kp=IA-401.C6:chercher titre="Par où commencer ?"
Entre 0,1 et 0,0001, il y a beaucoup de place.
:::

:::carte ref=K24 kp=IA-401.C6:chercher titre="Quatre idées"
Il est vendredi. Tout le monde veut essayer la sienne.
:::

:::classer ref=K22 kp=IA-401.C6:chercher titre="A ou B ?"
Cinq graines : cinq tirages différents des poids de départ.
:::

:::piege ref=K26 kp=IA-401.C6:chercher confiance=oui titre="« J'annonce 94 % »"
Deux cents essais, un tableau trié. Le premier brille.
--- apres ---
Et si le test donne 91 % ? **On annonce 91 %.** L'écart n'est pas une honte : c'est ce que coûte un choix fait sur les mêmes images.
:::

:::recap refs=P4,K23/1 kp=IA-401.C6:chercher titre="La recherche"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-401.C6:courbes titre="« 70 %. Et ensuite ? »"
Il ne donne aucun autre chiffre. À toi de demander.
--- apres ---
Garde cette phrase : **« Avant de proposer un remède, je veux savoir s'il échoue sur ce qu'il a appris. »** Elle montre que tu diagnostiques avant de soigner.
:::

:::predire ref=K28 kp=IA-401.C6:verifier titre="« Trois jours de calcul »"
Trois jours de machine coûtent cher.
--- apres ---
Ajoute une ligne de prudence : **« Je sauvegarde à chaque passage, pour pouvoir reprendre si la machine s'arrête. »**
:::

:::carte ref=K29 kp=IA-401.C6:soigner titre="« Deux remèdes »"
L'ordre compte autant que les noms.
:::

:::carte ref=K30 kp=IA-401.C6:chercher titre="« Vous le croyez ? »"
Il attend une question, pas un avis.
:::

:::recap refs=K04/2,K10/2 kp=IA-401.C6:courbes titre="Avant de partir"
:::
