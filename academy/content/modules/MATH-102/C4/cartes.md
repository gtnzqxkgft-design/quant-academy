## Multiplier à chaque étape {#S1}

:::mission ref=K01 kp=MATH-102.C4:terme-general retour=S5 titre="1 % par jour pendant un an"
L'offre a l'air modeste. Choisis une réponse et dis si tu en es sûr. À la fin du chapitre, tu sauras la vérifier de tête.
--- apres ---
$1{,}01^{365} \approx 37{,}8$. De tête : $1{,}01 \approx e^{0{,}01}$, donc $1{,}01^{365} \approx e^{3{,}65} \approx 38$. En deux ans, $1\,000$ € deviendraient $1{,}43$ million. Personne ne tient ce rythme : promettre $1$ % par jour est un signal d'arnaque. À l'inverse, perdre $1$ % par jour ne laisse que $2{,}6$ % du capital en un an.
:::

:::manipuler modele=fonction famille=exponentielle u0=100 taux=0.03 taux_min=0 taux_max=0.15 taux_pas=0.01 niveau=150 x=2 x_min=0 x_max=8 x_pas=1 y_min=50 y_max=320 masquer=antecedent nom_x=périodes ref=K02 kp=MATH-102.C4:terme-general titre="Quel taux mène à 150 ?"
Va jusqu'à $6$ périodes, puis règle le taux pour que la courbe passe par la ligne $150$. Est-ce la hausse totale divisée par six ?
--- apres ---
$8{,}3$ % serait trop : chaque hausse porte sur une somme déjà plus grande. La courbe se redresse, et un taux plus petit suffit.
:::

:::carte ref=K03 kp=MATH-102.C4:terme-general lire=def-geometrique titre="Une seule règle : multiplier par q"
Une suite est **géométrique** quand on passe d'un terme au suivant en multipliant toujours par le même nombre $q$, la **raison**. De $u_0$ à $u_n$, il y a $n$ multiplications :
$$u_n = u_0 \times q^n.$$
Quand une quantité varie de $t$ % par étape, $q = 1 + \dfrac{t}{100}$.
:::

:::classer ref=K04 kp=MATH-102.C4:terme-general titre="Géométrique ou pas ?"
Calcule deux ou trois valeurs si tu hésites. Des différences égales : on ajoute. Des quotients égaux : on multiplie.
:::

:::exemple kp=MATH-102.C4:terme-general ref=K05 pourquoi_apres=2 titre="Ce que coûtent 2 % de frais par an, résolu"
Un fonds fictif prélève $2$ % par an. Sans aucun gain, que reste-t-il de $10\,000$ € après $30$ ans ?
--- etape but="Trouver la raison" ---
Retirer $2$ %, c'est garder $98$ % : $q = 0{,}98$.
--- etape but="Écrire le terme cherché" ---
$u_{30} = 10\,000 \times 0{,}98^{30} \approx 5\,455$ €.
--- etape but="Lire le résultat" ---
Le fonds a pris environ $4\,545$ €, soit $45$ % du départ. Un petit pourcentage, répété trente fois, n'est plus petit.
:::

:::estompe ref=K06 kp=MATH-102.C4:terme-general montrer=1 titre="Remonter au départ, avec de l'aide"
Cette fois, on connaît deux relevés et on cherche la raison, puis le départ.
--- etape but="Compter les multiplications" ---
Du deuxième au cinquième mois, on multiplie trois fois par $q$.
--- etape but="Écrire le quotient" ---
$q^3 = \dfrac{6\,075}{1\,800} = 3{,}375$.
--- etape but="Défaire la puissance" ---
$q = 3{,}375^{1/3} = 1{,}5$.
--- etape but="Revenir en arrière" ---
$u_0 = \dfrac{1\,800}{1{,}5^2} = 800$.
:::

:::piege ref=K07 kp=MATH-102.C4:terme-general confiance=oui titre="Compter les relevés ou les hausses ?"
--- apres ---
C'est l'erreur des piquets et des intervalles : entre $n$ relevés, il n'y a que $n - 1$ hausses. Avant de calculer, demande-toi toujours combien de fois on multiplie.
:::

