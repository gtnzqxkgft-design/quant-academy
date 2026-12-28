## Cent contrôles du même lot {#S1}

:::mission ref=K01 kp=PRO-203.C3:trancher retour=S5 titre="Trente mille euros pour un point"
À la fin du chapitre, tu enverras une lettre à ce logisticien. Il cherchera la faille. Pour l'instant, décide avec ton intuition.
--- apres ---
Un pourcentage tiré d'un échantillon arrive toujours avec une marge. Si la limite du contrat tombe dedans, le contrôle ne tranche pas : compare le prix de contrôles en plus à l'enjeu.
:::

:::predire ref=K02 kp=PRO-203.C3:tirage confiance=oui titre="Quinze, puis vingt-six"
Même lot, même méthode, deux comptes très différents. Avant d'accuser quelqu'un, réfléchis.
--- apres ---
Refais l'expérience cent fois : les deux comptes s'écartent de $11$ colis ou plus environ $9$ fois. Les $400$ colis tirés forment un **échantillon** : une partie du lot, choisie au hasard, pour juger le tout.
:::

:::manipuler modele=frequence famille=urne ref=K03 kp=PRO-203.C3:tirage titre="« Vous voyez, on progresse »" boules=20 gagnantes=1 graine=5 n=0 n_min=0 n_max=2000 n_pas=50 nom_a=faux nom_b=juste experience="colis tirés au hasard" y_min=0 y_max=0.2 masquer=probabilite
Appuie sur Lancer, ou avance le curseur : chaque cran tire $50$ colis de plus, au hasard, dans un lot déjà préparé. Regarde la part de colis faux à $100$, à $400$, puis à $2\,000$.
--- apres ---
Le lot contenait $5$ % de colis faux du début à la fin. La courbe ne montre pas un progrès : elle montre ta précision qui s'améliore.
:::

:::predire ref=K04 kp=PRO-203.C3:tirage confiance=oui titre="Cent contrôleurs honnêtes"
Personne ne triche, personne ne compte mal. Essaie quand même de deviner combien se tromperont de conclusion.
--- apres ---
Une fois sur cinq, un contrôle honnête blanchit un lot en faute. Ton $5$ % à toi peut sortir d'un lot à $4$ %, ou à $6$ %. Reste à mesurer cette liberté du hasard.
:::

:::estompe ref=K05 kp=PRO-203.C3:tirage figure=cent-controles montrer=1 titre="Mesurer ce désordre"
Un point de la figure, c'est un contrôle. Tous viennent du même lot. Quelle largeur a ce tas ?
--- etape but="Le nombre de colis faux" ---
C'est une loi binomiale. Son écart-type est $\sqrt{np(1-p)}$ : ici $\sqrt{400 \times 0{,}05 \times 0{,}95} \approx 4{,}36$ colis.
--- etape but="La part, dans ce contrôle" ---
$4{,}36 \div 400 = 0{,}0109$, soit $1{,}1$ point.
--- etape but="La part, dans tous les cas" ---
$$\frac{\sqrt{np(1-p)}}{n} = \sqrt{\frac{p(1-p)}{n}}.$$
:::

:::piege ref=K06 kp=PRO-203.C3:tirage confiance=oui titre="« Vous n'avez vu que 0,8 % de mes colis »"
Première objection sérieuse : $400$ colis sur $50\,000$, cela paraît très peu.
--- apres ---
Pour juger une soupe, une cuillère suffit, dans une casserole comme dans une cuve. À une condition : avoir remué. Retiens-la, elle décidera de la fin de la dispute.
:::

:::recap kp=PRO-203.C3:tirage refs=K05 titre="Sans regarder"
:::

## Cinq pour cent, à combien près {#S2}

:::predire ref=K07 kp=PRO-203.C3:marge confiance=oui titre="Une phrase qu'il ne pourra pas attaquer"
« Cinq pour cent ? Un autre contrôleur aurait trouvé trois et demi. » Il a raison. Il te faut une phrase qui résiste à cela.
--- apres ---
Ces $2$ points s'appellent la **marge d'erreur** : deux écarts-types de la part. Les tableurs prennent $1{,}96$ ; nous prenons $2$, plus facile de tête et un peu plus prudent.
:::

:::carte ref=K08 kp=PRO-203.C3:marge lire=def-marge figure=intervalle titre="La part, la marge, l'intervalle"
$\hat p$ (« p chapeau ») est la part que tu **vois**. $p$ est la vraie, que personne ne connaît. La marge part de $\hat p$ et va de chaque côté :
$$\text{marge} = 2\sqrt{\frac{\hat p(1-\hat p)}{n}}.$$
:::

