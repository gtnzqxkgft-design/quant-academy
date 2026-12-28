## Quatre patients, un seul bulletin {#S1}

:::mission ref=K01 kp=PROB-204.C5:variations retour=S5 titre="$R^2 = 99$ % : tu signes ?"
Bienvenue au cabinet des régressions. On y apporte des tableaux de résultats avant de signer, comme on apporte une radio avant d'opérer. Irène, la cheffe, a une règle : ne jamais commencer par le tableau. Première cliente, Solène.
--- apres ---
Un $R^2$ de $99$ % dit que les points sont alignés, pas pourquoi. Deux séries qui montent avec les années s'alignent très facilement. Compare leurs **hausses** : quand l'une accélère, l'autre accélère-t-elle aussi ?
:::

:::predire ref=K02 kp=PROB-204.C5:voir-residus confiance=oui titre="Quatre dossiers, le même bulletin"
Avant Solène, Irène te donne un échauffement : quatre dossiers dont les tableaux sont identiques, au centième près.
--- apres ---
Dix-huit nombres entrent, une poignée en sort. Presque tout s'est perdu en route. Irène retourne les quatre feuilles : les nuages sont au dos.
:::

:::classer ref=K03 kp=PROB-204.C5:voir-residus figure=quatre-nuages titre="Au dos des quatre feuilles"
Même droite sur les quatre dessins. Le tableau ne les distingue pas ; tes yeux, si.
--- apres ---
Un seul des quatre dossiers va bien. Les trois autres ont chacun leur maladie, et une section de ce chapitre par maladie.
:::

:::carte ref=K04 kp=PROB-204.C5:voir-residus lire=def-nuage-residus titre="Le nuage des résidus"
Un **résidu**, c'est l'observé moins le prévu. Le **nuage des résidus** les range selon $x$, ou selon le temps. S'il ne reste que du bruit, tu n'y devines rien. Si tu peux parier sur le prochain point, la droite a oublié quelque chose.
:::

:::exemple ref=K05 kp=PROB-204.C5:voir-residus pourquoi_apres=2 titre="On ausculte la région B"
Ses résidus, des petites stations aux grandes : $4$ ; $2$ ; $-2$ ; $-2$ ; $-4$ ; $-2$ ; $-2$ ; $2$ ; $4$.
--- etape but="Lire les signes" ---
Deux plus, cinq moins, deux plus. Le hasard range rarement si bien.
--- etape but="Nommer la forme" ---
Dessus, dessous, dessus : un **U**. La droite coupe une courbe en deux endroits.
--- etape but="Changer d'outil" ---
On ajoute $x^2$ au modèle, comme une deuxième variable explicative. À $12\,000$ voitures par jour, la courbe annonce $54$ k€ là où la droite disait $34$.
:::

:::estompe ref=K06 kp=PROB-204.C5:voir-residus montrer=1 parties=b,c titre="Et si l'on ajoute des bornes ?"
Solène veut agrandir ses stations. Regarde ce que cachent ces sept résidus avant de commander.
--- etape but="Une station moyenne" ---
$4$ bornes : prévu $5 + 12 = 17$, observé $19$. Résidu : $2$ k€.
--- etape but="La plus grande" ---
$7$ bornes : prévu $5 + 21 = 26$, observé $22$. Résidu : $-4$ k€.
--- etape but="Lire le motif" ---
Dessous, dessus, dessous : un dôme. Les dernières bornes rapportent moins que les premières.
:::

:::pont ref=K07 kp=PROB-204.C5:voir-residus domaine=physique titre="Freiner : la notice est prête"
Un constructeur va imprimer cette droite dans la notice de la voiture. $R^2 = 95$ %, tout le monde est content. Regarde les résidus avant l'imprimeur.
--- apres ---
Les résidus disent **qu'**il manque quelque chose ; la physique dit **quoi**. Un motif n'est pas un échec : c'est une piste.
:::

