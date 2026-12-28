## Il manque un nombre {#S1}

:::mission ref=K01 kp=PORT-201.C1:variance-deux retour=S5 titre="La case vide"
Premier jour de stage chez un conseiller. Il te tend une fiche où tout est rempli, sauf une case. La **volatilité** (*volatility*) est l'écart-type du rendement sur un an. Réponds au jugé et indique ta confiance.
--- apres ---
Le nombre manquant était la **covariance** : $-0{,}0128$. Elle appartient au couple, pas à l'un des deux titres, et aucune fiche ne la porte. Avec elle, la réponse tombe : exactement $12$ %, moins que chacun des deux.
:::

:::predire ref=K02 kp=PORT-201.C1:rendement titre="Une année à la fois"
Avant le risque, le gain. Un seul pétrole, trois avenirs : l'un des deux titres le brûle, l'autre le vend.
--- apres ---
En récession, les deux baissent. L'année où le pétrole flambe, Brumor sauve tout. Autant d'euros des deux côtés : une simple moyenne suffit. Mais la pilote aime bien son ancien employeur, et voudrait lui laisser trois fois plus d'argent.
:::

:::carte ref=K03 kp=PORT-201.C1:rendement lire=def-poids titre="Trois fois plus d'un côté"
Le **poids** (*weight*) d'un titre est sa part de l'argent : $15\,000$ € sur $60\,000$, c'est $0{,}25$. Le rendement du portefeuille est la moyenne **pondérée** : $R_p = w_1R_1 + w_2R_2$. En espérance aussi : $E(R_p) = w_1E(R_1) + w_2E(R_2)$.
:::

:::piege ref=K04 kp=PORT-201.C1:rendement confiance=oui titre="Une année de montagnes russes"
Tu as sans doute déjà vu ces deux pourcentages ensemble. Regarde bien qui les subit.
--- apres ---
D'un titre à l'autre, la même année, on **ajoute** des euros. D'une année à la suivante, sur le même argent, on **multiplie**. Les gains se mélangent donc très bien. Et les risques ?
:::

:::estompe ref=K05 kp=PORT-201.C1:variance-deux montrer=1 titre="La volatilité, par la force"
On traite l'ensemble comme un seul titre. Il a trois années possibles : on sait calculer un écart-type.
--- etape but="Altavol seul, pour comparer" ---
Ses écarts à $8$ % : $-16$, $+16$, $-16$ points. Tous les carrés valent $256$. Variance $256$, volatilité $\sqrt{256} = 16$ %.
--- etape but="Les écarts de l'ensemble" ---
Flambe : $21 - 9 = 12$. Stable : $13 - 9 = 4$. Récession : $-11 - 9 = -20$ points.
--- etape but="La moyenne des carrés" ---
$0{,}25 \times 144 + 0{,}5 \times 16 + 0{,}25 \times 400 = 144$ points$^2$.
--- etape but="La racine" ---
$\sqrt{144} = 12$ %.
--- apres ---
Elle a acheté un titre **plus agité** qu'Altavol, et l'ensemble est plus calme que les deux. Reste un souci : si elle change d'avis sur la dose, tout est à refaire. On veut le nombre qui explique ce $12$.
:::

:::predire ref=K06 kp=PORT-201.C1:covariance titre="Deux paires de jumeaux"
Quatre fiches identiques, deux risques opposés. La différence se cache dans le tableau. Quel calcul la voit ?
--- apres ---
$+100$ pour A, $-100$ pour B. Un seul signe change, et le risque passe de $10$ % à zéro. Tu tiens le nombre qui manque sur la fiche. Il porte un nom.
:::

## Mesurer deux mouvements ensemble {#S2}

:::carte ref=K07 kp=PORT-201.C1:covariance lire=def-covariance figure=rectangles-signes titre="Trois années, trois rectangles"
La **covariance** est la moyenne des produits des deux **écarts à la moyenne**. On la note $\mathrm{Cov}(X, Y)$ ou $\sigma_{12}$. Ici, chaque année est un rectangle : en largeur l'écart d'Altavol, en hauteur celui de Brumor. L'aire compte en plus si les deux écarts ont le même signe, en moins sinon.
:::

