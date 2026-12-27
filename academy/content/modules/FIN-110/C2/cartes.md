## Tout ce que tu peux t'offrir {#S1}

:::mission ref=K01 kp=FIN-110.C2:aide retour=S5 titre="Moitié prix, ou l'argent ?"
La directrice de l'hôpital veut aider ses équipes de nuit. Elle a deux offres en tête, et Lison est assise en face d'elle. Laquelle Lison doit-elle demander ? Réponds au jugé, et dis à quel point tu en es sûr.
--- apres ---
L'argent permet tout ce que permet le rabais, et davantage. Mais si la directrice veut surtout que l'on rentre en taxi, c'est le rabais qui agit.
:::

:::predire ref=K02 kp=FIN-110.C2:budget titre="Deux trajets de plus"
Avant de négocier, il faut savoir ce qu'un trajet coûte vraiment à Lison. Pas en euros : en **repas**.
--- apres ---
Un trajet de plus lui coûte un repas et demi. Ce prix-là, compté dans l'autre bien, est celui qu'elle ressent. Tout le chapitre tourne autour de lui.
:::

:::carte ref=K03 kp=FIN-110.C2:budget lire=def-budget figure=droite-budget titre="La droite de budget"
Un point, c'est un mois : $x_1$ trajets, $x_2$ repas. La **droite de budget** réunit les mois qui dépensent tout, exactement : $12x_1 + 8x_2 = 96$. Au-dessus, c'est trop cher. En dessous, il reste de l'argent.
:::

:::exemple ref=K04 kp=FIN-110.C2:budget pourquoi_apres=3 titre="La tracer en trois gestes"
Deux points suffisent pour une droite. Prends les plus faciles : les deux mois où Lison met tout au même endroit.
--- etape but="Tout en repas" ---
$96 / 8 = 12$ repas. C'est le bout du haut.
--- etape but="Tout en trajets" ---
$96 / 12 = 8$ trajets. C'est le bout de droite.
--- etape but="La pente" ---
De $12$ repas à $0$ en $8$ trajets : $-\frac{12}{8} = -1{,}5$. Sans le signe, c'est aussi le prix du trajet divisé par celui du repas : $\frac{p_1}{p_2} = 1{,}5$. On l'appelle le **prix relatif**. (Retrouver $12$ et $8$ des deux côtés est un hasard.)
:::

:::manipuler modele=fonction famille=affine ref=K05 kp=FIN-110.C2:budget titre="Et si le trajet baissait ?" m=-1.5 m_min=-2 m_max=-0.5 m_pas=0.25 p=12 x=0 x_min=0 x_max=24 x_pas=1 y_min=0 y_max=12 niveau=3 nom_x="trajets par mois" nom_y="repas par mois" sans=racines,formule masquer=antecedent trace=complet
À $12$ € le trajet, la pente $m$ vaut $-1{,}5$. Trouve celle d'un trajet à $4$ €, puis avance le point jusqu'à la ligne des $3$ repas.
--- apres ---
La droite a **pivoté** autour du point « tout en repas ». Un mois sans taxi coûte autant qu'avant ; plus un mois compte de trajets, plus le rabais l'allège.
:::

:::classer ref=K06 kp=FIN-110.C2:budget titre="Pivote, glisse, ou rien ?"
Cinq nouvelles, cinq droites à redessiner dans ta tête. Méfie-toi de la dernière.
--- apres ---
Deux questions suffisent. Un trajet coûte-t-il toujours autant de repas ? Sinon, elle pivote. Peut-elle acheter plus, ou moins ? Si oui, elle glisse. Quant à la dernière nouvelle, elle fait les gros titres et ne change rien.
:::

:::estompe ref=K07 kp=FIN-110.C2:budget montrer=1 parties=b,c titre="Tarek habite plus loin"
Son trajet est plus cher que celui de Lison. La première étape est faite. Avant de calculer, parie : un trajet lui coûte-t-il plus de repas qu'à elle, ou moins ?
--- etape but="Tout en repas" ---
$120 / 8 = 15$ repas.
--- etape but="Un trajet, en repas" ---
$20 / 8 = 2{,}5$ repas.
--- etape but="Après quatre trajets" ---
$15 - 4 \times 2{,}5 = 5$ repas.
:::

