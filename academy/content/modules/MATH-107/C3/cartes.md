## Un angle droit et un côté {#S1}

:::mission ref=K01 kp=MATH-107.C3:triangulation retour=S5 figure=carte-cote titre="Un seul bateau peut partir"
Nuit noire. Deux stations de sauvetage voient la même fusée de détresse. Chacune relève un angle, rien de plus : **personne ne connaît la distance** du naufragé. Tu dois envoyer un seul bateau, tout de suite. Décide à l'œil, donne une durée. La question reviendra quand tu sauras calculer.
:::

:::predire ref=K02 kp=MATH-107.C3:rectangle titre="Du haut du phare"
La lunette du gardien penche à peine. Une hauteur, un angle : il n'a rien d'autre, et il ne descendra pas mesurer. Dessine la visée avant de choisir.
--- apres ---
À $6$°, la visée descend d'environ $1$ m tous les $10$ m. Pour perdre $45$ m, il lui faut donc à peu près $430$ m. Reste à trouver la distance au mètre près.
:::

:::carte ref=K03 kp=MATH-107.C3:rectangle lire=prop-rectangle figure=cercle-agrandi titre="Le cercle, en plus grand"
Sur le cercle de rayon $1$, l'angle $\theta$ dessine un petit triangle : $\cos\theta$ couché, $\sin\theta$ debout. Tout triangle rectangle d'angle $\theta$ est ce dessin **agrandi**, et le facteur est l'hypoténuse :
$$\text{adjacent} = \text{hypoténuse} \times \cos\theta$$
$$\text{opposé} = \text{hypoténuse} \times \sin\theta$$
--- apres ---
Et si l'hypoténuse n'intéresse personne ? Divise un côté par l'autre, elle disparaît : opposé $\div$ adjacent $= \tan\theta$.
:::

:::classer ref=K04 kp=MATH-107.C3:rectangle figure=deux-noms titre="Le même côté change de nom"
« Opposé » et « adjacent » ne sont pas collés aux côtés. Tout dépend de l'angle où **tu** te places. Pose le doigt sur l'angle, puis regarde en face.
:::

:::exemple ref=K05 kp=MATH-107.C3:rectangle pourquoi_apres=2 titre="Le bateau, au mètre près"
Le gardien est à $45$ m au-dessus de l'eau et vise $6$° sous l'horizontale.
--- etape but="Trouver un angle dans le triangle" ---
L'horizontale du gardien et la mer sont parallèles : vu du bateau, le haut du phare est aussi à $6$° au-dessus de l'eau.
--- etape but="Nommer les côtés, puis choisir" ---
Depuis le bateau, la hauteur est le côté opposé, la distance $d$ est l'adjacent. Opposé et adjacent : la tangente.
--- etape but="Calculer" ---
$\tan 6^\circ = \dfrac{45}{d}$, donc $d = \dfrac{45}{\tan 6^\circ} \approx 428$ m.
--- etape but="Contrôler" ---
En mode radians, la calculatrice répond $-155$ m. Une distance négative : le mode est faux, pas ton raisonnement.
:::

:::estompe ref=K06 kp=MATH-107.C3:rectangle montrer=0 titre="Jeter l'ancre"
Même chemin : nommer les côtés depuis l'angle connu, choisir, calculer. Le croquis d'abord.
--- etape but="Nommer la profondeur" ---
Elle fait face à l'angle de $40$° : c'est le côté opposé.
--- etape but="La calculer" ---
$26 \times \sin 40^\circ \approx 16{,}7$ m.
--- etape but="Changer de côté" ---
À l'horizontale, c'est l'adjacent : $26 \times \cos 40^\circ \approx 19{,}9$ m.
:::