:::classer ref=K08 kp=PORT-201.C1:covariance titre="Vers le haut ou vers le bas ?"
Cinq années, cinq produits d'écarts. La première est plus sournoise qu'elle n'en a l'air.
--- apres ---
On ne demande pas si un titre gagne. On demande s'il fait **mieux que d'habitude**. C'est la moitié du métier : un rendement se juge contre une moyenne.
:::

:::exemple ref=K09 kp=PORT-201.C1:covariance pourquoi_apres=3 titre="Le nombre de la pilote"
Trois rectangles, d'aires signées $-640$, $-128$ et $+384$. Probabilités : $0{,}25$, $0{,}5$ et $0{,}25$. Quelle est la covariance ?
--- etape but="Multiplier les écarts, année par année" ---
Flambe : $-16 \times 40 = -640$. Stable : $16 \times (-8) = -128$. Récession : $-16 \times (-24) = +384$.
--- etape but="Pondérer par les probabilités" ---
$0{,}25 \times (-640) = -160$, puis $0{,}5 \times (-128) = -64$, puis $0{,}25 \times 384 = +96$.
--- etape but="Additionner" ---
$-160 - 64 + 96 = -128$ points$^2$.
--- etape but="Passer en décimal" ---
Un point vaut $0{,}01$. Un point$^2$ vaut $0{,}01 \times 0{,}01 = 0{,}0001$. Donc $\mathrm{Cov} = -0{,}0128$.
:::

:::estompe ref=K10 kp=PORT-201.C1:covariance montrer=1 titre="La neige et les cocotiers"
**Skiar** loue des skis, **Palmor** des bungalows sous les tropiques. Un hiver sans neige ruine l'un et remplit l'autre. On cherche leur covariance.
--- etape but="Les deux moyennes" ---
Skiar : $8 + 2 - 4 = 6$ %. Palmor : $0 + 2 + 3 = 5$ %.
--- etape but="Le produit, hiver sans neige" ---
$-26 \times 10 = -260$. Froid : $14 \times (-5) = -70$. Doux : $-1 \times 0 = 0$.
--- etape but="La moyenne des produits" ---
$-28 + 0 - 52 = -80$ points$^2$.
--- etape but="En décimal" ---
$-80 / 10\,000 = -0{,}0080$.
--- apres ---
$-0{,}0080$ ici, $-0{,}0128$ pour la pilote. Skiar et Palmor s'opposent-ils moins bien ? Pas si vite.
:::

:::predire ref=K12 kp=PORT-201.C1:correlation confiance=oui titre="Le plus grand n'est pas le plus fidèle"
Deux covariances négatives. L'une est trois fois plus grande que l'autre. Est-elle pour autant plus forte ?
--- apres ---
Une covariance grossit avec l'agitation des titres. Avant de la juger, il faut la rapporter à son **maximum**. C'est une division, et elle règle la question.
:::

:::carte ref=K13 kp=PORT-201.C1:correlation lire=def-correlation figure=trois-nuages titre="Rapporter au maximum"
La **corrélation** rapporte la covariance à son maximum :

$$\rho_{12} = \frac{\sigma_{12}}{\sigma_1\sigma_2}$$

Elle va de $-1$, opposition sans faute, à $1$, toujours ensemble. Ci-dessous, chaque point est une année. Calcule celle de la pilote, puis cherche son nuage.
--- apres ---
$-0{,}33$ : un nuage presque rond. À l'œil, tu ne verrais rien. Et ce lien si mou suffit déjà à faire tomber son risque sous celui des deux titres.
:::

:::piege ref=K14 kp=PORT-201.C1:correlation confiance=oui titre="Le gagnant et le perdant"
Un titre qui monte, un titre qui fond. Tu voudrais les mettre ensemble pour te protéger.
--- apres ---
La corrélation ignore les niveaux. Y perd de l'argent chaque année, et il bouge **exactement** comme X : quand l'un déçoit, l'autre déçoit aussi. Il coûte, et il n'amortit rien.
:::

:::recap refs=K03/2,K11,K13/2 kp=PORT-201.C1:covariance titre="Sans regarder"
:::

## Le risque du mélange {#S3}

:::predire ref=K15 kp=PORT-201.C1:variance-deux titre="Huit points ont disparu"
$8$ points d'un côté, $12$ de l'autre, et l'ensemble n'en a que $12$. Où sont passés les autres ?
--- apres ---
$-64 = 2 \times 0{,}5 \times 0{,}5 \times (-128)$. Deux fois les poids, fois la covariance : c'est le **double produit** de $(a + b)^2$. Voilà ce que faisait le nombre manquant.
:::

