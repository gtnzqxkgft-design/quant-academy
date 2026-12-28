## Jusqu'à l'infini {#S1}

:::mission ref=K01 kp=MATH-104.C5:flux-continu retour=S5 titre="Soixante millions pour l'éternité"
Tu négocies une **concession** : le droit d'encaisser le péage d'un pont à la place de son propriétaire. Le vendeur repose son stylo : « Pour soixante millions de plus, il est à toi pour toujours. »
--- apres ---
Garde ton pari. Avant de juger un prix sans fin, il faut savoir si une somme sans fin peut tenir dans un nombre.
:::

:::predire ref=K02 kp=MATH-104.C5:borne-infinie confiance=oui figure=mur-sans-fin titre="Repeindre un mur sans fin"
Le mur baisse sans cesse, mais il ne touche jamais le sol. Parie d'abord. Ensuite, si tu doutes, calcule la surface jusqu'à une distance $A$ de ton choix.
--- apres ---
Une surface peut être infiniment **longue** sans être infiniment **grande**. Regardons comment la peinture s'épuise.
:::

:::manipuler modele=limite f="2 - 2*exp(-x/2)" en=inf limite=2 epsilon=0.5 epsilon_crans=0.1,0.25,0.5 rang=1 rang_min=1 rang_max=12 rang_pas=1 x_min=0 x_max=14 nom_x="distance (en m)" nom_y="surface peinte, en m²" ref=K03 kp=MATH-104.C5:borne-infinie titre="Presque tout le mur"
La courbe donne la surface peinte. Règle la bande sur $0{,}1$, puis éloigne $A$ jusqu'à ce que la courbe n'en sorte plus.
--- apres ---
Six mètres sur une infinité, et $95$ % du mur est peint. Diviser le reste par dix ne demande que $4{,}6$ mètres de plus.
:::

:::carte ref=K04 kp=MATH-104.C5:borne-infinie lire=def-impropre figure=aire-coupee-en-a titre="Les mots : converge, diverge"
On ne va pas à l'infini : on s'arrête en $A$, puis on éloigne $A$.
$$\int_a^{+\infty} f(x)\,\mathrm{d}x = \lim_{A \to +\infty} \int_a^A f(x)\,\mathrm{d}x$$
Si cette limite existe et est un nombre, l'intégrale **converge** ; sinon, elle **diverge**. Avec sa borne infinie, on l'appelle une intégrale **impropre**.
:::

:::exemple ref=K05 kp=MATH-104.C5:borne-infinie pourquoi_apres=1 titre="Le mur, en trois gestes"
Quelle est la surface exacte sous $e^{-x/2}$, de $0$ à l'infini ?
--- etape but="S'arrêter en A" ---
Une primitive de $e^{-x/2}$ est $-2e^{-x/2}$. On écrit $\int_0^A e^{-x/2}\,\mathrm{d}x = \big[-2e^{-x/2}\big]_0^A$.
--- etape but="Calculer avec A" ---
$-2e^{-A/2} - (-2) = 2 - 2e^{-A/2}$. La borne du bas compte : elle donne presque tout.
--- etape but="Éloigner A" ---
$e^{-A/2}$ tend vers $0$. L'intégrale converge et vaut $2$ : des mètres fois des mètres, donc $2$ m².
:::

:::estompe ref=K06 kp=MATH-104.C5:borne-infinie montrer=0 titre="Une fois pour toutes : la preuve"
**L'idée** : les trois mêmes gestes, avec une lettre à la place de $\dfrac{1}{2}$. Surveille l'endroit où « $k$ positif » sert.
--- etape but="S'arrêter en A et calculer" ---
$\int_0^A e^{-kt}\,\mathrm{d}t = \left[-\dfrac{1}{k}e^{-kt}\right]_0^A = \dfrac{1 - e^{-kA}}{k}$.
--- etape but="Éloigner A" ---
$k > 0$, donc $-kA$ tend vers $-\infty$ et $e^{-kA}$ vers $0$. C'est ici que le signe de $k$ sert.
--- etape but="Conclure" ---
$$\int_0^{+\infty} e^{-kt}\,\mathrm{d}t = \dfrac{1}{k}.$$
:::

