## Une infinité de passages {#S1}

:::mission ref=K01 kp=MATH-206.C6:bolzano retour=S6 figure=crete titre="Où poser la caméra ?"
Deux gardes, une seule caméra, un loup à collier. « Inutile de la poser, dit le garde pressé. Il va où il veut, on ne peut rien promettre. » La garde prudente regarde la carte : « On peut promettre quelque chose. Et je te dirai même en combien de coups de crayon. »
--- apres ---
Une seule information a suffi : la crête a deux bouts. Onze coups de crayon plus tard, la garde tient un tronçon où le loup reviendra sans fin. Ce qu'elle ne sait pas, elle le dit aussi : lequel, et quand.
:::

:::classer ref=K02 kp=MATH-206.C6:bolzano titre="Il reste, il revient, ou il s'en va ?"
Avant de promettre, il faut s'entendre sur les mots. « Il passe une infinité de fois » et « il y est à partir d'un certain moment » : à la radio, les deux gardes les confondent. Tu ne feras pas l'erreur.
--- apres ---
**Une infinité de fois** : après n'importe quel rang, il en reste un. C'est ta seule façon de le vérifier, car personne ne compte jusqu'au bout.
:::

:::piege ref=K03 kp=MATH-206.C6:bolzano confiance=oui titre="Presque là, sans fin"
Le garde pressé pose la caméra au km $5$ et attend le loup pile sur le poteau. Fais le calcul à sa place.
--- apres ---
Il n'est jamais sur le poteau, et toujours dans l'image. La bonne question n'est donc pas « où repasse-t-il **exactement** ? », mais « **autour de quoi** revient-il ? »
:::

## Garder certains termes, dans l'ordre {#S2}

:::predire ref=K04 kp=MATH-206.C6:extraite titre="La pile faiblit"
La pile du collier se vide. Pour l'économiser, on ne lit plus qu'une partie des signaux. Il faut une formule, sinon personne ne saura lesquels.
--- apres ---
On a jeté des signaux, et il en reste une infinité. Ce qui reste est encore une suite, avec sa propre numérotation. Il lui faut un nom.
:::

:::carte ref=K05 kp=MATH-206.C6:extraite lire=def-extraite figure=peigne titre="Le mot : suite extraite"
Une **suite extraite** de $(u_n)$ garde les rangs $\varphi(1) < \varphi(2) < \varphi(3) < \dots$, sans jamais reculer ni s'arrêter. On la note $(u_{\varphi(n)})$, et l'on lit « u de fi de n ». $\varphi(n)$ dit **où** chercher le terme gardé numéro $n$.
:::

:::classer ref=K06 kp=MATH-206.C6:extraite titre="Permis ou pas ?"
Le garde pressé propose cinq façons de trier les signaux. Certaines trichent avec l'ordre, une autre avec l'infini.
--- apres ---
Deux conditions : avancer strictement, et ne jamais s'arrêter. Une formule n'est pas demandée. Ce détail nous sauvera à la section suivante.
:::

:::piege ref=K07 kp=MATH-206.C6:extraite confiance=oui titre="Le centième signal lisible"
Au début, le collier crachote. On jette ces signaux-là. La garde prudente note au crayon le numéro d'arrivée de chaque signal qu'elle garde.
--- apres ---
Le même argument, sans rien jeter : le terme gardé numéro $n$ a un rang d'au moins $n$. On écrit $\varphi(n) \geq n$. Une petite ligne, et tout le reste va s'appuyer dessus.
:::