:::exemple ref=K09 kp=PRO-203.C3:marge pourquoi_apres=4 titre="Ton contrôle : 20 faux sur 400"
Cinq étapes, toujours dans cet ordre. Fais-les sur ton brouillon avant de révéler.
--- etape but="La part observée" ---
$20 \div 400 = 0{,}05$.
--- etape but="Multiplier par ce qui manque pour faire 1" ---
$0{,}05 \times 0{,}95 = 0{,}0475$.
--- etape but="Diviser par le nombre de colis tirés" ---
$0{,}0475 \div 400 = 0{,}00011875$.
--- etape but="Prendre la racine, puis doubler" ---
$\sqrt{0{,}00011875} \approx 0{,}0109$, et $2 \times 0{,}0109 \approx 0{,}022$.
--- etape but="Retirer, ajouter" ---
$5 - 2{,}2 = 2{,}8$ et $5 + 2{,}2 = 7{,}2$.
:::

:::estompe ref=K10 kp=PRO-203.C3:marge montrer=1 titre="Les étiquettes illisibles, à toi"
Mêmes gestes, autre défaut. La part est faite.
--- etape but="La part observée" ---
$60 \div 300 = 0{,}2$.
--- etape but="Le produit" ---
$0{,}2 \times 0{,}8 = 0{,}16$.
--- etape but="Diviser, racine, doubler" ---
$2\sqrt{0{,}16 \div 300} \approx 0{,}046$, soit $4{,}6$ points.
--- etape but="Retirer la marge" ---
$20 - 4{,}6 = 15{,}4$ %.
:::

:::pont ref=K11 kp=PRO-203.C3:marge domaine=finance titre="Le même calcul chez un auditeur"
Un auditeur vérifie les comptes d'une société. Il n'ouvre pas toutes les factures : il en tire au hasard, comme toi. Sa conclusion a donc une marge, comme la tienne.
:::

:::fichier nom=cent-audits.csv ref=K12 kp=PRO-203.C3:marge titre="Cent intervalles, combien de ratés ?" corrige=cent-audits-corrige.xlsx
Pour une fois, on connaît la vérité. Ouvre le fichier dans ton tableur : une ligne, un contrôle. La racine s'écrit `RACINE(…)`, deux conditions à la fois `ET(…;…)`, et `NB.SI` compte les `VRAI`.
--- apres ---
Quatre contrôleurs sur cent ont fait un travail impeccable et donnent un intervalle faux. Ils ne peuvent pas le savoir.
:::

:::piege ref=K13 kp=PRO-203.C3:marge confiance=oui titre="95 % de quoi ?"
Le fichier vient de te montrer la réponse. Presque tout le monde la formule de travers.
--- apres ---
Le nom complet est **intervalle de confiance à $95$ %**. La confiance va à la méthode, pas à un intervalle en particulier. Pense à un filet qui attrape son poisson $95$ fois sur $100$ : une fois remonté, le tien est plein ou vide.
:::

:::classer ref=K14 kp=PRO-203.C3:trancher titre="Quatre contrats, un seul contrôle"
Le même intervalle peut condamner, blanchir, ou ne rien dire. Tout dépend de la limite.
:::

:::carte ref=K15 kp=PRO-203.C3:trancher lire=def-trancher figure=trois-limites titre="Où tombe la limite ?"
Une limite est **dépassée** quand tout l'intervalle est au-dessus d'elle. **Respectée** quand il est tout entier en dessous. Si elle tombe dedans, le contrôle ne tranche pas.
:::

:::piege ref=K16 kp=PRO-203.C3:trancher confiance=oui titre="Il retourne ton argument"
--- apres ---
« On ne sait pas » est une réponse complète, à une condition : dire combien coûterait de savoir. C'est la section suivante.
:::

:::recap refs=K10,K15 titre="Sans regarder"
:::

## Le prix d'un point {#S3}

:::predire ref=K17 kp=PRO-203.C3:quatre-fois confiance=oui titre="Deux fois plus précis, s'il te plaît"
« Revenez avec un vrai contrôle », dit le logisticien. Ta marge est de $2{,}2$ points ; il te faudrait environ la moitié. Pose-toi la question sur un cas simple.
--- apres ---
Quatre fois plus de colis, donc quatre fois plus d'argent, pour une marge deux fois plus petite. Les premiers colis apprennent beaucoup, les derniers très peu.
:::

