## Il manque 1 500 euros {#S1}

:::mission ref=K01 kp=PROB-204.C3:signe-biais retour=S6 titre="Cent vingt postes sur ton bureau"
Le directeur a tracé sa droite, la lettre est prête. Il te la tend : « Relis, et signe. » Un détail te gêne.
--- apres ---
Dans une même rue, un vendeur rapporte $2\,000$ € et en coûte $800$. La droite comparait des rues difficiles à des rues tranquilles. Avant de croire une pente, demande **qui a décidé des $x$**.
:::

:::predire ref=K02/1 kp=PROB-204.C3:a-concurrence-egale titre="Refais son calcul"
Commence par le plus simple : le directeur s'est-il trompé dans ses comptes ? Voici huit de ses boutiques.
--- apres ---
$500$ € de marge, $800$ € de salaire. Le directeur sait compter. C'est bien ce qui rend l'affaire intéressante.
:::

:::predire ref=K03 kp=PROB-204.C3:a-concurrence-egale confiance=oui titre="Inès sort deux fiches"
Inès tient une des boutiques. Elle fouille dans le même paquet de huit fiches et en pose deux sur la table.
--- apres ---
Quatre fois plus que la droite, avec les mêmes boutiques. Mais deux fiches choisies par la personne qu'elles arrangent, ce n'est pas une preuve. Il faut voir tout le paquet.
:::

:::estompe ref=K04 kp=PROB-204.C3:a-concurrence-egale montrer=1 parties=b,c titre="La colonne qui manquait"
Range les huit boutiques par nombre de concurrents, puis cherche ce qui sépare les grosses équipes des petites.
--- etape but="Garder un seul concurrent" ---
De $11\,000$ à $15\,000$ € pour deux vendeurs de plus : $2\,000$ € chacun.
--- etape but="Recommencer avec deux concurrents" ---
De $8\,000$ à $12\,000$ € : encore $2\,000$ € chacun.
--- etape but="Comparer les rues" ---
$\dfrac{1 + 2 + 2 + 3}{4} = 2$ concurrents pour les grosses équipes, contre $1$ pour les petites.
--- apres ---
Les grosses équipes se battent dans les rues les plus dures. Et qui les y a envoyées ? Relis la première carte.
:::

:::carte ref=K05/1 kp=PROB-204.C3:a-concurrence-egale lire=def-egal figure=memes-rues titre="Comparer ce qui est comparable"
En tirets, la droite du directeur mélange toutes les rues. En traits pleins, on compare **à concurrence égale**. On dit aussi **toutes choses égales par ailleurs** (*ceteris paribus*). La même idée mesure l'effet d'un concurrent : à toi de choisir ce qui reste égal.
:::

## Une machine à égaliser {#S2}

:::predire ref=K06 kp=PROB-204.C3:a-concurrence-egale titre="Trier ne suffira pas"
Le tri a démasqué la concurrence. Inès veut le refaire sur toute l'enseigne, et plus sérieusement.
--- apres ---
Une boutique par case, donc plus personne à qui la comparer. Il faut une méthode qui égalise sans trier.
:::

:::carte ref=K07/1 kp=PROB-204.C3:lire-multiple lire=def-multiple titre="Trois nombres d'un coup"
La **régression multiple** cherche les trois nombres qui rendent la somme des carrés des résidus la plus petite :
$$\hat y = \hat\beta_0 + \hat\beta_1 x + \hat\beta_2 z.$$
$\hat\beta_1$ est l'effet estimé d'un vendeur de plus, **à nombre de concurrents égal**. $z$ s'appelle une **variable de contrôle**.
:::

:::classer ref=K08 kp=PROB-204.C3:lire-multiple titre="Trois nombres sans étiquette"
Avant de toucher au tableur, entraîne-toi à démasquer ses réponses. Où va chaque nombre ?
--- apres ---
Le tableur les écrit vraiment sans étiquette, et à l'envers : dernière colonne d'abord, constante à la fin. Qui lit trop vite donne aux vendeurs l'effet des concurrents.
:::

:::fichier nom=boutiques.csv corrige=boutiques-corrige.xlsx ref=K09 kp=PROB-204.C3:lire-multiple titre="Les 120 boutiques, pour de bon"
Tape `DROITEREG(D2:D121 ; B2:C121 ; VRAI ; VRAI)`. Si ton tableur ne connaît pas ce nom, essaie `LINEST`. Puis souviens-toi de l'ordre.
--- apres ---
Avec les vendeurs seuls, ce même fichier donne $500$ €. Pas une ligne n'a changé : seulement la question posée.
:::