:::predire ref=K07 kp=MATH-107.C3:reciproque titre="Une calculatrice à une seule touche"
Cette fois tu connais les longueurs, et c'est l'angle qui manque. Ta calculatrice n'a que la touche $\sin$. Tente $10$°, regarde, corrige, recommence.
--- apres ---
Tu viens de remonter la touche à l'envers, du sinus vers l'angle. Deux ou trois essais suffisent au degré près. La calculatrice, elle, sait le faire d'un coup.
:::

:::carte ref=K08 kp=MATH-107.C3:reciproque lire=def-reciproques titre="La touche à l'envers"
$\sin$, $\cos$ et $\tan$ vont de l'angle vers un nombre. $\operatorname{arcsin}$, $\operatorname{arccos}$ et $\operatorname{arctan}$ reviennent du nombre vers l'angle : $\operatorname{arcsin}(0{,}5) = 30^\circ$. Ta calculatrice les note souvent $\sin^{-1}$, $\cos^{-1}$, $\tan^{-1}$. Avant de toucher une touche, une question : je **cherche** l'angle, ou je l'**ai** ?
--- apres ---
$\sin^{-1}$ ressemble à « un sur sinus », et n'en est pas un : $\dfrac{1}{\sin 30^\circ} = 2$, alors que $\sin^{-1}(0{,}5)$ rend $30$°.
:::

:::piege ref=K09/1 kp=MATH-107.C3:reciproque confiance=oui titre="La calculatrice ne dit pas tout"
--- apres ---
$\operatorname{arcsin}$ répond toujours entre $-90$° et $90$°. $\operatorname{arccos}$ répond entre $0$° et $180$° : lui voit les angles obtus. Garde ce détail, il va bientôt faire apparaître un bateau fantôme.
:::

:::recap refs=P1,P2 kp=MATH-107.C3:rectangle titre="Sans regarder"
:::

## Sans angle droit : les sinus {#S2}

:::predire ref=K10 kp=MATH-107.C3:sinus figure=hauteur-cachee titre="L'angle droit caché"
Retour sur la côte. Aucun angle droit entre $A$, $B$ et la fusée $C$. Alors trace-le : de $C$, descends tout droit jusqu'à la côte. Cette hauteur appartient à **deux** triangles rectangles à la fois.
--- apres ---
Une seule hauteur, calculée deux fois : voilà une égalité entre $AC$ et $BC$, sans connaître la hauteur. En divisant, chaque côté se retrouve avec le sinus de l'angle **d'en face**.
:::

:::carte ref=K11 kp=MATH-107.C3:sinus lire=prop-sinus figure=triangle-noms titre="Chaque côté regarde son angle"
Dans un triangle $ABC$, on note $a$ le côté en face de $\hat A$, $b$ en face de $\hat B$, $c$ en face de $\hat C$. C'est la **loi des sinus** :
$$\dfrac{a}{\sin\hat A} = \dfrac{b}{\sin\hat B} = \dfrac{c}{\sin\hat C}.$$
Il suffit d'un côté et de l'angle qui lui fait face pour l'ouvrir.
--- apres ---
La même hauteur donne l'aire du triangle : la base $c$ fois la hauteur $b\sin\hat A$, divisée par deux, soit $\dfrac{1}{2}bc\sin\hat A$. Garde-la, elle resservira.
:::

:::exemple ref=K12 kp=MATH-107.C3:sinus pourquoi_apres=1 titre="La voile sur mesure"
Une voile triangulaire a un bord de $20$ m, en face d'un angle de $70$°. Un autre angle mesure $48$°. Quelle longueur de tissu lui fait face ?
--- etape but="Trouver la paire complète" ---
$20$ m et $70$° se font face : un côté et son angle, tous deux connus.
--- etape but="Écrire l'égalité" ---
$\dfrac{x}{\sin 48^\circ} = \dfrac{20}{\sin 70^\circ}$.
--- etape but="Isoler" ---
$x = \dfrac{20 \times \sin 48^\circ}{\sin 70^\circ} \approx 15{,}8$ m.
--- etape but="Contrôler" ---
$48$° est plus petit que $70$° : le côté doit être plus court que $20$ m. Il l'est.
:::

