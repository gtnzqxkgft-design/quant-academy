## Multiplier les choix {#S1}

:::mission ref=K01 kp=PROB-101.C2:combinaisons retour=S5 titre="Combien de grilles pour être sûr de gagner au Loto ?"
Donne ton ordre de grandeur et ta confiance. À la fin du chapitre, tu feras ce calcul en deux lignes.
--- apres ---
Deux idées suffisent : multiplier les étapes, et ne pas compter l'ordre. Une grille a une chance sur $19\,068\,840$ de tout avoir : autant que de deviner une seconde précise, tirée au hasard dans les $221$ prochains jours.
:::

:::predire ref=K02 kp=PROB-101.C2:multiplier confiance=oui titre="Combien d'entraînements ?"
Tester chaque combinaison de réglages d'un modèle s'appelle une recherche en grille. Réponds d'instinct.
--- apres ---
Un seul réglage de plus, et ce nombre est encore multiplié par $5$. On ne peut donc plus tout tester : on tire des combinaisons au hasard, ou on cherche plus finement.
:::

:::carte ref=K03 kp=PROB-101.C2:multiplier lire=prop-multiplicatif titre="Le principe multiplicatif"
Quand un résultat se construit en étapes, avec $a$ choix à la première et, **quel que soit ce choix**, $b$ à la deuxième, il y a $a \times b$ résultats. On continue ainsi à chaque étape.
:::

:::exemple kp=PROB-101.C2:multiplier ref=K04 pourquoi_apres=2 titre="Avec ou sans répétition, résolu"
On compose un code de $3$ couleurs choisies parmi $5$, dans l'ordre. Combien de codes ?
--- etape but="Si une couleur peut revenir" ---
$5 \times 5 \times 5 = 5^3 = 125$.
--- etape but="Si les couleurs doivent être différentes" ---
$5 \times 4 \times 3 = 60$.
--- etape but="Vérifier l'ordre de grandeur" ---
$60 < 125$ : une contrainte ne peut que retirer des codes.
:::

:::estompe ref=K05 kp=PROB-101.C2:multiplier montrer=1 parties=b titre="Des références de produits, avec de l'aide"
Le premier cas est fait ; termine le second.
--- etape but="Chiffres libres" ---
$6 \times 10 \times 10 \times 10 = 6\,000$ références.
--- etape but="Chiffres tous différents" ---
$6 \times 10 \times 9 \times 8 = 4\,320$ références.
:::

:::piege ref=K06 kp=PROB-101.C2:multiplier confiance=oui titre="Trois catégories, cinq séances"
--- apres ---
Dans le doute, écris un facteur par étape, avec le nombre de choix dessus. L'exposant est toujours le nombre d'étapes.
:::

:::pont ref=K07 kp=PROB-101.C2:multiplier domaine=info titre="Deux lettres qui changent tout"
La longueur d'un mot de passe compte plus que les symboles bizarres. Mesure-le.
--- apres ---
Un programme qui essaierait les mots de passe de $8$ lettres en une heure mettrait près d'un mois avec $10$ lettres : chaque lettre ajoutée multiplie son travail par $26$.
:::

:::carte ref=K08 kp=PROB-101.C2:multiplier titre="Compter le contraire"
« Au moins un » cache souvent beaucoup de cas : une répétition, deux paires, trois chiffres égaux… Compte plutôt ce que tu **ne veux pas**, et retire-le du total.
:::

:::recap refs=K03,P1 titre="Sans regarder"
:::

## Quand l'ordre compte {#S2}

:::predire ref=K09 kp=PROB-101.C2:arrangements confiance=oui titre="Dix livres sur une étagère"
Réponds sans calculer : à combien d'ordres t'attends-tu ?
--- apres ---
Ces produits grandissent si vite qu'aucun ordinateur ne peut tous les parcourir dès $30$ objets. Compter sans énumérer n'est pas un luxe.
:::