:::manipuler modele=limite ref=K18 kp=PRO-203.C3:quatre-fois titre="Trouve le nombre toi-même" f="200*racine(0.0475/x)" en=inf limite=0 epsilon=4 epsilon_crans=1,2,4 rang=100 rang_min=100 rang_max=2000 rang_pas=25 x_min=50 x_max=2400 nom_x="colis contrôlés" nom_y="marge en points" sans=formule
$\varepsilon$ (« epsilon ») est la marge que tu veux, en points. $A$ est le nombre de colis. Pour $\varepsilon = 4$, puis $2$, puis $1$, avance $A$ jusqu'à ce que la case du bas dise « aucun » : la marge est alors assez petite, et elle le reste.
--- apres ---
De $4$ à $2$ points, il a fallu $350$ colis de plus. De $2$ à $1$ point, $1\,425$. Le dernier point est le plus cher.
:::

:::estompe ref=K19 kp=PRO-203.C3:quatre-fois figure=quatre-fois montrer=1 titre="Pourquoi quatre, et pas deux"
Le curseur l'a montré. Trois lignes le démontrent, pour n'importe quel contrôle.
--- etape but="Partir de l'écart-type d'une part" ---
$\sqrt{\dfrac{p(1-p)}{n}}$ : le nombre de colis est **sous** la racine.
--- etape but="Tirer quatre fois plus de colis" ---
$\sqrt{\dfrac{p(1-p)}{4n}} = \dfrac{1}{\sqrt 4}\sqrt{\dfrac{p(1-p)}{n}} = \dfrac12\sqrt{\dfrac{p(1-p)}{n}}$.
--- etape but="Trois fois plus précis" ---
Il faut un facteur dont la racine est $3$ : $3^2 = 9$.
:::

:::exemple ref=K20 kp=PRO-203.C3:quatre-fois pourquoi_apres=1 titre="La taille qu'il te faut, à la calculatrice"
Entre $5$ % et la limite de $4$ %, il y a un point. Il te faut donc une marge d'un point au plus. On retourne la formule.
--- etape but="Écrire ce que l'on veut" ---
$2\sqrt{\dfrac{0{,}05 \times 0{,}95}{n}} = 0{,}01$.
--- etape but="Mettre au carré, pour libérer n" ---
$\dfrac{4 \times 0{,}0475}{n} = 0{,}0001$.
--- etape but="Isoler n" ---
$n = \dfrac{0{,}19}{0{,}0001} = 1\,900$ colis.
--- etape but="Compter ce qui manque" ---
$1\,900 - 400 = 1\,500$ colis, soit $1\,500 \times 1{,}50 = 2\,250$ €.
:::

:::carte ref=K21 kp=PRO-203.C3:quatre-fois titre="À toi : les abat-jour rayés"
Un autre problème, sans aide. Avant de valider, remets ton résultat dans la formule de la marge : c'est la vérification la plus rapide.
:::

:::piege ref=K22 kp=PRO-203.C3:quatre-fois confiance=oui titre="Je m'arrête quand ça m'arrange"
Il a l'air malin, et même économe.
--- apres ---
Écris la taille **avant** d'ouvrir le premier colis. Toi, tu auras regardé deux fois, à $400$ puis à $1\,900$ : le faux signal arrive alors $9$ fois sur $100$, pas $29$. Dis-le si l'on te le demande.
:::

:::recap refs=K21,K15 titre="Sans regarder"
:::

## Mille colis ne sauvent pas un mauvais tirage {#S4}

:::predire ref=K23 kp=PRO-203.C3:biais confiance=oui titre="Il contre-attaque avec 1 900 colis"
« Moi aussi, j'ai contrôlé $1\,900$ colis. $2$ %. Et ma marge est meilleure que la vôtre. » Les deux affirmations sont vraies.
--- apres ---
La cuillère était grande, mais la soupe n'était pas remuée. Un tirage qui penche d'un côté est **biaisé**. Reste une question : que cachent les colis qu'il n'a pas regardés ?
:::

:::carte ref=K24 kp=PRO-203.C3:biais lire=def-biais figure=deux-tirages titre="Trouver ce qu'il ne montre pas"
La marge mesure le hasard du tirage, et rien d'autre. Un contrôle biaisé, plus gros, devient seulement plus sûr d'une réponse fausse. Le groupe oublié, lui, se calcule.
:::

:::classer ref=K25 kp=PRO-203.C3:biais titre="Quatre façons de choisir les colis"
Pour chaque méthode, cherche un colis qui n'aurait presque aucune chance d'être regardé. S'il n'existe pas, le tirage tient.
--- apres ---
Refuse les colis « bien choisis », même par quelqu'un d'honnête. Demande la liste complète, et laisse le tableur tirer.
:::

:::predire ref=K26 kp=PRO-203.C3:petits-nombres confiance=oui titre="Soixante lampes, zéro erreur"
Il change de terrain : « Regardez plutôt notre nouveau modèle. Zéro défaut. » La formule donne $2\sqrt{0 \times 1 \div 60} = 0$.
--- apres ---
Une formule qui se dit sûre à cent pour cent après soixante lampes est une formule sortie de son domaine. Il faut poser la question autrement.
:::