:::piege ref=K13 kp=MATH-107.C3:sinus confiance=non titre="Une ligne ment"
--- apres ---
Un côté sur le sinus d'un autre angle : le calcul roule, le résultat a l'air sérieux, et tout est faux. Avant de diviser, pose le doigt sur l'angle et suis-le jusqu'au côté d'en face.
:::

:::estompe ref=K14 kp=MATH-107.C3:sinus montrer=0 titre="Le canot de B"
Retour à la mission, avec une vraie méthode. On commence par le canot de B. Garde toutes les décimales dans la calculatrice jusqu'au bout.
--- etape but="Le troisième angle" ---
$180 - 58 - 71 = 51$ : l'angle à la fusée fait $51$°. Il est en face des $12$ km de côte.
--- etape but="La distance de B" ---
$BC$ est en face de l'angle $A$ : $BC = \dfrac{12 \times \sin 58^\circ}{\sin 51^\circ} \approx 13{,}1$ km.
--- etape but="La durée" ---
$\dfrac{BC}{36} \times 60 \approx 22$ minutes.
--- apres ---
Et la vedette de A, plus rapide ? Tu as tout pour le savoir. La mission t'attend à la fin du chapitre.
:::

:::manipuler modele=vecteurs ax=0 ax_min=-8 ax_max=8 ax_pas=0.5 ay=-6 x_min=-9 x_max=9 y_min=-8 y_max=2 unite_x=km nom_a=écho ref=K15 kp=MATH-107.C3:sinus titre="Le bateau fantôme"
Le radar est au centre. La côte passe $6$ km plus bas, et le port A y est en $(-8 ; -6)$. Fais longer la côte à l'écho, et note chaque endroit où la flèche (sa « norme ») mesure $6{,}5$ km.
--- apres ---
Un seul écho, deux places possibles, et rien dans les mesures ne les départage. Il faut une information de plus : un second radar, ou un coup d'œil.
:::

:::carte ref=K16/1 kp=MATH-107.C3:sinus lire=prop-deux-triangles figure=deux-triangles-possibles titre="Deux triangles pour les mêmes mesures"
Deux côtés et un angle qui n'est **pas** entre eux : le côté $a$ pivote autour de $C$ et peut toucher la droite à deux endroits. La loi des sinus voit cela, car un angle et son supplément (ce qui lui manque pour faire $180$°) ont le même sinus.
--- apres ---
Dernier contrôle, à faire chaque fois : $\hat A + \hat B$ doit rester sous $180$°. Sinon, le second triangle n'existe pas.
:::

:::recap refs=P3,K09/2 kp=MATH-107.C3:sinus titre="Sans regarder"
:::

## Deux côtés et l'angle entre eux {#S3}

:::predire ref=K17 kp=MATH-107.C3:cosinus titre="Deux voiliers, un port"
Leurs routes s'écartent de $60$°. La loi des sinus se tait : aucun côté connu ne fait face à un angle connu. Dessine la situation, puis compare à la réponse de Pythagore, sans rien calculer d'autre.
--- apres ---
Pythagore répond à une autre question : celle où les routes font $90$°. Ici elles sont plus serrées, donc les bateaux sont plus proches. De combien ? Il faut une formule qui écoute l'angle.
:::

:::manipuler modele=vecteurs ax=6 ay=0 bx=0 bx_min=-5 bx_max=5 bx_pas=1 by=5 by_min=0 by_max=5 by_pas=1 nom_a="1re étape" nom_b="2e étape" unite_x=km x_min=-6 x_max=12 y_min=-1 y_max=6 ref=K18 kp=MATH-107.C3:cosinus titre="Un virage décide de tout"
Six kilomètres vers l'est, puis cinq dans la direction de ton choix. Tourne la seconde étape en gardant sa norme à $5$, jusqu'à ce que la somme mesure $5$ km elle aussi.
--- apres ---
Les mêmes étapes, $6$ et $5$ km, finissent à $11$ km du port si l'on va tout droit, à $1$ km si l'on fait demi-tour. Deux côtés ne suffisent pas : tout dépend de l'angle **entre** eux.
:::