:::exemple ref=K10 kp=PROB-204.C3:lire-multiple pourquoi_apres=3 titre="Une phrase que personne ne pourra attaquer"
Le directeur demande une ligne pour son rapport. Construis-la mot par mot.
--- etape but="Donner l'unité" ---
« Un vendeur de plus va avec $2\,025$ € de marge en plus **par semaine**… »
--- etape but="Dire ce qui est égal" ---
« … **à nombre de concurrents égal**… » : c'est tout ce que le calcul a égalisé.
--- etape but="Rester modeste" ---
« … **en moyenne**, dans nos $120$ boutiques. »
--- etape but="Éviter le mot de trop" ---
« Va avec », pas « fait gagner » : le calcul ne sait pas ce qui manque encore.
:::

:::piege ref=K11 kp=PROB-204.C3:lire-multiple confiance=oui titre="« Toutes choses », vraiment toutes ?"
--- apres ---
« Toutes choses égales » est la petite ligne en bas du contrat. Elle ne couvre que les colonnes du tableau. Alors, faut-il ajouter une colonne pour tout ce qui existe ?
:::

:::pont ref=K12 kp=PROB-204.C3:variable-oubliee domaine=physique titre="Le fil et la salle qui chauffe"
En travaux pratiques, le problème est le même, mais tu as plus de pouvoir : c'est toi qui choisis l'ordre des mesures.
--- apres ---
Tenir constant, mesurer puis contrôler, tirer au sort : trois façons d'égaliser. Répéter la même erreur dix fois ne fait que la rendre plus précise.
:::

:::recap refs=K05,K07 titre="Sans regarder"
:::

## Des suspects et des alibis {#S3}

:::predire ref=K13 kp=PROB-204.C3:variable-oubliee confiance=oui titre="La pluie au banc des accusés"
Impossible de mesurer tout ce qui existe. Il faut donc savoir quels oublis sont graves. Premier suspect : la pluie.
--- apres ---
La pluie avait un **mobile** : elle agit sur la marge. Mais elle n'a pas choisi son camp. Pour fausser une pente, il faut encore autre chose.
:::

:::carte ref=K14/1 kp=PROB-204.C3:variable-oubliee lire=prop-deux-conditions figure=triangle titre="Un mobile, et une présence"
Une **variable oubliée** (*omitted variable*) fausse la pente si elle agit sur $y$ **et** si elle varie avec $x$. Ce second lien se mesure : $\delta$ (« delta ») est la pente de $z$ sur $x$, ce que $z$ gagne en moyenne quand $x$ augmente de $1$.
:::

:::classer ref=K15 kp=PROB-204.C3:variable-oubliee titre="Cinq suspects, un par un"
Un mobile **et** une présence, sinon tu relâches. Rends ton verdict.
--- apres ---
Deux coupables sur cinq. Tu peux oublier la grève et les casiers. Mais pour le passage et la surface, le directeur demandera : « La droite se trompe, d'accord. Dans quel sens ? »
:::

:::predire ref=K16 kp=PROB-204.C3:signe-biais confiance=oui titre="Moins de pompiers, moins de dégâts ?"
Un maire a lu ces chiffres. Il propose d'envoyer moins de pompiers.
--- apres ---
Pour les pompiers, la droite est trop **grande**. Pour les vendeurs, elle était trop **petite**. Même oubli, deux sens opposés : qu'est-ce qui décide ?
:::

:::carte ref=K17 kp=PROB-204.C3:signe-biais lire=prop-signe figure=quatre-cases titre="Le détour"
Quand $x$ monte, $z$ bouge avec, et $z$ pousse $y$. La pente courte (sans $z$) compte ce détour en plus. Un détour qui pousse $y$ vers le haut la rend trop grande ; vers le bas, trop petite. Suis le détour dans chaque case vide.
:::

:::classer ref=K18 kp=PROB-204.C3:signe-biais titre="Quatre affaires à classer"
Deux questions, toujours les mêmes : que fait la variable oubliée à $y$ ? Et que fait-elle quand $x$ monte ?
--- apres ---
Dans la dernière affaire, le niveau de départ compte énormément, et son oubli ne fausse rien. Garde cette idée : elle va servir au directeur.
:::

