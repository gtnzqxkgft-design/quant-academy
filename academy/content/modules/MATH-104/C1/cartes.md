## Retrouver ce qui s'est accumulé {#S1}

:::mission ref=K01 kp=MATH-104.C1:constante retour=S5 titre="La nuit du barrage"
Exemple fictif. Minuit, une retenue d'eau derrière un barrage. Le capteur de niveau est en panne, mais le débitmètre marche encore : tu connais la **vitesse** à laquelle l'eau arrive, rien d'autre. L'équipe qui sait ouvrir la vanne arrive à $10$ h.
:::

:::predire ref=K02 kp=MATH-104.C1:remonter confiance=oui titre="Une nuit plus calme"
Autre nuit, autre pluie. Le débit grossit d'heure en heure. Aucune formule à connaître : réponds avec ce que tu sais.
--- apres ---
$5$ milliers de m³ **par heure**, pendant $5$ **heures** : les heures s'effacent, il reste des milliers de m³. La moyenne des deux bouts a suffi, parce que ce débit suit une droite. Celui de la mission monte, puis redescend. Il faut une méthode plus forte.
:::

:::classer ref=K03 kp=MATH-104.C1:remonter titre="Quatre suspects"
Quatre formules prétendent donner la quantité d'eau entrée en $t$ heures. Fais-les parler : dérive chacune, et compare au vrai débit.
--- apres ---
Dériver suffit à démasquer une fausse formule. Mais **deux** suspects passent le test, $t^2$ et $t^2 + 7$. Le débitmètre seul ne peut pas les départager : garde cette question en tête.
:::

:::carte ref=K04 kp=MATH-104.C1:remonter lire=def-primitive figure=aller-retour titre="Le mot : une primitive"
$F$ est **une primitive** de $f$ sur un intervalle si $F' = f$ sur cet intervalle. Dériver mène de la quantité à sa vitesse ; trouver une primitive fait le chemin inverse. Chercher peut être long. Vérifier prend une ligne.
:::

:::exemple ref=K05 kp=MATH-104.C1:remonter pourquoi_apres=3 titre="Propose, dérive, corrige"
Le débit vaut $2t^3$ : il s'emballe, et la moyenne des deux bouts ne marche plus. Combien est entré en $2$ heures ?
--- etape but="Proposer" ---
Dériver fait perdre $1$ à l'exposant. Pour retomber sur $t^3$, on part de $t^4$.
--- etape but="Dériver" ---
La dérivée de $t^4$ est $4t^3$. On voulait $2t^3$ : c'est deux fois trop.
--- etape but="Corriger" ---
$\dfrac{t^4}{2}$ a pour dérivée $2t^3$. Et la formule donne bien $0$ à $t = 0$, quand rien n'est encore entré.
--- etape but="Répondre" ---
$\dfrac{2^4}{2} = 8$ milliers de m³. La moyenne des deux bouts aurait annoncé $16$, le double.
:::

:::estompe ref=K06 kp=MATH-104.C1:remonter montrer=0 titre="À trous : un orage"
Les trois mêmes gestes, un par question. Cette fois, c'est toi qui tiens le crayon.
--- etape but="Dériver la proposition" ---
$t^3$ a pour dérivée $3t^2$.
--- etape but="Corriger" ---
On voulait $9t^2$, trois fois plus : on prend $3t^3$.
--- etape but="Répondre" ---
Au bout de $2$ heures : $3 \times 8 = 24$ milliers de m³.
:::

:::carte ref=K07 kp=MATH-104.C1:remonter titre="À toi, sans aide : la neige"
Plus de barrage, plus d'étapes. Une vitesse qui grandit, une quantité à retrouver. Avant de répondre, dérive ta formule.
:::

:::manipuler modele=fonction famille=trinome a=1 b=3 c=0 c_min=-6 c_max=6 c_pas=1 x=2 x_min=-4 x_max=4 sans=racines,delta,sommet ref=K08 kp=MATH-104.C1:constante titre="La même pente, partout"
Toutes ces courbes ont la même pente, $2x + 3$ (l'écran note `f` ce que l'énoncé appelle $F$). Fais glisser la courbe jusqu'à ce qu'elle passe à la hauteur $7$ en $x = 2$, puis lis sa hauteur en $0$.
--- apres ---
Monter ou descendre la courbe ne change aucune pente. Voilà pourquoi deux suspects passaient le test. Une seule hauteur connue, et la courbe s'arrête de glisser.
:::