:::manipuler modele=fonction famille=trinome ref=K08/1 kp=PROB-204.C5:voir-residus a=1 b=0 c=0 x=4 x_min=1 x_max=14 x_pas=1 compare=affine compare_m=11 compare_p=-22 trace=complet sans=racines,delta,sommet,formule nom_x="dizaines de km/h" nom_y=mètres nom_a="vraie distance" nom_b="droite" titre="Et sur l'autoroute ?"
Entre $30$ et $80$ km/h, les deux traits se frôlent. Les essais s'arrêtaient à $100$ km/h. Avance jusqu'à $130$ et lis les deux distances.
--- apres ---
$48$ mètres : dix voitures garées à la file. Pendant les essais, la droite ne se trompait jamais de plus de $12$ m. Un très bon $R^2$ ne dit rien de ce qui se passe hors des données.
:::

:::recap refs=K04,K08 titre="Sans regarder"
:::

## Un bruit qui grandit, un bruit qui dure {#S2}

:::predire ref=K09 kp=PROB-204.C5:dispersion titre="La lettre à la banque"
Retour à la région C, celle qui s'ouvre en éventail. Solène veut emprunter pour y construire une grande station.
--- apres ---
Un seul écart-type pour tout le monde, c'est une pointure moyenne pour toute la famille : trop grande pour l'un, trop petite pour l'autre.
:::

:::estompe ref=K10 kp=PROB-204.C5:dispersion montrer=1 parties=b,c titre="Mesurer l'éventail en trente secondes"
Pas besoin de formule. On coupe le nuage en tranches, et l'on compare leurs largeurs.
--- etape but="Les petites stations" ---
$1 - (-1) = 2$ k€ d'étendue.
--- etape but="Les moyennes" ---
$3 - (-1) = 4$ k€.
--- etape but="Les grandes" ---
$5 - (-5) = 10$ k€, cinq fois la première tranche.
:::

:::carte ref=K11 kp=PROB-204.C5:dispersion lire=def-heteroscedasticite figure=eventail titre="Un grand mot pour un éventail"
Quand la dispersion des erreurs change avec $x$, on parle d'**hétéroscédasticité** : en grec, *dispersion différente*. C'est courant dès qu'on mélange petits et gros. Premier remède : compter en **pour cent**, ou en logarithmes, comme au chapitre sur les pourcentages.
:::

:::piege ref=K12 kp=PROB-204.C5:dispersion confiance=oui titre="Alors, on jette tout ?"
--- apres ---
Garde la pente, jette la marge d'erreur. Il existe des erreurs types faites pour ce cas, dites **robustes** : tu les calculeras dans un prochain module.
:::

:::pont ref=K13 kp=PROB-204.C5:dispersion domaine=finance titre="La bourse a ses tempêtes"
Les rendements ont la même maladie : le calme et l'agitation arrivent par périodes. L'écart-type des rendements s'appelle la **volatilité**. Une seule pour toute l'année, est-ce raisonnable ?
--- apres ---
Un modèle qui suppose le même bruit toute l'année est trop sûr de lui pendant la tempête, trop prudent ensuite. C'est pourquoi on recalcule souvent une volatilité.
:::

:::predire ref=K14 kp=PROB-204.C5:memoire figure=residus-mois titre="Parie sur le mois prochain"
Le bruit peut avoir un autre défaut : la **mémoire**. Voici une station suivie mois par mois.
--- apres ---
Reste un doute. Une pièce de monnaie aussi fait parfois de longues séries. À partir de quand faut-il accuser le bruit ?
:::

:::manipuler modele=loi famille=binomiale ref=K15 kp=PROB-204.C5:memoire n=11 p=0.5 seuil=6 seuil_min=0 seuil_max=11 seuil_pas=1 cote=gauche sans=esperance,ecart_type nom_x="changements de signe" titre="Trop peu de changements, c'est combien ?"
Chaque bâton est la probabilité d'un nombre de changements à pile ou face. Descends le seuil et surveille le total coloré.
--- apres ---
La station n'a changé de signe que $2$ fois en onze passages. À pile ou face, on voit si peu de changements environ $3$ fois sur $100$. Ce bruit a très probablement une mémoire.
:::

:::carte ref=K16/1 kp=PROB-204.C5:memoire lire=def-autocorrelation titre="Des erreurs qui se suivent"
Quand une erreur ressemble à la précédente, on parle d'**autocorrélation** : le bruit est corrélé à lui-même, un pas plus tôt. La cause est souvent banale : des travaux, une météo, une mode qui durent. Premier test, sans formule : compter les changements de signe.
:::

