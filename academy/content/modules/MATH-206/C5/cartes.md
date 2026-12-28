## Écrire sans jamais s'arrêter {#S1}

:::mission ref=K01 kp=MATH-206.C5:convergence retour=S7 titre="Pour toujours, sur deux gigaoctets"
Antarctique. Une station sans personne, qui note tout. L'ingénieure hésite entre deux réglages. Tous deux écrivent chaque jour un peu moins que la veille, sans jamais s'arrêter. Le bateau repart ce soir, il ne reviendra pas. À toi d'appuyer sur le bouton.
--- apres ---
Deux écritures qui fondent, deux destins opposés. « Ce que l'on ajoute tend vers $0$ » ne dit rien du total : il faut un plafond pour l'un, un plancher qui grandit pour l'autre. Et ces deux preuves valent pour toujours, bateau ou pas.
:::

:::predire ref=K02 kp=MATH-206.C5:non-majoree titre="Les premiers soirs"
Le bateau est parti. Avant de savoir si tu as bien fait, remplis la mémoire toi-même, soir après soir. Les deux réglages commencent pareil. Surveille la limite des $2$ Go.
--- apres ---
A déborde dès le troisième soir. Sur un disque de $10$ Go, il tiendrait $32$ jours. B, lui, ralentit : $1{,}55$ Go après $10$ jours, $1{,}63$ après $100$. On dirait qu'il va s'arrêter. **On dirait.**
:::

:::piege ref=K03 kp=MATH-206.C5:majorer confiance=oui titre="Cent mille jours d'essai"
Le logisticien tient au réglage A, qui note plus de détails. « Il suffit d'un disque plus grand ! » Il lance une longue simulation, puis brandit le résultat : « Presque trois siècles, et il reste de la place. C'est prouvé. »
--- apres ---
Le disque serait plein au $250\,731$e jour, dans près de sept siècles. Aucun essai ne sait dire « pour toujours ». Il te faut deux preuves : le total de A dépasse tout, celui de B ne dépasse jamais $2$.
:::

:::carte ref=K04 kp=MATH-206.C5:monotone lire=def-total titre="Donner un nom aux totaux"
$A_n$ : tout ce que A a écrit après $n$ jours. $B_n$ : la même chose pour B. Ce sont deux **suites**, sans formule courte. Mais on sait très bien passer d'un soir au suivant, et presque tout ce chapitre tient dans ce passage.
--- apres ---
On ajoute **un** terme, et il est positif : le total monte. Voilà déjà la moitié du travail.
:::

## Ne jamais redescendre {#S2}

:::predire ref=K05 kp=MATH-206.C5:monotone titre="La porte sous la neige"
Tempête. D'heure en heure, un capteur mesure la neige contre la porte : $1$ cm, puis $5$, puis $12{,}5$, puis $20{,}8$, puis $26{,}0$. « Elle grimpe sans arrêt ! s'affole le logisticien. Nous sommes enfermés. » L'ingénieure, elle, regarde la formule.
--- apres ---
De l'heure $4$ à l'heure $5$, on multiplie par $\dfrac{5}{5}$. Ensuite par $\dfrac{5}{6}$, par $\dfrac{5}{7}$ : la neige redescend. Le sommet est à $26$ cm, la porte est sauvée, et il a suffi de regarder **un facteur**.
:::

:::carte ref=K06/1 kp=MATH-206.C5:monotone lire=def-monotone titre="Les mots : croissante, à partir d'un rang"
$(u_n)$ est **croissante** si $u_{n+1} \geq u_n$ pour tout $n$, **décroissante** si $u_{n+1} \leq u_n$. Parfois, cela ne commence qu'**à partir d'un rang**, comme la neige. Deux outils : le signe de $u_{n+1} - u_n$ ; ou, si tous les termes sont strictement positifs, le quotient $\dfrac{u_{n+1}}{u_n}$ comparé à $1$.
:::