:::manipuler modele=limite u="(-1)^n*(1 + 2/n)" limite=0 limite_min=-2 limite_max=2 limite_pas=0.5 epsilon=0.4 rang=1 rang_min=1 rang_max=25 rang_pas=1 n_max=40 sans_limite=oui y_min=-3.5 y_max=3.5 nom_y=position unite_y=km ref=K08 kp=MATH-206.C6:heritage titre="Un loup, deux tanières"
Déplace le centre du couloir et le rang. Aucun réglage ne garde **tous** les points. Mais à certaines hauteurs, le couloir en attrape une infinité. Lesquelles ?
--- apres ---
Les pairs s'approchent de $1$, les impairs de $-1$. Deux extraites, deux limites. Le loup n'a pas de gîte, il en a deux, et cela va suffire à prouver quelque chose.
:::

:::estompe ref=K09 kp=MATH-206.C6:heritage montrer=1 titre="Ce qu'une extraite hérite"
Si toute la suite finit dans le couloir, une partie de la suite peut-elle rester dehors ?
--- etape but="Le couloir" ---
Soit $\varepsilon > 0$. $(u_n)$ tend vers $\ell$ : il existe $N$ tel que, pour tout $n \geq N$, $\lvert u_n - \ell \rvert \leq \varepsilon$.
--- etape but="Le rang gardé" ---
Soit $n \geq N$. Alors $\varphi(n) \geq n \geq N$.
--- etape but="Conclure" ---
Donc $\lvert u_{\varphi(n)} - \ell \rvert \leq \varepsilon$ : l'extraite tend aussi vers $\ell$.
--- apres ---
**Toute extraite d'une suite convergente a la même limite.** C'est vrai, et un peu plat. Lis-le à l'envers, il devient une arme.
:::

:::exemple ref=K10 kp=MATH-206.C6:heritage pourquoi_apres=3 titre="Deux lignes suffisent"
Prouver qu'une suite n'a pas de limite, c'est d'habitude pénible : il faut battre tous les candidats. Regarde celle-ci tomber : $v_n = (-1)^n \left(1 + \dfrac{2}{n}\right)$.
--- etape but="Une première extraite" ---
$v_{2n} = 1 + \dfrac{2}{2n} = 1 + \dfrac{1}{n}$, qui tend vers $1$.
--- etape but="Une seconde" ---
$v_{2n+1} = -1 - \dfrac{2}{2n + 1}$, qui tend vers $-1$.
--- etape but="Le choc" ---
$1 \neq -1$ : $(v_n)$ n'a pas de limite.
:::

:::piege ref=K11 kp=MATH-206.C6:heritage confiance=oui titre="Une extraite trop sage"
« J'ai lu un signal sur deux pendant l'hiver, dit le garde pressé. Il va vers le km $7$, c'est réglé. »
--- apres ---
Une extraite seule désigne un candidat. Pour l'élire, il faut que les **autres** termes suivent : si les pairs **et** les impairs vont vers $7$, alors toute la suite y va, car il n'y a pas d'autre rang.
:::

:::recap refs=P1,K04/2 titre="Trier, puis conclure"
:::

## Couper en deux, garder l'infini {#S3}

:::predire ref=K12 kp=MATH-206.C6:bolzano titre="Un trait au km 8"
La garde prudente trace un trait au milieu de la crête. « De ce côté, ou de l'autre. » Le garde pressé hausse les épaules : « Et alors ? Ça ne t'apprend rien. »
--- apres ---
Une infinité de signaux dans deux boîtes : une boîte au moins en reçoit une infinité. Cela a l'air de rien. C'est le moteur de tout le théorème.
:::

:::piege ref=K13 kp=MATH-206.C6:bolzano confiance=oui titre="Neuf cents sur mille"
« Alors c'est l'ouest, dit le garde pressé, j'ai les relevés. » Il pose mille signaux sur la table.
--- apres ---
On sait qu'une bonne moitié existe, sans savoir la montrer. C'est étrange, et c'est honnête. La garde reprend son crayon : si une moitié marche, pourquoi s'arrêter là ?
:::