:::predire ref=K17 kp=PROB-204.C5:memoire confiance=oui titre="Le copier-coller du stagiaire"
Pourquoi craindre un bruit qui dure ? Parce que chaque mois répète un peu le précédent. Poussons l'idée au bout : des lignes qui se répètent **complètement**.
--- apres ---
Zéro information de plus, et un tableau deux fois plus sûr de lui. Tu vas refaire son calcul pour voir où il se fait avoir.
:::

:::estompe ref=K18 kp=PROB-204.C5:memoire montrer=1 parties=b,c titre="Une preuve fabriquée en trois collages"
La pente reste à $1$. C'est le reste du bulletin qui s'embellit.
--- etape but="Compter comme le tableur" ---
$24$ lignes, donc $n - 2 = 22$. Avant, c'était $4$.
--- etape but="Refaire l'erreur type" ---
$\sqrt{\dfrac{40}{22}} \times \dfrac{1}{\sqrt{40}} = \dfrac{1}{\sqrt{22}} \approx 0{,}21$, contre $0{,}50$.
--- etape but="Refaire le rapport" ---
$t \approx 4{,}7$, contre $2$. Zéro semble exclu, et personne n'a visité une station de plus.
:::

:::pont ref=K19 kp=PROB-204.C5:memoire domaine=physique titre="Un capteur très bavard"
Chez les ingénieurs, le copier-coller est caché dans la machine : un capteur qui mesure trop vite recopie son dernier chiffre.
--- apres ---
La question utile n'est pas « combien de mesures ? » mais « combien de mesures **neuves** ? ». C'est vrai d'un capteur, d'un sondage et d'un cours de bourse.
:::

:::recap refs=K11,K16 titre="Sans regarder"
:::

## Le point qui tient la droite {#S3}

:::predire ref=K20 kp=PROB-204.C5:influence confiance=oui titre="Un zéro de trop"
Nouveau patient. Quatre cases saines, une seule fausse. Encore faut-il savoir laquelle ferait le plus de dégâts.
--- apres ---
Même faute de frappe, deux dégâts sans rapport. Attrape la cinquième station et tire dessus.
:::

:::manipuler modele=fonction famille=affine ref=K21/1 kp=PROB-204.C5:influence m=0.2 p=-0.1 x=7 x_min=0 x_max=20 x_pas=0.5 niveau=2.3 compare=affine compare_m=0 compare_p=1.3 masquer=antecedent sans=racines,formule nom_x="valeur saisie" nom_y="pente estimée" nom_a="dernier point" nom_b="point du milieu" titre="Tire sur le bout de la droite"
En abscisse, la recette saisie, en k€ ; en hauteur, la pente que le tableur en tire. Un trait pour la dernière station, un autre pour celle du milieu. Fais passer la pente de $1{,}3$ à $2{,}3$.
--- apres ---
$5$ k€ de trop sur une seule case, et la pente gagne un point entier. Sur la station du milieu, tu peux saisir ce que tu veux : son trait reste plat.
:::

:::carte ref=K22/1 kp=PROB-204.C5:influence lire=def-influence titre="Le poids d'un point"
Dans la pente, un point pèse selon sa distance à la moyenne des $x$ :
$$\text{poids} = \dfrac{x_i - \bar x}{S_{xx}}.$$
Un point **aberrant** est loin de la droite. Un point **influent** fait bouger la pente. Ce sont deux défauts différents : au milieu du nuage, un point peut avoir le premier sans le second.
:::

:::estompe ref=K23 kp=PROB-204.C5:influence montrer=1 parties=b,c titre="La facture du zéro de trop"
Le tableur de Solène a reçu $70$ au lieu de $7$. Chiffre les dégâts sans refaire la régression.
--- etape but="Peser la station" ---
Elle est à $5 - 3 = 2$ de la moyenne : poids $\dfrac{2}{10} = 0{,}2$.
--- etape but="Peser la faute" ---
$63$ k€ de trop, à $0{,}2$ par k€ : la pente gagne $12{,}6$ et devient $13{,}9$.
--- etape but="Déplacer la faute au milieu" ---
Poids nul : la pente reste à $1{,}3$. La droite monte, sans pencher.
:::

