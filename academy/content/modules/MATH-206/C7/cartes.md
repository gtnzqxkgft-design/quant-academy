## Relancer la même formule {#S1}

:::mission ref=K01 kp=MATH-206.C7:point-fixe retour=S6 figure=offre titre="La division du vendeur"
Samedi, à l'association. Une cliente pose un contrat sur la table. « Le vendeur m'a montré le calcul : c'est du $4$ %. » La bénévole regarde la division, puis les dates des versements. Elle te tend la calculatrice. Ton avis, d'instinct ?
--- apres ---
La division du vendeur suppose que l'on doit $10\,000$ € pendant dix ans. Or la dette fond à chaque versement. Le vrai taux est sorti d'une formule relancée, et tu sais maintenant dire à la cliente de combien tu peux te tromper : moins de $0{,}01$ point, après treize tours.
:::

:::predire ref=K02 kp=MATH-206.C7:escalier titre="Prends-le au mot"
Croyons le vendeur. Un an, pas plus. S'il dit vrai, la dette devra valoir zéro, pile, après le dixième versement.
--- apres ---
Recommence dix fois. À $4$ %, la dette finit **sous** zéro : la cliente aurait rendu $2\,006$ € de trop. À $7$ %, il lui resterait $328$ € à payer. Le vrai taux est entre les deux. Comment tomber dessus ?
:::

:::carte ref=K03 kp=MATH-206.C7:escalier lire=prop-taux titre="Un taux des deux côtés du signe égal"
Au bon taux $r$, les dix versements, ramenés à aujourd'hui (on divise par $1 + r$ pour chaque année d'attente), valent $10\,000$ €. En rangeant l'égalité :

$$r = 0{,}14\left(1 - \dfrac{1}{(1 + r)^{10}}\right)$$

$r$ est des deux côtés : impossible de l'isoler. La bénévole hausse les épaules, met $5$ % à droite, et regarde ce qui sort.
:::

:::python kp=MATH-206.C7:escalier titre="Et si l'on remettait ce qui sort ?"
```python
r = 0.05
for tour in range(1, 31):
    r = 0.14 * (1 - 1 / (1 + r) ** 10)
    if tour in (1, 2, 5, 10, 30):
        print(tour, round(100 * r, 3))
```
```sortie
1 5.405
2 5.73
5 6.305
10 6.583
30 6.637
```
--- apres ---
Personne ne lui a soufflé $6{,}64$ %. La machine s'est calmée toute seule. Est-ce le vrai taux, ou seulement l'endroit où elle s'est fatiguée ? La cliente veut une réponse, pas une impression.
:::

:::carte ref=K04 kp=MATH-206.C7:point-fixe lire=def-recurrente titre="Les mots : suite récurrente, point fixe"
Une **suite récurrente** se fabrique en relançant une fonction : $u_0$ est donné, puis $u_{n+1} = f(u_n)$. Un **point fixe** est un nombre que la machine laisse en place : $f(\ell) = \ell$. La machine à taux en a un près de $6{,}64$ %. En a-t-elle un autre ?
--- apres ---
Pars de $0{,}1$ % : la machine donne $0{,}14$ %, puis davantage. Elle quitte zéro et monte vers l'autre. Deux points fixes, un seul qui attire. À quoi cela tient-il ?
:::

:::recap refs=P1,K02/2 titre="Deux machines, sans filet"
:::

## L'escalier et la toile {#S2}

:::manipuler modele=fonction famille=affine m=-0.5 p=90 compare=affine compare_m=1 compare_p=0 x=100 x_min=0 x_max=120 x_pas=2.5 trace=complet sans=racines,formule nom_a="prix suivant" nom_b="prix égal" nom_x="prix cette année" nom_y="prix l'an prochain" masquer=image_b ref=K05 kp=MATH-206.C7:escalier titre="Le prix de l'oignon"
L'oignon se vend cher. Tout le monde en plante, et l'an prochain le prix s'effondre. Alors plus personne n'en plante, et il remonte. Lis le prix suivant sur la droite, remets-le en bas, recommence. Quatre fois.
--- apres ---
$100$ ; $40$ ; $70$ ; $55$ ; $62{,}5$. Trop haut, trop bas, trop haut… et chaque écart à $60$ est la moitié du précédent. Tu viens de faire à la main ce qu'un dessin montre d'un coup.
:::