:::pont ref=K08 kp=MATH-102.C4:terme-general domaine=finance titre="Oublier le passé sans l'effacer"
Pour mesurer le risque d'aujourd'hui, la séance d'hier renseigne plus que celle d'il y a un an. Un modèle fait donc fondre le poids des séances anciennes.
--- apres ---
Rien n'est effacé, mais le passé lointain ne compte presque plus. Les équipes de risque parlent de poids exponentiels.
:::

:::recap refs=P1,K03 titre="Sans regarder"
:::

## Additionner les étapes {#S2}

:::predire ref=K09 kp=MATH-102.C4:somme confiance=oui titre="Doubler sa mise après chaque perte"
« Je finirai bien par gagner, et je récupérerai tout. » C'est une stratégie de casino très ancienne.
--- apres ---
Un euro de moins que la mise suivante. Au onzième coup, il risque donc $1\,024$ € pour finir avec $1$ € de gain. Pourquoi « un de moins » ? La démonstration tient en deux lignes.
:::

:::estompe ref=K10 kp=MATH-102.C4:somme montrer=1 titre="Une somme qui s'efface toute seule"
**L'idée** : décaler la somme d'un cran, puis soustraire. Presque tout disparaît.
--- etape but="Décaler" ---
On multiplie chaque terme de $S$ par $q$ : on retrouve les mêmes termes, un cran plus loin.
--- etape but="Soustraire" ---
$qS - S = q^n - 1$ : tous les termes du milieu s'effacent.
--- etape but="Isoler la somme" ---
$(q - 1)S = q^n - 1$, donc $S = \dfrac{q^n - 1}{q - 1}$.
:::

:::carte ref=K11 kp=MATH-102.C4:somme lire=prop-somme titre="La formule, et ce qu'il faut compter"
Pour $n$ termes, de l'exposant $0$ à l'exposant $n - 1$ :
$$1 + q + q^2 + \dots + q^{n-1} = \dfrac{q^n - 1}{q - 1}.$$
L'exposant du haut est le **nombre de termes**. Si la somme commence par $u_0$, on multiplie tout par $u_0$.
:::

:::exemple kp=MATH-102.C4:somme ref=K12 pourquoi_apres=1 titre="Des réserves pour 50 ans, vraiment ? Résolu"
Une mine fictive a $50\,000$ tonnes de réserves et en extrait $1\,000$ cette année : « $50$ ans de réserves ». Mais l'extraction augmente de $5$ % par an. Tiendra-t-elle plus de $26$ ans ?
--- etape but="Écrire les premières années" ---
Cette année $1\,000$ t, l'an prochain $1\,000 \times 1{,}05$, puis $1\,000 \times 1{,}05^2$…
--- etape but="Additionner 26 termes" ---
$1\,000 \times \dfrac{1{,}05^{26} - 1}{0{,}05} \approx 51\,100$ t.
--- etape but="Comparer" ---
C'est plus que les réserves : la mine est vide avant la fin de la vingt-sixième année. La croissance a divisé la durée presque par deux.
:::

:::estompe ref=K13 kp=MATH-102.C4:somme montrer=1 titre="Le prix de quatre paiements, avec de l'aide"
Recevoir $500$ € plus tard vaut moins que les recevoir aujourd'hui. Ramène chaque paiement à aujourd'hui, puis additionne.
--- etape but="Ramener le premier paiement" ---
$500$ € dans un an valent $\dfrac{500}{1{,}05} \approx 476$ € aujourd'hui.
--- etape but="Ramener le dernier" ---
$\dfrac{500}{1{,}05^4} \approx 411$ €.
--- etape but="Additionner les quatre" ---
$500 \times \dfrac{1 - 1{,}05^{-4}}{0{,}05} \approx 1\,773$ €.
:::

:::predire ref=K14 kp=MATH-102.C4:rente confiance=oui titre="Un contrat qui paie pour toujours"
Additionne tous les paiements, sans fin : le total des sommes versées n'a pas de plafond. Et le prix ?
--- apres ---
Si le vendeur demandait plus, tu placerais $1\,250$ € toi-même et tu te verserais les $50$ €. Ce contrat s'appelle une rente éternelle. Son prix est fini parce que les paiements lointains ne valent presque plus rien aujourd'hui.
:::