:::manipuler modele=vecteurs ax=8 ay=0 bx=0 bx_min=-5 bx_max=5 bx_pas=1 by=5 by_min=-5 by_max=5 by_pas=1 nom_a="80 % calme" nom_b="20 % agité" ref=K16 kp=PORT-201.C1:variance-deux titre="Deux flèches, un risque"
Au départ, l'angle est droit : les deux titres s'ignorent, et l'ensemble a $9{,}4$ % de volatilité. Fais tourner la seconde flèche.
--- apres ---
Tourner la flèche ne change ni l'un ni l'autre des deux titres. Seul l'angle bouge, et le risque peut aller de $13$ à $3$. La variance d'un mélange est la longueur au carré d'une somme de vecteurs.
:::

:::carte ref=K17 kp=PORT-201.C1:variance-deux lire=prop-variance-deux figure=trois-morceaux titre="Trois morceaux"
C'est le carré d'une somme, avec des risques dedans :

$$\sigma_p^2 = w_1^2\sigma_1^2 + w_2^2\sigma_2^2 + 2w_1w_2\sigma_{12}$$

Un morceau par titre, un morceau pour le couple. La figure montre la pilote, en points$^2$ : le troisième morceau redescend.
:::

:::exemple ref=K18 kp=PORT-201.C1:variance-deux pourquoi_apres=4 titre="Elle préfère 75 / 25"
Trois quarts d'Altavol (variance $0{,}0256$), un quart de Brumor ($0{,}0576$), covariance $-0{,}0128$. Quelle volatilité ? Plus besoin du tableau des années.
--- etape but="Le morceau d'Altavol" ---
$0{,}75^2 \times 0{,}0256 = 0{,}0144$.
--- etape but="Le morceau de Brumor" ---
$0{,}25^2 \times 0{,}0576 = 0{,}0036$.
--- etape but="Le morceau du couple" ---
$2 \times 0{,}75 \times 0{,}25 \times (-0{,}0128) = -0{,}0048$.
--- etape but="Additionner, puis la racine" ---
$0{,}0144 + 0{,}0036 - 0{,}0048 = 0{,}0132$. Volatilité : environ $11{,}5$ %.
:::

:::estompe ref=K19 kp=PORT-201.C1:variance-deux montrer=1 titre="L'assureur et le fabricant de meubles"
Une autre cliente met $40$ % sur **Vigie**, un assureur à $20$ % de volatilité, et $60$ % sur **Orme**, des meubles à $25$ %. Quel est son risque ?
--- etape but="Les deux morceaux faciles" ---
Vigie : $0{,}4^2 \times 0{,}20^2 = 0{,}0064$. Orme : $0{,}6^2 \times 0{,}25^2 = 0{,}0225$.
--- etape but="La covariance" ---
$-0{,}5 \times 0{,}20 \times 0{,}25 = -0{,}025$.
--- etape but="Le morceau du couple" ---
$2 \times 0{,}4 \times 0{,}6 \times (-0{,}025) = -0{,}0120$.
--- etape but="La volatilité" ---
$\sqrt{0{,}0064 + 0{,}0225 - 0{,}0120} = \sqrt{0{,}0169} = 13$ %.
--- apres ---
$20$ % et $25$ % donnent $13$ %. Est-ce toujours un bon plan d'ajouter un titre plus agité ? Il existe une frontière, et tu vas la toucher du doigt.
:::

:::manipuler modele=fonction famille=affine m=0.0192 p=0.0208 x=-1 x_min=-1 x_max=1 x_pas=0.05 niveau=0.0256 masquer=antecedent sans=racines,formule nom_x=corrélation nom_y=variance ref=K20 kp=PORT-201.C1:variance-deux titre="Jusqu'où ça calme ?"
Sous la ligne, le mélange est plus calme que le premier titre seul. Au-dessus, le second a ajouté du risque. Déplace le point.
--- apres ---
En dessous de $0{,}25$, un titre plus agité **calme** l'ensemble. Au-dessus, il l'agite. La pilote est à $-0{,}33$ : elle a de la marge.
:::