:::manipuler modele=fonction famille=exponentielle u0=16000 taux=-0.5 x=0 x_min=0 x_max=16 x_pas=1 niveau=10 echelle=log nom_x=coupes nom_y="longueur du tronçon" unite_y=m sans=formule masquer=antecedent ref=K14 kp=MATH-206.C6:bolzano titre="Coups de crayon"
Avant de toucher : dix coupes, cent, mille ? Avance d'une coupe à la fois, jusqu'à passer sous la ligne des $10$ m.
--- apres ---
De $16$ km à moins de $10$ m, en si peu de traits. Sur ce graphique, chaque coupe est une marche de même hauteur : couper en deux, c'est descendre d'une marche.
:::

:::estompe ref=K15 kp=MATH-206.C6:bolzano montrer=2 figure=coupes titre="Le crayon de la garde"
Sur la figure, les moitiés gardées sont : ouest, est, est, ouest. Suis les tronçons, puis refais le chemin avec d'autres choix.
--- etape but="Ouest" ---
De $[0\,; 16]$, on garde $[0\,; 8]$.
--- etape but="Est" ---
De $[0\,; 8]$, on garde $[4\,; 8]$.
--- etape but="Est, puis ouest" ---
$[6\,; 8]$, puis $[6\,; 7]$. Quatre coupes : la longueur est passée de $16$ km à $1$ km.
--- apres ---
Les bouts gauches montent, les bouts droits descendent, l'écart tend vers $0$ : ce sont deux **suites adjacentes**. Elles se referment sur un seul point, $\ell$. Reste à y envoyer des signaux.
:::

:::carte ref=K16 kp=MATH-206.C6:bolzano titre="Un signal par tronçon"
Il manque une chose : des signaux qui vont vers ce point. La règle est simple. Un par tronçon, et toujours **plus tard** que le précédent. À toi de les choisir.
--- apres ---
Personne ne t'a donné de formule pour ces rangs, et c'est une vraie extraite. Tu viens de faire, à la main, le cœur d'une preuve qui porte deux noms.
:::

:::carte ref=K17 kp=MATH-206.C6:bolzano lire=thm-bw titre="Le théorème : Bolzano-Weierstrass"
**Toute suite bornée de réels a une suite extraite convergente.** Aucune règle à connaître, aucune formule à deviner. Tu as tous les gestes : remets la preuve debout.
:::

:::piege ref=K18 kp=MATH-206.C6:bolzano confiance=oui titre="Sans clôture"
Le théorème demande une suite **bornée**. Enlève la clôture : est-ce toujours perdu ?
--- apres ---
« Bornée » suffit, mais n'est pas nécessaire. Sans elle, tout peut arriver : une extraite qui converge, ou aucune.
:::

:::pont ref=K19 kp=MATH-206.C6:bolzano domaine=physique titre="La pile est morte"
Aucun instrument n'envoie une infinité de mesures. Le théorème parle d'un modèle. Avec un nombre **fini** de signaux, il reste un cousin plus modeste, que l'on sait compter : si tout est réparti, un tronçon en reçoit au moins la moyenne.
--- apres ---
Avec une infinité, on promettait l'infini. Avec un nombre fini, on promet la moyenne, arrondie au-dessus. Les physiciens et les informaticiens s'en servent tous les jours.
:::

:::travail duree=30 titre="Lis une vraie preuve"
Ouvre, dans le livre libre cité en fin de leçon, la preuve du théorème de Bolzano-Weierstrass. Elle est plus sèche que la nôtre, et dit « sous-suite » pour « suite extraite ». Recopie-la à la main, et écris **en face de chaque ligne** ce qu'elle utilise.
--- grille ---
- La phrase « une infinité de » est soulignée partout où elle sert.
- La ligne qui utilise les suites adjacentes, ou un encadrement, est repérée.
- La ligne qui construit $\varphi$ est réexpliquée en une phrase à moi.
- L'endroit exact où sert le mot « bornée » est entouré.
- Un mot inconnu a été cherché, et sa définition est dans la marge.
--- apres ---
Une page lue ainsi en vaut dix parcourues. Garde-la dans ton carnet de preuves : un livre de maths se lit toujours comme cela, crayon en main.
:::