:::carte ref=K15 kp=MATH-102.C4:rente figure=somme-moities lire=prop-somme-infinie titre="Une somme sans fin qui a un plafond"
Si $q$ est entre $-1$ et $1$, $q^n$ se rapproche de $0$, et la somme se rapproche de
$$1 + q + q^2 + q^3 + \dots = \dfrac{1}{1 - q}.$$
Sur la figure, on ajoute toujours la moitié de ce qui manque : le carré se remplit sans jamais déborder.
:::

:::carte ref=K16 kp=MATH-102.C4:rente figure=rente-barres lire=prop-rente titre="Le prix d'une rente éternelle"
Une rente verse $C$ € par an, pour toujours, à partir de l'an prochain. Au taux $r$, son prix est le capital qui rapporte exactement $C$ :
$$V = \dfrac{C}{r}.$$
Sur la figure, chaque barre est un paiement ramené à aujourd'hui. $V$ est leur total.
:::

:::piege ref=K17 kp=MATH-102.C4:rente confiance=oui titre="Un paiement tout de suite"
--- apres ---
$\dfrac{C}{r}$ suppose un premier paiement dans un an. Devant un échéancier, commence toujours par lire la date du premier versement.
:::

:::pont ref=K18 kp=MATH-102.C4:rente domaine=finance titre="La mémoire d'un modèle de risque"
Reprends les poids qui fondent jour après jour. Combien pèse tout le passé réuni, comparé à la seule séance d'aujourd'hui ?
--- apres ---
Tout le passé pèse autant que ce nombre de séances à plein poids. C'est la mémoire du modèle : plus le coefficient approche de $1$, plus elle est longue.
:::

:::recap refs=P2,K08 kp=MATH-102.C4:somme titre="Sans regarder"
:::

## Entre deux étapes {#S3}

:::manipuler modele=fonction famille=exponentielle u0=100 taux=1.25 x=0 x_min=0 x_max=1 x_pas=0.25 y_min=50 y_max=250 compare=affine compare_m=125 compare_p=100 nom_x=temps nom_y=ventes nom_a="même rythme" nom_b="autant par jour" unite_x=an masquer=image confiance=oui ref=K19 kp=MATH-102.C4:taux-equivalent titre="À mi-chemin d'une hausse de 125 %"
Avance jusqu'à $1$ an, puis reviens à $0{,}5$. La droite ajoute, la courbe multiplie. Laquelle est au-dessus à six mois ?
--- apres ---
$2{,}25^{0{,}5} = \sqrt{2{,}25} = 1{,}5$. Un exposant peut donc être une fraction d'étape : $2{,}25^x$ a un sens pour chaque instant $x$, pas seulement pour les années entières.
:::

:::carte ref=K20 kp=MATH-102.C4:regles-exposants lire=prop-regles titre="Une puissance pour chaque instant"
Pour $a > 0$, $a^x$ existe pour tout nombre $x$. C'est la **fonction exponentielle** de base $a$. Tes règles sur les puissances restent vraies :
$$a^{x+y} = a^x \times a^y, \qquad (a^x)^y = a^{xy}.$$
Avancer de $y$ dans l'exposant multiplie par $a^y$ ; reculer divise.
:::

:::serie ref=K21 kp=MATH-102.C4:regles-exposants titre="Quatre calculs de tête"
Pense aux exposants, pas aux grands nombres.
:::

:::piege ref=K22 kp=MATH-102.C4:regles-exposants confiance=oui titre="Deux fois la même puissance"
--- apres ---
Les exposants s'ajoutent dans un **produit**, pas dans une somme. Ici, $2^{10} + 2^{10} = 2 \times 2^{10}$ : un seul facteur $2$ de plus.
:::

:::exemple kp=MATH-102.C4:taux-equivalent ref=K23 pourquoi_apres=2 titre="De l'année au mois, résolu"
Un prêt fictif coûte $6$ % par an. Quel taux mensuel donne exactement la même chose au bout d'un an ?
--- etape but="Écrire l'égalité sur un an" ---
Douze mois au coefficient $q$ : $q^{12} = 1{,}06$.
--- etape but="Défaire la puissance" ---
$q = 1{,}06^{1/12} \approx 1{,}00487$, soit environ $0{,}487$ % par mois.
--- etape but="Contrôler" ---
$1{,}00487^{12} \approx 1{,}060$. Un mois est un douzième d'année : l'exposant est $\dfrac{1}{12}$, pas le taux.
:::