:::carte ref=K06 kp=MATH-206.C7:escalier lire=def-escalier figure=escalier-toile titre="Suivre la suite au crayon"
Deux lignes suffisent. La courbe de $f$ **calcule**. La droite $y = x$ **recopie**. Quand la courbe monte, le trajet du crayon fait un **escalier** ; quand elle descend, une **toile d'araignée**. Là où les deux lignes se croisent, $f(x) = x$ : c'est un point fixe.
:::

:::piege ref=K07 kp=MATH-206.C7:escalier confiance=oui titre="L'autre vallée"
De l'autre côté de la colline, on plante plus nerveusement. « Même équilibre, $60$ €, dit le stagiaire. Donc même histoire : dans quelques années, tout sera calme. »
--- apres ---
**Un point fixe n'attire pas forcément.** Tout est dans la pente : ici, l'écart est multiplié par $-1{,}5$ à chaque récolte ; dans la première vallée, par $-0{,}5$.
:::

:::classer ref=K08 kp=MATH-206.C7:escalier titre="Même équilibre, quatre caractères"
Quatre machines, un seul point fixe. Ne dessine rien : choisis un départ, fais deux tours, et regarde l'écart à $60$.
:::

:::pont ref=K09 kp=MATH-206.C7:escalier domaine=finance titre="La toile d'araignée"
En économie, ces prix qui tournent autour de l'équilibre ont un nom : la **toile d'araignée** (*cobweb*, en anglais). Dans l'autre vallée, une coopérative stocke une partie des récoltes. Les prix deviennent moins nerveux, et la pente passe de $-1{,}5$ à $-0{,}6$.
--- apres ---
Personne n'a touché à l'équilibre, et pourtant tout a changé : la toile se referme. L'écart fond comme une suite géométrique. Garde cette image : elle va devenir une preuve, et la preuve donnera un devis.
:::

:::recap refs=P2,K09/2 titre="L'étang et la coopérative"
:::

## Enfermer, monter, conclure {#S3}

:::predire ref=K10 kp=MATH-206.C7:stable titre="Une racine dans une racine"
La machine à taux est compliquée. La bénévole en prend une plus simple pour s'entraîner. On ajoute, on prend la racine, on recommence. Les nombres montent. Jusqu'où ?
--- apres ---
$2{,}45$ ; $2{,}91$ ; $2{,}98$ ; $2{,}997$. Elle frôle $3$ et ne passe pas. Mais mille tours calculés ne disent rien du mille et unième. Il faut une preuve qui tienne **pour tous les tours d'un coup**.
:::

:::carte ref=K11 kp=MATH-206.C7:stable lire=def-stable figure=piece titre="Une pièce sans porte de sortie"
Un intervalle $I$ est **stable** par $f$ si, pour tout $x$ de $I$, $f(x)$ est encore dans $I$. Alors, si $u_0$ est dans $I$, $u_1$ aussi, puis $u_2$, puis tous les autres : la récurrence tient en une ligne. La suite est enfermée. Reste à trouver la bonne pièce.
:::

:::estompe ref=K12 kp=MATH-206.C7:stable montrer=1 titre="Elle monte, et rien ne l'arrête"
**L'idée** : un seul pas vers le haut, et la fonction le recopie à chaque tour.
--- etape but="Le premier pas" ---
$u_1 = \sqrt{6} \geq 0 = u_0$.
--- etape but="Recopier le pas" ---
Si $u_n \leq u_{n+1}$, alors $f(u_n) \leq f(u_{n+1})$, c'est-à-dire $u_{n+1} \leq u_{n+2}$.
--- etape but="Conclure" ---
Croissante, enfermée sous $3$ : la suite converge.
:::

:::piege ref=K13 kp=MATH-206.C7:stable confiance=oui titre="Qui monte fait monter ?"
Le stagiaire résume, content : « La fonction monte, donc la suite monte. » La bénévole ne discute pas. Elle change seulement le départ.
--- apres ---
Une fonction croissante **conserve** l'ordre des deux premiers termes : si $u_1 < u_0$, la suite descend. Une fonction décroissante le **renverse** à chaque tour, et c'est la toile. Avant de parler de sens, compare $u_1$ à $u_0$.
:::

:::carte ref=K14 kp=MATH-206.C7:point-fixe lire=prop-limite titre="Où peut-elle s'arrêter ?"
**Si** $(u_n)$ converge vers $\ell$, et si $f$ est continue **en $\ell$**, alors $f(\ell) = \ell$ : la limite est un point fixe. Deux « si », et les deux comptent. L'idée de la preuve : regarder la même suite de deux façons.
:::