:::exemple ref=K27 kp=PRO-203.C3:petits-nombres pourquoi_apres=3 titre="Quel taux aurait pu se cacher ?"
On suppose un taux, et l'on cherche la chance qu'il ne se montre pas sur $60$ lampes.
--- etape but="Si le vrai taux était de 1 %" ---
$0{,}99^{60} \approx 0{,}55$ : ne rien voir serait banal.
--- etape but="S'il était de 5 %" ---
$0{,}95^{60} \approx 0{,}046$ : ne rien voir serait rare, moins de $5$ fois sur $100$.
--- etape but="Conclure" ---
Jusqu'à $5$ % environ, un taux peut se cacher derrière ces soixante lampes. Au-delà, il se serait presque sûrement montré.
:::

:::carte ref=K28 kp=PRO-203.C3:petits-nombres lire=prop-trois-sur-n titre="Trois sur n"
Zéro cas sur $n$ : le vrai taux peut aller jusqu'à $\dfrac{3}{n}$ environ. Pour $60$ lampes, $3 \div 60 = 5$ %. La formule de la marge, elle, demande au moins une dizaine de cas **de chaque sorte** : faux et justes.
:::

:::pont ref=K29 kp=PRO-203.C3:biais domaine=finance titre="Neuf offres sur douze"
Un vrai cas, le nôtre. Nous aurions pu écrire « $75$ % des offres demandent un tableur ». Nous ne l'avons pas fait.
--- apres ---
Puisque tu te le demandes peut-être : dans les petites listes d'offres que nous avons lues, les statistiques sont rarement exigées, souvent seulement souhaitées. Elles servent d'abord à ne pas se tromper soi-même.
:::

:::carte ref=K30 kp=PRO-203.C3:trancher titre="Le grand contrôle : à toi"
$1\,500$ colis de plus, tirés au hasard, de jour comme de nuit. Avec tes $400$ premiers, cela fait $1\,900$. Rien n'est joué : à $4{,}9$ % de colis faux, la limite serait encore dans l'intervalle.
--- apres ---
$4{,}4$ % : même le bout de l'intervalle le plus favorable au logisticien dépasse $4$ %. Cette fois, la limite est dehors. Il reste à l'écrire.
:::

:::carte ref=K31 kp=PRO-203.C3:trancher titre="À toi : la lettre à envoyer"
Cinq phrases, dans un ordre que l'on ne peut pas démonter.
--- apres ---
Dépense : $2\,850$ € de contrôle en tout. Enjeu : $30\,000$ €. Et si l'intervalle avait été de $3{,}2$ à $5{,}2$ % ? La lettre honnête aurait été : « Nous ne pouvons pas conclure. »
:::

:::travail duree=30 titre="Cent observations autour de toi"
Choisis une question à deux réponses, que tu peux observer sans déranger personne : feux rouges ou verts à ton arrivée, livres avec ou sans image, pages d'un manuel avec ou sans figure. Note cent cas, puis écris une demi-page.
--- grille ---
- Le tableau contient cent observations, notées une par une, avec la façon dont chacune a été choisie.
- La part observée et sa marge sont calculées, en points, avec le détail du calcul.
- L'intervalle est écrit en toutes lettres, dans une phrase sans « 95 % de chances ».
- Une phrase dit ce que ces cent cas ne permettent pas de conclure, et quel cas ne pouvait pas être observé.
--- apres ---
La dernière ligne est la plus rare dans les rapports que tu liras. C'est souvent celle qui fait la différence entre un chiffre et une preuve.
:::

:::recap refs=K24,K28,K17 titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K32 kp=PRO-203.C3:marge titre="Un sondage, sans aide et de tête"
Pas de calculatrice. Le recruteur regarde comment tu simplifies.
:::

:::carte ref=K33 kp=PRO-203.C3:petits-nombres titre="« Garantissez-vous zéro ? » À toi"
La question est posée devant le conseil d'administration, qui espère entendre oui.
:::

:::carte ref=K34 kp=PRO-203.C3:biais titre="Compter les plaintes, sans aide"
Un tableau à deux lignes suffit : les lésés, les autres.
:::

:::piege ref=K35 kp=PRO-203.C3:trancher confiance=oui titre="Lequel est le meilleur entrepôt ?"
--- apres ---
Comparer deux mesures demande un outil de plus : le hasard habituel de leur **écart**. C'est le sujet du chapitre suivant.
:::

:::carte ref=K36 kp=PRO-203.C3:marge titre="À toi : une marge trop belle"
Le calcul est facile. La dernière question est celle qui compte : que suppose la formule ?
:::
