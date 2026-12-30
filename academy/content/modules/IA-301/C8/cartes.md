## La lampe de l'escalier {#S1}

:::mission ref=K01 kp=IA-301.C8:avant retour=S2 titre="La lampe de l'escalier"
Deux boutons, une lampe. Un enfant de six ans sait s'en servir.
--- apres ---
**Un seul juge ne suffit pas.** Avec deux juges intermédiaires, l'un qui repère « au moins un », l'autre « les deux », tout devient simple. Voilà la **couche cachée** d'un réseau de neurones.
:::

:::predire ref=K02 kp=IA-301.C8:arriere titre="La soupe trop salée"
Une erreur, trois responsables. Mais pas à parts égales.
--- apres ---
**On remonte de l'erreur vers chaque responsable, selon sa part.** Un réseau fait la même chose avec un million de poids, à chaque pas.
:::

## De l'entrée à la sortie {#S2}

:::exemple ref=K03/3 kp=IA-301.C8:avant figure=reseau pourquoi_apres=1 titre="Un seul neurone"
Poids (2 ; 1), entrées (3 ; 2), biais −3.
--- etape but="La somme pondérée" ---
$2 \times 3 + 1 \times 2 = 8$.
--- etape but="Le biais, puis la coupure" ---
$8 - 3 = 5$. C'est positif : le neurone laisse passer 5. Un résultat négatif aurait donné 0. Sur le dessin, chaque rond de la colonne du milieu fait ce calcul, avec ses propres poids.
:::

:::manipuler modele=fonction famille=affine ref=K04 kp=IA-301.C8:avant titre="Quand s'allume-t-il ?" m=2 p=-3 x=0 x_min=-1 x_max=4 x_pas=0.25 y_min=-5 y_max=5 nom_x="entrée" nom_y="avant la coupure" nom_zero="il s'allume" sans=formule masquer=racines
Augmente l'entrée, doucement. À quel moment le neurone passe-t-il au-dessus de zéro ?
--- apres ---
**Le biais règle le moment où un neurone s'allume.** Les poids règlent la vitesse à laquelle il monte ensuite.
:::

:::estompe ref=K05 kp=IA-301.C8:avant montrer=0 titre="Tout un réseau, à la main"
**L'idée** : couche par couche, de gauche à droite.
--- etape but="Le premier neurone" ---
Somme, puis coupure.
--- etape but="Le second" ---
Attention au signe avant la coupure.
--- etape but="La sortie" ---
Elle ne voit que les neurones cachés.
:::

:::carte ref=K06 kp=IA-301.C8:avant lire=def-reseau titre="Une couche en une ligne"
Une matrice fait le travail de tous les neurones à la fois.
:::

:::piege ref=K07 kp=IA-301.C8:avant confiance=oui titre="« Dix couches à la place »"
La coupure a l'air d'un détail. Un petit zéro, de temps en temps.
--- apres ---
Existe-t-il d'autres formes que la coupure ? **Oui, plusieurs, et toutes ont un point commun : ce ne sont pas des droites.** C'est le pli qui donne sa force au réseau.
:::

:::recap refs=P1,K03/1 kp=IA-301.C8:avant titre="Vers l'avant"
:::

## Remonter l'erreur {#S3}

:::exemple ref=K08/3 kp=IA-301.C8:arriere figure=chaine pourquoi_apres=1 titre="Deux pentes à la suite"
s = 4 × w, avec w = 1. On voulait 1.
--- etape but="La pente à la sortie" ---
s vaut 4 : $2 \times (4 - 1) = 6$.
--- etape but="Un cran plus tôt" ---
$6 \times 4 = 24$. Si w bouge un peu, s bouge quatre fois plus, et la perte six fois plus que s. Les pentes se multiplient le long du chemin.
:::

:::classer ref=K09 kp=IA-301.C8:arriere titre="À qui la faute ?"
Un éteint, un bruyant, un discret.
:::

:::carte ref=K10 kp=IA-301.C8:arriere titre="Trois facteurs"
La sortie, le poids, l'entrée.
:::

:::carte ref=K11 kp=IA-301.C8:arriere titre="Aller, puis retour"
Cinq gestes, répétés des milliers de fois.
:::

:::carte ref=K12 kp=IA-301.C8:arriere titre="La rétropropagation en cinq lignes"
Pense au neurone éteint.
:::

:::piege ref=K13 kp=IA-301.C8:arriere confiance=oui titre="« Toujours nulle »"
Il ne bouge plus. Est-il arrivé, ou en panne ?
--- apres ---
Comment en éviter ? **Des poids de départ petits, et un pas raisonnable.** Un pas trop grand peut éteindre un neurone pour toujours.
:::