:::exemple ref=K15 kp=MATH-206.C7:point-fixe pourquoi_apres=3 titre="La copie entière, en quatre lignes"
$u_0 = 0$ et $u_{n+1} = \sqrt{6 + u_n}$. Vers quoi va-t-elle, et de quel droit ?
--- etape but="Enfermer" ---
$f$ est croissante, $f(0) \geq 0$ et $f(3) = 3$ : $[0 \, ; 3]$ est stable.
--- etape but="Monter" ---
$u_1 \geq u_0$ et $f$ est croissante : la suite monte. Majorée par $3$, elle converge vers un $\ell$.
--- etape but="Passer à la limite" ---
$f$ est continue en $\ell$ : $\ell = \sqrt{6 + \ell}$, donc $\ell^2 - \ell - 6 = 0$. Deux solutions : $3$ et $-2$.
--- etape but="Trier" ---
$\ell = 3$.
:::

:::piege ref=K16 kp=MATH-206.C7:point-fixe confiance=oui titre="Trouvé, donc prouvé ?"
Autre machine. Le stagiaire résout $x = f(x)$, trouve un seul nombre, et range son stylo : « On part tout près. La suite tend vers lui. » Fais tourner la machine avant de signer.
--- apres ---
L'équation dit **où** la suite pourrait s'arrêter. Elle ne dit pas **si** elle s'arrête. D'abord prouver que la suite converge ; ensuite seulement, résoudre.
:::

:::predire ref=K17 kp=MATH-206.C7:point-fixe titre="La touche cassée"
Une calculette ajoute $1$ à la moitié de ce qu'on lui donne. Mais la touche « $2$ » est cassée : pour ce nombre-là, et lui seul, elle affiche $0$. Depuis $0$ : $1$ ; $1{,}5$ ; $1{,}75$ ; $1{,}875$…
--- apres ---
Un seul point changé, et la limite n'est plus un point fixe. D'où la demi-ligne à écrire dans **chaque** copie : « $f$ est continue en $\ell$ ».
:::

:::recap refs=P3,K10/2,K16/2 titre="Enfermer, monter, se méfier"
:::

## Combien de tours pour être sûr ? {#S4}

:::pont ref=K18 kp=MATH-206.C7:erreur domaine=info titre="Arrêtée trop tôt"
Lundi, la cliente rappelle : « Votre site affiche $6{,}62$ %. J'ai refait le calcul, je trouve $6{,}64$ %. » Deux centièmes de **point** ; un point, c'est l'écart entre $6$ % et $7$ %. La bénévole ouvre le programme. Il a fait exactement ce qu'on lui demandait.
--- apres ---
Le programme regarde ce qu'il vient de parcourir. La cliente veut savoir ce qu'il **reste**. Il faut borner l'erreur elle-même, et si possible avant de lancer la machine.
:::

:::manipuler modele=secante f="racine(6 + x)" a=3 h=-1 h_crans=-3,-2,-1,-0.5 x_min=0 x_max=4 sans=derivee ref=K19 kp=MATH-206.C7:erreur titre="Combien en disparaît d'un coup ?"
Retour à la petite machine : partie de $0$, elle va vers $3$. Le point fixe est en place. Amène le second point sur le départ. Le taux compare alors deux distances à $3$ : celle d'après le tour, et celle d'avant.
--- apres ---
De $3$ à $0{,}55$, en un tour. Depuis $1$, le facteur serait $0{,}177$ ; depuis $2$, $0{,}172$. Il change un peu à chaque tour. Un seul nombre peut-il les couvrir tous ?
:::

:::carte ref=K20 kp=MATH-206.C7:erreur lire=prop-geometrique figure=distances titre="Un même k pour toute la pièce"
Si $\lvert f' \rvert \leq k$ sur tout $I$, les accroissements finis donnent $\lvert f(x) - f(\ell) \rvert \leq k \, \lvert x - \ell \rvert$ : chaque tour multiplie la distance par $k$ **au plus**. Avec un même $k < 1$, elle fond. $k$ est une garantie : on l'arrondit vers le haut.
:::