:::carte ref=K07 kp=MATH-104.C5:borne-infinie titre="À toi : la fuite que personne ne répare"
Un filet d'eau pour toujours. Faut-il une citerne sans fond ?
:::

:::piege ref=K08 kp=MATH-104.C5:borne-infinie confiance=oui titre="Une aire de moins cinq"
--- apres ---
Une formule utilisée hors de sa condition donne quand même un nombre. Rien ne clignote. Avant de conclure, compare toujours le **signe** du résultat à celui de la courbe. Tu retrouveras ce piège à la fin, en millions d'euros.
:::

:::pont ref=K09 kp=MATH-104.C5:borne-infinie domaine=physique titre="La durée cachée de l'iode 131"
Chaque jour, une même part des noyaux restants se désintègre. Il n'y a jamais de « dernier jour », et pourtant une durée résume tout.
--- apres ---
Une aire sans fin, un rectangle bien fini : même hauteur de départ, et une largeur de $\dfrac{1}{k}$. Garde ce rectangle en tête : dans un moment, il donnera le prix du pont.
:::

:::recap refs=P1,K07 kp=MATH-104.C5:borne-infinie titre="Sans regarder"
:::

## Assez vite, ou pas {#S2}

:::predire ref=K10 kp=MATH-104.C5:puissances confiance=oui figure=deux-destins titre="Deux suspects"
Même départ, même allure, et tous deux descendent vers zéro. L'un des deux est peut-être un gouffre à peinture. Parie, puis calcule la surface de chacun jusqu'à $A$.
--- apres ---
Tendre vers $0$ ne suffit pas. Il faut y tendre **assez vite**. Regardons le mur qui ne se laisse pas finir.
:::

:::manipuler modele=limite u="ln(n)" limite=2 limite_min=1 limite_max=4.5 limite_pas=0.5 epsilon=0.5 rang=1 rang_min=1 rang_max=160 rang_pas=1 n_max=200 sans_limite=oui nom_y="peinture, en m²" ref=K11 kp=MATH-104.C5:puissances titre="Le mur qui ne se finit pas"
Monte $\ell$ pour que le haut de la bande soit à $4$, puis avance $N$ jusqu'à y entrer : quel point en ressort le premier ? Essaie d'autres $\ell$ : l'une d'elles garde-t-elle tous les points ?
--- apres ---
Chaque m² de peinture multiplie la longueur par $2{,}7$. Avec $20$ m², tu peindrais $485\,000$ km de mur : plus que la distance de la Terre à la Lune. Et le mur continuerait encore.
:::

:::python kp=MATH-104.C5:puissances titre="Doubler, encore doubler"
```python
A = 1
plancher = 0
for i in range(10):
    # de A à 2A, sous 1/x :
    # aire d'au moins 0.5
    A = 2 * A
    plancher = plancher + 0.5
print(A, plancher)
```
```sortie
1024 5.0
```
--- apres ---
De $A$ à $2A$, la largeur est $A$ et la hauteur dépasse $\dfrac{1}{2A}$ : au moins $0{,}5$ m² à chaque doublement. On peut doubler autant qu'on veut, donc aucun plafond ne tient. Une preuve sans logarithme.
:::

:::estompe ref=K12 kp=MATH-104.C5:puissances montrer=0 titre="Le verdict, exposant par exposant"
**L'idée** : remonter $x^{-p}$ entre $1$ et $A$, puis regarder si $A$ finit en bas ou en haut d'une fraction.
--- etape but="Un exposant plus grand que 1" ---
$\int_1^A x^{-3}\,\mathrm{d}x = \dfrac{1}{2} - \dfrac{1}{2A^2}$ : $A$ est en bas, il disparaît.
--- etape but="Un exposant plus petit que 1" ---
$\int_1^A x^{-1/2}\,\mathrm{d}x = 2\sqrt{A} - 2$ : $A$ est en haut, il emporte tout.
--- etape but="Le cas général" ---
Pour $p \neq 1$ : $\int_1^A x^{-p}\,\mathrm{d}x = \dfrac{1 - A^{1-p}}{p-1}$, de limite $\dfrac{1}{p-1}$ si $p > 1$. Pour $p = 1$, c'est $\ln A$ : elle diverge.
:::