:::recap refs=P2,K10/2 kp=IA-301.C8:arriere titre="Vers l'arrière"
:::

## Entraîner le réseau {#S4}

:::exemple ref=K14/3 kp=IA-301.C8:apprendre pourquoi_apres=1 titre="Compter les pas"
5 000 exemples, paquets de 250, quatre lectures.
--- etape but="Une lecture" ---
$5000 / 250 = 20$ paquets, donc 20 pas.
--- etape but="Quatre lectures" ---
$20 \times 4 = 80$ pas. Une lecture complète du fichier s'appelle une **époque**. On mélange les exemples avant chacune.
:::

:::carte ref=K15 kp=IA-301.C8:apprendre titre="Tous pareils au départ"
Une belle égalité. Que devient-elle ?
:::

:::estompe ref=K16 kp=IA-301.C8:apprendre montrer=2 titre="Vérifier une pente"
**L'idée** : bouger un peu, et regarder ce qui change.
--- etape but="Un peu à droite" ---
On lit la perte.
--- etape but="Un peu à gauche" ---
On la lit encore.
--- etape but="La pente" ---
La différence, divisée par le chemin.
:::

:::classer ref=K17 kp=IA-301.C8:apprendre titre="Que dit la perte ?"
Elle saute, elle traîne, ou elle ment.
:::

:::carte ref=K18 kp=IA-301.C8:apprendre titre="Par petits paquets"
Un million d'exemples. Faut-il tout lire avant de bouger ?
:::

:::piege ref=K19 kp=IA-301.C8:apprendre confiance=oui titre="« On continue ! »"
La courbe descend, tout le monde est content.
--- apres ---
Faut-il arrêter à la première remontée ? **Non : la courbe tremble.** On attend quelques lectures sans progrès, puis on revient aux meilleurs poids.
:::

:::recap refs=P3,K14/1 kp=IA-301.C8:apprendre titre="L'entraînement"
:::

## Régler et juger {#S5}

:::exemple ref=K20/3 kp=IA-301.C8:juger pourquoi_apres=1 titre="Combien de nombres ?"
20 entrées, 10 neurones cachés, une sortie.
--- etape but="La couche cachée" ---
$20 \times 10 + 10 = 210$.
--- etape but="La sortie" ---
$10 + 1 = 11$, donc 221 en tout. Presque tous les nombres sont dans la première matrice. C'est elle que l'on réduit quand le réseau récite.
:::

:::carte ref=K21 kp=IA-301.C8:juger titre="Les tailles"
L'erreur la plus fréquente, quand on écrit un réseau.
:::

:::carte ref=K22 kp=IA-301.C8:juger titre="N'importe quelle courbe"
Le théorème est vrai. Et alors ?
:::

:::carte ref=K23 kp=IA-301.C8:juger titre="Huit cents lignes"
Ton chef a dit « réseau de neurones ».
:::

:::carte ref=K24 kp=IA-301.C8:juger titre="Des images"
Un pixel seul ne veut rien dire.
:::

:::carte ref=K25 kp=IA-301.C8:juger titre="Lundi, mardi"
Rien n'a changé. Sauf le résultat.
:::

:::piege ref=K26 kp=IA-301.C8:juger confiance=oui titre="« Il va réciter »"
Deux cents poids par exemple. Le calcul fait peur.
--- apres ---
Que surveiller, alors ? **L'écart entre les deux courbes, à chaque époque.** Il te dit la vérité bien mieux qu'un compte de poids.
:::

:::recap refs=P4,K20/1 kp=IA-301.C8:juger titre="La taille"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-301.C8:avant titre="« Un neurone ? »"
On attend un calcul, pas une image du cerveau.
--- apres ---
Enchaîne : **« Une couche en contient plusieurs. Ensemble, ils plient la frontière. »**
:::

:::predire ref=K28 kp=IA-301.C8:arriere titre="« En une phrase ? »"
D'où l'on part, ce que l'on fait, à quoi cela sert.
--- apres ---
Ajoute la raison de son succès : **« Un seul aller-retour donne toutes les pentes à la fois. »**
:::

:::carte ref=K29 kp=IA-301.C8:apprendre titre="« Il n'apprend rien »"
La question préférée de ceux qui en ont construit un.
:::

:::carte ref=K30 kp=IA-301.C8:juger titre="« Plutôt qu'une forêt ? »"
La réponse dépend de ce qu'il y a dans le fichier.
:::

:::recap refs=K10/3,K14/2 kp=IA-301.C8:arriere titre="Avant de partir"
:::