:::estompe ref=K24 kp=MATH-102.C4:taux-equivalent montrer=1 titre="De la séance à l'année, avec de l'aide"
Dans l'autre sens, on passe d'une petite période à une grande. L'exposant est le nombre de séances.
--- etape but="Coefficient d'une séance" ---
$1 + \dfrac{0{,}05}{100} = 1{,}0005$.
--- etape but="Enchaîner les séances" ---
$1{,}0005^{252} \approx 1{,}134$.
--- etape but="Lire le taux" ---
$1{,}134 - 1 = 0{,}134$ : environ $13{,}4$ %.
:::

:::pont ref=K25 kp=MATH-102.C4:regles-exposants domaine=info titre="Dix chiffres de plus dans une clé secrète"
Pour casser une clé en essayant tout, il faut parcourir toutes les valeurs possibles. Chaque chiffre binaire ajouté, $0$ ou $1$, double leur nombre.
--- apres ---
Ajouter coûte presque rien à celui qui chiffre ; celui qui attaque, lui, multiplie. Retiens $2^{10} \approx 10^3$ : c'est l'outil le plus utile pour estimer de tête.
:::

:::pont ref=K26 kp=MATH-102.C4:taux-equivalent domaine=finance titre="Quatre ans d'inflation"
Les journaux donnent un taux par an. Ton pouvoir d'achat, lui, subit les quatre à la suite.
--- apres ---
Un panier moyen à $100$ € en 2021 coûte environ $113{,}6$ € en 2025. À l'inverse, $100$ € laissés dans un tiroir n'achètent plus que $\dfrac{100}{1{,}136} \approx 88$ € de ce qu'ils achetaient. Chiffres de l'Insee.
:::

:::carte ref=K27 kp=MATH-102.C4:taux-equivalent lire=prop-taux-equivalent titre="Comparer sur la même durée"
Un taux n'a de sens qu'avec sa durée. Pour en comparer deux, ramène-les à la même, souvent l'année :
$$1 + r_{\text{an}} = (1 + r)^k,$$
où $k$ est le nombre de périodes dans un an.
:::

:::recap refs=P3,K20 kp=MATH-102.C4:rente titre="Sans regarder"
:::

## Le nombre e {#S4}

:::predire ref=K28 kp=MATH-102.C4:nombre-e confiance=oui titre="Des intérêts à chaque seconde"
Plus on fractionne, plus les premiers intérêts travaillent tôt. Jusqu'où cela monte-t-il ?
--- apres ---
En $n$ versements, $1$ € devient $\left(1 + \dfrac{1}{n}\right)^n$. Pour $12$ : $2{,}613$. Pour $365$ : $2{,}7146$. Pour un million : $2{,}7183$. Le plafond a un nom : $e \approx 2{,}718$.
:::

:::python kp=MATH-102.C4:nombre-e titre="Une, deux, quatre fois par an"
```python
for n in [1, 2, 4]:
    v = (1 + 1 / n) ** n
    print(round(v, 2))
```
```sortie
2.0
2.25
2.44
```
--- apres ---
$1{,}25^4 \approx 2{,}44$. Chaque découpage ajoute un peu moins que le précédent : la montée s'essouffle, et $e$ est le plafond.
:::

:::carte ref=K29 kp=MATH-102.C4:nombre-e lire=prop-continu titre="Un taux qui travaille en continu"
Au taux continu $r$, les intérêts s'ajoutent à chaque instant. En $t$ années, un capital est multiplié par
$$e^{r t}.$$
C'est la fonction $e^x$, avec $x = rt$ : elle suit les règles de toutes les puissances. Sur la calculatrice, cherche la touche `e^x`.
:::

:::piege ref=K30 kp=MATH-102.C4:nombre-e confiance=oui titre="Un exposant négatif"
--- apres ---
$e^{-x} = \dfrac{1}{e^x}$ : toujours positif, et plus petit que $1$ si $x > 0$. Un exposant négatif fait fondre, il ne change pas de signe.
:::

