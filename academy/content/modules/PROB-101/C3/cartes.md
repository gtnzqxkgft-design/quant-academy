## Favorables sur possibles {#S1}

:::mission ref=K01 kp=PROB-101.C3:collisions retour=S5 titre="Vingt-trois personnes, un même anniversaire"
Réponds d'instinct, avec ta confiance. À la fin du chapitre, tu sauras le calculer, et surtout pourquoi l'instinct se trompe ici.
--- apres ---
Quand on compare beaucoup de choses **entre elles**, les coïncidences sont la règle. Un quant qui compare des milliers de séries de prix en trouve forcément deux qui bougent ensemble, sans aucune raison.
:::

:::predire ref=K02 kp=PROB-101.C3:choisir-univers confiance=oui titre="Un pile et un face"
Deux piles, deux faces, un de chaque : trois résultats. Et donc ?
--- apres ---
Le comptage n'est pas faux, mais les trois résultats ne se valent pas : « un de chaque » se produit de deux façons.
:::

:::carte ref=K03 kp=PROB-101.C3:equiprobabilite lire=prop-equiproba titre="Favorables sur possibles"
Quand toutes les issues ont la **même** probabilité :
$$P(A) = \dfrac{\text{nombre d'issues favorables}}{\text{nombre d'issues possibles}}.$$
Dé équilibré, carte tirée au hasard, urne bien mélangée : ces mots annoncent l'équiprobabilité.
:::

:::exemple kp=PROB-101.C3:choisir-univers ref=K04 pourquoi_apres=1 titre="Un écart de 1 entre deux dés, résolu"
On lance deux dés équilibrés. Quelle est la probabilité que leurs résultats diffèrent de $1$ ?
--- etape but="Choisir des issues qui se valent" ---
Les $36$ couples (premier dé ; second dé).
--- etape but="Compter les favorables" ---
$(1 ; 2)$, $(2 ; 3)$, $(3 ; 4)$, $(4 ; 5)$, $(5 ; 6)$, et les cinq couples inversés : $10$.
--- etape but="Diviser" ---
$\dfrac{10}{36} = \dfrac{5}{18} \approx 0{,}28$.
:::

:::estompe ref=K05 kp=PROB-101.C3:equiprobabilite montrer=1 parties=b,c titre="Acheteur et vendeur, avec de l'aide"
L'univers est compté. Trouve les couples où la banque A intervient.
--- etape but="Compter l'univers" ---
$5$ acheteurs, puis $4$ vendeurs : $20$ couples.
--- etape but="Compter les favorables" ---
A achète : $4$ couples. A vend : $4$ couples. Total : $8$.
--- etape but="Diviser" ---
$\dfrac{8}{20} = \dfrac{2}{5}$.
:::

:::piege ref=K06 kp=PROB-101.C3:choisir-univers confiance=oui titre="Une chance sur deux ?"
--- apres ---
« Ça arrive ou ça n'arrive pas » donne deux cas, jamais une probabilité. Il faut des issues qui se valent, ou des observations.
:::

:::pont ref=K07 kp=PROB-101.C3:equiprobabilite domaine=maths titre="Une seule case de trop"
Une roulette à un seul zéro : $18$ cases rouges, $18$ noires, une verte.
--- apres ---
$48{,}65\ \%$ au lieu de $50\ \%$ : personne ne le sent en jouant une soirée. Sur des milliers de tours, cet écart devient un revenu régulier. Un petit avantage répété très souvent, c'est aussi le métier d'un teneur de marché (*market maker*).
:::

:::recap refs=K03,P1 titre="Sans regarder"
:::

## Compter des tirages {#S2}

:::predire ref=K08 kp=PROB-101.C3:tirages confiance=oui titre="Deux gagnants sur dix"
Quatre bons titres parmi dix, et tu en prends deux au hasard.
--- apres ---
Prendre un bon titre est facile. En prendre deux est bien plus rare. Un gérant qui choisit bien plusieurs fois de suite est peut-être doué, peut-être chanceux : il faut compter pour le savoir.
:::

:::carte ref=K09 kp=PROB-101.C3:tirages figure=urne lire=def-tirage titre="Avec remise, sans remise"
**Avec remise**, l'urne redevient la même avant chaque tirage. **Sans remise**, ce qui est sorti ne revient pas : l'urne change. Tirer plusieurs objets ensemble, c'est tirer sans remise, sans regarder l'ordre.
:::