:::exemple ref=K07 kp=MATH-206.C5:monotone pourquoi_apres=2 titre="Le lac sous la glace"
Un capteur donne le niveau d'un lac caché : $c_n = n^2 - 8n + 60$ centimètres le jour $n$. Monte-t-il ? On compare un jour au suivant.
--- etape but="Écrire le lendemain" ---
$c_{n+1} = (n + 1)^2 - 8(n + 1) + 60 = n^2 - 6n + 53$.
--- etape but="Soustraire" ---
$c_{n+1} - c_n = 2n - 7$ : tous les $n^2$ ont disparu.
--- etape but="Lire le signe" ---
Négatif pour $n \leq 3$, positif dès $n = 4$. Le lac se vide jusqu'au jour $4$, puis se remplit : la suite est croissante **à partir du rang** $4$.
:::

:::classer ref=K08 kp=MATH-206.C5:monotone titre="Quatre caractères"
Une qui monte, une qui descend, une qui n'arrive pas à se décider, et une qui ment à ses débuts. Ne te fie pas aux premiers termes : demande-leur comment elles passent d'un rang au suivant.
:::

:::piege ref=K09 kp=MATH-206.C5:monotone confiance=oui titre="Couper le chauffage ?"
Trois relevés, deux divisions, et le logisticien annonce la bonne nouvelle : « Dehors, la température **monte**. Coupez le chauffage ! » L'ingénieure garde son bonnet et relit le calcul, ligne par ligne.
--- apres ---
Multiplier un nombre **négatif** par $1{,}2$ le fait descendre. Le quotient n'a la parole que si tous les termes sont strictement positifs. Dans le doute, prends la différence : elle ne ment jamais.
:::

:::recap refs=P1,K06/2 kp=MATH-206.C5:monotone titre="Deux rangs à trouver"
Une différence, un quotient. À toi de choisir l'outil.
:::

## Un plafond pour tous les jours {#S3}

:::predire ref=K10/1 kp=MATH-206.C5:majorer titre="Une preuve qui coince"
Retour à B. L'ingénieure veut prouver $B_n \leq 2$ par récurrence. « Supposons que ce soit vrai un soir. Montrons que c'est encore vrai le lendemain. » Mets-toi à sa place, et imagine **le pire**.
--- apres ---
Un cheveu au-dessus de $2$ : la preuve cale. « Au plus $2$ » ne dit pas **combien de place il reste**. Il va falloir en savoir plus sur B, et pour cela passer par un réglage plus docile.
:::

:::predire ref=K11 kp=MATH-206.C5:majorer titre="Le réglage docile"
L'ingénieure en invente un troisième, C, qui ressemble beaucoup à B. « Additionne en fractions, surtout pas à la calculatrice. Tu vas voir, il ne sait rien cacher. »
--- apres ---
$\dfrac{1}{2}$, $\dfrac{2}{3}$, $\dfrac{3}{4}$… On devine $\dfrac{n}{n + 1}$, toujours sous $1$. Mais deviner n'est pas prouver. Pourquoi une somme aussi longue tombe-t-elle si juste ?
:::

:::carte ref=K12/1 kp=MATH-206.C5:majorer lire=def-majoree figure=bande titre="Le mot : majorée"
$\dfrac{1}{k(k + 1)} = \dfrac{1}{k} - \dfrac{1}{k + 1}$ : ce qu'un jour retire, le lendemain le rend. Il ne reste que les deux bouts, $1 - \dfrac{1}{n + 1}$. Le nombre $1$ est un plafond pour **tous** les jours : la suite est **majorée**. Même tour, autre habit : à toi.
:::

:::manipuler modele=limite u="1 - 1/(n + 1)" limite=1 epsilon=0.1 epsilon_crans=0.02,0.05,0.1 rang=1 rang_min=1 rang_max=60 rang_pas=1 n_max=80 unite_y=Go ref=K13/1 kp=MATH-206.C5:plafond titre="Un disque d'un gigaoctet, trop grand ?"
C ne remplira jamais $1$ Go. Le logisticien voudrait gagner sur la facture : « Prenons $0{,}98$. » Règle $\varepsilon$ sur $0{,}02$ : le bas de la bande est son disque. Quand C le remplit-il pour de bon ?
--- apres ---
Tout disque plus petit que $1$ Go finit plein. $1$ est donc le **plus bas** des plafonds : la borne supérieure des totaux de C. Et B ? Lui n'a pas de formule. Mais il a un voisin qui en a une.
:::