:::piege ref=K24 kp=PROB-204.C5:influence figure=levier confiance=oui titre="Où est passé le coupable ?"
--- apres ---
Un point isolé se fait obéir : la droite vient à lui, et son résidu fond. Le test qui ne se trompe pas de suspect : calculer la pente avec lui, puis sans lui.
:::

:::carte ref=K25 kp=PROB-204.C5:influence titre="À toi : que faire du point suspect ?"
L'effacer arrangerait tout le monde. C'est justement ce qui doit t'arrêter.
:::

:::recap refs=K22,K21 titre="Sans regarder"
:::

## Deux séries qui montent {#S4}

:::predire ref=K26 kp=PROB-204.C5:fausse-liaison confiance=oui titre="L'âge de la patronne"
On rouvre le dossier de Solène. Un contrat à $3$ M€ par an, et un $R^2$ de $99$ % pour le défendre.
--- apres ---
Personne ne propose de sponsoriser l'anniversaire de Solène. Alors d'où sort ce $99{,}8$ % ?
:::

:::exemple ref=K27 kp=PROB-204.C5:fausse-liaison pourquoi_apres=1 titre="Refaire la pente sans aucun effet"
On fait comme si l'émission ne servait à rien. Quelle pente le tableur afficherait-il quand même ?
--- etape but="Poser le vrai modèle" ---
Les écoutes ont un effet nul : $\beta_1 = 0$. Autre chose fait monter les recettes, de $5$ M€ par an.
--- etape but="Relier l'absente aux écoutes" ---
Un million d'écoutes de plus prend $\dfrac{1}{2{,}4}$ d'année. C'est $\delta$.
--- etape but="Calculer le biais" ---
$0 + 5 \times \dfrac{1}{2{,}4} \approx 2{,}1$ M€ par million d'écoutes. Le tableau de Solène affichait $2{,}0$. Un effet nul suffit donc à tout expliquer.
:::

:::carte ref=K28 kp=PROB-204.C5:fausse-liaison lire=def-fausse-liaison figure=calendrier titre="À toi : des ruches et des bornes"
Une pente fabriquée par le temps s'appelle une **fausse liaison** (*spurious regression*). Le temps pousse les deux séries ; la régression ne le voit pas et relie les deux.
:::

:::predire ref=K29 kp=PROB-204.C5:variations titre="Deux suspects, un seul graphique"
L'émission, ou le calendrier ? Les deux expliquent la même montée. Cherche une situation où ils n'annoncent **pas** la même chose.
--- apres ---
Le calendrier, lui, avance d'un an chaque année, que les écoutes accélèrent ou non. Voilà enfin de quoi départager les deux.
:::

:::estompe ref=K30 kp=PROB-204.C5:variations montrer=1 parties=b,c titre="Le contrôle qui valait $3$ M€"
Les écoutes ont accéléré deux fois. Les recettes ont-elles suivi ?
--- etape but="Calculer les hausses" ---
De l'année $2$ à l'année $3$ : $20 - 16 = 4$ M€. De même pour les autres : $6$ ; $4$ ; $5$ ; $5$ ; $5$.
--- etape but="Les années à $+3$ millions" ---
$\dfrac{4 + 5}{2} = 4{,}5$ M€ en moyenne.
--- etape but="Les années à $+2$ millions" ---
$\dfrac{6 + 5 + 5}{3} \approx 5{,}3$ M€. Quand les écoutes accélèrent, les recettes ne suivent pas.
--- apres ---
Cinq hausses ne prouvent pas que l'effet est nul. Elles disent que la belle courbe du vendeur n'en est pas une preuve.
:::

:::carte ref=K31/1 kp=PROB-204.C5:variations lire=def-variations figure=niveaux-variations titre="Pourquoi les variations voient clair"
La **variation** $\Delta y$ est la valeur d'une année moins celle d'avant. Si $y = \beta_0 + \beta_1 x + \beta_2 t + \varepsilon$, alors
$$\Delta y = \beta_1\,\Delta x + \beta_2 + \Delta\varepsilon.$$
La tendance n'est plus qu'une constante : elle ne peut plus fabriquer de pente.
:::

