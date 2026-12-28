## Deux chemins, un prix {#S1}

:::mission ref=K01 kp=FIN-205.C5:arbitrage-parite retour=S6 titre="Quatre prix qui ne vont pas ensemble"
Jour d'essai à côté de Maud. Elle est **teneuse de marché** (*market maker*) : toute la journée, elle affiche des prix auxquels elle accepte d'acheter et de vendre. Elle tourne un écran vers toi. « Il y a un menteur là-dedans. Combien vaut son mensonge ? » Réponds au jugé : la question reviendra à la fin.
--- apres ---
Quatre gestes faits ensemble, et le cours de l'action ne compte plus. Reste à comprendre pourquoi ces quatre-là, et pas d'autres.
:::

:::predire ref=K02 kp=FIN-205.C5:prix-unique confiance=oui titre="Deux billets, un gagnant"
Avant les options, un jeu plus simple. Maud pose deux billets sur le bureau. Dans un an, un seul des deux paiera : tout dépend de l'endroit où finira l'action.
--- apres ---
Chaque billet seul est un pari, et personne ne peut dire s'il est trop cher. La paire, elle, ne dépend plus de rien. Regarde ce que l'on peut en faire.
:::

:::estompe ref=K03 kp=FIN-205.C5:prix-unique montrer=1 parties=b,c,d titre="Une paire en solde"
Deux autres billets, plus petits. Cette fois, la paire coûte moins que ce qu'elle vaut. Tu n'as pas un euro en poche, et ce n'est pas un problème.
--- etape but="Le prix de la paire" ---
$14 + 10{,}20 = 24{,}20$ €.
--- etape but="La somme à emprunter" ---
$26 / 1{,}04 = 25$ €.
--- etape but="Ce matin" ---
$25 - 24{,}20 = 0{,}80$ € dans ta poche.
--- etape but="Dans un an" ---
La paire paie $26$ €, la banque en réclame $26$. Il reste $0$ €.
:::

:::carte ref=K04 kp=FIN-205.C5:prix-unique lire=def-arbitrage figure=billets titre="Un gain que rien ne menace"
Un **arbitrage** ne demande aucune mise, ne perd dans aucun cas, et rapporte quelque chose, ce matin ou plus tard. S'il n'en existe aucun, deux montages qui paient pareil **dans tous les cas** ont le même prix : c'est la **loi du prix unique** (*law of one price*). La paire et un placement, par exemple.
:::

:::pont ref=K05 kp=FIN-205.C5:prix-unique domaine=physique titre="Le manège qui fabrique de l'énergie"
Un inventeur déroule ses plans : une rampe douce pour monter, une rampe raide pour redescendre. À chaque tour, jure-t-il, on gagne un peu d'énergie. Ni moteur caché, ni frottement.
--- apres ---
Deux chemins entre les mêmes points, une seule énergie. Sinon, on tournerait en rond pour en fabriquer. Deux montages avec la même arrivée, un seul prix. Sinon, on tournerait en rond pour fabriquer des euros. Une différence : la nature interdit, le marché corrige.
:::

:::piege ref=K06 kp=FIN-205.C5:prix-unique confiance=oui titre="Trente contre vingt"
Un autre stagiaire se penche sur l'écran. « Deux billets qui paient la même somme, et dix euros d'écart ? Je vends l'un, j'achète l'autre. » Il a déjà la main sur la souris.
--- apres ---
Ces deux billets paient la même somme, mais dans des cas opposés : ils n'ont rien de jumeaux. L'écart de dix euros est une opinion sur le cours. On peut la discuter, pas la ramasser gratuitement.
:::

## Les jumeaux {#S2}

:::predire ref=K07 kp=FIN-205.C5:parite confiance=oui titre="Avis de tempête"
Passons aux options. Maud garde une action de l'armateur Brisemer, avec un put pour la protéger. Toi, tu n'as pas d'action : un call, et de l'argent à la banque. Dans l'année, une tempête coule le cours.
--- apres ---
Le put a remonté Maud jusqu'à $52$ €. Ton placement y arrivait tout seul. Hasard d'un mauvais jour ? Essaie avec un beau.
:::

