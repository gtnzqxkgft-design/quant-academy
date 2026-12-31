## Ce que lit un modèle {#S1}

:::mission ref=K01 kp=IA-503.C5:cout retour=S3 titre="La liste de mots"
Le web brut est sale. On le nettoie avant de le faire lire. Reste à savoir qui on jette.
--- apres ---
**Un filtre choisit aussi des voix.** La liste visait des pages choquantes. Elle a jeté des témoignages et des façons de parler. Le modèle, ensuite, n'en a presque rien lu.
:::

:::predire ref=K02 kp=IA-503.C5:filtres titre="Trois filtres de suite"
80 %, puis encore 80 %, puis encore 80 %.
--- apres ---
**Chaque filtre travaille sur ce que le précédent a laissé.** Les parts gardées se multiplient. Dix filtres de ce genre ne laisseraient qu'environ une page sur dix.
:::

## L'entonnoir {#S2}

:::exemple ref=K03/3 kp=IA-503.C5:filtres pourquoi_apres=1 titre="Compter à chaque étage"
1 000 pages. Les filtres gardent 70 %, puis 90 %.
--- etape but="Le premier étage" ---
$0{,}7 \times 1\,000 = 700$ pages.
--- etape but="Le second étage" ---
$0{,}9 \times 700 = 630$ pages. Le second filtre jette 70 pages, pas 100 : il n'a pas vu les autres.
:::

:::carte ref=K04 kp=IA-503.C5:filtres titre="Dix pour cent de quoi ?"
Le même filtre, jugé depuis le départ.
:::

:::estompe ref=K05 kp=IA-503.C5:filtres montrer=0 titre="Lequel d'abord ?"
**L'idée** : un filtre coûte selon ce qu'il lit, pas selon ce qu'il garde.
--- etape but="Le léger en premier" ---
Il lit tout. Le lourd lit ce qui reste.
--- etape but="Le lourd en premier" ---
Mêmes prix, autres nombres de pages.
--- etape but="Le corpus final" ---
Deux parts, un produit.
:::

:::carte ref=K06 kp=IA-503.C5:filtres titre="L'entonnoir, en code"
Une boucle, une ligne à trouver.
:::

:::piege ref=K07 kp=IA-503.C5:filtres confiance=oui titre="« 30 et 30 font 60 »"
Deux filtres, essayés chacun sur le corpus entier.
--- apres ---
Comment savoir, alors ? **Compte les pages jetées par les deux à la fois.** Un produit comme 0,7 × 0,7 n'est juste que si les deux filtres n'ont aucun lien.
:::

:::recap refs=P1,K03/1 kp=IA-503.C5:filtres titre="L'entonnoir"
:::

## Ce que la moyenne cache {#S3}

:::predire ref=K08 kp=IA-503.C5:cout titre="Neuf sur dix, vraiment ?"
Une belle moyenne, et un petit groupe.
--- apres ---
**Une moyenne est faite surtout par les gros groupes.** Un petit groupe peut perdre beaucoup sans la faire bouger. Il faut donc une ligne par groupe.
:::

:::exemple ref=K09/3 kp=IA-503.C5:cout pourquoi_apres=1 titre="La part d'un sujet"
400 textes sur le sujet, 280 après. En tout : 5 000, puis 4 500.
--- etape but="Le bon départ" ---
On compare ces textes à leur propre nombre d'avant : 400.
--- etape but="Les deux parts" ---
Le sujet : $280 / 400 = 70$ %. L'ensemble : $4\,500 / 5\,000 = 90$ %. Vingt points d'écart, que la moyenne ne montre pas.
:::

:::estompe ref=K10 kp=IA-503.C5:cout montrer=0 titre="Cinq fois plus souvent"
**L'idée** : sépare le groupe du reste, puis compare ce que chacun perd.
--- etape but="Le groupe" ---
Son propre pourcentage.
--- etape but="Les autres" ---
Le total gardé, moins le groupe.
--- etape but="La part jetée ailleurs" ---
Des textes jetés, sur leur nombre de départ.
--- etape but="La comparaison" ---
Un rapport de deux parts jetées.
:::

:::carte ref=K11 kp=IA-503.C5:cout titre="La plus basse"
Une seule valeur à surveiller, pour cent groupes.
:::

:::carte ref=K12 kp=IA-503.C5:cout titre="Sa place, après"
Le sujet rétrécit. Le corpus aussi, mais moins.
:::

:::piege ref=K13 kp=IA-503.C5:cout confiance=oui titre="« Seulement 2 % »"
La réunion touche à sa fin.
--- apres ---
Que faire, en pratique ? **Lis cent pages jetées, prises au hasard.** On relit souvent ce qu'un filtre garde. Ses erreurs sont dans l'autre tas.
:::

:::recap refs=P2,K09/1 kp=IA-503.C5:cout titre="Les groupes"
:::

## Presque la même page {#S4}

:::predire ref=K14 kp=IA-503.C5:doublons titre="Une phrase, 60 000 fois"
Le web se recopie beaucoup.
--- apres ---
**Une copie n'apprend rien de neuf, et elle s'imprime.** Sans les copies, il faut aussi moins d'étapes d'entraînement pour une qualité égale ou meilleure, selon la même étude.
:::