:::carte ref=K19 kp=MATH-107.C3:cosinus figure=triangle-repere titre="La preuve est en morceaux"
**L'idée** : poser le triangle sur un repère, $A$ au centre, $B$ sur l'axe. Le point $C$ est alors sur un cercle de rayon $b$, à l'angle $\hat A$. Il ne reste qu'à mesurer la distance de $B$ à $C$, avec Pythagore. Remets la preuve en ordre.
--- apres ---
Rien n'a demandé un angle aigu : les coordonnées de $C$ sont celles du cercle, valables pour **tout** angle. La formule l'est donc aussi.
:::

:::carte ref=K20/1 kp=MATH-107.C3:cosinus lire=prop-cosinus titre="Pythagore, corrigé par l'angle"
C'est la **loi des cosinus** :
$$a^2 = b^2 + c^2 - 2bc\cos\hat A.$$
$\hat A$ est l'angle **entre** les côtés $b$ et $c$ ; $a$ lui fait face. Le dernier terme est la correction. Les deux voiliers attendent toujours leur réponse : à toi.
:::

:::estompe ref=K21 kp=MATH-107.C3:cosinus montrer=0 titre="Pousser une formule à bout"
Une formule se contrôle dans les cas où l'on connaît déjà la réponse. Trois essais, de tête.
--- etape but="Le cœur de la preuve" ---
$b^2(\cos^2\hat A + \sin^2\hat A) = b^2 \times 1$ : c'est l'égalité du cercle.
--- etape but="Un angle droit" ---
$\cos 90^\circ = 0$ : la correction disparaît, et Pythagore revient.
--- etape but="Un angle plat" ---
$\cos 180^\circ = -1$ : $a^2 = b^2 + c^2 + 2bc = (b + c)^2$. Les deux côtés sont bout à bout.
:::

:::piege ref=K22 kp=MATH-107.C3:cosinus confiance=oui titre="Passé l'angle droit"
--- apres ---
Un cosinus négatif, et « moins $2bc\cos\hat A$ » devient un **ajout**. C'est logique : plus les routes s'écartent, plus les bateaux s'éloignent. Fie-toi au signe, il sait où est l'angle droit.
:::

:::predire ref=K23 kp=MATH-107.C3:trois-cotes titre="D'équerre ?"
Un menuisier cloue trois lattes en triangle. Il n'a ni équerre ni rapporteur, seulement son mètre. Trois longueurs peuvent-elles trahir un angle ?
--- apres ---
On compare le carré du grand côté à la somme des deux autres carrés. Plus petit : angle aigu. Égal : droit. Plus grand : obtus. Reste à dire combien de degrés.
:::

:::estompe ref=K24 kp=MATH-107.C3:trois-cotes montrer=0 titre="Combien de degrés ?"
La loi des cosinus se lit aussi à l'envers. Pars du plus **grand** côté : s'il y a un angle obtus, c'est lui qui le regarde.
--- etape but="Isoler le cosinus" ---
$\cos\hat A = \dfrac{b^2 + c^2 - a^2}{2bc} = \dfrac{16 + 25 - 36}{2 \times 4 \times 5} = \dfrac{5}{40} = \dfrac{1}{8}$.
--- etape but="Remonter à l'angle" ---
$\hat A = \operatorname{arccos}\left(\dfrac{1}{8}\right) \approx 82{,}8^\circ$ : presque d'équerre, mais pas tout à fait.
:::

