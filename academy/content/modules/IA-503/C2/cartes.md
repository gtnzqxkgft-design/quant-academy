## La mémoire déborde {#S1}

:::mission ref=K01 kp=IA-503.C2:partager retour=S5 titre="La mémoire déborde"
Un client colle un très long contrat dans la conversation. L'assistant s'arrête au milieu.
--- apres ---
**Avant de changer une pièce, demande ce qui grossit.** Les clés et les valeurs des jetons déjà lus restent en mémoire : c'est le cache. Partager une clé et une valeur entre plusieurs têtes de requêtes réduit cette croissance. On accepte en échange une description moins riche de chaque mot, et on mesure la perte.
:::

:::predire ref=K02 kp=IA-503.C2:tourner titre="Qui suit qui ?"
Les mêmes mots, dans un autre ordre.
--- apres ---
**Il faut écrire le rang quelque part.** On peut l'ajouter au vecteur du mot. On peut aussi faire tourner la requête et la clé, d'un angle qui grandit avec le rang.
:::

## Diviser par l'échelle {#S2}

:::predire ref=K04 kp=IA-503.C2:normaliser titre="Dix fois trop grand"
Une couche s'emballe. La suivante attend des nombres raisonnables.
--- apres ---
**Normaliser, c'est retirer la taille et garder la direction.** Le modèle multiplie ensuite chaque coordonnée par un gain qu'il apprend, pour choisir lui-même la taille utile.
:::

:::exemple ref=K03/3 kp=IA-503.C2:normaliser pourquoi_apres=1 titre="La taille moyenne d'un vecteur"
Le vecteur (7 ; 23).
--- etape but="Les carrés, puis leur moyenne" ---
$49 + 529 = 578$, et $578 / 2 = 289$.
--- etape but="La racine" ---
$\sqrt{289} = 17$. Sans les carrés, un vecteur comme ($-5$ ; 5) aurait une taille nulle : les signes s'annuleraient.
:::

:::carte ref=K05 kp=IA-503.C2:normaliser lire=def-echelle titre="La normalisation, en code"
Trois lignes de calcul. Il en manque un morceau.
:::

:::estompe ref=K06 kp=IA-503.C2:normaliser montrer=0 titre="Le cas qui gêne"
**L'idée** : comparer deux normalisations sur le même vecteur.
--- etape but="L'écart type" ---
La distance de chaque nombre à la moyenne.
--- etape but="L'ancienne" ---
On retire 100, puis on divise.
--- etape but="La nouvelle" ---
On divise, sans rien retirer.
--- etape but="La cause" ---
Qu'est-ce qui est resté ?
:::

:::carte ref=K08 kp=IA-503.C2:normaliser titre="Trois zéros"
Un vecteur vide traverse le modèle.
:::

:::piege ref=K07 kp=IA-503.C2:normaliser confiance=oui titre="« Il faut garder l'ancienne »"
Le calcul est juste. Et la conclusion ?
--- apres ---
Quelle expérience trancherait ? **Deux modèles de même taille, entraînés sur les mêmes données, avec une seule pièce différente.** Et plusieurs départs, pour connaître le bruit.
:::

:::recap refs=P1,K03/1 kp=IA-503.C2:normaliser titre="L'échelle"
:::

## Tourner selon le rang {#S3}

:::predire ref=K13 kp=IA-503.C2:tourner titre="Une aiguille par mot"
Au premier mot, elle pointe vers la droite. Elle avance à chaque mot.
--- apres ---
**Une seule aiguille confond des écarts éloignés.** On découpe donc le vecteur en paires de coordonnées. La première tourne vite. Ensuite, d'une paire à la suivante, la vitesse est divisée par un même nombre. Les paires rapides séparent les mots voisins, les lentes séparent les mots éloignés.
:::

