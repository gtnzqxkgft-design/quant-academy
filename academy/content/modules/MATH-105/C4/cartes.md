## Démêler {#S1}

:::mission ref=K01 kp=MATH-105.C4:nombre-solutions retour=S5 figure=trois-factures titre="Trois factures suffisent-elles ?"
Un tarif caché, trois factures. Réponds avec ton intuition, puis dis si tu en es sûr.
--- apres ---
Les palettes suivent toujours les kilomètres. Avec une facture différente, $100$ km et $6$ palettes pour $250$ €, tout se débloque : forfait $40$ €, $1{,}20$ € par kilomètre, $15$ € par palette. On ne compte pas les équations, on compte les informations.
:::

:::predire ref=K02 kp=MATH-105.C4:pivot titre="Au comptoir"
Deux commandes, deux prix inconnus. Aucune formule : compare simplement les deux tickets.
--- apres ---
Tu as soustrait une commande de l'autre pour faire disparaître le croissant. Tout ce chapitre tient dans ce geste, répété avec méthode.
:::

:::carte ref=K03 kp=MATH-105.C4:deux-regards lire=def-systeme titre="Le mot : système linéaire"
Un **système linéaire** réunit plusieurs équations du premier degré. Une **solution** est une liste de nombres qui les vérifie **toutes en même temps**, pas l'une après l'autre.
:::

:::manipuler modele=fonction famille=affine m=0 m_min=-3 m_max=3 m_pas=0.5 p=3 compare=affine compare_m=2 compare_p=-1 x_min=-4 x_max=8 y_min=-10 y_max=14 sans=racines ref=K04 kp=MATH-105.C4:deux-regards titre="Fais disparaître la solution"
Chaque équation est une droite, et la solution est leur point commun. Change la pente de la première droite et suis ce point. Où file-t-il ?
--- apres ---
Juste avant de disparaître, le point part très loin. Deux équations presque pareilles donnent une solution très sensible : on y reviendra au dernier chapitre du module.
:::

:::carte ref=K05 kp=MATH-105.C4:deux-regards figure=trois-cas titre="Premier regard : des droites"
Deux droites se croisent en un point, ne se croisent jamais, ou sont une seule et même droite. Il n'y a **pas d'autre cas**. Pour trancher, écris-les sous la même forme.
:::

:::manipuler modele=combinaison ux=1 uy=2 vx=3 vy=-1 wx=6 wy=5 a=0 a_min=-2 a_max=4 a_pas=1 b=0 b_min=-2 b_max=4 b_pas=1 nom_a=x nom_b=y ref=K06 kp=MATH-105.C4:deux-regards titre="Le même problème, en flèches"
Voici $x + 3y = 6$ et $2x - y = 5$, vus autrement : on mélange deux flèches pour atteindre une cible. Règle les deux doses.
--- apres ---
Lire un système en lignes donne des droites ; en colonnes, un mélange de flèches. Le second regard marche encore avec mille inconnues, quand plus personne ne sait dessiner de droites.
:::

:::carte ref=K07 kp=MATH-105.C4:deux-regards lire=prop-ecriture titre="Second regard : un tableau"
Un système s'écrit $AX = B$. Chaque **ligne** de $A$ est une équation, chaque **colonne** est une inconnue. Range toujours les inconnues dans le même ordre avant de recopier.
:::

## Le pivot de Gauss {#S2}

:::predire ref=K08 kp=MATH-105.C4:pivot titre="Un système gentil"
Trois inconnues, et pourtant tu peux trouver la première en quelques secondes. Cherche par où entrer.
--- apres ---
On entre par le bas et on **remonte**. Tout l'art du pivot est de donner cette forme à un système qui ne l'a pas.
:::

:::carte ref=K09 kp=MATH-105.C4:pivot lire=def-echelonne figure=escalier titre="Le mot : échelonné"
Un système est **échelonné** quand chaque ligne commence plus à droite que la précédente, les lignes nulles étant en bas. Le premier coefficient non nul d'une ligne est son **pivot**.
:::

:::classer ref=K10 kp=MATH-105.C4:operations-lignes titre="Permis ou interdit ?"
Pour transformer un système, on a envie de tout faire. Avant de lire la règle, essaie de la deviner : peut-on défaire chaque geste ?
:::

:::carte ref=K11 kp=MATH-105.C4:operations-lignes lire=prop-operations titre="Trois opérations permises"
Échanger deux lignes. Multiplier une ligne par un nombre non nul. Ajouter à une ligne un multiple d'une autre :
$$L_2 \leftarrow L_2 - 3L_1.$$
La flèche se lit « devient ». Toute la ligne change, **second membre compris**.
:::