:::recap refs=P2,K07/2 titre="Couper, puis compter"
:::

## Des pas minuscules {#S4}

:::predire ref=K20 kp=MATH-206.C6:petits-pas titre="Le loup fatigué"
Autre loup, autre crête, sans fin celle-là. Il vieillit : $1$ km le premier jour, puis $\dfrac{1}{2}$, puis $\dfrac{1}{3}$… Au bout d'un an, il fait moins de $3$ mètres par jour. « Lui au moins, dit le garde pressé, il va s'arrêter quelque part. »
--- apres ---
Mille ans d'observation, et l'on se trompait. Voici comment le voir en une minute, avec une simple addition.
:::

:::carte ref=K21 kp=MATH-206.C6:petits-pas titre="Compter par paquets"
Additionner un million d'étapes, personne n'en a envie. La garde prudente, elle, les ramasse par **paquets**. Prends-en un, et ne cherche pas la valeur exacte : cherche ce qui est garanti.
--- apres ---
Des étapes deux fois plus petites, mais deux fois plus nombreuses. Chaque paquet rapporte au moins un demi-kilomètre. Et des paquets, il y en a une infinité.
:::

:::carte ref=K22 kp=MATH-206.C6:petits-pas lire=prop-harmonique figure=paquets titre="Ce que gagne un doublement"
Du rang $n + 1$ au rang $2n$, il y a $n$ termes, tous au moins égaux à $\dfrac{1}{2n}$ : leur somme vaut au moins $\dfrac{1}{2}$. Donc $1 + \dfrac{1}{2} + \dots + \dfrac{1}{n}$ dépasse tout nombre. Combien de doublements pour être tranquille ?
:::

:::python kp=MATH-206.C6:petits-pas titre="Le programme qui s'arrête trop tôt"
```python
somme = 0
n = 1
# on s'arrête dès que le terme
# passe sous un millième
while 1 / n >= 0.001:
    somme = somme + 1 / n
    n = n + 1
print(n)
```
```sortie
1001
```
--- apres ---
À cet instant, `somme` vaut $7{,}485$. « C'est le total », annonce le stagiaire. Avec un arrêt à $0{,}00001$, le même programme trouverait $12{,}09$. Ce nombre dit où l'on s'est lassé, rien d'autre.
:::

:::pont ref=K23 kp=MATH-206.C6:petits-pas domaine=info titre="Le total qui se fige"
« Alors je n'arrête plus rien, dit le stagiaire. Je laisse tourner jusqu'à ce que l'écran ne bouge plus. » Il choisit une petite machine, économe en chiffres, et va dîner. Au retour, l'écran est figé.
--- apres ---
« Ça ne bouge plus » est une phrase sur la machine, pas sur la somme.
:::

:::manipuler modele=limite u="4.5 + 0.5*cos(4*racine(n))" limite=4.5 limite_min=4 limite_max=5 limite_pas=0.25 epsilon=0.2 rang=1 rang_min=1 rang_max=120 rang_pas=1 n_max=180 sans_limite=oui y_min=3.5 y_max=5.5 sans=formule nom_y=position unite_y=km ref=K24 kp=MATH-206.C6:petits-pas titre="Cherche-lui un gîte"
« D'accord, dit le garde pressé, mais si je l'**enferme** ? » Un enclos entre le km $4$ et le km $5$, et des étapes qui raccourcissent. Cherche un couloir d'où il ne sort plus.
--- apres ---
Bornée, avec des pas qui tendent vers $0$, et pas de limite. Alors, quelle phrase dirait vraiment « il se stabilise » ?
:::

:::recap refs=P3,K14/2 titre="Doubler, tripler, couper"
:::

## Proches entre eux {#S5}