:::estompe ref=K08 kp=FIN-205.C5:parite montrer=1 parties=b,c,d titre="Et par beau temps ?"
Mêmes montages, autre fin d'histoire. Maud : l'action et son put. Toi : le call et ton placement. Combien avez-vous chacun, un an plus tard ?
--- etape but="Maud, si l'action finit à 70 €" ---
Le put ne sert à rien : $70 + 0 = 70$ €.
--- etape but="Ton call, à 70 €" ---
$70 - 52 = 18$ €.
--- etape but="Toi, en tout" ---
$18 + 52 = 70$ €.
--- etape but="Nouvelle tempête, à 31 €" ---
Maud : $31 + 21 = 52$ €. Toi : $0 + 52 = 52$ €.
:::

:::manipuler ref=K09 kp=FIN-205.C5:parite modele=fonction famille=option k=52 prime=6 prime_min=1 prime_max=8 prime_pas=0.5 x_min=30 x_max=80 compare=option compare_k=52 compare_prime=3 lettre=s sans=formule nom_a="put + action" nom_b="call + placement" nom_x="cours final" nom_y="valeur finale - prix" unite_x=€ unite_y=€ masquer=seuil titre="Deux courbes à superposer"
Ton montage coûte $5 + 50 = 55$ €. Celui de Maud coûte $52$ €, plus son put. Les courbes montrent ce qui reste une fois le prix retiré. Règle la prime du put jusqu'à ne plus voir qu'une seule courbe.
--- apres ---
Un cran de trop, et une courbe passe au-dessus de l'autre **pour tous les cours**. Vendre celle du bas, acheter celle du haut : c'est l'histoire des deux billets qui recommence.
:::

:::carte ref=K10 kp=FIN-205.C5:parite lire=prop-parite figure=jumeaux titre="La parité"
Mêmes euros à l'arrivée, donc même prix au départ : $S_0 + P = C + \mathrm{VA}(K)$, où $\mathrm{VA}(K) = \frac{K}{(1+r)^T}$ est la somme à placer. En déplaçant deux termes : $C - P = S_0 - \mathrm{VA}(K)$. C'est la **parité call-put**. Options **européennes**, mêmes $K$ et $T$, action sans dividende.
:::

:::piege ref=K11 kp=FIN-205.C5:parite titre="Une ligne fausse au tableau"
Maud écrit la démonstration au tableau blanc, puis te tend un feutre rouge. « Une seule ligne est fausse. Barre-la. »
--- apres ---
Garde la forme de la preuve : deux cas, une égalité dans chacun, puis le prix. Elle ne dit rien du cours futur. C'est ce qui la rend si solide.
:::

:::piege ref=K12 kp=FIN-205.C5:parite confiance=oui titre="Soixante contre soixante-trois"
« Exercé maintenant, le put rapporterait déjà trois euros. Le call, rien du tout. Donc le put coûte plus cher. » L'autre stagiaire a l'air très sûr de lui. Tu as de quoi vérifier.
--- apres ---
La parité compare le cours à $\mathrm{VA}(K)$, pas à $K$. Un prix d'exercice se paie à l'échéance : aujourd'hui, il pèse moins lourd qu'il n'en a l'air.
:::

:::recap refs=P1,P2 kp=FIN-205.C5:parite titre="Sans regarder"
:::

## Le prix qui manque, le prix qui ment {#S3}

:::exemple ref=K13 kp=FIN-205.C5:prix-manquant pourquoi_apres=2 titre="La case vide"
Exemple fictif. Un client veut un put $46{,}80$ à un an. Pas un échange depuis trois jours : la case est vide. L'écran donne l'action à $47$ €, le call de même prix d'exercice à $6{,}30$ €, le taux à $4$ %. Quel prix lui annoncer ?
--- etape but="La somme à placer" ---
$\mathrm{VA}(K) = 46{,}80 / 1{,}04 = 45$ €.
--- etape but="Le montage dont on connaît tout" ---
Call et placement : $6{,}30 + 45 = 51{,}30$ €.
--- etape but="Le put comble l'écart" ---
L'action et le put coûtent autant : $P = 51{,}30 - 47 = 4{,}30$ €.
:::