:::estompe ref=K14 kp=MATH-206.C5:majorer montrer=0 titre="B, caché derrière C"
**L'idée** : on ne sait pas additionner B. On remplace chaque jour par un nombre **un peu plus grand** que l'on sait additionner.
--- etape but="Comparer un seul jour" ---
Pour $k \geq 2$, $k^2 \geq k(k - 1)$, donc $\dfrac{1}{k^2} \leq \dfrac{1}{k(k - 1)} = \dfrac{1}{k - 1} - \dfrac{1}{k}$. C'est ce que C écrivait la veille.
--- etape but="Additionner, du jour 2 au jour n" ---
La chaîne se simplifie : il reste $1 - \dfrac{1}{n}$.
--- etape but="Rendre le premier jour" ---
$B_n \leq 1 + 1 - \dfrac{1}{n} = 2 - \dfrac{1}{n} \leq 2$, pour tout $n \geq 1$. B ne débordera jamais.
:::

:::carte ref=K15 kp=MATH-206.C5:majorer titre="Demander plus, pour avoir moins de mal"
Et la récurrence bloquée ? Relance-la avec un énoncé **plus fort** : $B_n \leq 2 - \dfrac{1}{n}$. Il exige davantage. Mais chaque soir, il te donne aussi davantage : la place qu'il reste. Refais le passage du jour $10$ au jour $11$.
--- apres ---
$1{,}9083$ sous $1{,}9091$ : ça passe d'un cheveu, et ça passe à chaque rang. Quand une récurrence cale, essaie de prouver **plus**.
:::

:::piege ref=K16 kp=MATH-206.C5:majorer confiance=oui titre="Un plafond à roulettes"
Le logisticien n'a pas renoncé à A. « Tu voulais un plafond ? Le voilà : $n$. Aucun soir, mon total ne passe au-dessus. »
--- apres ---
Un majorant est **un seul nombre**, choisi une fois, valable tous les soirs. Un plafond qui monte avec toi n'arrête personne.
:::

:::recap refs=P2,K12/2 kp=MATH-206.C5:majorer titre="Deux chaînes à défaire"
:::

## Un plafond suffit {#S4}

:::predire ref=K17 kp=MATH-206.C5:convergence titre="Le défi du dessin"
Prends une feuille et trace une ligne à la hauteur $2$ : c'est le plafond. L'ingénieure te lance un défi, et t'accorde cinq essais. Dessine vraiment avant de répondre.
--- apres ---
Monter d'un millième à chaque fois ? Parti de $0$, tu crèves le plafond après deux mille pas. Coincé entre « jamais plus bas » et « jamais au-dessus », on se serre. Reste à savoir contre quoi.
:::

:::manipuler modele=limite u="4 - 6/(n + 2)" limite=5 limite_min=3.5 limite_max=5 limite_pas=0.5 epsilon=0.2 rang=1 rang_min=1 rang_max=40 rang_pas=1 n_max=60 y_min=1 y_max=6 unite_y=Go ref=K18 kp=MATH-206.C5:plafond titre="Quelle hauteur les attire ?"
Encore un réglage, avec une formule cette fois. $5$ est bien un plafond, et pourtant aucun point ne s'en approche. Déplace la hauteur $\ell$ et avance $N$ : autour de quoi finissent-ils tous ?
--- apres ---
$5$ et $4{,}5$ sont des plafonds, eux aussi. Mais un seul attire les termes : **le plus bas**. La limite serait-elle toujours la borne supérieure ?
:::

:::carte ref=K20 kp=MATH-206.C5:convergence lire=prop-monotone figure=marches titre="Le théorème de la limite monotone"
Une suite **croissante et majorée converge**, vers le plus bas de ses plafonds. **L'idée** : descends d'un cheveu $\varepsilon$ sous ce plafond. Ce n'est plus un plafond : un terme passe au-dessus. Et comme rien ne redescend, tous les suivants y restent. Le vent a mélangé la preuve, remets-la debout.
--- apres ---
Une suite décroissante et minorée converge aussi, vers sa borne inférieure : retourne le dessin.
:::