:::predire ref=K25 kp=MATH-206.C6:cauchy titre="Attrape le tricheur"
Tu veux annoncer « ce loup se stabilise » sans dire **où**, car tu l'ignores. Le loup fatigué se présente au contrôle, l'air innocent. Écris la phrase qui le recale.
--- apres ---
Tout tient dans « deux positions **quelconques** ». Pas deux voisines : deux quelconques, aussi éloignées dans le temps que l'on veut.
:::

:::carte ref=K26 kp=MATH-206.C6:cauchy lire=def-cauchy titre="Le mot : suite de Cauchy"
Une suite est **de Cauchy** (on dit « co-chi ») si, pour toute marge $\varepsilon > 0$, il existe un rang $N$ après lequel **deux termes quelconques** sont à $\varepsilon$ au plus l'un de l'autre. Aucune limite n'est nommée. Pour recaler un tricheur, il faut savoir nier la phrase.
:::

:::predire ref=K27 kp=MATH-206.C6:cauchy titre="Tous près du même chêne"
Celui-là a vraiment un gîte, au pied d'un chêne. Passera-t-il le contrôle, où l'on ne regarde que les distances entre signaux ?
--- apres ---
Proches du même point, donc proches entre eux. Avec $\dfrac{\varepsilon}{2}$ de chaque côté, on tient la preuve : **toute suite convergente est de Cauchy**. Et dans l'autre sens ?
:::

:::carte ref=K28 kp=MATH-206.C6:critere titre="D'abord, un plafond"
Dans l'autre sens, on part d'une suite de Cauchy, et l'on cherche une limite que personne ne nous donne. Premier pas : montrer qu'elle ne s'échappe pas.
--- apres ---
Quelques termes au début, puis tous les autres serrés contre un seul : une suite de Cauchy est **bornée**. Et une suite bornée, tu sais ce qu'elle contient.
:::

:::estompe ref=K29 kp=MATH-206.C6:critere montrer=1 titre="Un seul entraîne les autres"
Tout est en place pour le grand théorème. Une extraite trouve le gîte, le reste de la meute suit.
--- etape but="Un candidat" ---
La suite est bornée, donc une extraite $(u_{\varphi(m)})$ tend vers un nombre $\ell$.
--- etape but="Deux petites distances" ---
$\lvert u_n - \ell \rvert \leq \lvert u_n - u_{\varphi(m)} \rvert + \lvert u_{\varphi(m)} - \ell \rvert \leq \dfrac{\varepsilon}{2} + \dfrac{\varepsilon}{2} = \varepsilon$.
--- etape but="Quels rangs ?" ---
Pour $n \geq N$, on choisit $m$ assez grand pour que $\varphi(m) \geq N$ **et** que le terme gardé soit déjà près de $\ell$.
--- apres ---
**Dans $\mathbb{R}$, une suite converge exactement quand elle est de Cauchy.** On peut donc prouver qu'une limite existe sans jamais la connaître. Voyons ce que cela rapporte.
:::

:::predire ref=K30 kp=MATH-206.C6:critere titre="Le loup économe"
Un troisième loup. Chaque jour, il a droit à la moitié du trajet permis la veille, dans le sens qu'il veut. Tu ne sais pas où est son gîte. La garde prudente dit : « Je sais à combien de mètres près. »
--- apres ---
Une position, une marge, et la limite inconnue est enfermée dedans. Le loup fatigué n'offrait rien de tel. La différence ? Ses pas ne fondaient pas assez **vite**.
:::