:::exemple kp=MATH-102.C4:nombre-e ref=K31 pourquoi_apres=2 titre="1 000 € dans trois ans, résolu"
On te doit $1\,000$ € dans trois ans. Au taux continu de $4$ %, combien vaut cette promesse aujourd'hui ?
--- etape but="Écrire ce que devient V" ---
$V \times e^{0{,}04 \times 3} = V \times e^{0{,}12} = 1\,000$.
--- etape but="Revenir en arrière" ---
$V = 1\,000 \times e^{-0{,}12} \approx 887$ €.
--- etape but="Lire" ---
C'est la **valeur actuelle**. Multiplier par $e^{-rt}$ recule de $t$ années : les quants l'écrivent partout, des obligations aux options.
:::

:::carte ref=K32 kp=MATH-102.C4:regles-exposants titre="À toi : deux années à la suite"
Voici pourquoi les quants aiment les taux continus. Écris le coefficient de chaque année, puis le produit : que deviennent les deux exposants ?
:::

:::carte ref=K33 kp=MATH-102.C4:nombre-e lire=prop-petit-taux titre="Une puissance énorme, de tête"
Pour un petit taux, $e^r \approx 1 + r$ : par exemple, $e^{0{,}01} \approx 1{,}01005$. On peut donc remplacer
$$(1 + r)^n \approx e^{rn}.$$
Il reste une multiplication, puis une puissance de $e$ : $e \approx 2{,}7$, $e^2 \approx 7{,}4$, $e^3 \approx 20$.
:::

:::pont ref=K34 kp=MATH-102.C4:nombre-e domaine=ia titre="Transformer un score en probabilité"
Un filtre à messages indésirables calcule un score, positif ou négatif, sans plafond. Il faut en faire une probabilité.
--- apres ---
Un score très grand donne $e^{-x}$ presque nul, donc une probabilité proche de $1$. Un score très négatif donne une probabilité proche de $0$. L'exponentielle fait entrer tous les scores entre $0$ et $1$.
:::

:::recap refs=P4,P5 kp=MATH-102.C4:nombre-e titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K35 kp=MATH-102.C4:terme-general titre="À toi : plier une feuille jusqu'à la Lune"
On te demande un ordre de grandeur, puis le nombre exact. Cherche sans calculatrice : les puissances de $2$ se comptent par paquets de dix.
--- apres ---
Le réflexe : $2^{10} \approx 10^3$. Quarante plis multiplient par $10^{12}$ ; deux de plus fournissent le facteur $4$ qui manque.
:::

:::carte ref=K36 kp=MATH-102.C4:rente titre="À toi : la balle qui rebondit"
Question classique. L'erreur n'est pas dans la formule, elle est dans ce que l'on additionne : fais un dessin.
--- apres ---
Chaque rebond se parcourt deux fois, la première chute une seule. Et dès qu'une quantité est réduite de la même proportion à chaque étape, pense à la somme sans fin.
:::

:::carte ref=K37 kp=MATH-102.C4:terme-general titre="À toi : un jeu favorable, à rejouer"
En moyenne, un coup rapporte $5$ %. Faut-il jouer tout son argent, encore et encore ?
--- apres ---
Regroupe un gain et une perte : $1{,}5 \times 0{,}6 = 0{,}9$. Un pari favorable ruine celui qui mise tout. Choisir la taille de la mise compte autant que trouver le bon pari.
:::

:::carte ref=K38 kp=MATH-102.C4:rente titre="À toi : que vaut l'éternité ?"
Tu peux additionner vingt termes. Il existe un chemin plus court, que l'on attend de toi en entretien.
--- apres ---
Au lieu d'additionner le début, retire la fin : dans vingt ans, ce qui reste à recevoir est la même rente. Ce tour de main sert à découper toutes les séries de paiements.
:::

:::carte ref=K39 kp=MATH-102.C4:somme titre="À toi : une somme qui n'est pas géométrique"
Aucune formule du chapitre ne s'applique telle quelle. Commence par calculer quelques sommes partielles, puis cherche un rangement.
--- apres ---
Range la somme en couches, et chaque couche devient géométrique. Une somme inconnue est souvent une pile de sommes connues.
:::