:::exemple kp=PROB-101.C3:tirages ref=K10 pourquoi_apres=2 titre="Exactement un défaut, résolu"
Exemple fictif. Sur $12$ obligations, $3$ vont faire défaut. On en tire $4$ au hasard. Quelle est la probabilité qu'**exactement une** fasse défaut ?
--- etape but="Compter les tirages" ---
$\binom{12}{4} = 495$.
--- etape but="Compter les favorables" ---
Une mauvaise parmi $3$, et trois bonnes parmi $9$ : $\binom{3}{1} \times \binom{9}{3} = 3 \times 84 = 252$.
--- etape but="Diviser" ---
$\dfrac{252}{495} \approx 0{,}51$ : une fois sur deux.
:::

:::estompe ref=K11 kp=PROB-101.C3:tirages montrer=1 parties=b,c titre="Deux dossiers contrôlés, avec de l'aide"
Les tirages sont comptés. Continue.
--- etape but="Compter les tirages" ---
$\binom{8}{2} = 28$.
--- etape but="Compter les favorables" ---
$\binom{5}{2} = 10$ paires de dossiers complets.
--- etape but="Diviser" ---
$\dfrac{10}{28} \approx 0{,}36$.
:::

:::piege ref=K12 kp=PROB-101.C3:tirages confiance=oui titre="Vingt-quatre sur trente-cinq ?"
--- apres ---
Deux façons justes : tout compter **avec** ordre, ou tout compter **sans** ordre. Mélanger les deux est l'erreur la plus fréquente sur les tirages.
:::

:::carte ref=K13 kp=PROB-101.C3:tirages titre="À toi de jouer, sans aide"
Trois lignes suffisent : compter les tirages, compter les favorables, diviser. Pense à ce qui **complète** le tirage.
:::

:::recap refs=K09,P2 titre="Sans regarder"
:::

## Au moins un {#S3}

:::manipuler modele=frequence famille=piece ref=K14 kp=PROB-101.C3:au-moins-un titre="Quatre lancers pour un six" confiance=oui p=0.5177 nom_a=six nom_b=aucun graine=15 n=0 n_min=0 n_max=2000 n_pas=50 masquer=probabilite experience="quatre lancers d'un dé"
Chaque partie compte quatre lancers. Joues-en $2\,000$, puis décide : la fréquence penche-t-elle assez pour conclure ?
--- apres ---
Même $2\,000$ parties ne départagent pas franchement $51{,}8\ \%$ de $50\ \%$. Un avantage de deux points ne se voit presque pas en jouant : il se calcule.
:::

:::exemple kp=PROB-101.C3:au-moins-un ref=K15 pourquoi_apres=1 titre="Passer par « aucun », résolu"
Dans un jeu de $32$ cartes, dont $4$ as, on tire une carte, on la remet, et on recommence : six tirages. Probabilité d'au moins un as ?
--- etape but="Prendre le contraire" ---
« Aucun as en six tirages. »
--- etape but="Le calculer" ---
Chaque tirage évite les as avec une probabilité de $\dfrac{28}{32} = \dfrac{7}{8}$, sans dépendre des autres : on multiplie, $\left(\dfrac{7}{8}\right)^6 \approx 0{,}449$.
--- etape but="Retirer de 1" ---
$1 - 0{,}449 = 0{,}551$.
:::

:::estompe ref=K16 kp=PROB-101.C3:au-moins-un montrer=1 parties=b,c titre="Cinq capteurs en orbite, avec de l'aide"
Un capteur sur dix tombe en panne. Le premier calcul est fait.
--- etape but="Un capteur fonctionne" ---
$1 - 0{,}1 = 0{,}9$.
--- etape but="Les cinq fonctionnent" ---
$0{,}9^5 \approx 0{,}59$.
--- etape but="Au moins une panne" ---
$1 - 0{,}59 = 0{,}41$.
:::

:::piege ref=K17 kp=PROB-101.C3:au-moins-un confiance=oui titre="Six lancers, donc un six"
--- apres ---
Additionner des chances compte plusieurs fois les parties où l'événement arrive plusieurs fois. Dès que tu lis « au moins un », pense « un moins aucun ».
:::