:::estompe ref=K14 kp=FIN-205.C5:prix-manquant montrer=1 parties=b,c titre="La ligne de l'action est noire"
Panne d'affichage. Les options s'affichent encore, l'action non. Un client demande à Maud ce qu'elle vaut **en ce moment**. Maud te regarde.
--- etape but="La somme à placer" ---
$42 / 1{,}05 = 40$ €.
--- etape but="Le montage dont on connaît tout" ---
$7{,}80 + 40 = 47{,}80$ €.
--- etape but="Retirer le put" ---
$S_0 = 47{,}80 - 2{,}30 = 45{,}50$ €.
:::

:::carte ref=K15 kp=FIN-205.C5:prix-manquant titre="À toi : le taux caché"
Un écran d'options contient un taux, même quand personne ne l'a écrit. Isole la somme placée, puis compare-la au prix d'exercice.
:::

:::python kp=FIN-205.C5:arbitrage-parite titre="Le détecteur de menteurs"
```python
# Action à 52 €, taux 4 %, un an
lignes = [
    (46.8, 8.6, 1.6),
    (49.4, 6.7, 2.2),
    (54.6, 3.6, 4.9),
    (57.2, 2.5, 5.5),
]
for k, call, put in lignes:
    a = 52 + put
    b = call + k / 1.04
    if abs(a - b) > 0.01:
        print(k, round(a - b, 2))
```
```sortie
54.6 0.8
```
--- apres ---
Une seule ligne sort. La boucle ne dit pas **lequel** de ses prix est faux, seulement qu'ils ne vont pas ensemble. Pour gagner, cela suffit.
:::

:::predire ref=K16 kp=FIN-205.C5:arbitrage-parite confiance=oui titre="La machine a sonné. Et maintenant ?"
Ligne $54{,}60$. Deux montages jumeaux, deux prix. Maud lève un doigt : « Attention, l'autre stagiaire a déjà répondu trop vite. »
--- apres ---
N'acheter que le moins cher, c'est encore dépendre du cours. Il faut tenir **les deux côtés** : vendre le montage cher, acheter son jumeau.
:::

:::exemple ref=K17 kp=FIN-205.C5:arbitrage-parite pourquoi_apres=2 titre="Quatre ordres, deux dates"
Exemple fictif. Action à $52$ €, call $54{,}60$ à $3{,}60$ €, put $54{,}60$ à $4{,}90$ €, un an, $4$ %. L'action vendue est empruntée : il faudra la rendre.
--- etape but="Ce matin, vendre le montage cher" ---
Put $+4{,}90$, action $+52$ : tu reçois $56{,}90$ €.
--- etape but="Ce matin, acheter son jumeau" ---
Call $-3{,}60$, placement $-52{,}50$. Il reste $0{,}80$ €.
--- etape but="Dans un an, l'action a monté" ---
Le placement rend $54{,}60$ €. Ton call te livre l'action à ce prix, et tu la rends. Total : $0$ €.
--- etape but="Dans un an, l'action a baissé" ---
Le porteur du put te vend son action $54{,}60$ €. Ton placement paie, et tu la rends. Total : $0$ €.
:::

:::estompe ref=K18 kp=FIN-205.C5:arbitrage-parite montrer=1 parties=b,c,d titre="Le put en solde"
Onze heures. Un put est tombé si bas que tout s'inverse : c'est l'action avec son put qu'il faut acheter, et le jumeau qu'il faut vendre.
--- etape but="Ce matin, acheter l'action et le put" ---
$52 + 2{,}40 = 54{,}40$ € à payer.
--- etape but="Ce matin, vendre le jumeau" ---
Call vendu $5$ €, emprunt de $50$ €. Il reste $55 - 54{,}40 = 0{,}60$ €.
--- etape but="Dans un an, à 70 € : la dette du call" ---
$70 - 52 = 18$ €.
--- etape but="Dans un an, à 70 € : le total" ---
$70 - 18 - 52 = 0$ €.
:::

:::classer ref=K19 kp=FIN-205.C5:arbitrage-parite titre="Midi moins dix : le call ment aussi"
Sur une autre ligne, c'est le **call** qui est trop cher. Donne le sens de chaque ordre avant que l'écart ne se referme.
:::