:::recap refs=K02,K05 kp=FIN-110.C2:budget titre="Sans regarder"
:::

## Ce que tu préfères {#S2}

:::predire ref=K08 kp=FIN-110.C2:indifference titre="Combien pour te consoler ?"
« À moitié prix, vous doublerez vos trajets, dit la directrice. C'est bien ce que vous voulez ? » Personne n'a encore demandé à Lison ce qu'elle **préfère**. Elle a donc noté ses mois sur un carnet. Sans taxi, ou sans repas : zéro.
--- apres ---
Chaque trajet retiré se console plus cher que le précédent. Moins il lui en reste, plus elle y tient. Ce n'est pas un caprice, c'est la forme de ses goûts.
:::

:::carte ref=K09 kp=FIN-110.C2:indifference lire=def-indifference figure=courbe-24 titre="La courbe des mois qui se valent"
Relie tous les mois que Lison note comme son mois ordinaire : c'est une **courbe d'indifférence**. Dessus, elle hésite. Au-dessus, elle est plus contente. En dessous, elle râle.
:::

:::carte ref=K10 kp=FIN-110.C2:indifference titre="À toi : du pire au meilleur"
Cinq mois, sans parler d'argent. Parie d'abord à l'œil, puis calcule les cinq notes et corrige ton classement.
:::

:::piege ref=K11 kp=FIN-110.C2:indifference confiance=oui titre="Deux fois plus contente ?"
Un mois noté $48$ rend-il Lison deux fois plus contente qu'un mois noté $24$ ? Avant de dire oui, regarde comment sa collègue Awa note les siens.
--- apres ---
Les économistes appellent cette note l'**utilité**. Elle sert à **ranger**, pas à mesurer : $48$ passe devant $24$, c'est tout. Et la note de Lison ne se compare pas à celle d'Awa : chacune a son barème.
:::

:::pont ref=K12 kp=FIN-110.C2:tms domaine=maths titre="Une vieille connaissance"
La courbe des mois notés $24$ a pour équation $x_2 = \frac{24}{x_1}$. Tu sais déjà calculer sa pente.
--- apres ---
Au mois ordinaire de Lison, quatre trajets et six repas, la pente vaut $-1{,}5$. Un repas et demi par trajet : c'était déjà le **prix** du trajet, compté en repas. Un hasard ?
:::

:::manipuler modele=secante ref=K14 kp=FIN-110.C2:tms titre="Juste un peu plus de taxi" f="24/x" a=4 a_min=2 a_max=8 a_pas=1 h=1 h_crans=0.01,0.1,0.5,1 x_min=1 x_max=10 y_min=0 y_max=24 nom_x="trajets" nom_y="repas" sans=formule masquer=derivee
La courbe des mois notés $24$. Place le point sur $2$ trajets. Essaie $h = 1$, un trajet entier, puis réduis $h$ : l'échange change de rythme.
--- apres ---
Pour un trajet entier, elle rendrait $4$ repas. Sur le tout premier morceau, elle en rend au rythme de $6$ par trajet. C'est ce rythme **au départ** qui porte un nom.
:::

:::carte ref=K13 kp=FIN-110.C2:tms lire=def-tms titre="Le taux marginal de substitution"
Le **taux marginal de substitution**, ou **TMS** : combien de repas **par trajet** elle accepte de rendre, pour un tout petit supplément de trajet, à note égale. « Marginal » veut dire « pour le prochain petit morceau ». Avec sa note, il vaut $\frac{x_2}{x_1}$, et on l'écrit positif.
:::

:::exemple ref=K15 kp=FIN-110.C2:tms pourquoi_apres=3 titre="Trois mois, trois taux"
Trois mois qui coûtent $96$ € chacun. Seul le partage change. Regarde le taux tomber.
--- etape but="Peu de taxi : 2 trajets, 9 repas" ---
$9 / 2 = 4{,}5$ repas pour un trajet. Elle en donnerait beaucoup.
--- etape but="Le mois ordinaire : 4 trajets, 6 repas" ---
$6 / 4 = 1{,}5$ repas pour un trajet.
--- etape but="Beaucoup de taxi : 6 trajets, 3 repas" ---
$3 / 6 = 0{,}5$ repas pour un trajet. Le frigo est presque vide, elle ne rend plus grand-chose.
:::