:::carte ref=K15 kp=IA-503.C5:doublons titre="Couper en morceaux"
Deux phrases qui finissent autrement.
:::

:::exemple ref=K16/3 kp=IA-503.C5:doublons pourquoi_apres=1 titre="Mesurer la ressemblance"
20 morceaux d'un côté, 16 de l'autre, 12 en commun.
--- etape but="Les morceaux différents" ---
$20 + 16 = 36$ compte les communs deux fois. On en retire 12 : il reste 24.
--- etape but="La ressemblance" ---
$12 / 24 = 0{,}5$. Elle vaut 0 sans rien de commun, et 1 pour deux pages faites des mêmes morceaux.
:::

:::carte ref=K17 kp=IA-503.C5:doublons lire=def-ressemblance titre="La ressemblance, en code"
Deux listes, une fraction.
:::

:::estompe ref=K18 kp=IA-503.C5:doublons montrer=0 titre="Trop de paires"
**L'idée** : le nombre de paires grandit comme le carré du nombre de pages.
--- etape but="Mille pages" ---
Chacune avec toutes les autres, sans compter deux fois.
--- etape but="Un million de pages" ---
Mille fois plus de pages. Et de paires ?
--- etape but="Le temps" ---
Des paires, divisées par une vitesse.
:::

:::carte ref=K19 kp=IA-503.C5:doublons lire=prop-signature titre="Un seul nombre par page"
Comparer deux signatures va plus vite que comparer deux pages.
:::

:::piege ref=K20 kp=IA-503.C5:doublons confiance=oui titre="« Plus aucune copie »"
Le programme a fini en une nuit. Il n'a gardé que des pages différentes.
--- apres ---
Quel seuil prendre ? **Il se choisit en lisant des paires.** Trop haut, des copies passent. Trop bas, on jette deux recettes qui se ressemblent.
:::

:::recap refs=P3,K16/1 kp=IA-503.C5:doublons titre="Les copies"
:::

## L'examen dans le livre {#S5}

:::predire ref=K21 kp=IA-503.C5:fuite titre="Déjà vu"
Le corrigé circulait sur un forum.
--- apres ---
**C'est une fuite du test.** En 2021, l'équipe qui a ouvert C4 y a trouvé des exemples venus de tests publics. La note mesure alors un mélange de savoir et de mémoire.
:::

:::manipuler ref=K22 kp=IA-503.C5:fuite modele=fonction famille=affine m=0.4 p=60 x=0 x_min=0 x_max=100 x_pas=5 y_min=0 y_max=100 niveau=70 nom_x="questions lues (%)" nom_y="note affichée (%)" sans=formule masquer=antecedent titre="La note qui monte seule"
Ajoute des questions déjà lues. Le modèle, lui, ne change pas.
--- apres ---
**Dix points de plus, sans aucun progrès.** À 100 % de fuite, tous les modèles auraient 100.
:::

:::exemple ref=K23/3 kp=IA-503.C5:fuite pourquoi_apres=1 titre="Deux paquets de questions"
500 questions, 100 déjà lues, 40 % de réussite sur les autres.
--- etape but="Les réussites" ---
100 de mémoire, et $0{,}4 \times 400 = 160$ trouvées.
--- etape but="La note affichée" ---
$260 / 500 = 52$ %. Douze points au-dessus de ce que le modèle sait faire sur du neuf.
:::

:::estompe ref=K24 kp=IA-503.C5:fuite montrer=0 titre="Retrouver la vraie note"
**L'idée** : retire les questions lues, en haut et en bas de la fraction.
--- etape but="Toutes les réussites" ---
Un pourcentage de mille.
--- etape but="Les réussites sur le neuf" ---
Sans les réponses de mémoire.
--- etape but="La note propre" ---
Sur les questions neuves seulement.
:::

:::carte ref=K25 kp=IA-503.C5:fuite titre="Chercher la fuite"
Deux listes, un compteur.
:::

:::piege ref=K26 kp=IA-503.C5:fuite confiance=oui titre="« Mot pour mot, rien »"
La recherche a duré trois jours. Elle est vide.
--- apres ---
Que chercher, alors ? **Des morceaux communs, puis un œil humain.** Une étude de 2022 a trouvé des textes d'entraînement dans plus de 4 % de certains jeux de validation courants.
:::

:::recap refs=P4,K23/1 kp=IA-503.C5:fuite titre="La fuite"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-503.C5:filtres titre="« Par où commences-tu ? »"
Elle te tend un feutre.
--- apres ---
Dis aussi pourquoi : **le filtre cher ne lira que ce que l'autre laisse.** Une phrase, un ordre, une raison.
:::

:::carte ref=K28 kp=IA-503.C5:cout titre="« Un seul filtre »"
Il y en a sept dans la chaîne.
:::

:::carte ref=K29 kp=IA-503.C5:doublons titre="« Tu en jettes un ? »"
Deux journaux, le même soir.
:::

:::carte ref=K30 kp=IA-503.C5:fuite titre="« Convaincs-moi »"
Il a déjà vu trois notes trop belles cette semaine.
:::

:::recap refs=K09/2,K23/2 kp=IA-503.C5:fuite titre="Avant de partir"
:::