:::piege ref=K20 kp=FIN-205.C5:arbitrage-parite confiance=oui figure=un-ordre titre="Un seul ordre"
L'autre stagiaire va au plus court. Un put trop cher ? Il le vend, encaisse la prime et part déjeuner. Un an plus tard, l'action finit très bas.
--- apres ---
Avec les quatre ordres, tu n'aurais rien dû à personne. Lui a fait un pari, à peine mieux payé que d'habitude. Un prix faux ne protège pas celui qui n'en tient qu'un bout.
:::

:::recap refs=K10,P3,P4 kp=FIN-205.C5:arbitrage-parite titre="Sans regarder"
:::

## Les murs {#S4}

:::predire ref=K21 kp=FIN-205.C5:bornes confiance=oui titre="Un call tout seul"
Un client te propose un call. Pas de put en face, donc pas de parité. « Peut-être un bon prix, peut-être un mensonge », dit Maud. « Regarde mieux. »
--- apres ---
Sans put, il manque un quatrième ordre. Le montage ne finit donc plus tout à fait à zéro. Va voir de quel côté il penche.
:::

:::estompe ref=K22 kp=FIN-205.C5:bornes montrer=1 parties=b,c titre="Soixante centimes, parfois plus"
Tu achètes ce call, tu vends une action empruntée, tu places $60$ €. Dans un an, il faudra rendre l'action. Compte ce qui reste, selon le cours.
--- etape but="Ce matin" ---
$66 - 5{,}40 - 60 = 0{,}60$ € dans ta poche.
--- etape but="Dans un an, à 80 €" ---
Le placement rend $63$ €, le call livre l'action à $63$ €. Il reste $0$ €.
--- etape but="Dans un an, à 50 €" ---
Le placement rend $63$ €, l'action se rachète $50$ €. Il reste $13$ €.
:::

:::manipuler ref=K23 kp=FIN-205.C5:bornes modele=fonction famille=affine m=1 p=-40 x=44 x_min=40 x_max=70 x_pas=1 niveau=9 compare=affine compare_m=1 compare_p=0 nom_a=plancher nom_b="cours de l'action" nom_x="cours aujourd'hui" nom_y="prix du call" unite_x=€ unite_y=€ sans=racines,formule masquer=antecedent titre="Jusqu'où ce prix tient-il ?"
La ligne horizontale est le prix affiché du call. La droite pleine est son **plancher** : le cours, moins la somme à placer. Fais monter le cours jusqu'à ce que le plancher atteigne le prix.
--- apres ---
Plus loin, le call coûte moins que son plancher, et le montage de tout à l'heure recommence. La droite en tirets est l'autre mur : un call ne vaut pas plus que l'action.
:::

:::carte ref=K24 kp=FIN-205.C5:bornes lire=prop-bornes figure=murs titre="Deux murs"
Un **call** sans dividende vaut au moins $S_0 - \mathrm{VA}(K)$, au moins $0$, et au plus $S_0$. Un **put** vaut au moins $\mathrm{VA}(K) - S_0$, au moins $0$, et au plus $\mathrm{VA}(K)$. Hors des murs, un montage gagne à coup sûr. Entre les murs, il faudra un modèle pour choisir.
:::

:::classer ref=K25 kp=FIN-205.C5:bornes titre="Trois prix impossibles"
Chaque mur tient grâce à un montage. Voici trois prix qui passent au travers. Associe chacun au plus petit montage qui le punit.
:::

:::piege ref=K26 kp=FIN-205.C5:bornes confiance=oui titre="Le put d'une action morte"
Imagine le pire pour l'armateur : plus un bateau, une action qui ne vaut plus rien. Un put ne peut pas rapporter davantage. Remonte un an en arrière, avant le désastre.
--- apres ---
Au-dessus de ce prix, vends le put et place l'argent : le placement paiera même le pire. Le call, lui, peut rapporter sans limite. Son plafond n'est donc pas une somme fixe, c'est l'action elle-même.
:::

## Quand l'arbitrage n'en est pas un {#S5}

