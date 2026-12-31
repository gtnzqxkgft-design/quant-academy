## Le cercle et la droite {#S1}

:::mission ref=K01 kp=IA-403.C5:astuce retour=S2 titre="Le tri des pièces"
Un atelier inventé mesure deux écarts sur chaque pièce. Il te faut une règle de tri pour ce soir.
--- apres ---
**Une frontière ronde devient droite quand on ajoute la bonne mesure.** Un noyau va plus loin : il calcule dans l'espace agrandi sans écrire les nouvelles mesures. Le prix est ailleurs, dans le nombre de paires d'exemples.
:::

:::predire ref=K02 kp=IA-403.C5:largeur titre="Qui sont les voisins ?"
Une ville inventée, quelques loyers connus.
--- apres ---
**La largeur dit jusqu'où un exemple compte.** Elle change beaucoup : selon elle, le même calcul récite ses exemples, ou donne presque la même réponse à toute la ville.
:::

## Calculer sans construire {#S2}

:::exemple ref=K03/3 kp=IA-403.C5:astuce pourquoi_apres=1 titre="Un produit, un carré"
$x = (3 ; 1)$ et $z = (2 ; 2)$.
--- etape but="Le produit scalaire" ---
$3 \times 2 + 1 \times 2 = 8$.
--- etape but="Le carré" ---
$8^2 = 64$. Trois opérations et un carré. Ce nombre est aussi un produit scalaire dans un espace plus grand. Lequel ?
:::

:::estompe ref=K04 kp=IA-403.C5:astuce montrer=0 titre="La route longue"
**L'idée** : agrandir les points, puis multiplier coordonnée par coordonnée.
--- etape but="La première coordonnée" ---
Un carré de chaque côté.
--- etape but="Le milieu" ---
Deux racines se rencontrent.
--- etape but="Le total" ---
Compare-le au carré du produit scalaire de départ.
:::

:::carte ref=K05 kp=IA-403.C5:astuce lire=def-astuce titre="Deux routes, un nombre"
Une fonction $k$ qui donne un produit scalaire caché s'appelle un **noyau**.
:::

:::carte ref=K06 kp=IA-403.C5:astuce titre="Tous les produits de pixels"
Sans calculatrice. L'ordre de grandeur suffit.
:::

:::carte ref=K07 kp=IA-403.C5:astuce titre="Les mesures cachées"
Cette fois, on part du noyau et on cherche l'espace.
:::

:::piege ref=K08 kp=IA-403.C5:astuce confiance=oui titre="« C'est gratuit »"
La phrase est sur la première diapositive.
--- apres ---
Quand choisir le noyau ? **Quand il y a peu d'exemples et beaucoup de mesures cachées.** Dans l'autre sens, écrire les mesures coûte souvent moins cher.
:::

:::recap refs=P1,K03/1 kp=IA-403.C5:astuce titre="Le produit caché"
:::

## Reconnaître un vrai noyau {#S3}

:::predire ref=K09 kp=IA-403.C5:noyau titre="Une ressemblance inventée"
Elle a l'air naturelle : proche ou pas proche.
--- apres ---
**Une ressemblance n'est pas forcément un produit scalaire.** Pour en être un, elle doit respecter la géométrie : des longueurs, des angles, des distances possibles.
:::

:::exemple ref=K10/3 kp=IA-403.C5:noyau pourquoi_apres=1 titre="Une distance sans coordonnées"
$k(x, x) = 6$, $k(z, z) = 3$, $k(x, z) = 1$.
--- etape but="Développer" ---
Le carré de la distance vaut $k(x, x) - 2\,k(x, z) + k(z, z)$.
--- etape but="Remplacer" ---
$6 - 2 + 3 = 7$. On connaît une distance dans un espace que l'on n'a jamais vu.
:::

:::estompe ref=K11 kp=IA-403.C5:noyau montrer=0 titre="0,8, 0,8 et 0"
**L'idée** : si l'espace existe, tout carré de longueur y est positif ou nul.
--- etape but="Chacun avec lui-même" ---
Trois termes, avec leurs signes.
--- etape but="Les croisements" ---
Chaque paire compte deux fois.
--- etape but="Le verdict" ---
Regarde le signe du total.
:::

:::carte ref=K13 kp=IA-403.C5:noyau lire=def-noyau titre="Le testeur de tableaux"
Un tableau et des poids entrent. Un nombre sort. Son signe compte.
:::

:::carte ref=K12 kp=IA-403.C5:noyau titre="Deux rubans"
Voici une ressemblance qui, elle, est un vrai noyau sur une droite.
:::

:::piege ref=K14 kp=IA-403.C5:noyau confiance=oui titre="« Aucune case négative »"
Il te montre son tableau, très propre.
--- apres ---
Comment être sûr ? **On trouve l'espace, ou on démontre le signe pour tous les points et tous les poids.** Que le signe suffise à garantir un espace est un théorème, admis dans ce cours.
:::

:::recap refs=P2,K10/1 kp=IA-403.C5:noyau titre="Le test du noyau"
:::

## Un poids par exemple {#S4}