:::piege ref=K25 kp=MATH-107.C3:trois-cotes confiance=oui titre="Un terrain à vendre"
--- apres ---
$30 + 40 = 70$ : les deux petits côtés, mis bout à bout, n'atteignent même pas l'extrémité du grand. Un cosinus hors de $[-1 ; 1]$ n'est pas un angle bizarre, c'est une alarme.
:::

:::pont ref=K26/1 kp=MATH-107.C3:cosinus domaine=finance titre="Deux risques mis bout à bout"
Le risque d'un placement se mesure par l'**écart-type** de son gain : de combien il s'écarte d'habitude de sa moyenne. La **corrélation** $\rho$, entre $-1$ et $1$, dit si deux placements bougent ensemble. Pour les deux réunis :
$$\sigma^2 = \sigma_1^2 + \sigma_2^2 + 2\rho\,\sigma_1\sigma_2.$$
Tu connais cette formule.
--- apres ---
C'est la loi des cosinus, où $\rho$ joue le rôle du cosinus. Le signe est un **plus** parce que les deux flèches se suivent au lieu de partir du même point. Diversifier, c'est mettre un virage entre elles.
:::

:::recap refs=P4,P5 kp=MATH-107.C3:cosinus titre="Sans regarder"
:::

## De la côte aux étoiles {#S4}

:::classer ref=K27 kp=MATH-107.C3:triangulation titre="Trois outils, quatre triangles"
Personne ne te dira quelle loi employer. Pour chaque triangle, demande-toi seulement : **qu'est-ce qu'on me donne** ? Choisis l'outil qui ouvre le calcul.
:::

:::manipuler modele=fonction famille=affine m=1 m_min=0.5 m_max=3 m_pas=0.5 p=0 compare=affine compare_m=-1 compare_p=60 x=0 x_min=0 x_max=60 x_pas=5 y_min=0 y_max=70 sans=racines,formule nom_a="visée de A" nom_b="visée de B" nom_x="le long de la côte" nom_y="vers le large" unite_x=m unite_y=m ref=K28/1 kp=MATH-107.C3:triangulation titre="Une épave à la croisée"
La pente d'une visée est la tangente de son angle. Redresse la visée de A jusqu'à la pente $2$, puis avance jusqu'au point où les deux visées se croisent : l'épave est là.
--- apres ---
Une base mesurée au sol, un angle à chaque bout, et le croisement donne la distance. C'est la **triangulation**. Personne n'est allé sur l'épave.
:::

:::estompe ref=K29 kp=MATH-107.C3:triangulation montrer=0 titre="La largeur du fleuve"
Pas de barque, pas de pont. Tu marches $100$ m le long de l'eau, et tu vises deux fois le même arbre sur l'autre rive.
--- etape but="L'angle à l'arbre" ---
$180 - 65 - 72 = 43$ : l'angle à l'arbre fait $43$°, en face des $100$ m.
--- etape but="Une première visée" ---
$PC = \dfrac{100 \times \sin 72^\circ}{\sin 43^\circ} \approx 139$ m. C'est la visée, en biais, pas la largeur.
--- etape but="La largeur" ---
Un triangle rectangle, maintenant : $PC \times \sin 65^\circ \approx 126$ m.
:::

:::predire ref=K30 kp=MATH-107.C3:triangulation titre="Fais-le vraiment"
Tends le bras, pouce levé, devant un mur lointain. Ferme un œil, puis l'autre : le pouce saute. Recommence avec le pouce à dix centimètres du nez.
--- apres ---
Tes yeux sont deux stations, et l'écart entre eux est la base. L'angle dont l'objet semble bouger s'appelle la **parallaxe**. Plus il est petit, plus l'objet est loin. Avec une base plus large que ton visage, on peut viser plus loin que ton pouce.
:::

:::pont ref=K31 kp=MATH-107.C3:triangulation domaine=physique figure=parallaxe-lune titre="Mesurer la Lune sans quitter le sol"
Choisis bien l'instant : celui où la Lune passe juste au-dessus de ta tête. Ailleurs, au même moment, quelqu'un la voit posée sur l'horizon. À vous deux, vous êtes les deux yeux d'un géant, et votre base est la Terre.
--- apres ---
La distance moyenne de référence est $384\,400$ km. Un rayon connu, un angle mesuré, un sinus : la Lune est au bout de la règle.
:::