:::estompe ref=K12 kp=MATH-105.C4:operations-lignes montrer=1 titre="La démonstration : rien n'est perdu"
**L'idée** : prouver que l'ancien et le nouveau système ont exactement les mêmes solutions. On le montre dans un sens, puis dans l'autre.
--- etape but="De l'ancien au nouveau" ---
Une solution vérifie $L_1$ et $L_2$. Elle vérifie donc aussi $L_2 - 3L_1$ : on retire des quantités égales.
--- etape but="Du nouveau à l'ancien" ---
$L_1$ est toujours là. En ajoutant $3L_1$ à la nouvelle ligne, on retrouve $L_2$. Une solution du nouveau système vérifie donc l'ancien.
--- etape but="Conclusion" ---
Aucune solution perdue, aucune ajoutée. Les deux autres opérations se défont aussi.
:::

:::piege ref=K13 kp=MATH-105.C4:operations-lignes confiance=oui titre="Une ligne trop vite recopiée"
--- apres ---
C'est l'erreur la plus fréquente du pivot. Une habitude la supprime : quand tu écris $L_2 - 2L_1$, calcule le second membre **en premier**.
:::

:::exemple kp=MATH-105.C4:pivot ref=K14 pourquoi_apres=2 titre="Un pivot complet, résolu"
$$\begin{cases} x + y + z = 6 \\ x + 2y + 3z = 14 \\ 2x + y - z = 1 \end{cases}$$
--- etape but="Éliminer x sous la première ligne" ---
$L_2 - L_1$ : $y + 2z = 8$. $L_3 - 2L_1$ : $-y - 3z = -11$.
--- etape but="Éliminer y sous la deuxième" ---
$L_3 + L_2$ : $-z = -3$. Le système est en escalier.
--- etape but="Remonter" ---
$z = 3$, puis $y = 8 - 6 = 2$, puis $x = 6 - 2 - 3 = 1$. Contrôle : $2 + 2 - 3 = 1$.
:::

:::estompe ref=K15 kp=MATH-105.C4:pivot montrer=1 titre="Un pivot, avec un peu d'aide"
**L'idée** : un escalier d'abord, la remontée ensuite. Une étape à la fois, sur le brouillon.
--- etape but="Éliminer x" ---
$L_2 \leftarrow L_2 - 2L_1$ et $L_3 \leftarrow L_3 + L_1$.
--- etape but="Éliminer y" ---
Il reste $y + 3z = 7$ et $3y + z = 5$. Avec $L_3 - 3L_2$ : $-8z = -16$.
--- etape but="Remonter" ---
$z = 2$, puis $y = 7 - 6 = 1$, puis $x = 3 - 2 + 2 = 3$.
:::

:::carte ref=K16 kp=MATH-105.C4:pivot titre="Quand le pivot est nul"
Un zéro en haut à gauche bloque l'élimination : aucun multiple de $0$ ne fait disparaître $2x$. Ce n'est pas la fin. Regarde les trois opérations permises : l'une d'elles sert exactement à cela.
:::

:::carte ref=K17 kp=MATH-105.C4:pivot titre="À toi, sans aide"
Échange si nécessaire, élimine, remonte. Puis contrôle ton triplet dans **les trois** équations : une minute qui évite presque toutes les erreurs.
:::

:::pont ref=K18 kp=MATH-105.C4:pivot domaine=physique titre="La chaleur dans une barre"
Dans une pièce de métal au repos, chaque point prend la température moyenne de ses voisins. Écris-le pour chaque point : c'est un système.
--- apres ---
C'est ainsi qu'un ingénieur calcule la chaleur dans une pièce de moteur, avec des millions de points au lieu de trois. La machine fait le même pivot que toi, en plus long.
:::

:::python kp=MATH-105.C4:operations-lignes titre="Un pas de pivot"
```python
L1 = [1, 2, -1, 2]
L2 = [2, 5, 1, 11]
ligne = []
for i in range(4):
    v = L2[i] - 2 * L1[i]
    ligne.append(v)
print(ligne)
```
```sortie
[0, 1, 3, 7]
```
--- apres ---
Le second membre est la dernière case de la liste : la boucle ne peut pas l'oublier. Un programme de pivot répète cette boucle pour chaque ligne et chaque inconnue.
:::

:::recap refs=P1 kp=MATH-105.C4:pivot titre="Sans regarder"
:::

## Zéro, une, une infinité {#S3}