:::estompe ref=K21 kp=MATH-206.C7:erreur montrer=2 titre="Le devis : combien de tours ?"
**L'idée** : on ne sait pas où est la limite, mais on sait dans quelle pièce elle est.
--- etape but="Un tour" ---
$\lvert u_{n+1} - \ell \rvert = \lvert f(u_n) - f(\ell) \rvert \leq k \, \lvert u_n - \ell \rvert$
--- etape but="Beaucoup de tours" ---
Par récurrence, $\lvert u_n - \ell \rvert \leq k^n \, \lvert u_0 - \ell \rvert$.
--- etape but="Se passer de la limite" ---
$u_0$ et $\ell$ sont tous les deux dans $[0 \, ; 3]$ : leur distance est au plus $3$.
--- apres ---
Un devis signé sans connaître la réponse. Il est un peu large : pour un millionième, neuf tours suffisent en réalité, et la preuve en promet dix. Et il fait d'une pierre deux coups, car $k^n$ tend vers $0$ : la suite converge.
:::

:::piege ref=K22 kp=MATH-206.C7:erreur confiance=oui titre="Le k le plus flatteur"
Le programme de l'association doit maintenant promettre une précision. Le stagiaire prend la pente au point d'arrivée : « C'est bien là que l'on va, non ? »
--- apres ---
**$k$ se prend au pire endroit**, pas au point fixe. Sous le résultat, le site écrit désormais : « $6{,}64$ %, à $0{,}01$ point près. » Treize tours promis ; en réalité, huit auraient suffi. L'écart entre les deux, c'est le prix d'une signature.
:::

:::pont ref=K23 kp=MATH-206.C7:point-fixe domaine=finance figure=dette titre="Contre-enquête"
Le vendeur, vexé, sort un autre contrat : « $8\,000$ €, cinq versements de $1\,800$ €. Mille euros d'intérêts en cinq ans : celui-là est à $2{,}5$ %. » La bénévole n'allume même pas l'ordinateur. Elle dessine ce que l'on doit, année après année. Une division suffira. La bonne.
--- apres ---
Même contrôle sur le contrat de la cliente : en moyenne, elle doit $6\,027$ € et paie $400$ € d'intérêts par an : $\dfrac{400}{6\,027} \approx 6{,}64$ %. Le tableau et la machine s'accordent. Le vendeur sait diviser, mais par la mauvaise somme.
:::

:::travail duree=40 titre="Deux programmes pour racine de 2"
Écris deux programmes qui cherchent $\sqrt{2}$. Le premier coupe $[1 \, ; 2]$ en deux, encore et encore, et garde la moitié où $x^2 - 2$ change de signe. Le second relance $u_{n+1} = \dfrac{1}{2}\left(u_n + \dfrac{2}{u_n}\right)$ depuis $u_0 = 2$. Fais afficher chaque étape.
--- grille ---
- Le premier programme affiche les deux bouts de l'intervalle et sa largeur, à chaque étape.
- Le second affiche chaque terme : $1{,}5$, puis environ $1{,}4167$, puis la suite.
- Une phrase dit ce que le premier garantit à chaque étape.
- Une phrase dit ce que je ne sais pas encore garantir pour le second.
--- apres ---
Le second semble bien plus rapide. Sembler ne garantit rien. Garde les deux fichiers : ils ouvrent le projet du module, où il faudra une majoration de l'erreur pour chacun.
:::

:::recap refs=P4,K21/2,K22/2 titre="Trois devis à signer"
:::

## Ce qui compte, ce qui ne compte plus {#S5}

:::predire ref=K24 kp=MATH-206.C7:negligeable titre="Cinq mille euros, à oublier ?"
L'association imprime son guide du crédit. Le devis : des frais fixes, puis un prix par exemplaire. « Les frais fixes, on peut les oublier », dit le stagiaire. La bénévole lève la tête : « À partir de combien ? »
--- apres ---
Pour cent exemplaires, les $5\,000$ € écrasent tout. Pour un million, ils pèsent $0{,}17$ % du reste. Ils n'ont pas bougé d'un centime : c'est le reste qui a grandi.
:::

:::carte ref=K25 kp=MATH-206.C7:negligeable lire=def-negligeable titre="Petit, mais à côté de quoi ?"
$(u_n)$ est **négligeable devant** $(v_n)$ si $\dfrac{u_n}{v_n}$ tend vers $0$. Les livres écrivent $u_n = o(v_n)$, « petit o ». Le mot ne parle pas de taille, il parle de comparaison. Range ces cinq suites.
--- apres ---
Quand $n$ vaut un million, $1\,000\,n$ vaut un milliard. Énorme, et négligeable devant $n^2$, mille fois plus gros. **Négligeable veut dire petit à côté de. Pas petit.**
:::