:::piege ref=K19 kp=PROB-204.C3:signe-biais confiance=oui titre="Les kilomètres ou les années ?"
La fleuriste avait deux colonnes qui montaient ensemble, et une seule droite. Les voici enfin dans le même calcul.
--- apres ---
« Trop petite » fait hésiter tout le monde avec des nombres négatifs. Dis-le en mots : « sans l'âge, on accuse trop les kilomètres ».
:::

:::carte ref=K20 kp=PROB-204.C3:signe-biais titre="À toi : l'enquête à l'envers"
D'habitude, on connaît le suspect et on cherche le sens de l'erreur. Cette fois, tu vois l'erreur, et tu en déduis ce qu'a fait le suspect.
:::

:::recap refs=K14,K02 titre="Sans regarder"
:::

## La reconstitution {#S4}

:::predire ref=K21 kp=PROB-204.C3:taille-biais titre="Refaire le trajet de l'erreur"
Tu sais que la droite des vendeurs est trop petite. Peux-tu retrouver son chiffre exact, sans refaire la régression ?
--- apres ---
$500$ € : la pente du directeur, au centime près. Les $1\,500$ € disparus étaient un demi-concurrent, caché derrière chaque vendeur.
:::

:::carte ref=K22/1 kp=PROB-204.C3:taille-biais lire=prop-biais figure=deux-chemins titre="Le biais, en une multiplication"
$$\text{pente courte} = \beta_1 + \beta_2\,\delta$$
Le **biais** est $\beta_2\,\delta$ : l'effet de la variable oubliée, multiplié par ce qu'elle gagne quand $x$ augmente de $1$. Les unités suivent : des € par concurrent, fois des concurrents par vendeur, donnent des € par vendeur.
:::

:::estompe ref=K23 kp=PROB-204.C3:taille-biais montrer=1 parties=b,c titre="Pourquoi ça tombe juste"
Coïncidence ? Coupe une marge en morceaux, et mesure de combien chacun penche.
--- etape but="Le morceau des vendeurs" ---
De $3\,000$ à $9\,000$ € pour quatre vendeurs : il penche de $1\,500$ €. C'est $\beta_1$.
--- etape but="Le morceau des concurrents" ---
De $-1\,000$ à $-3\,000$ € pour quatre vendeurs : il penche de $-500$ €. C'est $\beta_2\,\delta$.
--- etape but="La marge entière" ---
De $7\,000$ à $11\,000$ € : elle penche de $1\,000$ €, soit $1\,500 - 500$.
--- apres ---
Voilà toute la démonstration : **la pente d'une somme est la somme des pentes**. La constante ne penche pas. Le hasard $\varepsilon$ serait un morceau de plus ; sans lien avec $x$, il ne penche pas non plus, en moyenne.
:::

:::manipuler modele=fonction famille=affine ref=K24 kp=PROB-204.C3:taille-biais m=-3000 p=2000 x=-1 x_min=-1 x_max=1 x_pas=0.1 niveau=800 y_min=-2000 y_max=6000 nom_x="concurrents en plus" nom_y="pente courte" unite_y=€ masquer=antecedent sans=racines,formule titre="À partir d'où licencie-t-on à tort ?"
En abscisse, $\delta$. En hauteur, la pente que lira le directeur. Pars de la gauche, où les équipes sont dans les rues calmes, et descends jusqu'au salaire.
--- apres ---
Continue vers la droite. Après $0{,}67$, la pente devient négative : chaque vendeur semble **détruire** de la marge, alors qu'il en rapporte $2\,000$ €. Un oubli peut renverser un signe.
:::

:::piege ref=K25 kp=PROB-204.C3:taille-biais confiance=oui titre="Avec cent fois plus de boutiques ?"
--- apres ---
C'est même pire. Avant, l'erreur type invitait à la prudence. Maintenant, la réponse fausse a l'air certaine. Plus de données réduisent le tremblement, pas le biais.
:::