:::predire ref=K15 kp=IA-403.C5:regression titre="Un million de réglages ?"
Trois exemples face à un espace immense.
--- apres ---
**Le meilleur modèle est une somme sur les exemples** : un poids pour chacun, multiplié par la ressemblance. Ce résultat s'appelle le théorème du représentant.
:::

:::exemple ref=K16/3 kp=IA-403.C5:regression pourquoi_apres=1 titre="Prédire avec trois poids"
Poids 4, 8 et 4. Ressemblances 0,75, 0,75 et 0,25.
--- etape but="Les deux plus proches" ---
$0{,}75 \times 4 + 0{,}75 \times 8 = 9$.
--- etape but="Le plus éloigné" ---
$0{,}25 \times 4 = 1$. Total : 10. Un exemple éloigné parle encore, mais moins fort.
:::

:::estompe ref=K17 kp=IA-403.C5:regression montrer=0 titre="Trois points, à la main"
**L'idée** : une équation par exemple.
--- etape but="Un bout" ---
Compte la ressemblance à soi, puis la pénalité.
--- etape but="Le milieu" ---
Il a un voisin de chaque côté.
--- etape but="La prédiction" ---
Les poids sont connus. Reste la somme.
:::

:::carte ref=K19 kp=IA-403.C5:regression titre="Du choix à la prédiction"
Six gestes. Deux seulement attendent le nouveau point.
:::

:::carte ref=K18 kp=IA-403.C5:regression lire=prop-representant titre="Trouver les poids"
Le programme fait le tour des trois équations, encore et encore.
:::

:::piege ref=K20 kp=IA-403.C5:regression confiance=oui titre="« Un gros poids »"
Il a trié les exemples par poids.
--- apres ---
À quoi sert cette lecture ? **À trouver les exemples à vérifier.** Un poids énorme signale parfois une réponse mal recopiée.
:::

:::recap refs=P3,K16/1 kp=IA-403.C5:regression titre="Les poids"
:::

## Régler la largeur {#S5}

:::exemple ref=K21/3 kp=IA-403.C5:largeur pourquoi_apres=1 titre="Deux largeurs plus loin"
Distance 10, largeur 5.
--- etape but="L'exposant" ---
$10 / 5 = 2$, puis $2^2 = 4$.
--- etape but="La ressemblance" ---
$0{,}5^4 = 0{,}0625$, soit $6{,}25\,\%$. À une largeur, il restait la moitié. À deux, presque plus rien.
:::

:::manipuler ref=K22 kp=IA-403.C5:largeur modele=fonction famille=exponentielle u0=100 taux=-0.5 x=1 x_min=0 x_max=8 x_pas=0.5 y_min=0 y_max=100 niveau=12.5 nom_x="distance au carré" nom_y="ressemblance (%)" sans=formule masquer=antecedent titre="Jusqu'où compte-t-il ?"
Éloigne le point. Où la courbe passe-t-elle à 12,5 % ?
--- apres ---
**La courbe s'écrase vite.** Une largeur deux fois plus grande étire cet axe par quatre, car c'est le carré de la distance qui compte.
:::

:::classer ref=K23 kp=IA-403.C5:largeur titre="Étroite, large, adaptée"
Deux erreurs par essai. Lis-les ensemble.
:::

:::carte ref=K24 kp=IA-403.C5:largeur titre="Tout le monde se ressemble"
On pousse le bouton de la largeur jusqu'au bout.
:::

:::carte ref=K25 kp=IA-403.C5:largeur lire=prop-gaussien titre="« Dimension infinie »"
La citation est inventée. L'argument, lui, revient souvent.
:::

:::piege ref=K26 kp=IA-403.C5:largeur confiance=oui titre="« 96 % au test »"
Le tableau de résultats est net, et le code est fourni.
--- apres ---
Que demander aux auteurs ? **Le score de la largeur choisie sur des données jamais consultées.** Le nombre d'essais compte autant que le score.
:::

:::recap refs=P4,K21/1 kp=IA-403.C5:largeur titre="La largeur"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-403.C5:astuce titre="« En une phrase ? »"
Elle a posé son stylo et attend.
--- apres ---
Pars d'un exemple : $(x \cdot z)^2$. Puis conclus : **« Je connais les ressemblances, pas les coordonnées, et cela suffit pour apprendre. »**
:::

:::carte ref=K28 kp=IA-403.C5:noyau titre="« Un nouveau noyau ? »"
Ses données mêlent du texte et des nombres.
:::

:::predire ref=K29 kp=IA-403.C5:regression titre="« Et la pénalité ? »"
Il montre le $\lambda$ que tu viens d'écrire.
--- apres ---
Donne les deux bouts : **à zéro, il passe par les exemples ; très grande, il répond zéro.** Entre les deux, on mesure. Passer par les exemples suppose un tableau que l'on peut inverser.
:::

:::carte ref=K30 kp=IA-403.C5:largeur titre="« Quelle largeur ? »"
La question paraît technique. Elle porte sur ta méthode.
:::

:::recap refs=K16/2,K21/2 kp=IA-403.C5:regression titre="Avant de partir"
:::