:::manipuler modele=limite u="(n^2 + 5n)/n^2" limite=1 epsilon=0.5 epsilon_crans=0.1,0.2,0.5 rang=1 rang_min=1 rang_max=80 rang_pas=1 n_max=100 nom_y=quotient ref=K26 kp=MATH-206.C7:equivalent titre="Ils s'éloignent, et pourtant"
$n^2 + 5n$ et $n^2$ s'écartent de plus en plus : $5$, puis $10$, puis $15$. Le stagiaire voudrait quand même écrire l'un à la place de l'autre. Règle $\varepsilon$ sur $0{,}1$, et cherche à partir d'où il en a le droit à $10$ % près.
--- apres ---
Au rang $50$, l'écart vaut $250$. Au rang $1\,000$, il vaut $5\,000$, et le quotient n'est plus qu'à $1{,}005$. L'écart explose, le facteur se calme. Tout dépend de la question : combien **de plus**, ou combien **de fois** ?
:::

:::carte ref=K27 kp=MATH-206.C7:equivalent lire=def-equivalent figure=courbes-quotient titre="Équivalent : un facteur qui tend vers 1"
$(u_n)$ est **équivalente** à $(v_n)$, noté $u_n \sim v_n$, si $\dfrac{u_n}{v_n}$ tend vers $1$. Un équivalent garde l'essentiel et jette le reste. Ainsi $n^2 + 5n \sim n^2$. On n'écrit jamais « $u_n \sim 0$ » : on ne divise pas par zéro.
:::

:::piege ref=K28 kp=MATH-206.C7:equivalent confiance=oui titre="L'addition du stagiaire"
Il a compris les équivalents. Il en a même deux, tous les deux justes. Alors il fait ce que l'on fait avec des égalités : il additionne.
--- apres ---
**On n'additionne pas des équivalents.** C'est le danger de toute soustraction entre deux grands nombres presque égaux : l'essentiel se détruit, et il ne reste que les erreurs.
:::

:::estompe ref=K29 kp=MATH-206.C7:equivalent montrer=1 titre="Ce qui survit à la multiplication"
**L'idée** : le quotient de deux produits est le produit des quotients.
--- etape but="Pourquoi on a le droit" ---
Si $\dfrac{u_n}{v_n}$ et $\dfrac{a_n}{b_n}$ tendent vers $1$, leur produit $\dfrac{u_n a_n}{v_n b_n}$ aussi. Même chose pour un quotient.
--- etape but="Garder le plus gros de chaque facteur" ---
Dans chaque parenthèse, puis en bas, un seul terme survit.
--- etape but="Assembler" ---
On multiplie les survivants du haut, on divise par celui du bas, on simplifie.
:::

:::pont ref=K30 kp=MATH-206.C7:negligeable domaine=info titre="Dix fois plus d'offres"
Le comparateur a du succès : dix fois plus d'offres à trier que l'an dernier. Le serveur tiendra-t-il ? La bénévole ne chronomètre rien. Elle regarde la formule, et raye un terme.
--- apres ---
Les informaticiens font cela toute la journée : ils ne gardent que le terme dominant pour prévoir si un programme tiendra. Un serveur dix fois plus rapide n'aurait pas suffi.
:::

:::recap refs=P5,K24/2,K29/2 titre="Garder l'essentiel, trois fois"
:::

## Comme un quant {#S6}

:::carte ref=K31 kp=MATH-206.C7:point-fixe titre="À toi : trois petits points"
Trois petits points ne sont pas un nombre. Dis d'abord ce qu'ils cachent, puis de quel droit tu calcules.
:::

:::piege ref=K32 kp=MATH-206.C7:equivalent confiance=oui titre="Un cheveu, n fois"
Un produit d'équivalents est un équivalent. Le carré aussi, donc, et le cube. Le stagiaire voit déjà la suite : pourquoi pas la puissance $n$ ?
:::

:::carte ref=K33 kp=MATH-206.C7:equivalent titre="À toi : la somme qui prend son temps"
Tu l'as déjà croisée : ses pas tendent vers $0$, et pourtant aucun plafond ne la retient. Restait une question. Combien de temps met-elle ?
:::

:::predire ref=K34 kp=MATH-206.C7:erreur titre="Elle ralentit, elle n'arrive pas"
Une pente strictement inférieure à $1$, partout, sans exception. Le stagiaire signe déjà la convergence. Et toi ?
:::

:::carte ref=K35 kp=MATH-206.C7:erreur titre="À toi : quand as-tu le droit de t'arrêter ?"
Le programme du début s'arrêtait dès que le pas était petit. L'idée n'était pas idiote : le dernier pas dit bien quelque chose de l'erreur. Il manquait un facteur.
:::