:::estompe ref=K26 kp=PROB-204.C3:taille-biais montrer=1 parties=b,c titre="La rivale embauche à tour de bras"
De l'autre côté de la rue, une enseigne lit $1\,600$ € par vendeur, et recrute. Vérifie avant de l'imiter.
--- etape but="Trouver le sens" ---
Un concurrent retire de la marge, et il y en a moins là où l'équipe est grosse. Deux signes moins : pente trop grande.
--- etape but="Trouver la taille" ---
$-2\,500 \times (-0{,}4) = 1\,000$ € de trop.
--- etape but="Corriger" ---
$1\,600 - 1\,000 = 600$ € par vendeur, pour un salaire de $800$ €.
--- apres ---
Le même oubli pousse une enseigne à licencier à tort, et l'autre à embaucher à perte.
:::

:::pont ref=K27 kp=PROB-204.C3:taille-biais domaine=finance titre="Couvrir une compagnie aérienne"
Un gérant détient des actions d'une compagnie aérienne et veut se protéger d'une baisse du marché. Sa pente sur le marché, le **bêta**, lui dit combien d'indice vendre.
--- apres ---
Il ne couvre que le marché ? La pente courte, $1$, est la bonne. Il couvre déjà le pétrole ? Il lui faut $1{,}2$. La pente courte n'est pas fausse : elle répond à une autre question.
:::

:::pont ref=K28 kp=PROB-204.C3:variable-oubliee domaine=ia titre="La colonne qu'on a effacée"
Ici, l'oubli est volontaire, et part d'une bonne intention. Regarde où passe l'effet.
--- apres ---
Effacer une colonne n'efface pas ce que ses voisines savent d'elle. Pour vérifier un logiciel, on compare ses décisions entre les âges : il faut donc garder la colonne, au moins pour le contrôle.
:::

:::predire ref=K29 kp=PROB-204.C3:variable-oubliee titre="Et si le hasard avait choisi ?"
Contrôler les concurrents a sauvé $120$ postes. Mais le passage, lui, n'a pas été mesuré. Existe-t-il une parade contre **tous** les oublis à la fois ?
--- apres ---
La régression n'égalise que ce qu'on a mesuré. Le tirage au sort égalise aussi, en moyenne, ce à quoi personne n'a pensé. Quand on peut tirer au sort, on gagne d'avance.
:::

:::python kp=PROB-204.C3:taille-biais titre="Facultatif : deux directeurs, la même ville"
```python
def pente(x, y):
    mx = sum(x) / len(x)
    my = sum(y) / len(y)
    haut = 0
    bas = 0
    for i in range(len(x)):
        haut = haut + (x[i] - mx) * (y[i] - my)
        bas = bas + (x[i] - mx) ** 2
    return haut / bas

vendeurs = [2, 2, 2, 2, 4, 4, 4, 4]
# concurrents : renforts choisis, puis équipes réparties partout
choisi = [0, 1, 1, 2, 1, 2, 2, 3]
croise = [0, 1, 2, 3, 0, 1, 2, 3]
for rues in [choisi, croise]:
    marge = []
    for i in range(8):
        marge.append(10000 + 2000 * vendeurs[i] - 3000 * rues[i])
    # delta, puis la pente courte
    print(pente(vendeurs, rues), pente(vendeurs, marge))
```
```sortie
0.5 500.0
0.0 2000.0
```
--- apres ---
Les vendeurs n'ont pas changé, les concurrents non plus : seule leur répartition a bougé. Change `choisi` pour fabriquer une pente négative.
:::

:::recap refs=K22,K07 titre="Sans regarder"
:::

## Deux jumelles {#S5}

:::predire ref=K30 kp=PROB-204.C3:jumelles confiance=oui titre="Les rayons coûtent-ils de l'argent ?"
Fort de ton succès, un collègue ajoute des colonnes partout. Il t'apporte un résultat étrange.
--- apres ---
Seule, la surface était bien connue. Une colonne de plus, et tout tremble sept fois plus. Que s'est-il passé ?
:::

:::manipuler modele=combinaison ref=K31 kp=PROB-204.C3:jumelles ux=1 uy=2 vx=1 vy=2 wx=2 wy=4 a=0 a_min=-5 a_max=5 a_pas=1 b=0 b_min=-5 b_max=5 b_pas=1 nom_a=b₁ nom_b=b₂ titre="Trouve la bonne réponse. Puis une autre."
Première boutique en abscisse, seconde en ordonnée : la flèche doit atteindre leurs marges, $(2 ; 4)$. Règle $b_1$ et $b_2$. Quand tu y es, cherche un **autre** couple qui marche aussi.
--- apres ---
$(1 ; 1)$, $(5 ; -3)$, $(-2 ; 4)$ : mêmes prévisions, histoires opposées. Les données fixent la **somme**, pas le partage. Entre deux jumelles, le calcul choisit presque au hasard.
:::