:::carte ref=K10 kp=PROB-101.C2:arrangements lire=def-factorielle titre="La factorielle"
$n!$, « factorielle $n$ », est le produit $n \times (n-1) \times \dots \times 2 \times 1$ : le nombre de façons de ranger $n$ objets différents. Pour $k$ objets rangés parmi $n$, on s'arrête après $k$ facteurs : $\dfrac{n!}{(n-k)!}$.
:::

:::exemple kp=PROB-101.C2:arrangements ref=K11 pourquoi_apres=1 titre="Le tiercé d'un stratège, résolu"
Un stratège classe $12$ valeurs et publie ses trois premières, dans l'ordre. Combien de classements ?
--- etape but="Un facteur par place" ---
$12$ choix pour la première, $11$ pour la deuxième, $10$ pour la troisième.
--- etape but="Multiplier" ---
$12 \times 11 \times 10 = 1\,320$ classements.
:::

:::estompe ref=K12 kp=PROB-101.C2:arrangements montrer=1 parties=b titre="Trois rôles à distribuer, avec de l'aide"
Le nombre de bureaux est trouvé. Impose maintenant une présidente.
--- etape but="Tous les bureaux" ---
$9 \times 8 \times 7 = 504$.
--- etape but="Avec Alice présidente" ---
Il reste deux rôles et huit personnes : $8 \times 7 = 56$.
:::

:::piege ref=K13 kp=PROB-101.C2:arrangements confiance=oui titre="Et zéro factorielle ?"
--- apres ---
Une bonne convention est celle qui évite les exceptions : avec $0! = 1$, les formules de ce chapitre marchent aussi quand on choisit tout, ou rien.
:::

:::carte ref=K14 kp=PROB-101.C2:arrangements titre="Coller ce qui doit rester ensemble"
Deux objets qui doivent se toucher se comptent comme **un seul bloc**. On range les blocs, puis on range l'intérieur du bloc.
:::

:::pont ref=K15 kp=PROB-101.C2:arrangements domaine=finance titre="Le même prix final, mais pas la même histoire"
Une action finit la semaine avec cinq variations connues. Seul leur ordre change.
--- apres ---
Le prix final est le même dans tous les cas : multiplier dans un autre ordre donne le même produit. Mais une **option à barrière**, annulée si le cours touche un certain niveau, dépend de l'ordre : c'est le chemin qui compte.
:::

:::recap refs=K10,P2 titre="Sans regarder"
:::

## Quand l'ordre ne compte pas {#S3}

:::predire ref=K16 kp=PROB-101.C2:combinaisons confiance=oui titre="De soixante listes à combien de groupes ?"
Écris un groupe de trois personnes, puis toutes les façons de le ranger.
--- apres ---
L'ordre a été compté alors qu'il ne servait à rien. On ne recommence pas : on **divise**.
:::

:::carte ref=K17 kp=PROB-101.C2:combinaisons lire=def-combinaison titre="k parmi n"
$\binom{n}{k}$, « $k$ parmi $n$ », est le nombre de façons de choisir $k$ objets parmi $n$, sans ordre. Pour $k = 2$, on multiplie deux facteurs, puis on divise par $2$ : chaque paire a été comptée deux fois.
:::

:::exemple kp=PROB-101.C2:combinaisons ref=K18 pourquoi_apres=2 titre="D'où vient la formule, résolu"
Combien de façons de choisir $4$ titres parmi $9$, sans ordre ?
--- etape but="Compter les listes" ---
$9 \times 8 \times 7 \times 6 = 3\,024$ listes ordonnées.
--- etape but="Retirer les ordres en trop" ---
Chaque groupe y apparaît $4! = 24$ fois. $\dfrac{3\,024}{24} = 126$ groupes.
--- etape but="En général" ---
$$\binom{n}{k} = \dfrac{n \times (n-1) \times \dots}{k!}$$
avec $k$ facteurs en haut.
:::

:::estompe ref=K19 kp=PROB-101.C2:combinaisons montrer=1 parties=b,c titre="Quatre titres parmi onze, avec de l'aide"
Les listes sont comptées ; passe aux groupes.
--- etape but="Listes ordonnées" ---
$11 \times 10 \times 9 \times 8 = 7\,920$.
--- etape but="Ordres d'un même groupe" ---
$4! = 24$.
--- etape but="Groupes" ---
$\dfrac{7\,920}{24} = 330$.
:::