:::manipuler modele=fonction famille=exponentielle ref=K18 kp=PROB-101.C3:au-moins-un titre="Tôt ou tard" confiance=oui u0=1 taux=-0.02 niveau=0.5 x=10 x_min=0 x_max=60 x_pas=1 y_min=0 y_max=1 nom_x=jours nom_y="aucune panne" masquer=antecedent
La courbe donne la probabilité de n'avoir eu **aucune** panne. Avance jusqu'à passer sous $0{,}5$.
--- apres ---
Deux chances sur cent par jour paraissent peu. Mais en un an, une panne devient presque certaine : $1 - 0{,}98^{365} \approx 99{,}9\ \%$. Ce qui peut arriver finit par arriver.
:::

:::pont ref=K19 kp=PROB-101.C3:au-moins-un domaine=finance titre="Chercher longtemps, trouver par hasard"
Aucune de ces stratégies ne vaut quoi que ce soit, et l'équipe ne le sait pas encore.
--- apres ---
Une stratégie « à $5\ \%$ de hasard » n'est rassurante que si elle a été **la seule** testée. Avant de croire un résultat, demande combien d'autres ont été essayés.
:::

:::pont ref=K20 kp=PROB-101.C3:au-moins-un domaine=finance titre="Que vaut un contrôle par sondage ?"
Un auditeur ne lit pas tout : il tire quelques dossiers.
--- apres ---
Un contrôle qui ne trouve rien ne prouve pas qu'il n'y a rien. Il dit seulement que les erreurs, s'il y en a, ne sont pas très nombreuses.
:::

:::carte ref=K21 kp=PROB-101.C3:collisions figure=anniversaires lire=prop-collisions titre="Les paires, pas les personnes"
Chaque **paire** est une occasion de coïncidence. Un groupe deux fois plus grand contient environ quatre fois plus de paires. C'est pour cela que la courbe monte si vite.
:::

:::exemple kp=PROB-101.C3:collisions ref=K22 pourquoi_apres=1 titre="Cinq amis, douze mois, résolu"
Cinq amis, mois de naissance équiprobables. Quelle est la probabilité que deux au moins soient nés le même mois ?
--- etape but="Prendre le contraire" ---
« Les cinq mois sont tous différents. »
--- etape but="Placer les amis un par un" ---
$\dfrac{12}{12} \times \dfrac{11}{12} \times \dfrac{10}{12} \times \dfrac{9}{12} \times \dfrac{8}{12} \approx 0{,}38$.
--- etape but="Retirer de 1" ---
$1 - 0{,}38 = 0{,}62$ : plus d'une chance sur deux, avec cinq personnes seulement.
:::

:::python kp=PROB-101.C3:collisions titre="Prédis la sortie : trois personnes, dix chiffres"
```python
p = 1
for k in range(3):
    p = p * (10 - k) / 10
print(round(1 - p, 2))
```
```sortie
0.28
```
--- apres ---
Trois personnes choisissent un chiffre au hasard : voilà la probabilité que deux au moins choisissent le même. Remplace $10$ par $365$ et $3$ par $40$ : Python affiche $0.89$. À $40$ personnes, un anniversaire commun est presque la règle.
:::

:::pont ref=K23 kp=PROB-101.C3:collisions domaine=info titre="Quand deux fichiers portent le même numéro"
$4{,}3$ milliards de numéros possibles : on se croit tranquille pour longtemps.
--- apres ---
Pour éloigner les doublons, on allonge le numéro : deux fois plus de chiffres, et la coïncidence attend un nombre de fichiers élevé au carré.
:::

:::recap refs=K21,P3 kp=PROB-101.C3:au-moins-un titre="Sans regarder"
:::

## Des issues inégales {#S4}

:::predire ref=K24 kp=PROB-101.C3:issues-inegales confiance=oui titre="Un dé pipé"
La règle « favorables sur possibles » ne marche plus. Que reste-t-il ?
--- apres ---
La règle du total. Elle est vraie pour toutes les expériences, équilibrées ou non.
:::

:::carte ref=K25 kp=PROB-101.C3:issues-inegales lire=prop-issues titre="Additionner les issues"
Quand les issues n'ont pas la même probabilité, on ne compte plus, on **additionne** : la probabilité d'un événement est la somme de celles de ses issues. L'équiprobabilité n'est qu'un cas particulier.
:::