:::estompe ref=K32 kp=MATH-107.C3:triangulation montrer=0 titre="Jusqu'à une étoile"
Pour une étoile, la Terre entière est une base trop courte. On prend plus large : la distance de la Terre au Soleil. Pour Proxima, l'étoile la plus proche du Soleil, la parallaxe vaut $0{,}768$ seconde d'arc ; une seconde d'arc est $\dfrac{1}{3\,600}$ de degré.
--- etape but="Passer en degrés" ---
$\dfrac{0{,}768}{3\,600} \approx 0{,}000213$ degré.
--- etape but="Trouver la distance" ---
Triangle rectangle au Soleil : distance $= \dfrac{1}{\tan(0{,}768/3\,600)} \approx 270\,000$ fois la base.
--- apres ---
Une maquette pour y croire : mets la Terre à $1$ m du Soleil, et l'étoile **la plus proche** est à environ $270$ km.
:::

:::python kp=MATH-107.C3:triangulation titre="Un dixième de degré"
```python
import math
# deux stations, même angle
# l'objet est face au milieu
base = 70
for angle in [89, 89.1]:
    t = math.radians(angle)
    d = base / 2 * math.tan(t)
    print(round(d))
```
```sortie
2005
2228
```
--- apres ---
Un dixième de degré de plus, et l'objet recule de plus de $200$ m. Les deux visées sont presque parallèles : leur croisement glisse au moindre tremblement. Voilà le prix d'une base trop courte.
:::

:::pont ref=K33 kp=MATH-107.C3:triangulation domaine=info titre="Et sans aucun angle ?"
Un récepteur de navigation ne vise rien. Il compare des temps de trajet et en tire des **distances**. « Tu es à $5$ km de la balise P » : cela dessine un cercle, pas un point.
--- apres ---
Le vrai système travaille dans l'espace, et il doit aussi régler l'horloge du récepteur : il écoute donc au moins quatre satellites. Le principe reste celui-ci : chaque distance élimine des fantômes.
:::

:::recap refs=P6,K16/2 kp=MATH-107.C3:triangulation titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K34 kp=MATH-107.C3:trois-cotes titre="À toi : la corrélation cachée"
On te donne trois risques, et pas l'angle. Dessine les deux flèches bout à bout avant d'ouvrir ta calculatrice.
:::

:::carte ref=K35 kp=MATH-107.C3:sinus titre="À toi : deux tiges et un élastique"
Aucun angle dans l'énoncé : c'est à toi de le choisir. Dis d'abord ton intuition, puis prouve-la en une ligne.
:::

:::carte ref=K36 kp=MATH-107.C3:triangulation titre="À toi : meilleur appareil ou base plus longue ?"
On te demande une erreur, pas une distance. Le rapport de deux résultats suffit : tout ce qui ne change pas se simplifie.
--- apres ---
Avant de payer un meilleur instrument, change la question que tu lui poses. En finance, deux placements presque identiques rendent un calcul de portefeuille tout aussi fragile.
:::

:::carte ref=K37 kp=MATH-107.C3:triangulation titre="À toi : le cap du retour"
Un cap se compte depuis le nord, et vers la droite : le contraire des angles du cercle. Fais le croquis avant tout, et cherche ce qui simplifie.
:::

:::carte ref=K38 kp=MATH-107.C3:sinus confiance=oui titre="À toi : zéro, un ou deux ?"
Un côté qui pivote au bout d'un autre, comme une porte. Avant toute formule, demande-toi : à partir de quelle longueur touche-t-il la droite ? Et à partir de laquelle ne la touche-t-il plus qu'une fois ?
:::
