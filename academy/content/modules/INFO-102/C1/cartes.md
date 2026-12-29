## Des grains sur un échiquier {#S1}

:::mission ref=K01 kp=INFO-102.C1:total retour=S3 titre="Le prix d'une partie d'échecs"
Une vieille légende : l'inventeur des échecs demande au roi un peu de riz. Le roi rit. Il a tort.
--- apres ---
Doubler soixante-trois fois dépasse toutes les récoltes. À la main, c'est interminable. Avec une boucle, ce sont quatre lignes, et tu les écris à la section 3.
:::

:::predire ref=K02 kp=INFO-102.C1:plage titre="Partir d'ailleurs"
Avec un seul nombre, `range` part de 0. Et avec deux ?
--- apres ---
Le premier nombre dit où **commencer**, le second où **s'arrêter**, sans jamais l'atteindre.
:::

## Choisir ses valeurs {#S2}

:::carte ref=K03 kp=INFO-102.C1:plage titre="Avancer par bonds"
On peut sauter des nombres. Lis la ligne lentement : départ, fin, pas.
:::

:::carte ref=K04 kp=INFO-102.C1:plage lire=def-range titre="À toi de régler"
Trois réglages, séparés par des virgules.
:::

:::predire ref=K05 kp=INFO-102.C1:plage titre="Compte à rebours"
Et si l'on recule ?
--- apres ---
La règle ne change pas : la fin n'est jamais fournie, même en descendant.
:::

:::piege ref=K08 kp=INFO-102.C1:plage confiance=oui titre="Dix années"
Une question toute simple, que tout le monde rate un jour.
--- apres ---
Cette erreur a un nom chez les programmeurs : l'erreur d'**une unité**. Réflexe : regarde toujours la première et la dernière valeur.
:::

:::recap refs=P1,K06/1,K07/1 kp=INFO-102.C1:plage titre="Premier, dernier, combien"
:::

## Accumuler {#S3}

:::exemple ref=K10/1 kp=INFO-102.C1:total pourquoi_apres=2 titre="Ce que garde la boucle"
Exemple : une rumeur. Une personne la connaît, et chaque heure, le nombre de personnes **triple**. On suit `g`.
--- etape but="Avant la boucle" ---
`g = 1` : une seule personne.
--- etape but="À chaque tour" ---
`g` devient `g * 3` : 3, puis 9, puis 27.
--- etape but="Après la boucle" ---
On affiche `g`, une seule fois.
:::

:::carte ref=K09 kp=INFO-102.C1:total lire=def-accumulateur titre="Les grains de riz"
La mission t'attend. Une seule ligne à écrire, et le roi est ruiné.
:::

:::piege ref=K13 kp=INFO-102.C1:total confiance=oui titre="Un produit qui reste nul"
Pas de message d'erreur. Juste un zéro.
--- apres ---
Une somme part de **0**, un produit part de **1** : la valeur qui ne change rien.
:::

:::carte ref=K11 kp=INFO-102.C1:total titre="Des intérêts sur les intérêts"
Le même programme que le riz, avec de l'argent.
:::

:::estompe ref=K12 kp=INFO-102.C1:total montrer=2 titre="Verser chaque année"
**L'idée** : deux actions par tour, dans le bon ordre.
--- etape but="Verser" ---
On ajoute 1 000 € au capital.
--- etape but="Faire grandir" ---
Les 10 % portent sur **tout** le capital, versement compris.
--- etape but="Vérifier" ---
Deux ans : plus de 2 200 €, car la première somme a grandi deux fois.
:::

:::carte ref=K14 kp=INFO-102.C1:total titre="Avant, pendant, après"
Le décalage te donne un indice.
:::

:::recap refs=P2,K10/2 kp=INFO-102.C1:total titre="Suivre le total"
:::

## Garder un record {#S4}

:::predire ref=K15 kp=INFO-102.C1:record titre="Le meilleur score"
Comme au stade : le record tient tant que personne ne le bat.
--- apres ---
Une variable, un test, et on trouve le plus grand nombre d'une liste, même s'il y en a un million.
:::

:::carte ref=K16 kp=INFO-102.C1:record titre="Le plus bas de l'année"
Le record, dans l'autre sens.
:::