:::recap refs=K09,K13 kp=FIN-110.C2:tms titre="Sans regarder"
:::

## Le point où l'échange s'arrête {#S3}

:::predire ref=K16 kp=FIN-110.C2:optimum figure=sentier titre="Le point le plus haut du sentier"
Quitte l'hôpital deux minutes. Te voilà en montagne, avec une carte et un sentier que tu ne choisis pas.
--- apres ---
Remplace le sentier par la droite de budget, et les altitudes par les notes de Lison. Elle cherche la même chose que toi : le point le plus haut d'un chemin imposé.
:::

:::predire ref=K17 kp=FIN-110.C2:optimum titre="Monter le long du budget"
« Et qui me dit que vous dépensez bien votre argent ? » demande la directrice. Lison refait le chemin, un trajet à la fois.
--- apres ---
Une montée, puis une descente. Elle avait trouvé son meilleur mois, son **optimum**, sans calcul, par habitude. Reste à comprendre ce que ce point a de spécial.
:::

:::carte ref=K18 kp=FIN-110.C2:optimum lire=prop-tangence figure=tangence titre="Ce qu'elle rendrait, ce qu'on lui demande"
Au meilleur mois, la droite **touche** la courbe sans la couper : même pente. Le TMS (ce qu'elle rendrait) égale $\frac{p_1}{p_2}$ (ce que le marché demande). Voilà pourquoi $1{,}5$ revenait deux fois. Tant qu'ils diffèrent, il reste un échange à faire.
:::

:::exemple ref=K19 kp=FIN-110.C2:optimum pourquoi_apres=1 titre="Le trouver sans tableau"
Un tableau compare cinq mois. Une dérivée les compare tous.
--- etape but="Écrire les repas avec les trajets" ---
$12x_1 + 8x_2 = 96$, donc $x_2 = 12 - 1{,}5x_1$.
--- etape but="Écrire la note avec une seule variable" ---
$u = x_1(12 - 1{,}5x_1) = 12x_1 - 1{,}5x_1^2$.
--- etape but="Annuler la dérivée" ---
$12 - 3x_1 = 0$, donc $x_1 = 4$, puis $x_2 = 6$. La dérivée est positive avant, négative après : c'est un sommet.
--- etape but="Contrôler" ---
$\frac{6}{4} = 1{,}5$ et $\frac{12}{8} = 1{,}5$ : les deux nombres se rejoignent.
:::

:::estompe ref=K20 kp=FIN-110.C2:optimum montrer=1 parties=b,c,d titre="Le meilleur mois de Tarek"
Même façon de noter, autre budget, autres prix. La première étape est faite, le reste est à toi.
--- etape but="Les repas, avec les trajets" ---
$20x + 8x_2 = 120$, donc $x_2 = 15 - 2{,}5x$.
--- etape but="La dérivée de sa note" ---
$u(x) = 15x - 2{,}5x^2$, donc $u'(x) = 15 - 5x$.
--- etape but="Ses trajets" ---
$15 - 5x = 0$ donne $x = 3$.
--- etape but="Ses repas" ---
$15 - 2{,}5 \times 3 = 7{,}5$ repas. Contrôle : $\frac{7{,}5}{3} = 2{,}5$, le prix relatif de Tarek.
:::

:::carte ref=K21 kp=FIN-110.C2:optimum lire=prop-moitie titre="Le raccourci : moitié-moitié"
Où sont partis les $96$ € de Lison ? $48$ € de taxi, $48$ € de repas. Ceux de Tarek ? $60$ € et $60$ €. Avec la note **produit**, chaque bien reçoit la moitié du budget. Plus besoin de dériver.
:::

:::piege ref=K22 kp=FIN-110.C2:optimum confiance=oui titre="Deux taxis, le même trajet"
Ce mois-ci, les repas sont offerts. Lison n'a plus qu'à répartir son argent entre deux compagnies de taxi. Réponds vite, puis compte ses trajets.
--- apres ---
Pour Lison, un trajet en vaut un autre : son TMS vaut $1$, quoi qu'elle achète. Les prix, eux, demandent $1{,}2$. Les deux nombres ne se rejoignent pas, et elle va au **bout** de la droite. L'égalité vaut quand on achète des deux biens.
:::

:::recap refs=K14,K21 kp=FIN-110.C2:optimum titre="Sans regarder"
:::

## Un prix baisse : deux effets {#S4}

:::predire ref=K23 kp=FIN-110.C2:effets confiance=oui titre="Le cadeau repris"
« À moitié prix, vous doublez vos trajets. C'est donc que mon rabais vous donne envie de rouler », triomphe la directrice. Pas si vite : son ancien mois coûte moins cher, Lison est aussi devenue un peu plus **riche**.
--- apres ---
Ni plus riche ni plus pauvre, elle prend quand même plus de taxis. Cette partie de la hausse vient du prix relatif. L'autre viendra de l'argent économisé.
:::

:::manipuler modele=fonction famille=trinome ref=K24 kp=FIN-110.C2:effets titre="Combien de trajets, sans le cadeau ?" a=-0.75 b=9 c=0 x=0 x_min=0 x_max=12 x_pas=1 y_min=0 y_max=30 compare=trinome compare_a=-1.5 compare_b=12 compare_c=0 nom_a="trajet à 6 €" nom_b="trajet à 12 €" nom_x="trajets par mois" nom_y="note du mois" sans=racines,delta,formule masquer=sommet trace=complet
Chaque colline donne la note du mois selon le nombre de trajets. En tirets : avant la baisse. En trait plein : après, mais avec $72$ € seulement. Promène le point jusqu'au sommet de la nouvelle colline.
--- apres ---
Les deux collines se croisent à $4$ trajets : son ancien mois restait possible. Elle ne l'a pas gardé. Avec juste de quoi le racheter, elle prend deux trajets de plus : le prix relatif seul en est la cause.
:::

:::carte ref=K25 kp=FIN-110.C2:effets lire=def-effets figure=deux-effets titre="Deux effets pour un seul prix"
**Effet de substitution** : le prix relatif change, on remplace un bien par l'autre. **Effet de revenu** : on peut acheter plus, ou moins, de tout. Pour passer de l'un à l'autre, une étape imaginaire : le **revenu compensé**, juste de quoi racheter l'ancien mois.
:::

:::exemple ref=K26 kp=FIN-110.C2:effets pourquoi_apres=2 titre="D'où viennent les quatre trajets de plus ?"
À $12$ €, Lison prend $4$ trajets ; à $6$ €, elle en prend $8$. Ce sont deux points de sa **courbe de demande** : voilà d'où elle sort, d'un budget et d'un goût.
--- etape but="La hausse entière" ---
$8 - 4 = 4$ trajets de plus, avec ses $96$ €.
--- etape but="Le revenu compensé" ---
L'ancien mois aux nouveaux prix : $4 \times 6 + 6 \times 8 = 72$ €.
--- etape but="L'effet de substitution" ---
Avec $72$ €, la moitié pour le taxi : $36 / 6 = 6$ trajets. De $4$ à $6$ : $+2$.
--- etape but="L'effet de revenu" ---
On lui rend son argent : de $6$ à $8$, encore $+2$. Total : $2 + 2 = 4$.
:::

:::estompe ref=K27 kp=FIN-110.C2:effets montrer=1 parties=b,c,d titre="Maud aime moins le taxi"
Chez Lison, les deux effets sont égaux. Vérifie sur quelqu'un d'autre avant d'en faire une loi.
--- etape but="Avant la baisse" ---
$96 / 4 = 24$ € de taxi : $24 / 12 = 2$ trajets. Le reste, $72$ €, paie $72 / 8 = 9$ repas.
--- etape but="Le revenu compensé" ---
$2 \times 6 + 9 \times 8 = 84$ €.
--- etape but="Le mois compensé" ---
$84 / 4 = 21$ € de taxi : $21 / 6 = 3{,}5$ trajets. Substitution : $3{,}5 - 2 = 1{,}5$.
--- etape but="L'effet de revenu" ---
À la fin, $24 / 6 = 4$ trajets : $4 - 3{,}5 = 0{,}5$.
:::

:::predire ref=K28 kp=FIN-110.C2:effets titre="Moins cher, et pourtant"
Quand un prix baisse, on se sent un peu plus riche. En profite-t-on pour acheter plus de **tout** ? Regarde le placard de Théo.
--- apres ---
Pour lui, les nouilles sont un **bien inférieur** : dès qu'il a un peu plus d'argent, il mange autre chose. Les taxis de Lison sont un **bien normal**. Le mot ne juge pas l'objet, il décrit une habitude.
:::

:::pont ref=K29 kp=FIN-110.C2:budget domaine=finance titre="Dépenser aujourd'hui a un prix"
Remplace les trajets par « dépenser aujourd'hui », et les repas par « dépenser dans un an ». La droite de budget existe encore. Son prix relatif s'affiche même en vitrine des banques.
--- apres ---
Un euro d'aujourd'hui coûte $1{,}017$ euro de l'an prochain : un **taux d'intérêt** fixe donc un prix relatif, $1$ plus le taux. Quand il monte, il y a là aussi deux effets : tu vas en avoir besoin.
:::

:::recap refs=K25,K08 kp=FIN-110.C2:effets titre="Sans regarder"
:::

## Comme en entretien : l'argent ou le rabais ? {#S5}

:::carte ref=K30 kp=FIN-110.C2:aide titre="À toi : chiffrer les deux offres"
Dernier rendez-vous. La directrice aime les chiffres, mais elle se méfie des notes inventées. Il te faut donc deux arguments : un calcul, et une phrase qui tienne sans lui.
:::

:::carte ref=K31 kp=FIN-110.C2:optimum titre="À toi : le panier mal rempli"
On te montre ce qu'un client achète. Peut-il faire mieux **sans dépenser plus** ? Ne calcule pas tout de suite : compare d'abord deux nombres.
:::

:::predire ref=K32 kp=FIN-110.C2:budget titre="L'inflation appauvrit-elle tout le monde ?"
« Tout augmente, donc tout le monde s'appauvrit. » Avant d'approuver, prends une personne précise et demande-toi où va sa droite de budget.
--- apres ---
Tout dépend de l'écart entre la hausse des prix et celle du revenu. C'est la cinquième nouvelle de ton classement : quand les deux montent ensemble, rien ne bouge.
:::

:::carte ref=K33 kp=FIN-110.C2:aide titre="À toi : quatre trajets offerts"
« Et si j'offrais simplement quatre trajets par mois ? » La directrice ne lâche rien. Ton instinct te souffle une réponse. Fais le compte avant de la dire.
:::

:::predire ref=K34 kp=FIN-110.C2:effets titre="Le taux monte. Épargne-t-on plus ?"
« Évidemment », dit ton voisin de bureau. Prends une seule personne, écris sa note, et regarde ce qu'elle fait.
--- apres ---
Un prix a changé, deux effets se sont opposés. Avec d'autres goûts, l'un des deux l'emporterait : Hugo épargnerait plus, ou moins.
:::

:::piege ref=K35 kp=FIN-110.C2:aide confiance=oui titre="La vraie question de la directrice"
Tu as gagné l'argument. Elle pose alors son stylo et te dit enfin pourquoi elle veut cette aide.
--- apres ---
Tes calculs étaient justes ; ils répondaient à **une autre question**. Le modèle suppose deux biens, un goût connu et stable, et un seul but : contenter Lison. Avant de conseiller une aide, demande ce que l'on veut obtenir.
:::

:::travail duree=15 titre="Quatre phrases pour la directrice"
Demain, elle défend son choix devant la direction financière. Écris ce qu'elle dira : quatre phrases, pas une de plus, aucune formule. Son but, tu le connais maintenant : que ses soignantes rentrent en taxi.
--- grille ---
- J'ai donné ce que coûte chaque offre par mois pour une personne comme Lison.
- J'ai dit pourquoi l'argent contenterait au moins autant, sans parler de note.
- J'ai comparé le nombre de trajets en taxi des deux offres.
- La dernière phrase dit l'offre choisie, et le but qui la justifie.
- Quelqu'un qui n'a pas suivi ce chapitre comprendrait chaque phrase.
--- apres ---
Une version possible : « Pour une infirmière comme Lison, chaque offre coûte $48$ € par mois. En argent, cette somme paierait les mêmes trajets et les mêmes repas, ou un mois qu'elle préfère. Mais elle prendrait six taxis, contre huit avec le rabais. Notre but est que l'on rentre en taxi : nous choisissons le rabais. »
:::