:::exemple kp=PROB-101.C3:issues-inegales ref=K26 pourquoi_apres=1 titre="Des poids aux probabilités, résolu"
Trois résultats : le premier est deux fois plus probable que le deuxième, lui-même deux fois plus probable que le troisième.
--- etape but="Donner des poids" ---
$4$, $2$ et $1$ : le plus petit vaut $1$, et on remonte.
--- etape but="Diviser par le total" ---
$4 + 2 + 1 = 7$, donc $\dfrac{4}{7}$, $\dfrac{2}{7}$ et $\dfrac{1}{7}$.
--- etape but="Vérifier" ---
$\dfrac{4}{7} + \dfrac{2}{7} + \dfrac{1}{7} = 1$, et les proportions sont respectées.
:::

:::estompe ref=K27 kp=PROB-101.C3:issues-inegales montrer=1 parties=b,c titre="Un dé qui préfère les impairs, avec de l'aide"
Le poids total est trouvé. Additionne.
--- etape but="Peser les faces" ---
Trois faces de poids $2$, trois de poids $1$ : total $9$. Donc $P(1) = \dfrac{2}{9}$.
--- etape but="Face impaire" ---
$\dfrac{2}{9} + \dfrac{2}{9} + \dfrac{2}{9} = \dfrac{2}{3}$.
--- etape but="Au moins 5" ---
$P(5) + P(6) = \dfrac{2}{9} + \dfrac{1}{9} = \dfrac{1}{3}$.
:::

:::piege ref=K28 kp=PROB-101.C3:issues-inegales confiance=oui titre="Le rouge est dû"
--- apres ---
« Il est bien descendu, il va forcément remonter » est la même erreur appliquée à une action. Si les cours ont une mémoire, elle se **mesure** sur des données : c'est le travail d'un quant, pas une évidence.
:::

:::piege ref=K29 kp=PROB-101.C3:choisir-univers confiance=oui titre="Un, deux, trois, quatre, cinq"
--- apres ---
Une suite précise et un **type** de suite sont deux événements différents. Le premier a la probabilité d'une issue, le second celle de toutes les issues qui lui ressemblent.
:::

:::carte ref=K30 kp=PROB-101.C3:issues-inegales titre="À toi : la pièce truquée"
Liste les issues favorables, calcule la probabilité de **chacune**, puis additionne. Un arbre à deux étages aide à n'en oublier aucune.
:::

:::recap refs=K25,P4 titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::piege ref=K31 kp=PROB-101.C3:choisir-univers confiance=oui titre="Trois fourmis sur un triangle"
--- apres ---
Vu de loin, le problème parle de fourmis. En réalité, c'est « lancer trois pièces et obtenir trois côtés identiques ».
:::

:::piege ref=K32 kp=PROB-101.C3:tirages confiance=oui titre="Deux cartes de la même couleur"
--- apres ---
Avant d'accepter un pari, cherche ce que l'autre sait et que tu ne vois pas : ici, la carte qui manque.
:::

:::piege ref=K33 kp=PROB-101.C3:au-moins-un confiance=oui titre="Le plus grand des trois dés"
--- apres ---
« Le plus grand vaut $6$ », « au moins un vaut $6$ », « tous ne sont pas sous $6$ » : trois phrases, un seul calcul. Reformuler est souvent la moitié du travail.
:::

:::piege ref=K34 kp=PROB-101.C3:tirages confiance=oui titre="Quatre lettres, quatre enveloppes"
--- apres ---
Une réponse exacte pour $3$, puis pour $4$ : essayer de petits cas est la meilleure réponse à « je ne sais pas par où commencer ».
:::

:::piege ref=K35 kp=PROB-101.C3:choisir-univers confiance=oui titre="Le passager qui a perdu son billet"
--- apres ---
Cent passagers ou deux, même réponse. Quand un nombre énorme apparaît dans un énoncé, demande-toi s'il sert à quelque chose.
:::

:::piege ref=K36 kp=PROB-101.C3:equiprobabilite confiance=oui titre="Il n'y a pas de meilleur dé"
--- apres ---
A bat B, B bat C, C bat A : aucun classement n'est possible. En finance non plus, « meilleur » n'a pas de sens sans dire **contre quoi** l'on se compare.
:::