:::piege ref=K17 kp=INFO-102.C1:record confiance=oui titre="Un hiver très froid"
Ce programme marchait pour les scores.
--- apres ---
Fais partir le record du **premier élément**, `v[0]`. Il marche pour les scores, les températures et les pertes.
:::

:::carte ref=K18 kp=INFO-102.C1:record titre="Où, et pas combien"
Le jour du plus haut compte parfois plus que le prix.
:::

:::recap refs=P3,K19/1 kp=INFO-102.C1:record titre="Records battus"
:::

## Compter seulement certains {#S5}

:::carte ref=K20 kp=INFO-102.C1:compter titre="Un de plus"
Un test dans une boucle, et un compteur.
:::

:::carte ref=K21 kp=INFO-102.C1:compter titre="Le reste d'une division"
Ce petit signe sert à trier : pair ou impair, un jour sur sept, une ligne sur dix.
:::

:::piege ref=K23 kp=INFO-102.C1:compter confiance=oui titre="Quatre espaces"
Le même programme, ou presque.
--- apres ---
En Python, le décalage **est** le sens. Quatre espaces de moins, et la ligne échappe au `if`.
:::

:::estompe ref=K22 kp=INFO-102.C1:compter montrer=2 titre="La hausse moyenne"
**L'idée** : une somme et un compteur, mis à jour ensemble.
--- etape but="Filtrer" ---
On ne garde que les nombres positifs.
--- etape but="Mettre à jour" ---
La somme reçoit la valeur, le compteur reçoit 1.
--- etape but="Diviser" ---
Après la boucle : la somme, divisée par le compteur.
:::

:::recap refs=P4,K33/1 kp=INFO-102.C1:compter titre="Compter ou ajouter"
:::

## Une boucle dans une boucle {#S6}

:::predire ref=K24 kp=INFO-102.C1:double titre="Deux aiguilles"
Pense à une horloge.
--- apres ---
La boucle du dedans tourne vite, celle du dehors lentement. On lit ainsi une grille, ligne après ligne.
:::

:::carte ref=K25/1 kp=INFO-102.C1:double lire=prop-imbriquees titre="Combien de tours ?"
Une grille, avec des lignes et des colonnes.
:::

:::carte ref=K26 kp=INFO-102.C1:double titre="Tous les duos"
Tu connais la formule. Fais-la vérifier par Python.
:::

:::piege ref=K27 kp=INFO-102.C1:double confiance=oui titre="Le total de la grille"
Regarde où `s` repart de zéro.
--- apres ---
Une remise à zéro dans la boucle du dehors donne un total **par ligne**. Pour toute la grille, sors-la.
:::

:::recap refs=P5,K25/2 kp=INFO-102.C1:double titre="Deux boucles"
:::

## S'arrêter à temps {#S7}

:::carte ref=K28 kp=INFO-102.C1:sortir titre="Casser la boucle"
Tu as trouvé tes clés. Continues-tu à les chercher ?
:::

:::predire ref=K29 kp=INFO-102.C1:sortir titre="Passer son tour"
Un seul mot change.
--- apres ---
`break` quitte la boucle. `continue` ne quitte que le **tour**.
:::

:::carte ref=K30 kp=INFO-102.C1:sortir titre="Le premier qui convient"
Une alerte de prix, en quatre lignes.
:::

:::carte ref=K31 kp=INFO-102.C1:sortir lire=def-break titre="Jusqu'où va break ?"
Deux boucles, un seul `break`.
:::

:::recap refs=P6,K34/1 kp=INFO-102.C1:sortir titre="Sortir au bon moment"
:::

## Comme un quant {#S8}

:::carte ref=K32 kp=INFO-102.C1:sortir titre="Quand le capital double-t-il ?"
Le calcul exact demande un logarithme. La boucle, elle, se contente d'essayer.
:::

:::carte ref=K33/2 kp=INFO-102.C1:compter titre="Lire sans lancer"
En entretien, il n'y a pas de bouton. Seulement ton brouillon.
:::

:::carte ref=K19/2 kp=INFO-102.C1:record titre="Combien de records ?"
Note `m` après chaque nombre.
:::

:::carte ref=K10/3 kp=INFO-102.C1:total titre="Un produit de tête"
Attention à la dernière valeur.
:::

:::recap refs=K34/2,K25/3,K33/3 kp=INFO-102.C1:sortir titre="Trois lectures"
:::