:::fichier nom=mensuel.csv ref=K32 kp=PROB-204.C5:variations titre="Cinq ans de relevés, mois par mois"
Le vendeur revient avec un fichier plus long. En `D3`, tape `=B3-B2` et recopie vers le bas ; en `E3`, `=C3-C2`. Compare ensuite les colonnes deux à deux avec `COEFFICIENT.CORRELATION`.
--- apres ---
$0{,}99$ sur les niveaux, $0{,}03$ sur les variations. Plus le fichier est long, plus la fausse liaison a l'air vraie. Les variations, elles, ne se laissent pas impressionner.
:::

:::python kp=PROB-204.C5:variations titre="Facultatif : mille faux couples"
```python
import random
random.seed(7)

def r2(a, b):
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    ab = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    aa = sum((x - ma) ** 2 for x in a)
    bb = sum((y - mb) ** 2 for y in b)
    return ab ** 2 / (aa * bb)

def pas():  # soixante pas au hasard
    return [1 if random.random() < 0.5 else -1 for i in range(60)]

def chemin(p):  # la somme des pas
    return [sum(p[:i + 1]) for i in range(60)]

niveaux = variations = 0
for couple in range(1000):
    a, b = pas(), pas()
    niveaux += r2(chemin(a), chemin(b)) > 0.5
    variations += r2(a, b) > 0.5
print(niveaux, variations)
```
```sortie
165 0
```
--- apres ---
Mille couples de courbes sans aucun lien, et sans tendance. En niveaux, $165$ dépassent quand même un $R^2$ de $50$ % ; en variations, aucun. Une série qui garde la mémoire de son passé suffit à créer l'illusion.
:::

:::pont ref=K33 kp=PROB-204.C5:variations domaine=finance titre="L'inflation fait-elle monter la bourse ?"
Un article aligne deux vraies séries qui montent. Tu connais maintenant le contrôle à faire. Mais il a lui aussi ses limites.
--- apres ---
Les variations suppriment la tendance. Elles ne fabriquent pas de données : quatre années restent quatre années.
:::

:::classer ref=K34 kp=PROB-204.C5:pente-ou-doute titre="La planche d'Irène"
Au mur du cabinet, cinq maladies et une seule question : est-ce la pente qui est fausse, ou le doute qu'on affiche autour ?
--- apres ---
Pente malade : ajouter des données n'y change rien, il faut changer le modèle ou corriger le fichier. Erreur type malade : l'effet est peut-être vrai, mais moins sûr qu'affiché.
:::

:::recap refs=K28,K31 titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K35/1 kp=PROB-204.C5:memoire confiance=oui titre="À toi : « Je copie ton fichier neuf fois »"
Beaucoup répondent : « $t$ triple. » C'est la bonne idée, pas le bon nombre.
--- apres ---
**À dire** : « La pente ne change pas ; seul $n - 2$ change, de $4$ à $52$, donc $t$ passe de $2$ à $7{,}2$. Aucune information n'a été ajoutée : ce $t$ est faux. »
:::

:::carte ref=K36 kp=PROB-204.C5:memoire titre="À toi : dix ans de rendements glissants"
Voici le copier-coller le plus élégant de la finance. Trouve combien de lignes sont vraiment neuves.
--- apres ---
**À dire** : « Vos lignes se recouvrent : dix ans ne contiennent que dix fenêtres d'un an distinctes. Je referais le calcul sur celles-là avant de croire ce $t$. »
:::

:::piege ref=K37 kp=PROB-204.C5:variations confiance=oui titre="Il prédit le cours de demain à $99{,}8$ %"
--- apres ---
**À dire** : « Un cours ressemble à celui de la veille ; ce $R^2$ ne mesure que cela. Montrez-moi votre $R^2$ sur les rendements, comparé à une prévision toute bête. »
:::

:::carte ref=K38 kp=PROB-204.C5:dispersion titre="À toi : où est passé $\beta_1$ ?"
Compter en proportion guérit l'éventail. Mais le nouveau tableau ne se lit pas comme l'ancien.
--- apres ---
**À dire** : « Je divise par $m$ pour égaliser le bruit. Les coefficients échangent leurs places : l'effet d'une borne se lit alors dans la constante. »
:::