:::classer ref=K13 kp=MATH-104.C5:puissances titre="Fini ou infini ?"
Aucun calcul long : écris chaque fonction avec un seul exposant $p$, puis compare-le à $1$.
:::

:::carte ref=K14 kp=MATH-104.C5:puissances titre="À toi : verdict et valeur"
D'abord le verdict, ensuite la valeur. Dans cet ordre, on ne calcule jamais pour rien.
:::

:::predire ref=K15 kp=MATH-104.C5:comparer confiance=oui titre="Un suspect qui refuse de parler"
Impossible de remonter cette fonction avec ce que tu connais : ni par parties, ni par changement de variable. Peut-on la juger quand même ?
--- apres ---
On ne connaît pas l'aire, mais on sait qu'elle est finie. Il a suffi de la glisser sous une courbe déjà jugée.
:::

:::carte ref=K16 kp=MATH-104.C5:comparer lire=prop-comparaison figure=couvercle titre="Poser un couvercle"
Pour $f$ et $g$ continues, si $0 \leq f \leq g$ et si $\int_a^{+\infty} g(x)\,\mathrm{d}x$ converge, alors $\int_a^{+\infty} f(x)\,\mathrm{d}x$ converge et ne la dépasse pas. L'aire de $f$ jusqu'à $A$ monte sans crever le couvercle : elle a une limite (admis, démontré dans un prochain module).
:::

:::piege ref=K18 kp=MATH-104.C5:comparer confiance=oui titre="L'infini moins l'infini"
--- apres ---
« $\infty - \infty$ » n'est pas une réponse, c'est un avertissement : tu as éloigné $A$ trop tôt. Garde les morceaux **ensemble** jusqu'à $A$, simplifie, et seulement après, éloigne $A$.
:::

:::recap refs=P2,K17 kp=MATH-104.C5:comparer titre="Sans regarder"
:::

## La bonne moyenne {#S3}

:::predire ref=K19 kp=MATH-104.C5:moyenne confiance=oui titre="Le râteau"
Le tas est presque plat au bord et très haut contre la planche. Le sable d'en haut va remplir le creux. Où s'arrête le râteau ?
--- apres ---
La hauteur nivelée ne se lit ni aux deux bouts, ni au milieu. Il faut compter **tout** le sable, puis l'étaler.
:::

:::carte ref=K20 kp=MATH-104.C5:moyenne lire=def-moyenne figure=surface-nivelee titre="Le mot : valeur moyenne"
La **valeur moyenne** de $f$ sur $[a \, ; b]$ est la hauteur du rectangle qui a la même aire :
$$\dfrac{1}{b-a}\int_a^b f(x)\,\mathrm{d}x.$$
Elle a la même unité que $f$. À l'envers : valeur moyenne × largeur = aire.
:::

:::exemple ref=K21 kp=MATH-104.C5:moyenne pourquoi_apres=3 titre="Le trafic du matin"
Exemple fictif. $t$ heures après $6$ h, il passe $10 + 12t - 3t^2$ voitures par minute au péage. Quelle est la moyenne entre $6$ h et $10$ h ?
--- etape but="Additionner" ---
$\int_0^4 (10 + 12t - 3t^2)\,\mathrm{d}t = \big[10t + 6t^2 - t^3\big]_0^4 = 40 + 96 - 64 = 72$.
--- etape but="Étaler" ---
$\dfrac{72}{4} = 18$ voitures par minute.
--- etape but="Contrôler" ---
Le trafic va de $10$ (aux deux bouts) à $22$ (à $8$ h) : $18$ est entre les deux.
:::

:::piege ref=K23 kp=MATH-104.C5:moyenne confiance=oui titre="La moyenne des moyennes"
--- apres ---
Une moyenne n'emporte pas sa durée avec elle. Avant d'en mélanger deux, redonne à chacune son poids. La même erreur se commet avec des rendements calculés sur des périodes inégales.
:::