:::predire ref=K19 kp=MATH-105.C4:nombre-solutions titre="Zéro égale zéro"
Tu élimines, et tout disparaît. Est-ce une bonne ou une mauvaise nouvelle ?
--- apres ---
Une équation toujours vraie n'interdit rien. Elle dit seulement que tu avais une information de moins que tu ne le croyais.
:::

:::carte ref=K20 kp=MATH-105.C4:nombre-solutions lire=prop-nombre titre="Lire la dernière ligne"
Après le pivot, trois cas. Une ligne $0 = 5$ : **aucune** solution. Sinon, un pivot par inconnue : **une seule**. Sinon : **une infinité**. Le nombre d'équations du départ ne décide de rien.
:::

:::carte ref=K21 kp=MATH-105.C4:nombre-solutions titre="Le réglage qui casse tout"
Presque toutes les valeurs de $k$ donnent une solution unique. Une seule fait disparaître un pivot. Élimine $x$, puis regarde ce qui reste devant $y$.
:::

:::predire ref=K22 kp=MATH-105.C4:infinite titre="Écrire une liste sans fin"
Une équation, deux inconnues : des solutions à l'infini. Impossible de les écrire une par une. Et si l'une des inconnues était au choix ?
--- apres ---
Une seule lettre, $t$, suffit pour tout écrire. Donne-lui une valeur, tu obtiens une solution ; donne-lui toutes les valeurs, tu les as toutes.
:::

:::carte ref=K23 kp=MATH-105.C4:infinite lire=def-libre titre="Le mot : inconnue libre"
Une inconnue **libre** est une inconnue sans pivot. On la choisit comme on veut, on l'appelle $t$, et les autres s'en déduisent en remontant. Ce n'est pas toujours la dernière.
:::

:::estompe ref=K24 kp=MATH-105.C4:infinite montrer=1 titre="Une infinité, avec un peu d'aide"
**L'idée** : le pivot fait apparaître une ligne inutile. L'inconnue choisie comme libre commande les deux autres.
--- etape but="Le pivot" ---
$L_2 - L_1$ et $L_3 - 3L_1$ donnent deux fois la même ligne : $-2y + z = -1$. Il reste donc $0 = 0$.
--- etape but="Choisir l'inconnue libre" ---
$y = t$ évite les fractions : $z = 2t - 1$.
--- etape but="Remonter" ---
$x = 2 - y - z = 2 - t - (2t - 1) = 3 - 3t$.
:::

:::piege ref=K25 kp=MATH-105.C4:infinite confiance=oui titre="Infini, donc n'importe quoi ?"
--- apres ---
Une infinité de points sur une droite, et pourtant presque tout l'espace est en dehors. **Une infinité n'est pas « tout ».**
:::

:::carte ref=K26 kp=MATH-105.C4:infinite titre="Deux écritures, une même droite"
Ton livre et toi pouvez trouver des formules différentes et avoir raison tous les deux. Tout dépend de l'inconnue choisie et du point de départ. Une seule vérification compte : reporter dans l'équation.
:::

:::pont ref=K27 kp=MATH-105.C4:pivot domaine=finance titre="Le prix d'un euro promis"
Personne ne vend directement « un euro dans deux ans ». Mais les prix de deux titres le contiennent, mélangé. Le système est déjà en escalier : par où entres-tu ?
--- apres ---
Les professionnels extraient ainsi, titre après titre, la valeur d'un euro à chaque date. Presque tous les calculs de taux partent de cette liste.
:::

:::recap refs=P2,P3 kp=MATH-105.C4:infinite titre="Sans regarder"
:::

## Le pivot tranche {#S4}

:::predire ref=K28 kp=MATH-105.C4:famille confiance=oui titre="À l'œil"
Une famille est **libre** quand aucun de ses vecteurs ne se fabrique avec les autres. Regarde ces trois-là, sans rien calculer.
--- apres ---
À l'œil, on se trompe souvent. Le pivot, lui, ne devine pas : il compte.
:::

:::carte ref=K29 kp=MATH-105.C4:famille lire=prop-famille titre="Compter les pivots"
Range les vecteurs en **colonnes** et échelonne. Un pivot dans chaque colonne : famille **libre**. Un pivot dans chaque ligne : famille **génératrice**. Les deux : une base.
:::