:::exemple ref=K21 kp=MATH-206.C5:convergence pourquoi_apres=2 titre="Prouver qu'elle existe, sans la connaître"
Le réglage D écrit $\dfrac{1}{n \times 2^n}$ Go le jour $n$. Personne dans la station ne connaît la limite de son total $D_n$. On va prouver qu'elle existe.
--- etape but="Le sens" ---
$D_{n+1} - D_n = \dfrac{1}{(n + 1) \times 2^{n+1}} > 0$ : la suite est croissante.
--- etape but="Le plafond" ---
Chaque terme vérifie $\dfrac{1}{k \times 2^k} \leq \dfrac{1}{2^k}$. Donc $D_n \leq \dfrac{1}{2} + \dfrac{1}{4} + \dots + \dfrac{1}{2^n} = 1 - \dfrac{1}{2^n} < 1$.
--- etape but="Conclure, et seulement cela" ---
Croissante et majorée par $1$ : elle converge. Sa limite est au plus $1$. On n'en sait pas plus, et l'on n'a rien inventé.
:::

:::classer ref=K22 kp=MATH-206.C5:convergence titre="Retire une hypothèse"
Le théorème a deux conditions. Laisse-en tomber une, et regarde ce qui arrive. Pour chaque suite, dis ce qu'elle respecte.
:::

:::piege ref=K19 kp=MATH-206.C5:plafond confiance=oui titre="Le rapport du logisticien"
« B monte, et tous ses totaux sont **strictement** sous $2$. J'écris donc : la limite de B est $2$. Ou alors : elle est strictement sous $2$. Laquelle je garde ? » L'ingénieure sort son stylo rouge, et raye les deux.
--- apres ---
Un plafond trouvé n'est qu'**un** plafond. Et à la limite, « strictement inférieur » devient « inférieur ou égal » : tous les $2 - \dfrac{1}{n}$ sont sous $2$, leur limite ne l'est pas.
:::

:::pont ref=K27 kp=MATH-206.C5:plafond domaine=physique titre="Le colis qui tombe du ciel"
Un avion largue le courrier. Le colis accélère, mais plus il va vite, plus l'air le freine. Un calcul prudent donne un plafond à sa vitesse. Que sais-tu **vraiment** de la suite ?
--- apres ---
Une vitesse limite existe parce que la vitesse monte **et** qu'elle est majorée. Pour la calculer, il faut autre chose : l'équilibre entre le poids et le frottement de l'air.
:::

:::pont ref=K28/1 kp=MATH-206.C5:majorer domaine=finance titre="Une rente dont personne ne connaît les montants"
Un mécène promet à la station un chèque par an, pour toujours. Combien ? Il ne le dit pas : jamais négatif, jamais plus qu'un certain maximum. La banque demande ce que vaut cette promesse.
--- apres ---
La valeur des $n$ premiers chèques monte avec $n$ et reste sous ce plafond : elle converge. La promesse **a** une valeur, même si personne n'en a la formule.
:::

:::recap refs=K23/1,K13/2 kp=MATH-206.C5:convergence titre="Serrer, puis attendre"
:::

## Sans plafond {#S5}

:::predire ref=K24/1 kp=MATH-206.C5:non-majoree titre="Le plus petit, cent fois"
Reste à condamner A pour de bon, quel que soit le disque. Aucune formule pour son total. Mais dans une pile de cent jours, tu connais **le plus maigre** : le centième. Et si tous les autres étaient aussi maigres que lui ?
--- apres ---
Le vrai total est $18{,}59$ Go. Peu importe : $10$ est **garanti**. Et pour $n$ jours, $n \times \dfrac{1}{\sqrt{n}} = \sqrt{n}$. Un compte grossier, mais il grandit sans fin.
:::

:::carte ref=K25 kp=MATH-206.C5:non-majoree lire=prop-infini figure=rectangle titre="Croissante et non majorée : l'infini"
Une suite **croissante et non majorée** tend vers $+\infty$. L'adversaire annonce $M$ : ce n'est pas un plafond, donc un terme le dépasse, et tous les suivants sont au moins aussi hauts. Pour A, tu as mieux, car $A_n \geq \sqrt{n}$. Il annonce un disque de $M$ Go : réponds.
--- apres ---
Pour $1\,000$ Go : un million de jours, **garanti**. En vrai, $250\,731$ suffisent. Une preuve n'a pas besoin du meilleur jour, il lui en faut un qui soit sûr.
:::