:::predire ref=K27 kp=FIN-205.C5:limites-parite confiance=oui titre="Deux euros par terre"
L'après-midi, un écart énorme s'affiche. Dans la salle, personne ne bouge. « Soit tout le monde dort, dit Maud, soit tu as oublié quelque chose. »
--- apres ---
Ces jumeaux étaient faux. Le jour où le dividende est versé, celui qui détient l'action touche de l'argent. Le porteur du call, non.
:::

:::carte ref=K28 kp=FIN-205.C5:limites-parite lire=def-dividende titre="Qui touche le dividende ?"
Celui qui détient l'action. On retire donc du cours $D$, la **valeur actuelle** des dividendes versés avant l'échéance : $C - P = S_0 - D - \mathrm{VA}(K)$. Le plus utile est de lire l'égalité à l'envers : les prix des options trahissent le dividende que le marché attend.
:::

:::piege ref=K29 kp=FIN-205.C5:limites-parite titre="Six paires à contrôler"
Tu tiens une formule, et très envie de t'en servir. Maud te tend six paires d'options. Certaines sont là pour les stagiaires pressés.
--- apres ---
Ce tri se fait **avant** le calcul. Devant un écart énorme, soupçonne d'abord ta lecture de l'écran, ensuite seulement le marché.
:::

:::piege ref=K30 kp=FIN-205.C5:limites-parite titre="Deux cadeaux en moins"
Reprends la ligne $54{,}60$ et ses quatre-vingts centimes. Jusqu'ici, tout était gratuit et tout partait en même temps. Enlève ces deux cadeaux, l'un après l'autre.
--- apres ---
« Sans risque » voulait dire : quatre ordres exécutés **ensemble**, aux prix affichés, frais compris. S'il en manque un, tu tiens un pari. C'est là que l'on perd de l'argent.
:::

:::travail duree=25 titre="Un vrai menteur ?"
Sur le site d'une Bourse, trouve un call et un put **européens**, de même prix d'exercice et de même échéance, avec le cours du sous-jacent. Calcule $C - P$, puis $S_0 - \mathrm{VA}(K)$. Aucun ordre, aucun argent.
--- grille ---
- J'ai noté la source, la date et l'heure des trois prix.
- J'ai vérifié dans la fiche du contrat que les options sont européennes.
- J'ai écrit le taux choisi et d'où il vient.
- J'ai donné une cause précise à l'écart : dividende, heure, frais ou taux.
--- apres ---
Un écart vient souvent des données : deux prix relevés à des heures différentes, ou un dividende oublié. Garde la feuille : elle montre comment tu réagis devant un prix étrange.
:::

:::recap refs=P5,P6 kp=FIN-205.C5:limites-parite titre="Sans regarder"
:::

## Comme en entretien {#S6}

:::carte ref=K31 kp=FIN-205.C5:parite titre="À toi : la ligne des égaux"
Le recruteur fait défiler un écran d'options. « Sur l'une de ces lignes, le call et le put ont exactement le même prix. Laquelle ? » Il ne te donne aucun prix d'option.
:::

:::carte ref=K32 kp=FIN-205.C5:parite titre="À toi : l'action fantôme"
Un client veut gagner et perdre exactement comme une action Brisemer. Son règlement lui interdit d'en détenir une seule. « Débrouillez-vous », dit le recruteur.
:::

:::carte ref=K33 kp=FIN-205.C5:arbitrage-parite titre="À toi : deux calls, pas de put"
« Ni put, ni action, ni parité. Deux calls seulement. L'un des deux est-il de trop ? » Cherche d'abord ce que leur écart peut payer, au maximum.
:::

:::piege ref=K34 kp=FIN-205.C5:bornes confiance=oui titre="À toi : moins cher que ce qu'il rapporte"
« Exercé ce matin, ce put rapporterait quarante euros. On me le vend moins. Où est l'erreur ? » Le recruteur sourit un peu trop.
:::

:::carte ref=K35 kp=FIN-205.C5:parite titre="À toi : le call s'envole"
« Le call monte, donc le marché croit à la hausse. » Le recruteur a dit cela très vite. Vérifie avant de hocher la tête.
:::