:::exemple kp=MATH-105.C4:famille ref=K30 pourquoi_apres=1 titre="Une famille au pivot, résolu"
$\vec{u} = (1\,; 0\,; 2)$, $\vec{v} = (1\,; 1\,; 3)$, $\vec{w} = (3\,; 1\,; 7)$.
--- etape but="Ranger en colonnes" ---
$\begin{pmatrix} 1 & 1 & 3 \\ 0 & 1 & 1 \\ 2 & 3 & 7 \end{pmatrix}$
--- etape but="Échelonner" ---
$L_3 - 2L_1$ : $(0\,; 1\,; 1)$. Puis $L_3 - L_2$ : $(0\,; 0\,; 0)$. Deux pivots pour trois colonnes : la famille est liée.
--- etape but="Trouver la relation" ---
Dans l'escalier, la troisième colonne $\begin{pmatrix} 3 \\ 1 \\ 0 \end{pmatrix}$ vaut $2 \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix} + \begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix}$. Les colonnes de départ aussi : $\vec{w} = 2\vec{u} + \vec{v}$.
:::

:::estompe ref=K31 kp=MATH-105.C4:famille montrer=1 titre="Le nombre qui lie la famille"
**L'idée** : la famille est liée quand un pivot manque. Garde $k$ jusqu'au bout, sans jamais diviser par une expression qui le contient.
--- etape but="Ranger et éliminer sous le premier pivot" ---
$\begin{pmatrix} 1 & 2 & 1 \\ 1 & 3 & 3 \\ 2 & 5 & k \end{pmatrix}$, puis $L_2 - L_1$ et $L_3 - 2L_1$.
--- etape but="Éliminer sous le deuxième" ---
$(0\,; 1\,; k - 2)$ moins $(0\,; 1\,; 2)$ donne $(0\,; 0\,; k - 4)$.
--- etape but="Conclure" ---
Il manque un pivot exactement quand $k - 4 = 0$.
:::

:::carte ref=K32 kp=MATH-105.C4:famille titre="Parfois, pas besoin de pivot"
Avant de calculer, regarde les zéros. Quand deux vecteurs portent chacun leur coordonnée, les coefficients de la combinaison **se lisent**. Un bon calcul commence par un coup d'œil.
:::

:::piege ref=K33 kp=MATH-105.C4:nombre-solutions confiance=oui titre="Compter les équations"
--- apres ---
Moins d'équations que d'inconnues : jamais une solution unique. Mais autant d'équations que d'inconnues ne garantit rien non plus. **Seuls les pivots comptent.**
:::

:::carte ref=K34 kp=MATH-105.C4:nombre-solutions figure=factures-alignees titre="La facture qui manque"
Place chaque facture sur un plan : les kilomètres vers la droite, les palettes vers le haut. Les trois factures de la mission sont sur une même droite, qui passe par l'origine. Une facture utile doit en sortir.
:::

:::pont ref=K35 kp=MATH-105.C4:deux-regards domaine=pro titre="Le forfait caché"
Un prestataire annonce un total, jamais son forfait. Deux missions de durées différentes suffisent à le retrouver.
--- apres ---
Avant de négocier, demande **une** situation vraiment différente plutôt que dix devis semblables. Deux missions de même durée ne t'auraient rien appris.
:::

:::recap refs=P4 kp=MATH-105.C4:famille titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K36 kp=MATH-105.C4:pivot titre="À toi : trois sommes"
Le pivot marche. Mais les trois équations se ressemblent beaucoup : il y a plus court.
--- apres ---
Avant de lancer une méthode générale, cherche une symétrie. Elle fait souvent le travail à ta place.
:::

:::carte ref=K37 kp=MATH-105.C4:nombre-solutions titre="À toi : une infinité, vraiment ?"
Attention à la réponse qui vient toute seule. Va jusqu'au bout de la ligne.
--- apres ---
Une réponse peut être « aucune valeur ». Un énoncé qui demande « pour quelle valeur » ne promet pas qu'elle existe.
:::

:::carte ref=K38 kp=MATH-105.C4:nombre-solutions titre="À toi : autour de la table"
À trois, les sommes de voisins suffisent à tout trouver. À quatre, quelque chose se passe.
--- apres ---
La même question se pose quand on contrôle un réseau d'eau ou de trafic par ses débits : autour d'une boucle, une mesure est toujours prévisible.
:::

:::carte ref=K39 kp=MATH-105.C4:infinite titre="À toi : cent volailles"
Ce problème a plus de quinze siècles. Deux équations, trois inconnues : ne t'arrête pas au premier achat trouvé.
--- apres ---
Quand les inconnues doivent être entières, une infinité de solutions peut se réduire à quatre, à une, ou à rien.
:::

:::carte ref=K40 kp=MATH-105.C4:pivot titre="À toi : dix fois plus gros"
Tu connais la règle de croissance et une durée. Pas besoin de connaître l'ordinateur.
--- apres ---
Avant d'agrandir un modèle, demande comment son temps grandit. C'est la première question d'un ingénieur.
:::