:::piege ref=K26/1 kp=MATH-206.C5:non-majoree confiance=oui titre="Presque plus rien"
Dernière offre du logisticien : le réglage E. « Au bout de $9\,999$ jours, il n'écrit plus que $0{,}005$ Go. Autant dire rien. Il s'arrête, ton total ! » Vraiment ? Regarde comment les jours s'enchaînent.
--- apres ---
C et E écrivent tous deux de moins en moins, jusqu'à presque rien. L'un tient sur $1$ Go, l'autre déborde de tout. « Ce que l'on ajoute tend vers $0$ » **ne dit rien du total**.
:::

## Deux suites qui se referment {#S6}

:::predire ref=K29 kp=MATH-206.C5:adjacentes titre="Un plafond neuf chaque soir"
B converge, c'est démontré. Vers quoi ? Du jour $n + 1$ au jour $m$, la chaîne de tout à l'heure donne au plus $\dfrac{1}{n} - \dfrac{1}{m}$. Tout ce que B écrira **encore** tient donc dans $\dfrac{1}{n}$ Go. Chaque soir, l'ingénieure note un plafond neuf : le total, plus cette marge. Premier soir : $1 + 1 = 2$.
--- apres ---
B monte, $P$ descend. Au dixième soir, le nombre cherché est coincé entre $1{,}5498$ et $1{,}6498$. Personne dans la station ne le connaît, et tu l'as à un dixième près.
:::

:::estompe ref=K30 kp=MATH-206.C5:adjacentes montrer=1 titre="Descend-il vraiment ?"
**L'idée** : d'un soir au suivant, $P$ gagne ce que B écrit, et perd un peu de sa marge. Qui l'emporte ?
--- etape but="Écrire la différence" ---
$P_{n+1} - P_n = \dfrac{1}{(n + 1)^2} + \dfrac{1}{n + 1} - \dfrac{1}{n}$.
--- etape but="Réunir" ---
$\dfrac{1}{n + 1} - \dfrac{1}{n} = \dfrac{-1}{n(n + 1)}$. Tout au même dénominateur : $\dfrac{n - (n + 1)}{n(n + 1)^2} = \dfrac{-1}{n(n + 1)^2}$, négatif.
--- etape but="Garder tout le monde en ordre" ---
Pour $m \geq n$, $B_m \leq P_m \leq P_n$. Chaque $P_n$ majore **tous** les totaux de B, passés et futurs : il majore donc leur limite.
:::

:::carte ref=K31/1 kp=MATH-206.C5:adjacentes lire=def-adjacentes figure=machoires titre="Les mots : suites adjacentes"
$(u_n)$ et $(v_n)$ sont **adjacentes** si l'une est croissante, l'autre décroissante, et si leur écart $v_n - u_n$ tend vers $0$. Alors elles convergent vers la **même** limite $\ell$, et $u_n \leq \ell \leq v_n$ à chaque rang. La largeur de la mâchoire est ton erreur maximale.
:::

:::classer ref=K32 kp=MATH-206.C5:adjacentes titre="Trois conditions, quatre couples"
Pour chaque couple, passe les trois conditions en revue : l'une monte, l'autre descend, l'écart tend vers $0$. Un seul couple les tient toutes.
:::

:::estompe ref=K33 kp=MATH-206.C5:adjacentes montrer=0 titre="Coincées, donc convergentes"
$(u_n)$ est croissante, $(v_n)$ décroissante, à partir de $n = 1$, et $v_n - u_n$ tend vers $0$. **L'idée** : chacune sert de barrière à l'autre.
--- etape but="Prouver que u reste sous v" ---
L'écart $v_n - u_n$ est décroissant. S'il devenait strictement négatif, il le resterait, de plus en plus bas : il ne tendrait pas vers $0$. Donc $u_n \leq v_n$.
--- etape but="Donner un plafond à l'une, un plancher à l'autre" ---
$u_1 \leq u_n \leq v_n \leq v_1$. $(u_n)$ est croissante et majorée par $v_1$, $(v_n)$ décroissante et minorée par $u_1$ : elles convergent toutes les deux.
--- etape but="Comparer les deux limites" ---
Leur différence est la limite de $v_n - u_n$, donc $0$. Une seule limite, $\ell$, qui majore les $u_n$ et minore les $v_n$.
:::