:::python kp=PROB-101.C2:combinaisons titre="Prédis la sortie : 5 parmi 12"
```python
r = 1
for i in range(5):
    r = r * (12 - i) // (i + 1)
print(r)
```
```sortie
792
```
--- apres ---
On multiplie et on divise à tour de rôle : les nombres restent petits. La division `//` tombe toujours juste : après chaque tour, `r` vaut $12$, $66$, $220$, $495$ puis $792$, c'est-à-dire $1$, $2$, $3$, $4$ puis $5$ parmi $12$.
:::

:::carte ref=K20 kp=PROB-101.C2:combinaisons lire=prop-symetrie titre="Prendre ou laisser, c'est pareil"
Choisir ce que l'on garde, c'est choisir ce que l'on laisse : $\binom{n}{k} = \binom{n}{n-k}$. Quand $k$ dépasse la moitié de $n$, passe toujours par l'autre côté.
:::

:::manipuler modele=loi famille=binomiale ref=K21 kp=PROB-101.C2:combinaisons titre="Au moins quatre indicateurs" n=6 p=0.5 seuil=2 seuil_min=0 seuil_max=6 seuil_pas=1 nom_x="indicateurs retenus" sans=esperance,ecart_type
Chaque bâton est une part des $64$ sélections possibles, et $X$ est le nombre d'indicateurs retenus. Déplace le seuil, puis transforme la part affichée en nombre de sélections.
--- apres ---
$22$ sur $64$, soit $34\ \%$. Les sélections de taille moyenne sont de loin les plus nombreuses.
:::

:::piege ref=K22 kp=PROB-101.C2:choisir-modele confiance=oui titre="Au moins une femme"
--- apres ---
Dès que tu écris « j'en choisis un, puis je complète », cherche un résultat fabriqué deux fois. Pour « au moins un », passe par « aucun ».
:::

:::classer ref=K23 kp=PROB-101.C2:choisir-modele titre="Trois calculs, trois situations"
Avant tout calcul, pose deux questions : l'ordre compte-t-il ? peut-on répéter ?
:::

:::pont ref=K24 kp=PROB-101.C2:combinaisons domaine=finance titre="Trop chercher, c'est trouver"
Un analyste teste toutes les stratégies à trois indicateurs, puis garde la meilleure sur le passé.
--- apres ---
Parmi autant d'essais, la meilleure peut être seulement la plus chanceuse. Un quant demande toujours **combien** d'idées ont été testées avant celle qu'on lui montre. Le chapitre suivant calcule ce risque.
:::

:::recap refs=K20,P3 titre="Sans regarder"
:::

## Le triangle et les chemins {#S4}

:::estompe ref=K25 kp=PROB-101.C2:pascal montrer=1 titre="Un titre est dedans, ou pas"
**Idée** : isoler un seul titre, T, et séparer les choix en deux familles. À toi de mener la démonstration.
--- etape but="Séparer" ---
Chaque groupe contient T, ou ne le contient pas. On compte les deux familles, puis on additionne.
--- etape but="Avec T" ---
Il manque $k-1$ titres, à choisir parmi $n-1$ : $\binom{n-1}{k-1}$.
--- etape but="Sans T" ---
$k$ titres à choisir parmi $n-1$ : $\binom{n-1}{k}$.
--- etape but="Vérifier et additionner" ---
$\binom{7}{2} + \binom{7}{3} = 21 + 35 = 56 = \binom{8}{3}$.
:::

:::carte ref=K26 kp=PROB-101.C2:pascal figure=triangle lire=def-triangle titre="Le triangle de Pascal"
Chaque nombre est la somme des deux nombres au-dessus de lui :
$$\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}.$$
La ligne $n$ donne les $\binom{n}{k}$, de $k = 0$ à $k = n$. Aucune division, aucun risque d'erreur.
:::