:::carte ref=K32/1 kp=PROB-204.C3:jumelles lire=def-jumelles titre="Le prix de la ressemblance"
Deux variables presque proportionnelles sont dites **colinéaires**. Si $r$ est leur corrélation, l'erreur type de chaque coefficient est multipliée, à bruit égal, par
$$\dfrac{1}{\sqrt{1 - r^2}}.$$
Avec $r = 0{,}99$, comme la surface et les rayons : par $7$ environ.
:::

:::piege ref=K33 kp=PROB-204.C3:jumelles confiance=oui titre="Deux « non significatif » d'un coup"
--- apres ---
Deux remèdes : garder une seule des deux colonnes, ou ne poser que les questions où elles bougent ensemble. Essaie le second.
:::

:::carte ref=K34/1 kp=PROB-204.C3:jumelles titre="À toi : la boutique s'agrandit"
Quand une boutique grandit, sa surface et ses rayons grandissent ensemble. Cette question-là, le tableau sait y répondre.
--- apres ---
La surface seule donnait $210$ € elle aussi, avec une erreur type de $27$. Séparés, les deux coefficients étaient illisibles ; ensemble, ils disent la même chose qu'au début.
:::

:::travail duree=15 titre="Démonte un titre de presse"
Trouve un titre du genre « Ceux qui font ceci sont plus cela » : sport et santé, lecture et notes, café et longévité. Mène l'enquête en cinq lignes.
--- grille ---
- $x$ et $y$ sont nommés, avec leur unité.
- Une variable oubliée est nommée, et n'est pas une conséquence de $x$.
- Ses deux liens sont écrits : avec $x$, puis avec $y$.
- Le sens de l'erreur est donné en mots : le titre exagère, ou cache.
- Une façon de vérifier est proposée : contrôler, ou tirer au sort.
:::

## Comme en entretien {#S6}

:::carte ref=K35 kp=PROB-204.C3:signe-biais confiance=oui titre="À toi : les cours qui font baisser les notes"
On ne te demande pas si le proviseur a tort. On te demande de dire pourquoi, avec le bon mot pour le sens.
--- apres ---
**À dire** : « Ceux qui prennent des cours partent souvent de plus bas. La pente leur met ce retard sur le dos : l'effet réel est meilleur que $-1{,}2$, et peut-être positif. »
:::

:::carte ref=K36/1 kp=PROB-204.C3:taille-biais titre="À toi : trois nombres au tableau"
L'examinateur écrit trois nombres et efface le quatrième. Aucune donnée, aucun tableur.
--- apres ---
**À dire** : « Courte moins longue, c'est le biais. Le biais, c'est l'effet cherché multiplié par le lien avec $x$. Je divise. »
:::

:::carte ref=K37 kp=PROB-204.C3:variable-oubliee titre="À toi : le contrôle de trop"
Tu as passé un chapitre à ajouter des variables. L'examinateur veut savoir si tu sais t'arrêter.
--- apres ---
**À dire** : « Amener des clients, c'est le travail du vendeur. Je contrôle ce qui précède la décision, pas ce qu'elle produit. »
:::

:::carte ref=K38 kp=PROB-204.C3:lire-multiple confiance=oui titre="À toi : le numéro de téléphone"
« Votre collègue a ajouté une variable et le modèle s'est amélioré. Vous validez ? »
--- apres ---
**À dire** : « $R^2$ monte même avec une colonne absurde. Je demande plutôt si la variable manquait : agit-elle sur $y$, et varie-t-elle avec $x$ ? »
:::

:::carte ref=K39 kp=PROB-204.C3:taille-biais titre="À toi : la facture de la lettre"
Le directeur attend toujours ta signature. Donne-lui un montant.
--- apres ---
**À dire** : « Vous comptiez économiser $36\,000$ € par semaine ; à concurrence égale, vous en perdriez $144\,000$. Réserve : j'ai égalisé les concurrents, pas le passage. Avant de toucher aux équipes, essayons sur quelques boutiques tirées au sort. »
:::