:::python kp=MATH-206.C5:adjacentes titre="Un programme qui sait quand s'arrêter"
```python
n = 0
b = 0
ecart = 1
while ecart > 0.25:
    n = n + 1
    # n**2 : n au carré
    b = b + 1 / n**2
    ecart = 1 / n
print(n)
# round(x, 2) : x arrondi
# à deux décimales
print(round(b, 2))
print(round(b + ecart, 2))
```
```sortie
4
1.42
1.67
```
--- apres ---
Ce programme ne s'arrête pas quand le total semble calme, mais quand son erreur est **garantie**. Remplace `0.25` par `0.001` : il fait mille tours et affiche, avec six décimales, `1.643935` et `1.644935`.
:::

:::piege ref=K34/1 kp=MATH-206.C5:adjacentes confiance=oui titre="Six chiffres à l'écran"
Le logisticien recopie sur le rapport : « Limite de B : $1{,}643935$. Six décimales, calculées par ordinateur. » L'ingénieure regarde les **deux** nombres affichés, puis raye presque toutes les décimales.
--- apres ---
L'écran montre ce qu'il a calculé, pas ce qui est vrai. Les chiffres sûrs sont ceux que les deux mâchoires ont en commun depuis la gauche.
:::

:::recap refs=P5,P3,P4 kp=MATH-206.C5:adjacentes titre="Trois barrières"
Une mâchoire, un plancher, et un disque à faire déborder.
:::

## Comme un quant {#S7}

:::carte ref=K35 kp=MATH-206.C5:adjacentes titre="Une mâchoire paresseuse"
Avec la mâchoire $\left[B_n ; B_n + \dfrac{1}{n}\right]$, une erreur d'un dix-millième demande dix mille jours. L'ingénieure n'a pas la patience. Le plafond $B_n + \dfrac{1}{n}$ est bien serré. Le plancher $B_n$ oublie tous les jours à venir : remonte-le.
:::

:::carte ref=K36 kp=MATH-206.C5:convergence titre="De plus en plus petits, de plus en plus nombreux"
Chaque terme fond. Mais à chaque tour, il y en a un de plus. Qui gagne ? Ne réponds pas avant d'avoir le sens, puis les barrières.
:::

:::carte ref=K37 kp=MATH-206.C5:convergence titre="La neige disparaît-elle ?"
La tempête est finie. La neige redescend depuis la cinquième heure, c'est démontré. Redescendre ne veut pas dire disparaître : elle pourrait se figer à trois centimètres. Prouve qu'elle s'en va.
:::

:::carte ref=K38 kp=MATH-206.C5:adjacentes titre="Deux moyennes face à face"
Deux nombres. À chaque tour, l'un devient $\sqrt{ab}$, l'autre $\dfrac{a + b}{2}$ : deux façons de faire une moyenne. Ils se rapprochent. Vers quoi ? Personne n'a de formule simple. Et pourtant, tu peux répondre.
--- apres ---
En vrai, deux tours suffisent, et au troisième l'écart n'est plus que de $0{,}00000003$. Le mathématicien Gauss a étudié cette limite. Elle donne la durée exacte d'un balancement de pendule, même quand il s'écarte beaucoup.
:::

:::pont ref=K39 kp=MATH-206.C5:plafond domaine=finance titre="Un prix qui ne fait que monter"
Le prix d'un contrat compliqué, sans formule. Un programme l'approche par en dessous, et affine à chaque passage. Le client s'impatiente : « Il reste sous $100$ € ? Alors il vaut $100$ ! »
--- apres ---
Un calcul qui monte, un autre qui descend, et le prix entre les deux : beaucoup de prix difficiles se donnent ainsi, avec une borne basse et une borne haute. Le client achète le prix. Toi, tu vends la largeur.
:::