:::piege ref=K21 kp=PORT-201.C1:variance-deux confiance=oui titre="Le stagiaire trouve 14,4"
La formule est juste, les nombres viennent bien de la fiche. Et le résultat est faux. C'est l'erreur la plus fréquente du sujet.
--- apres ---
Un seul réflexe : **une unité pour toute l'addition**. Tout en points$^2$, ou tout en décimal. Sa covariance pesait si peu qu'elle avait disparu, et personne ne s'en serait aperçu.
:::

:::pont ref=K23 kp=PORT-201.C1:variance-deux domaine=physique titre="Le silence d'un casque"
La même formule tient dans tes oreilles. Un bon casque est un portefeuille de deux sons corrélés à presque $-1$.
--- apres ---
En finance, deux titres corrélés à $-0{,}95$ n'existent presque pas : on ne fabrique pas l'anti-bruit d'une entreprise. On se contente de liens faibles, mais on en réunit beaucoup.
:::

:::predire ref=K24 kp=PORT-201.C1:bilinearite titre="Doubler l'un, tripler l'autre"
D'où sort ce facteur $2$ de la formule ? D'une règle de calcul. Devine-la d'abord sur un cas.
--- apres ---
Les coefficients sortent en se **multipliant**. Une covariance se comporte donc comme un produit. Et un produit, tu sais le développer.
:::

:::carte ref=K26 kp=PORT-201.C1:bilinearite lire=prop-bilineaire titre="La formule, prouvée en cinq lignes"
Une covariance se développe comme un produit, à gauche comme à droite :

$$\begin{aligned} \mathrm{Cov}(aX + bY, Z) = {} & a\,\mathrm{Cov}(X, Z) \\ & {} + b\,\mathrm{Cov}(Y, Z) \end{aligned}$$

Cette seule règle prouve la formule des trois morceaux. En cinq lignes, mais dans le désordre.
--- apres ---
Tu n'as plus à retenir la formule : tu peux la refaire. Et la troisième ligne contient un nombre précieux, la covariance d'**un** titre avec **tout** le portefeuille. Il revient bientôt.
:::

:::piege ref=K27 kp=PORT-201.C1:bilinearite confiance=oui titre="Vendre, est-ce retirer du risque ?"
Acheter l'un, vendre l'autre. Le signe moins est tentant.
--- apres ---
Le carré efface le signe moins : les deux variances **s'ajoutent**. Vendre ne retire du risque que par le morceau du couple, donc seulement si les deux titres vont ensemble.
:::

:::recap refs=K22,K25,K24/2 kp=PORT-201.C1:variance-deux titre="À toi, sans aide"
:::

## Trois titres, un tableau {#S4}

:::predire ref=K28 kp=PORT-201.C1:matrice titre="Des supermarchés en plus"
Les gens mangent aussi en récession : la pilote ajoute Cabas. Il y a maintenant trois couples. On les range.
--- apres ---
Neuf cases, mais six nombres : Altavol–Cabas et Cabas–Altavol, c'est le même couple. Ce tableau remplace toutes les fiches.
:::

:::carte ref=K29 kp=PORT-201.C1:matrice lire=def-sigma titre="Le tableau s'appelle Σ"
La **matrice de covariance** $\Sigma$ (sigma majuscule) range tout : les variances sur la diagonale, les covariances ailleurs. Avec la colonne $w$ des poids :

$$\sigma_p^2 = w^\top\Sigma w$$

Le module sur les matrices te donnait $\Sigma$ et appelait cette colonne $W$. Ici, tu fabriques le tableau, avec $\sigma_{12} = \rho_{12}\,\sigma_1\sigma_2$.
:::

:::exemple ref=K30 kp=PORT-201.C1:matrice pourquoi_apres=1 titre="Trois titres, trois lignes de calcul"
Poids : $40$ % d'Altavol, $40$ % de Brumor, $20$ % de Cabas. Voici le tableau complet. Quelle volatilité ?

$$\Sigma = \begin{pmatrix} 0{,}0256 & -0{,}0128 & 0{,}0048 \\ -0{,}0128 & 0{,}0576 & -0{,}0024 \\ 0{,}0048 & -0{,}0024 & 0{,}01 \end{pmatrix}$$
--- etape but="Chaque ligne du tableau, fois les poids" ---
Altavol : $0{,}4 \times 0{,}0256 + 0{,}4 \times (-0{,}0128) + 0{,}2 \times 0{,}0048 = 0{,}00608$. De même, Brumor : $0{,}01744$ ; Cabas : $0{,}00296$. Ces trois nombres forment $\Sigma w$.
--- etape but="Les poids fois cette colonne" ---
$0{,}4 \times 0{,}00608 + 0{,}4 \times 0{,}01744 + 0{,}2 \times 0{,}00296 = 0{,}01$.
--- etape but="La racine" ---
$\sqrt{0{,}01} = 10$ %. La moyenne des trois volatilités vaut $18$ %.
:::