:::carte ref=K09 kp=MATH-104.C1:constante lire=prop-constante figure=courbes-glissees titre="Une famille entière, un seul nombre à trouver"
Sur un intervalle, si $F$ est une primitive de $f$, **toutes** les autres s'écrivent $F + C$, où $C$ est un nombre : la **constante**. Une valeur connue suffit à la fixer : un relevé, un solde, une hauteur de départ.
:::

:::estompe ref=K10 kp=MATH-104.C1:constante montrer=0 titre="Et si une autre se cachait ? La preuve"
**L'idée** : ne pas chercher à quoi ressemblent les primitives. Regarder seulement l'**écart** entre deux d'entre elles.
--- etape but="Dériver l'écart" ---
$(F - H)' = f - f = 0$.
--- etape but="Conclure sur un intervalle" ---
Une fonction de dérivée nulle sur un intervalle y est constante. Donc $F - H = C$.
--- etape but="Surveiller l'hypothèse" ---
Avec un trou au milieu, chaque côté peut avoir sa propre constante. « Sur un intervalle » n'est pas une politesse.
:::

:::piege ref=K11 kp=MATH-104.C1:constante confiance=oui titre="Zéro en zéro"
--- apres ---
« Vaut $0$ en $0$ » ne veut pas dire « constante nulle ». Avec $x^2$, les deux coïncident. Avec $e^x$, non, parce que $e^0 = 1$. Écris $+ C$ à chaque fois, puis remplace.
:::

:::recap refs=P1,K07 titre="Sans regarder"
:::

## Les primitives à connaître {#S2}

:::manipuler modele=secante f="x^4" a=1 a_min=1 a_max=3 a_pas=1 h=0.1 h_crans=0.001,0.01,0.1 x_min=0 x_max=4 y_min=0 y_max=100 masquer=derivee ref=K12 kp=MATH-104.C1:usuelles titre="Une pente trop forte"
On veut les pentes $1$, $8$ et $27$ en $1$, $2$ et $3$. Règle le plus petit $h$, puis relève celles de $x^4$ : combien de fois trop fortes ?
--- apres ---
Quatre fois trop, à chaque arrêt : c'est l'exposant, descendu devant. On l'efface en divisant.
:::

:::carte ref=K13 kp=MATH-104.C1:usuelles lire=prop-usuelles titre="Un exposant de plus, puis on divise"
Une primitive de $x^n$ est $\dfrac{x^{n+1}}{n+1}$, si $n \neq -1$. L'exposant gagne $1$, puis on divise par le **nouvel** exposant. La règle vaut aussi, pour $x > 0$, avec $\dfrac{1}{x^2} = x^{-2}$ et $\sqrt{x} = x^{1/2}$.
:::

:::piege ref=K14 kp=MATH-104.C1:usuelles confiance=oui titre="La règle tombe en panne"
--- apres ---
Il y a un trou dans la liste des puissances, juste en $-1$. Or tu connais déjà une fonction dont la dérivée est $\dfrac{1}{x}$ pour $x > 0$ : c'est $\ln x$. Le logarithme bouche ce trou.
:::

:::classer ref=K15 kp=MATH-104.C1:usuelles titre="Quatre vitesses, quatre quantités"
Les mauvaises réponses se ressemblent toutes : une règle prise dans le mauvais sens. En cas de doute, dérive.
:::

:::carte ref=K16 kp=MATH-104.C1:usuelles titre="À toi, sans aide : sous la barre"
Deux endroits où glisser : le signe, puis la constante. Contrôle les deux avant de valider.
:::

:::predire ref=K17 kp=MATH-104.C1:terme-a-terme confiance=oui titre="La règle qu'on aimerait avoir"
Primitive du premier, fois primitive du second : ce serait commode. Mets cette idée à l'épreuve sur le plus petit exemple possible.
--- apres ---
Un seul exemple, et la règle s'effondre. **La primitive d'un produit n'est pas le produit des primitives.** Ici, il fallait multiplier d'abord : $x \times x = x^2$, dont une primitive est $\dfrac{x^3}{3}$.
:::

:::carte ref=K18 kp=MATH-104.C1:terme-a-terme lire=prop-somme titre="Une somme se sépare"
Une primitive d'une **somme** est la somme des primitives. Un **nombre** qui multiplie reste devant. On avance donc terme par terme. Devant un produit de deux fonctions, on développe d'abord, ou l'on cherche l'une des formes de la suite.
:::