:::exemple ref=K09/3 kp=IA-503.C2:tourner pourquoi_apres=1 titre="Tourner un vecteur"
Le vecteur (20 ; 5), un cosinus de 0,8, un sinus de 0,6.
--- etape but="La première coordonnée" ---
$20 \times 0{,}8 - 5 \times 0{,}6 = 16 - 3 = 13$.
--- etape but="La seconde, et le contrôle" ---
$20 \times 0{,}6 + 5 \times 0{,}8 = 16$. La somme des carrés valait 425. Elle vaut $169 + 256 = 425$ : la longueur n'a pas bougé.
:::

:::carte ref=K11 kp=IA-503.C2:tourner titre="La rotation, en code"
Python compte les angles en radians. La conversion est déjà écrite.
:::

:::estompe ref=K10 kp=IA-503.C2:tourner montrer=0 titre="Seul l'écart compte"
**L'idée** : suivre les angles, puis regarder ce qui s'annule.
--- etape but="La requête tourne" ---
Son angle de départ, plus celui de son rang.
--- etape but="L'angle entre les deux" ---
La clé a tourné aussi.
--- etape but="Le score" ---
Deux longueurs et un cosinus.
--- etape but="Le décalage" ---
Les deux rangs augmentent d'autant.
:::

:::carte ref=K12 kp=IA-503.C2:tourner lire=prop-ecart titre="Où placer la rotation ?"
Six gestes, une seule attention.
:::

:::piege ref=K14 kp=IA-503.C2:tourner confiance=oui titre="« Dix fois plus long »"
La démonstration est au tableau. Quelqu'un en tire une promesse.
--- apres ---
Comment le vérifier ? **Cache une information au début d'un texte, et pose la question à la fin.** Allonge ensuite le texte, et note à quelle longueur les réponses se dégradent.
:::

:::recap refs=P2,K09/1 kp=IA-503.C2:tourner titre="La rotation"
:::

## Une porte dans le bloc dense {#S4}

:::predire ref=K18 kp=IA-503.C2:porte titre="Deux calculs pour un mot"
Le même mot entre dans deux petites machines.
--- apres ---
**Une porte est un nombre calculé qui en multiplie un autre.** L'ancienne activation, ReLU, garde les nombres positifs et met les négatifs à zéro. Avec une porte, un second calcul, appris lui aussi, décide de ce qui passe.
:::

:::exemple ref=K15/3 kp=IA-503.C2:porte pourquoi_apres=1 titre="Contenu et portes"
Contenu (3 ; 20), portes (0 ; 0,1).
--- etape but="Coordonnée par coordonnée" ---
$3 \times 0 = 0$, et $20 \times 0{,}1 = 2$.
--- etape but="La somme" ---
$0 + 2 = 2$. La première porte est fermée : le 3 a disparu. La seconde n'a laissé passer qu'un dixième du 20.
:::

:::carte ref=K17 kp=IA-503.C2:porte lire=def-porte titre="La porte, en code"
Les trois premiers calculs sont faits. Il manque la rencontre.
:::

:::estompe ref=K16 kp=IA-503.C2:porte montrer=0 titre="Le prix d'une porte"
**L'idée** : payer le même nombre de poids, avant et après.
--- etape but="Le bloc classique" ---
On élargit, puis on revient.
--- etape but="Avec la porte" ---
Une matrice de plus.
--- etape but="À poids égaux" ---
L'inconnue est la largeur cachée.
--- etape but="En lettres" ---
La même égalité, pour toute largeur.
:::

:::classer ref=K20 kp=IA-503.C2:porte titre="Trois annonces"
La même phrase, trois façons de l'obtenir.
:::

:::piege ref=K19 kp=IA-503.C2:porte confiance=oui titre="Un gain sans explication"
Dans l'article, l'auteur plaisante : il crédite la bienveillance divine.
--- apres ---
Que gagne-t-on à l'avouer ? **Le lecteur sait ce qui est mesuré et ce qui ne l'est pas.** Une fausse explication se recopie, et plus personne ne la teste.
:::