:::pont ref=K24 kp=MATH-104.C5:moyenne domaine=pro titre="Trois mégawatts, vraiment ?"
La plaque d'une éolienne annonce son maximum. L'investisseur, lui, est payé pour l'énergie produite.
--- apres ---
Le rapport entre la puissance moyenne et la puissance maximale s'appelle le **facteur de charge** : ici, deux tiers. La plaque dit ce que la machine **peut** faire ; lui dit ce qu'elle fait.
:::

:::pont ref=K25 kp=MATH-104.C5:moyenne domaine=physique titre="Ce que coûte un départ arrêté"
La sprinteuse n'atteint jamais tout à fait $10$ m/s. Son retard grandit donc sans fin. Est-il infini pour autant ?
--- apres ---
$12{,}5$ m à $10$ m/s : le départ arrêté coûte $1{,}25$ s, et pas davantage. La moyenne d'Usain Bolt sur $100$ m en 2009, $10{,}44$ m/s, compte elle aussi son départ : sa vitesse de pointe est plus grande.
:::

:::recap refs=K22,P3,K14 kp=MATH-104.C5:moyenne titre="Sans regarder"
:::

## De l'argent qui coule {#S4}

:::predire ref=K26 kp=MATH-104.C5:flux-continu confiance=oui titre="Douze millions, dans trente ans"
Retour au pont. Avant d'additionner trente ans de recettes, regarde ce que pèse la dernière.
--- apres ---
Un euro promis dans trente ans vaut aujourd'hui $22$ centimes. Reste à faire ce calcul pour **chaque instant**, puis à tout additionner.
:::

:::carte ref=K27 kp=MATH-104.C5:flux-continu lire=def-flux figure=tranche-actualisee titre="Une tranche, puis toutes"
$c$ est un **débit**, en M€ par an. En un court instant $\mathrm{d}t$, on reçoit $c\,\mathrm{d}t$ ; vu d'aujourd'hui, $c\,e^{-rt}\,\mathrm{d}t$. La **valeur actuelle** du revenu additionne toutes les tranches :
$$\int_0^T c\,e^{-rt}\,\mathrm{d}t.$$
:::

:::estompe ref=K28 kp=MATH-104.C5:flux-continu montrer=1 titre="Le prix du pont"
**L'idée** : $c$ se met devant, et il reste l'exponentielle du mur. Des M€ par an fois des années : le résultat est en M€.
--- etape but="Trouver la formule" ---
$\int_0^T c\,e^{-rt}\,\mathrm{d}t = \left[-\dfrac{c}{r}e^{-rt}\right]_0^T = \dfrac{c}{r}\left(1 - e^{-rT}\right)$.
--- etape but="L'appliquer au pont" ---
$\dfrac{12}{0{,}05} = 240$, puis $240\left(1 - e^{-1{,}5}\right) \approx 186{,}45$ M€.
--- etape but="Éloigner la fin du contrat" ---
$e^{-rT}$ tend vers $0$ : il reste $\dfrac{c}{r}$. C'est la rente perpétuelle, version continue, et le rectangle de l'iode : $12$ M€ pendant $\dfrac{1}{0{,}05} = 20$ ans.
:::

:::piege ref=K29 kp=MATH-104.C5:flux-continu confiance=oui titre="L'acheteur trop malin"
--- apres ---
On réduit **avant** d'additionner, tranche par tranche. Additionner d'abord efface les dates, et les dates font le prix.
:::

:::manipuler modele=limite f="240 - 240*exp(-t/20)" lettre=t en=inf limite=240 epsilon=40 epsilon_crans=10,20,40 rang=10 rang_min=2 rang_max=80 rang_pas=1 x_min=0 x_max=120 nom_x="durée (en années)" nom_y="prix, en M€" ref=K30 kp=MATH-104.C5:flux-continu titre="À partir de quand dure-t-on toujours ?"
La courbe est le prix de la concession selon sa durée. Règle la bande sur $10$ M€, puis éloigne $A$ jusqu'à ce que la courbe n'en sorte plus.
--- apres ---
Cent ans de péage valent $238{,}38$ M€ : à moins de $2$ M€ de l'éternité. Quand le taux monte, « pour toujours » arrive plus tôt.
:::