:::estompe ref=K31 kp=PORT-201.C1:matrice montrer=1 titre="Une case négative"
$10$ % au lieu de $18$ : la pilote y prend goût. Elle essaie $10$ % d'Altavol, $50$ % de Brumor, $40$ % de Cabas.
--- etape but="La première case de Σw" ---
$0{,}1 \times 0{,}0256 + 0{,}5 \times (-0{,}0128) + 0{,}4 \times 0{,}0048 = -0{,}00192$.
--- etape but="La deuxième case" ---
$-0{,}00128 + 0{,}0288 - 0{,}00096 = 0{,}02656$.
--- etape but="La volatilité" ---
$\sqrt{0{,}0144} = 12$ %.
--- etape but="Lire la case négative" ---
Altavol va contre ce portefeuille : un peu plus d'Altavol le calme.
--- apres ---
Altavol est agité, et en racheter **calme** ce portefeuille. Un titre ne se juge donc pas seul, mais contre ce que l'on possède déjà. Tout le module repose sur cette idée.
:::

:::classer ref=K33 kp=PORT-201.C1:matrice titre="Le contrôle qualité"
Un fournisseur t'envoie cinq tableaux. Si l'un est faux et que tu ne le vois pas, tous tes calculs le seront.
--- apres ---
Trente secondes de contrôle : la diagonale, la symétrie, puis le maximum $\sigma_1\sigma_2$. Un tableau impossible peut donner une variance négative, et une racine qui n'existe pas.
:::

:::fichier nom=trois-titres-36-mois.csv corrige=trois-titres-36-mois-corrige.xlsx ref=K34 kp=PORT-201.C1:matrice titre="Trente-six mois, deux chemins"
Sur ordinateur, vingt minutes. Fais-le d'abord avec une colonne, puis avec la matrice. Si les deux nombres diffèrent au centième, l'un des deux chemins contient une erreur.
--- apres ---
Pour passer à l'année, on multiplie par $\sqrt{12}$ : environ $10$ %. Les deux chemins donnent le même nombre, mais seul le second se refait en changeant trois poids. Garde ton fichier.
:::

:::predire ref=K35 kp=PORT-201.C1:rendement titre="Un an plus tard, sans rien toucher"
La fiche est rendue, la pilote part en voyage. À son retour, le pétrole a flambé.
--- apres ---
Le $12$ % supposait une seule période, des poids fixés au départ et une loi connue. Dans la réalité, les poids dérivent, et les corrélations montent souvent en pleine crise. Un modèle se recalcule.
:::

:::recap refs=K32,K29/2,K22/2 kp=PORT-201.C1:matrice titre="Trois gestes, sans aide"
:::

## Comme en entretien {#S5}

:::carte ref=K36 kp=PORT-201.C1:correlation titre="À toi : la corrélation cachée"
« Vous avez les volatilités et le résultat. Retrouvez ce que le gérant ne vous dit pas. »
:::

:::piege ref=K37 kp=PORT-201.C1:bilinearite confiance=oui titre="Acheter l'une, vendre l'autre"
« Deux pétrolières presque identiques. J'achète la bonne, je vends la mauvaise. Que reste-t-il comme risque ? »
:::

:::predire ref=K38 kp=PORT-201.C1:bilinearite titre="La donnée qui manque"
Le recruteur attend de voir si tu vas réclamer la corrélation. En as-tu besoin ?
:::

:::predire ref=K39 kp=PORT-201.C1:variance-deux confiance=oui titre="Une goutte de titre agité"
Tu as trouvé $0{,}25$ pour un mélange moitié-moitié. Ici, la dose est minuscule. Le seuil va-t-il bouger ?
:::

:::carte ref=K40 kp=PORT-201.C1:variance-deux titre="Sans aide : elle vend son amortisseur"
Dernière question. La pilote a changé d'avis, et cette fois elle emprunte pour parier.
:::