:::pont ref=K19 kp=MATH-104.C1:terme-a-terme domaine=physique titre="Remonter deux fois"
La pesanteur donne l'accélération : la vitesse **de la vitesse**. Pour retrouver une hauteur, il faut remonter deux fois. Prévois une constante à chaque étage.
--- apres ---
Toute la chute libre tient dans ces deux remontées. Un guidage de fusée fait de même : il mesure son accélération, et remonte jusqu'à sa position. Une erreur dans la vitesse de départ le suit donc jusqu'au bout.
:::

:::recap refs=P2,K09 titre="Sans regarder"
:::

## Trois formes cachées {#S3}

:::predire ref=K20 kp=MATH-104.C1:forme-exp confiance=oui titre="Un produit qui n'en est pas un"
Tu sais qu'on ne multiplie pas les primitives. Alors d'où peut venir ce $2x$ ? Dérive les candidats.
--- apres ---
Le $2x$ n'est pas un second facteur : c'est la **trace** laissée par la dérivation de $e^{x^2}$. Devant un produit, demande d'abord si l'un des facteurs est la vitesse de quelque chose dans l'autre.
:::

:::carte ref=K21 kp=MATH-104.C1:forme-exp lire=prop-formes titre="Première forme : l'exponentielle et sa trace"
Une primitive de $u' e^{u}$ est $e^{u}$. S'il manque un **nombre**, propose quand même, dérive, corrige. Pour $x e^{x^2}$ : $e^{x^2}$ a pour dérivée $2x e^{x^2}$, deux fois trop. Une primitive est donc $\dfrac{1}{2} e^{x^2}$.
:::

:::classer ref=K22 kp=MATH-104.C1:forme-exp titre="Réparer, ou renoncer ?"
Un nombre qui manque se répare. Et un $x$ qui manque ? Dérive l'exposant, puis regarde ce qui se trouve devant.
--- apres ---
$e^{x^2}$ a bien des primitives, mais aucune ne s'écrit avec les fonctions que tu connais (résultat admis). Même chose pour la courbe en cloche des statistiques : ses probabilités se lisent dans une table, ou se calculent à la machine.
:::

:::predire ref=K23 kp=MATH-104.C1:forme-puissance confiance=oui titre="Le contrôle en un point"
La formule proposée a l'air juste : un exposant de plus, puis on divise. Teste-la là où le calcul est le plus simple.
--- apres ---
Trois fois trop : $3x + 1$ avance trois fois plus vite que $x$. En dérivant, on **multiplie** par la vitesse du dedans. En remontant, on **divise**. Par combien en tout ? Le programme suivant essaie trois diviseurs.
:::

:::python kp=MATH-104.C1:forme-puissance titre="Trois diviseurs à l'essai"
```python
# pente de (3x+1)**5 / n, en 0
for n in [5, 10, 15]:
    a = (3*0 + 1)**5 / n
    b = (3*0.001 + 1)**5 / n
    pente = (b - a) / 0.001
    print(n, round(pente, 1))
```
```sortie
5 3.0
10 1.5
15 1.0
```
--- apres ---
La pente voulue en $0$ est $1$ : seul le dernier diviseur convient, et c'est $5 \times 3$. Un programme ne trouve pas la primitive à ta place. Il attrape celles qui sont fausses.
:::

:::carte ref=K24 kp=MATH-104.C1:forme-puissance lire=prop-formes titre="Deuxième forme : une puissance et sa trace"
Une primitive de $u' u^n$ est $\dfrac{u^{n+1}}{n+1}$, si $n \neq -1$. Quand $u = ax + b$, sa vitesse est le nombre $a$ : on divise par le nouvel exposant **et** par $a$.
:::

:::estompe ref=K25 kp=MATH-104.C1:forme-puissance montrer=0 titre="À trous : un dedans qui se courbe"
Le $x$ de devant n'est pas là par hasard. Propose, dérive, corrige, puis règle la constante.
--- etape but="Dériver le dedans" ---
$u = x^2 + 1$, donc $u' = 2x$. Devant, il y a $x$ : il manque un nombre, rien d'autre.
--- etape but="Proposer et comparer" ---
$(x^2+1)^4$ a pour dérivée $4 \times 2x (x^2+1)^3 = 8x(x^2+1)^3$ : huit fois trop.
--- etape but="Corriger, puis régler" ---
$\dfrac{(x^2+1)^4}{8}$ vaut $\dfrac{1}{8}$ en $0$. On le retire.
:::

:::predire ref=K26 kp=MATH-104.C1:forme-log confiance=oui titre="Par où attraper cette fraction ?"
Le haut ressemble à la dérivée du bas. Presque. Remets l'enquête dans l'ordre.
--- apres ---
Une fraction dont le haut est la dérivée du bas trahit un logarithme. Le facteur $3$ qui manquait se répare comme tout à l'heure.
:::