:::recap refs=P3,K15/1 kp=IA-503.C2:porte titre="La porte"
:::

## Partager les clés et les valeurs {#S5}

:::predire ref=K22 kp=IA-503.C2:partager titre="De tête, sans calculatrice"
Arrondis chaque étape. Seule la taille du résultat compte.
--- apres ---
**Une page ou deux coûtent déjà des centaines de mégaoctets.** À 50 000 jetons, ce modèle inventé en garderait cinquante fois plus : environ 33 Go. Et chaque conversation ouverte a son propre cache.
:::

:::exemple ref=K21/3 kp=IA-503.C2:partager pourquoi_apres=1 titre="Compter les groupes"
32 têtes de requêtes, 8 groupes, des clés et des valeurs de 64 nombres.
--- etape but="Les clés et les valeurs" ---
8 clés et 8 valeurs, soit 16 vecteurs.
--- etape but="Les nombres gardés" ---
$16 \times 64 = 1\,024$. Sans partage, on en garderait $2 \times 32 \times 64 = 4\,096$ : quatre fois plus, car quatre têtes se partagent chaque clé.
:::

:::carte ref=K24 kp=IA-503.C2:partager lire=def-groupes titre="Une tête, en entier"
L'attention est écrite. Il manque le lien entre la tête et son groupe.
:::

:::manipuler ref=K23 kp=IA-503.C2:partager modele=fonction famille=affine m=0.2 p=14 x=5 x_min=0 x_max=80 x_pas=5 y_min=0 y_max=32 niveau=24 nom_x="milliers de jetons" nom_y="mémoire (Go)" sans=formule,racines masquer=antecedent titre="Où la carte est-elle pleine ?"
Allonge le texte. Quand la droite touche-t-elle la limite ?
--- apres ---
**Si l'on suppose les poids inchangés, le partage ne change que la pente.** Quatre fois moins de clés et de valeurs : 0,05 Go par millier, et 200 milliers de jetons tiennent. En réalité, les matrices des clés et des valeurs rétrécissent aussi, donc le départ baisse un peu.
:::

:::carte ref=K25 kp=IA-503.C2:partager titre="Combien de regards ?"
Deux clés seulement. Et combien de questions ?
:::

:::piege ref=K26 kp=IA-503.C2:partager confiance=oui titre="« Quatre fois plus vite »"
La diapositive ne montre qu'un seul chiffre.
--- apres ---
Que mesurer ? **Le temps par mot écrit, avec le nombre d'utilisateurs prévu.** Un cache plus petit permet aussi de servir plus de conversations à la fois : ce gain-là n'apparaît pas sur une seule réponse.
:::

:::recap refs=P4,K21/1 kp=IA-503.C2:partager titre="Le partage"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-503.C2:normaliser titre="« Que perdez-vous ? »"
Elle a repéré la ligne qui manque dans ton code.
--- apres ---
Garde un exemple prêt : **(90 ; 110) devient environ (0,9 ; 1,1), au lieu de ($-1$ ; 1).** Un cas chiffré vaut mieux qu'un adjectif.
:::

:::predire ref=K28 kp=IA-503.C2:tourner titre="« Pourquoi pas les valeurs ? »"
Il montre les trois flèches de ton schéma.
--- apres ---
Ajoute la conséquence : **le score dépend de l'écart entre les rangs, et le contenu mélangé n'a pas été tourné.** Deux rôles, deux traitements.
:::

:::carte ref=K29 kp=IA-503.C2:porte titre="« Pourquoi 8/3 ? »"
Un nombre bizarre, au milieu d'un fichier de réglages.
:::

:::carte ref=K30 kp=IA-503.C2:partager titre="« Quand ne pas partager ? »"
On te demande la limite de ton propre choix.
:::

:::recap refs=K09/2,K21/2 kp=IA-503.C2:tourner titre="Avant de partir"
:::