:::exemple ref=K31 kp=MATH-206.C6:critere pourquoi_apres=3 titre="Le prix de ce qui reste"
Et si les étapes fondent moins vite que de moitié ? Chaque étape permise vaut $q$ fois la précédente, avec $0 \leq q < 1$ : $\lvert u_{n+1} - u_n \rvert \leq C q^n$. On additionne tout ce qui peut encore arriver.
--- etape but="Aller de n à p" ---
On passe par tous les termes entre $u_n$ et $u_p$ : $\lvert u_p - u_n \rvert \leq C q^n + C q^{n+1} + \dots$
--- etape but="Mettre en facteur" ---
$= C q^n \left(1 + q + q^2 + \dots\right)$
--- etape but="Additionner" ---
$= \dfrac{C q^n}{1 - q}$. Le facteur $\dfrac{1}{1 - q}$ est le **prix** de tout ce qui reste.
--- apres ---
À $q = 0{,}5$, le prix est $2$. Plus $q$ s'approche de $1$, plus il explose. Un petit pas ne vaut donc une garantie que si l'on connaît $q$.
:::

:::piege ref=K32 kp=MATH-206.C6:critere confiance=oui titre="Personne au rendez-vous"
« Dans $\mathbb{R}$ », dit le théorème. Est-ce une politesse ? Souviens-toi de la vente aux enchères où l'on ne misait que des fractions.
--- apres ---
Chez les fractions, des signaux se resserrent autour d'un trou. Chez les réels, il y a **toujours** quelqu'un au rendez-vous. C'est le sens du mot « complet », que tu liras dans les livres.
:::

:::pont ref=K33 kp=MATH-206.C6:critere domaine=finance titre="Le prix que personne ne connaît"
Beaucoup de prix se calculent en découpant le temps en étapes : plus il y en a, plus le résultat est fin. Le vrai prix reste inconnu. On compare donc les calculs **entre eux**. Tu reconnais l'idée.
--- apres ---
Le « si » compte autant que le nombre. Tant que l'on n'a pas une raison de croire à cette division par $2$, on tient une estimation, pas une garantie.
:::

:::recap refs=P4,K30/2 titre="Ce qui reste à venir"
:::

## Comme un quant {#S6}

:::carte ref=K34 kp=MATH-206.C6:heritage titre="À un cheveu d'un entier"
Elle est bornée. Ses pas fondent. Un candidat pressé dit : « Elle converge. » Ne calcule pas au hasard : demande-toi pour quels $n$ tu connais la réponse sans machine.
--- apres ---
Le loup enfermé, version racines carrées. Quand une suite hésite, choisis toi-même les rangs qui la font parler.
:::

:::carte ref=K35 kp=MATH-206.C6:critere titre="Une erreur sans la réponse"
On te demande la précision d'un calcul dont personne ne connaît le résultat. Ce n'est pas une question piège, à condition de regarder au bon endroit.
--- apres ---
Un rang plus tôt, le prochain pas était déjà assez petit. C'est ce rang-là que donne le candidat pressé.
:::

:::carte ref=K36 kp=MATH-206.C6:heritage titre="Le témoin"
Trois morceaux de la même suite convergent. Rien ne dit que leurs limites sont égales. Cherche quelqu'un qui les a rencontrés tous les deux.
--- apres ---
Un témoin commun, deux fois. Cette façon de penser sert bien au-delà des suites : pour comparer deux inconnus, trouve ce qu'ils partagent.
:::

:::carte ref=K37 kp=MATH-206.C6:extraite titre="Dix nombres en file"
Écris dix nombres différents, dans le désordre que tu veux. La garde prudente parie qu'elle peut en rayer six, et qu'il en restera quatre qui montent, ou quatre qui descendent. Essaie de la battre. Puis prouve que c'est impossible.
--- apres ---
Deux étiquettes, neuf paires, dix nombres. Aucun calcul, et la preuve vaut pour toutes les files à la fois. C'est exactement ce qu'un jury aime voir naître au tableau.
:::

:::carte ref=K38 kp=MATH-206.C6:cauchy titre="À un millième près ?"
Dernière question, posée debout, dans un couloir. Elle a l'air technique. Elle demande surtout de dire non, poliment, avec une raison.
--- apres ---
Tu peux maintenant refuser « ça ne bouge presque plus », et dire ce qu'il faudrait à la place. Il reste une caméra à poser.
:::