:::carte ref=K31 kp=MATH-104.C5:flux-continu titre="À toi : le tunnel d'à côté"
Commence par le prix pour toujours, puis retire ce que tu n'achètes pas.
:::

:::predire ref=K32 kp=MATH-104.C5:discret-continu confiance=oui titre="Le banquier n'est pas d'accord"
Vous avez les mêmes données et presque cinq millions d'écart. L'un de vous s'est-il trompé ?
--- apres ---
Aucun des deux ne se trompe : vous ne décrivez pas les mêmes dates. Un loyer versé chaque année se compte à la façon du banquier ; un péage, à la tienne.
:::

:::carte ref=K33 kp=MATH-104.C5:discret-continu lire=prop-ratio figure=batons-sous-la-courbe titre="Les bâtons sous la courbe"
Chaque versement de fin d'année est un bâton qui tient **sous** la courbe de son année. Le rapport des deux prix est
$$\dfrac{r}{e^r - 1} \approx 1 - \dfrac{r}{2} \quad (r \text{ petit}).$$
Il ne dépend que du taux, pas de la durée.
:::

:::pont ref=K34 kp=MATH-104.C5:discret-continu domaine=finance titre="L'astuce du milieu d'année"
Beaucoup d'évaluateurs n'ont pas envie d'intégrer. Ils gardent un versement par an, mais le placent au milieu de l'année.
--- apres ---
Presque le prix continu, sans aucune intégrale. Quand quelqu'un te montre une évaluation d'entreprise, demande où tombent les sommes dans l'année : à $5$ %, cela déplace le prix de $2{,}5$ %.
:::

:::recap refs=P4,K31,K33 kp=MATH-104.C5:flux-continu titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K35 kp=MATH-104.C5:puissances titre="À toi : quitter la Terre"
La Terre t'attire où que tu sois, même à des milliards de kilomètres. Faut-il donc une énergie infinie pour partir ?
--- apres ---
Un exposant décide si un univers a une porte de sortie. En entretien, dis l'hypothèse avant le chiffre : sans air, sans rotation, et sans les autres astres.
:::

:::carte ref=K36 kp=MATH-104.C5:flux-continu titre="À toi : un péage qui grandit"
Le vendeur revient : « Le trafic augmente chaque année, votre calcul est trop prudent. » Il n'a pas tort. Jusqu'où le suivre ?
--- apres ---
Près de la frontière, un dixième de point de croissance déplace des dizaines de millions. Méfie-toi d'un prix qui dépend autant d'un seul chiffre supposé.
:::

:::carte ref=K37 kp=MATH-104.C5:puissances titre="À toi : à la frontière"
Sous $\dfrac{1}{x}$, l'aire est infinie ; sous $\dfrac{1}{x^{1{,}01}}$, elle est finie. Et ce qui se glisse entre les deux ?
--- apres ---
La première aire met un temps presque inimaginable à grandir : jusqu'à $A = 10^{100}$, elle n'atteint pas $6$. Aucune machine ne la verrait diverger. Le calcul, si.
:::

:::carte ref=K38 kp=MATH-104.C5:moyenne titre="À toi : moyenne de quoi ?"
Une même chute, une même vitesse, et deux moyennes qui ne sont pas d'accord.
--- apres ---
Le même débat existe en finance : le prix moyen d'une journée change selon qu'on compte par minute ou par titre échangé.
:::

:::carte ref=K39 kp=MATH-104.C5:comparer confiance=oui titre="À toi : la queue de la cloche"
Cette courbe mesure la rareté des grands écarts. Il te faut un couvercle, et tu as le droit de le fabriquer.
--- apres ---
Fabriquer un couvercle calculable, c'est tout l'art de borner un risque : on ne connaît pas le nombre exact, mais on sait ce qu'il ne dépasse pas.
:::