:::piege ref=K32 kp=PROB-101.C2:pascal confiance=oui titre="Le troisième nombre de la ligne"
--- apres ---
On compte les places à partir de zéro, comme les listes en Python. La première case répond toujours à « n'en choisir aucun » : une seule façon.
:::

:::manipuler modele=loi famille=binomiale ref=K27 kp=PROB-101.C2:chemins titre="Où finissent les chemins ?" confiance=oui n=4 n_min=2 n_max=12 n_pas=1 p=0.5 nom_x="nombre de hausses" sans=esperance,ecart_type
Chaque bâton est la part des $2^n$ chemins qui comptent ce nombre de hausses. Ajoute des étapes et suis le bâton du milieu.
--- apres ---
Plus il y a d'étapes, plus les chemins s'entassent vers le milieu. Les deux bords, eux, ne reçoivent toujours qu'un seul chemin.
:::

:::carte ref=K38 kp=PROB-101.C2:chemins figure=arbre-prix lire=prop-chemins titre="L'arbre des prix"
Sur chaque nœud, le nombre de chemins qui y mènent. Un chemin de $n$ étapes à $k$ hausses se décrit par la place de ses hausses : il y en a $\binom{n}{k}$.
:::

:::exemple kp=PROB-101.C2:chemins ref=K29 pourquoi_apres=1 titre="Traverser une grille, résolu"
On va de $(0\,;\,0)$ à $(5\,;\,3)$, d'une case à droite ou d'une case en haut à chaque pas. Combien de chemins ?
--- etape but="Écrire un chemin comme un mot" ---
Par exemple DDHDHDDH : huit lettres, dont trois H.
--- etape but="Placer les H" ---
$\binom{8}{3} = \dfrac{8 \times 7 \times 6}{6} = 56$ chemins.
:::

:::estompe ref=K30 kp=PROB-101.C2:chemins montrer=1 parties=b,c titre="Finir trois crans plus haut, avec de l'aide"
Le nombre de hausses est trouvé. Compte les chemins.
--- etape but="Combien de hausses" ---
$h - (9 - h) = 3$, donc $h = 6$.
--- etape but="Chemins qui finissent là" ---
$\binom{9}{6} = \binom{9}{3} = 84$.
--- etape but="Tous les chemins" ---
$2^9 = 512$.
:::

:::pont ref=K31 kp=PROB-101.C2:chemins domaine=finance titre="Pourquoi un arbre de prix se calcule"
Les options se calculent sur des arbres comme celui-ci. Le nombre de chemins explose, et pourtant l'ordinateur s'en sort.
--- apres ---
Deux chemins qui ont autant de hausses arrivent au même prix : l'arbre se **recombine**. Avec $1\,000$ étapes, $1\,001$ prix finals suffisent, pour un nombre de chemins à $302$ chiffres.
:::

:::recap refs=K28,P4,P5 kp=PROB-101.C2:chemins titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::piege ref=K33 kp=PROB-101.C2:combinaisons confiance=oui titre="Les poignées de main"
--- apres ---
Les paires grandissent comme le carré du groupe : retiens $\dfrac{n(n-1)}{2}$, tu l'utiliseras sans arrêt.
:::

:::piege ref=K34 kp=PROB-101.C2:arrangements confiance=oui titre="A avant B, B avant C"
--- apres ---
Quand toutes les situations se valent, partage le total au lieu de compter cas par cas.
:::

:::piege ref=K35 kp=PROB-101.C2:chemins confiance=oui titre="Un point de passage obligé"
--- apres ---
$100$ sur $210$ : près d'un chemin sur deux passe par le milieu. Couper un problème en morceaux qui ne se gênent pas est le réflexe le plus rentable de l'entretien.
:::

:::piege ref=K36 kp=PROB-101.C2:multiplier confiance=oui titre="Les zéros de cent factorielle"
--- apres ---
Devant un nombre impossible à écrire, cherche ce qui **limite** le résultat.
:::

:::piege ref=K37 kp=PROB-101.C2:choisir-modele confiance=oui titre="Dix lots, trois équipes"
--- apres ---
Traduire un problème en un autre que l'on sait déjà compter : les mathématiciens appellent cela une **bijection**.
:::