:::carte ref=K27 kp=MATH-104.C1:forme-log lire=prop-formes titre="Troisième forme : le haut, dérivée du bas"
Une primitive de $\dfrac{u'}{u}$ est $\ln u$, **là où** $u > 0$. Devant une fraction, un réflexe : dérive le bas. S'il redonne le haut, à un nombre près, tu tiens la réponse. Il reste à régler la constante.
:::

:::piege ref=K28 kp=MATH-104.C1:forme-log confiance=oui titre="Le faux jumeau"
--- apres ---
Cette fonction a bien une primitive, et cette primitive a un nom. Il faut un peu de trigonométrie pour la présenter : ce sera dans un prochain module.
:::

:::pont ref=K29 kp=MATH-104.C1:forme-log domaine=finance titre="Une dette qui grandit toute seule"
Les intérêts s'ajoutent à la dette, puis portent intérêt à leur tour, sans jamais attendre la fin de l'année. Une seule chose est connue : son taux de croissance.
--- apres ---
Voilà d'où sort le $e^{rt}$ des intérêts continus. Personne ne l'a choisi : c'est la seule quantité dont la vitesse reste proportionnelle à ce qui est déjà là.
:::

:::recap refs=P3,K18 titre="Sans regarder"
:::

## Choisir, ajuster, contrôler {#S4}

:::classer ref=K30 kp=MATH-104.C1:forme-puissance figure=trois-formes titre="Quelle piste d'abord ?"
Rien à calculer jusqu'au bout. Repère un dedans, dérive-le, cherche sa trace, puis choisis ta piste.
--- apres ---
Ces pistes ne règlent pas tout. $\ln x$, $x e^x$ ou $\dfrac{1}{x(x+1)}$ ne sont d'aucune des trois formes : il faudra un nouvel outil, plus loin dans ce module.
:::

:::estompe ref=K31 kp=MATH-104.C1:constante montrer=0 titre="Retour à la retenue"
Tu as maintenant tout ce qui manquait à minuit. La mission t'attend à la fin du chapitre : prépare ta réponse.
--- etape but="Remonter, puis régler la constante" ---
$V(t) = 200 + 6t^2 - \dfrac{t^3}{3}$. Contrôle : $V'(t) = 12t - t^2$ et $V(0) = 200$.
--- etape but="Regarder à 9 h" ---
$V(9) = 200 + 486 - 243 = 443$ : encore un peu de marge.
--- etape but="Regarder à 10 h" ---
$V(10) = 200 + 600 - 333{,}33 \approx 466{,}67$.
:::

:::piege ref=K32 kp=MATH-104.C1:constante confiance=oui titre="Le corrigé n'est pas d'accord avec toi"
--- apres ---
Un écart constant : les deux réponses sont justes. Quand le corrigé ne ressemble pas à ta réponse, ne raye rien. Dérive-la, ou soustrais les deux.
:::

:::pont ref=K33 kp=MATH-104.C1:constante domaine=pro titre="La note du stagiaire"
Un débit au départ, un stock à l'arrivée : c'est le calcul le plus courant d'une usine, d'un entrepôt ou d'une trésorerie. Relis cette note avant qu'elle parte.
--- apres ---
« Combien est entré ? » et « combien y a-t-il ? » sont deux questions différentes. Entre les deux, il y a la constante : le stock de départ. Et si l'on n'a aucune formule, seulement des relevés toutes les heures ? Au prochain chapitre, on additionnera.
:::

## Comme un quant {#S5}

:::carte ref=K34 kp=MATH-104.C1:constante titre="Deux courbes sœurs"
Aucune formule n'est donnée, et il n'en faut aucune. Cherche la bonne quantité à regarder.
:::

:::carte ref=K35 kp=MATH-104.C1:forme-puissance titre="Le logarithme en haut"
Un produit se cache dans cette fraction. Sépare-la, et demande qui est la vitesse de qui.
:::

:::carte ref=K36 kp=MATH-104.C1:forme-log confiance=oui titre="Trois fois sa taille"
La réponse qui vient toute seule est un petit nombre entier. Elle est fausse.
:::

:::carte ref=K37 kp=MATH-104.C1:forme-log titre="Le logarithme en bas"
Presque la même fraction qu'il y a deux écrans. Pas du tout la même primitive.
:::

:::carte ref=K38 kp=MATH-104.C1:forme-log titre="Il manque le haut"
Le bas a une dérivée, mais elle n'est nulle part. Peux-tu la faire apparaître sans changer la valeur de la fraction ?
:::
