## Un petit coup de pouce {#S1}

:::mission ref=K01 kp=FIN-201.C6:sensibilite retour=S5 titre="« Bouge un peu le CMPC »"
Dimanche, 20 h. Message de ton chef : « Ta note sur Astrévane part demain à 8 h. Tu trouves $25{,}15$ €, l'action cote $30$. Le client va tousser. Bouge un peu le CMPC, ça passera. » Ton wifi est mort. Tu montes sonner chez Octavine, $81$ ans, commissaire de police à la retraite.
--- apres ---
Octavine lit le message par-dessus ses lunettes. « De mon temps, on appelait ça fabriquer une preuve. » Elle te sert une soupe, puis tourne la lampe de la cuisine vers ton écran. L'interrogatoire commence.
:::

:::predire ref=K02 kp=FIN-201.C6:sensibilite confiance=oui titre="Un point pour tout le monde"
« Un point de CMPC, c'est beaucoup ou c'est peu ? » Tu ouvres la bouche, puis tu la refermes. Cela dépend de qui le reçoit. Prends deux sociétés plus simples qu'Astrévane.
--- apres ---
Même flux, même point de taux. D'un côté $+20$ %, de l'autre $+50$ %. « Donc ton point n'a pas le même poids pour tous. Et sur ta société à toi ? »
:::

:::manipuler ref=K03 kp=FIN-201.C6:sensibilite modele=secante f="(33/(1+x/100) + 43.8/(1+x/100)^2 + 50.49/(1+x/100)^3 + 54.4698/((x/100-0.02)*(1+x/100)^3) - 200)/25" a=8 h=2 h_crans=-2,-1.5,-1,-0.5,0.5,1,1.5,2 x_min=5.5 x_max=11 y_min=0 y_max=50 unite_x=% unite_y=€ unite_taux="€/point" nom_x=CMPC nom_y="valeur par action" sans=derivee,formule titre="Astrévane sous la lampe"
En bas, le CMPC. En hauteur, la valeur d'une action. Le point $a$ est ton calcul, à $8$ % ; $h$ est ton erreur, en points. Fais-la glisser des deux côtés, et compare $f(a)$ à $f(a + h)$ : ce sont les deux valeurs.
--- apres ---
La même erreur ne coûte pas pareil des deux côtés : la courbe est raide à gauche, plus douce à droite. Octavine plisse les yeux. « Pourquoi ? »
:::

:::carte ref=K04 kp=FIN-201.C6:sensibilite lire=def-sensibilite figure=ecart titre="Tout se joue dans l'écart"
Une suite sans fin vaut $\frac{F}{k - g}$. Le taux ne travaille pas seul : c'est l'**écart** $k - g$ qui divise. Retirer un point à un écart de $6$, c'est en retirer un sixième. À un écart de $3$, c'est un tiers.
--- apres ---
Ce que devient un résultat quand **une** hypothèse bouge, et elle seule, s'appelle sa **sensibilité** (*sensitivity*). Plus l'écart est mince, plus elle est forte.
:::

:::pont ref=K05 kp=FIN-201.C6:sensibilite domaine=physique titre="L'oreille d'Octavine se met à siffler"
Elle pose la main sur son appareil auditif, et il siffle. C'est l'effet **Larsen** : le micro reprend le son de l'écouteur, l'appareil l'amplifie, et le tour recommence.
--- apres ---
Elle retire sa main, le silence revient. « Donc ton calcul siffle quand $g$ s'approche trop de $k$. » Tu notes la phrase. Son appareil est un **Murmurelle**. Elle en possède aussi des actions. On y reviendra.
:::

:::piege ref=K06 kp=FIN-201.C6:sensibilite confiance=oui titre="Trois fois un point"
Tu as l'effet d'un point. Pour trois points, tu multiplies par trois, et tu gagnes du temps. Octavine tapote la table avec sa cuillère : « Tu as vérifié, ou tu as supposé ? »
--- apres ---
$59{,}33$ €, presque $14$ € de plus que prévu. Une sensibilité se mesure **tout près** d'un calcul. On ne la prolonge pas comme une droite.
:::

:::recap refs=P1,K04 kp=FIN-201.C6:sensibilite titre="Deux écarts, avant que la soupe refroidisse"
:::

## Vingt-cinq témoins {#S2}

:::predire ref=K07 kp=FIN-201.C6:table confiance=oui titre="Et s'ils sont deux ?"
21 h. « Une seule hypothèse qui bouge, c'est un seul témoin, dit Octavine. Dans la vie, ils viennent à deux. » Tu connais l'effet de chacun, seul. Parie sur l'effet des deux.
--- apres ---
$+6{,}14$ €. Regarder les hypothèses une par une ne suffit pas : ensemble, elles se poussent. « Alors fais-les défiler par paires. »
:::

:::exemple ref=K08 kp=FIN-201.C6:table pourquoi_apres=2 titre="Premier témoin : 7,5 % et 2,5 %"
Un témoin, c'est un CMPC, une croissance sans fin, et **tout** le DCF à refaire. Les flux d'Astrévane : $33{,}0$, $43{,}8$ et $50{,}49$ M€. À retirer à la fin : $200$ M€. Actions : $25$ millions.
--- etape but="Les trois flux prévus, au nouveau taux" ---
$\frac{33{,}0}{1{,}075} + \frac{43{,}8}{1{,}075^2} + \frac{50{,}49}{1{,}075^3} = 109{,}2$ M€.
--- etape but="Le flux normal de l'année 4, à la nouvelle croissance" ---
Il passe de $54{,}470$ à $54{,}227$ M€.
--- etape but="Toute la suite, puis la même aujourd'hui" ---
$\frac{54{,}227}{0{,}075 - 0{,}025} = 1\,084{,}5$, puis $\frac{1\,084{,}5}{1{,}075^3} = 873{,}0$ M€.
--- etape but="Une action" ---
$\frac{109{,}2 + 873{,}0 - 200}{25} = 31{,}29$ €.
:::

:::estompe ref=K09 kp=FIN-201.C6:table montrer=1 parties=b,c titre="Deuxième témoin : 8,5 % et 1,5 %"
Celui-ci voit tout en gris : un taux plus haut, une croissance plus basse. Le début de sa déposition est déjà tapé.
--- etape but="Les flux, au nouveau taux et à la nouvelle croissance" ---
Trois flux prévus : $107{,}15$ M€ aujourd'hui. Flux normal : $54{,}71$ M€.
--- etape but="Toute la suite, à sa date" ---
$\frac{54{,}71}{0{,}085 - 0{,}015} = 781{,}6$ M€.
--- etape but="Une action" ---
$\frac{107{,}15 + 611{,}9 - 200}{25} = 20{,}76$ €.
--- apres ---
$31{,}29$ € pour l'un, $20{,}76$ pour l'autre. Un demi-point de chaque côté, et les témoins ne parlent plus de la même société.
:::

:::carte ref=K10 kp=FIN-201.C6:table lire=def-table titre="La table de sensibilité"
Un CMPC par ligne, une croissance par colonne, un DCF entier dans chaque case : c'est une **table de sensibilité** (*sensitivity table*). Au centre, ton calcul. Autour, des hypothèses qu'un collègue sérieux pourrait défendre aussi.
--- apres ---
$25{,}15$ € n'est plus un nombre tout seul : c'est le centre d'une fourchette. Et le cours, $30$ €, est tout au bord. Octavine se penche : « Six sur vingt-cinq… »
:::

:::piege ref=K11 kp=FIN-201.C6:table figure=temoins confiance=oui titre="24 % de chances ?"
Chaque point est une case de la table. Tu tapes déjà : « $24$ % de chances d'atteindre $30$ €. » Voilà qui fera sérieux chez le client.
--- apres ---
« Vingt-cinq témoins que tu as convoqués toi-même, ça ne vote pas. » La table dit ce qui **pèse**. Elle ne dit pas ce qui va arriver.
:::

:::fichier nom=astrevane-table.xlsx ref=K12 kp=FIN-201.C6:table titre="Quatre-vingt-une cases" corrige=astrevane-table-corrige.xlsx
21 h 50. En vrai, personne ne remplit une table à la main. Le DCF d'Astrévane tourne déjà dans le fichier ; la table, elle, est vide. Une formule, bien écrite, suffit pour toutes les cases. Compte un quart d'heure.
--- apres ---
Un point de marge en plus, et quinze cases de plus passent la barre. Mais pourquoi la marge monterait-elle ? La table ne le demande pas. Octavine, si.
:::

:::recap refs=P2,K04 kp=FIN-201.C6:table titre="D'un coin à l'autre"
:::

## Des histoires qui se tiennent {#S3}

:::predire ref=K13 kp=FIN-201.C6:scenarios confiance=oui titre="Un des quatre ment"
22 h 15. « Maintenant, raconte-moi une histoire. Une vraie, avec une cause. » Tu en essaies quatre, sur la maison qui fabrique son appareil. Elle en arrête une tout de suite.
--- apres ---
« Dans un mensonge, il y a deux détails qui ne se sont pas parlé. » Dans un modèle aussi : ici, des prix qui tombent et une marge qui grimpe.
:::

:::carte ref=K14 kp=FIN-201.C6:scenarios lire=def-scenario titre="Une cause, plusieurs hypothèses"
Un **scénario** (*scenario*) part d'une cause et change **ensemble** tout ce qu'elle touche. La table bouge des hypothèses sans dire pourquoi : elle montre ce qui pèse. Le scénario raconte ce qui pourrait arriver.
--- apres ---
Trois histoires, trois modèles complets. C'est plus long qu'une table, et bien plus dur à truquer : il faut inventer une cause.
:::

:::estompe ref=K15 kp=FIN-201.C6:scenarios montrer=1 parties=b,c titre="Le mauvais jour d'Astrévane"
Une histoire sombre, maintenant. Un concurrent brade ses viseurs d'étoiles. Astrévane doit suivre : la marge tombe, et la croissance avec elle. Les flux sont refaits.
--- etape but="Les flux de cette histoire" ---
$24{,}0$, $33{,}9$ et $40{,}1$ M€ : $83{,}1$ aujourd'hui. Flux normal : $44{,}16$ M€.
--- etape but="Toute la suite, à sa date" ---
$\frac{44{,}16}{0{,}08 - 0{,}015} = 679{,}4$ M€.
--- etape but="Une action" ---
$\frac{83{,}1 + 539{,}3 - 200}{25} = 16{,}90$ €.
--- apres ---
L'histoire inverse, $14$ % de marge et $2{,}5$ % de croissance, donne $34{,}79$ €. Le cours est entre les deux, plus près de la belle. « Tiens. Quelqu'un y croit », dit Octavine.
:::

:::carte ref=K16 kp=FIN-201.C6:scenarios titre="À toi : l'enveloppe d'Octavine"
Elle ouvre un tiroir et sort ses actions **Murmurelle**. Le nouvel appareil attend son autorisation. « Trois histoires, chacune avec sa chance. Je garde quoi en tête, moi ? »
--- apres ---
$20$ € le plus souvent, $27$ € en moyenne. La seconde s'appelle une **espérance**, comme au jeu : chaque valeur, comptée selon sa chance.
:::

:::piege ref=K17 kp=FIN-201.C6:scenarios confiance=oui titre="Trois fois sur quatre"
Octavine compte sur ses doigts. « Dix, vingt : deux histoires sur trois sous le cours. Trois chances sur quatre d'y perdre. Affaire réglée. » On la contredit rarement.
--- apres ---
Mais d'où sortent ces $25$ % ? À $17{,}5$ % de grand succès, et le reste en ventes calmes, la moyenne retombe à $24$ €, le cours. Tout tient à un nombre que personne n'a mesuré. Elle referme l'enveloppe.
:::

:::recap refs=P3,K04 kp=FIN-201.C6:scenarios titre="Une moyenne, un écart"
:::

## 30 € passe aux aveux {#S4}

:::predire ref=K18 kp=FIN-201.C6:cours-inverse titre="Le prix est assis en face de toi"
23 h. « Tu cherches une valeur, et tu la compares au prix. Fais l'inverse. Le prix, on le tient, il est là. Demande-lui ce qu'il **croit**. » Elle pousse vers toi l'enveloppe Murmurelle.
--- apres ---
« Et voilà. Il a parlé. » Tu n'as pas demandé à $24$ € s'il avait raison. Tu sais seulement ce qu'il suppose. À Astrévane, maintenant.
:::

:::carte ref=K19 kp=FIN-201.C6:cours-inverse titre="Chaud, froid"
Trois flux d'abord, une suite ensuite : une seule ligne de calcul ne suffit plus. Mais le tableur répond à la seconde. Tu proposes une croissance, il rend une valeur, et tu serres.
--- apres ---
Trois essais encore, et tu tiens $2{,}9$ %. C'est la **dichotomie**. Les tableurs en ont fait un bouton : la **valeur cible** (*goal seek*). Reste à savoir le faire sans machine.
:::

:::carte ref=K20 kp=FIN-201.C6:cours-inverse lire=def-inverse figure=rebours titre="Le DCF inversé"
Le **DCF inversé** (*reverse DCF*) part du cours et remonte jusqu'à **une** hypothèse. Toutes les autres restent les tiennes. Chaque marche défait une marche du DCF. À toi la première, sur une autre société.
--- apres ---
À l'aller, on retirait la dette. Au retour, on la remet. Tout le reste suit la même règle : ce que l'on avait fait, on le défait.
:::

:::exemple ref=K21 kp=FIN-201.C6:cours-inverse pourquoi_apres=3 titre="« 30 €, on reprend depuis le début »"
Le même DCF, descendu à reculons. CMPC : $8$ %. Trois flux prévus : $108{,}2$ M€ aujourd'hui. Flux normal : $54{,}47$ M€.
--- etape but="Ce que le cours paie, en tout" ---
$30 \times 25 + 200 = 950$ M€.
--- etape but="Ce qu'il paie pour la suite" ---
$950 - 108{,}2 = 841{,}8$ M€, vus d'aujourd'hui.
--- etape but="La même somme, à la date de la suite" ---
$841{,}8 \times 1{,}08^3 = 1\,060{,}4$ M€.
--- etape but="La croissance" ---
$k - g = \frac{54{,}47}{1\,060{,}4} = 5{,}1$ %, donc $g = 8 - 5{,}1 = 2{,}9$ %.
--- apres ---
Tu écris $2$ %. Le cours, lui, suppose $2{,}9$ % par an, sans fin. Neuf dixièmes de point : tout votre désaccord tient là, si le reste est juste.
:::

:::estompe ref=K22 kp=FIN-201.C6:cours-inverse montrer=1 parties=b,c,d titre="La bouillotte aussi est en bourse"
Octavine serre sa bouillotte. Connectée, évidemment. « Celle-là aussi, elle est cotée. $18$ €. Fais-la avouer. » Deux années prévues seulement.
--- etape but="Ce que le cours paie, en tout" ---
$18 \times 10 + 20 = 200$ M€.
--- etape but="Ce qu'il paie pour la suite" ---
$200 - \frac{8}{1{,}09} - \frac{10}{1{,}09^2} = 184{,}2$ M€.
--- etape but="La même somme, à la date de la suite" ---
$184{,}24 \times 1{,}09^2 = 218{,}9$ M€.
--- etape but="La croissance" ---
$9 - 4{,}8 = 4{,}2$ %.
--- apres ---
$4{,}2$ % par an, sans fin, pour des bouillottes. Octavine regarde la sienne avec un respect nouveau. « Et s'il fait doux l'hiver prochain ? »
:::

:::manipuler ref=K23 kp=FIN-201.C6:cours-inverse modele=fonction famille=affine m=3.307 p=-14.53 niveau=30 x=12 x_min=10 x_max=16 x_pas=0.1 nom_x="marge de REX" nom_y="valeur par action" unite_x=% unite_y=€ sans=racines,formule masquer=antecedent titre="Il change de version"
23 h 40. « Il a peut-être dit $2{,}9$ % pour te faire plaisir. Pose une autre question. » Remets la croissance à $2$ %, et ne bouge plus que la **marge**, jusqu'à $30$ €.
--- apres ---
Même cours, autre aveu : $13{,}5$ % de marge, avec une croissance bien sage. Octavine sourit. « Un suspect qui a deux versions en a quatre. »
:::

:::carte ref=K24 kp=FIN-201.C6:cours-inverse lire=prop-aveux figure=aveux titre="Quatre aveux, un seul prix"
À chaque ligne, **une seule** hypothèse bouge, et l'action vaut $30$ €. La dernière est un prix de revente, fin de l'année 3, en nombre de fois l'EBITDA. Que peux-tu écrire dans ta note ?
--- apres ---
« Suppose », pas « prévoit ». Un prix, plusieurs histoires. Laquelle tient debout ? Minuit. Octavine éteint la lampe. « Reviens à six heures. »
:::

:::recap refs=P4,K20 kp=FIN-201.C6:cours-inverse titre="Deux prix à faire parler"
:::

## Lundi, huit heures {#S5}

:::predire ref=K25 kp=FIN-201.C6:vraisemblance titre="Dis-le en années"
6 h. Café. « $2{,}9$ %, ça ne me parle pas. Dis-le autrement. » Une croissance sans fin se juge mieux en années qu'en pourcentage.
--- apres ---
À $2{,}9$ % par an, des ventes sont multipliées par $3{,}1$ en quarante ans. Ce n'est pas absurde. C'est beaucoup demander, **sans fin**.
:::

:::carte ref=K26 kp=FIN-201.C6:vraisemblance lire=def-vraisemblance titre="Vérifier l'alibi"
Juger une hypothèse, c'est la **comparer**. À l'économie : sans fin, on ne court pas plus vite qu'elle. À la hausse des prix, qui gonfle toutes les ventes. Pour une marge : au passé de la société, et à ses concurrents.
--- apres ---
$2{,}9$ % avec des prix à $+2$ % : moins d'un point de vraie croissance. L'aveu devient presque raisonnable. « Les bons alibis le sont. D'où sort ton $2$ % ? »
:::

:::carte ref=K27 kp=FIN-201.C6:vraisemblance titre="De vrais prix, deux réponses"
Pour une fois, rien de fictif : la hausse des prix à la consommation en France, mesurée par l'Insee. Tu cherches un repère. Les chiffres vont t'en donner deux.
--- apres ---
Si les prix montent de $3{,}2$ % par an, $2{,}9$ % est un **recul**. À $0{,}9$ %, c'est une vraie croissance. Le repère compte autant que le calcul. Ton téléphone sonne.
:::

:::piege ref=K28 kp=FIN-201.C6:vraisemblance confiance=oui titre="Trois fois rien"
7 h 10. Ton chef. « Bon, pas tout sur le CMPC, j'ai compris. Alors un peu de chaque. Trois dixièmes par-ci, trois par-là, quatre sur la marge. Qui va voir la différence ? »
--- apres ---
$30{,}03$ €. Une retouche passe inaperçue. Trois retouches du **même côté** fabriquent un cours. C'est ce qu'un bon relecteur cherche en premier.
:::

:::carte ref=K29 kp=FIN-201.C6:vraisemblance titre="Une phrase, à 7 h 50"
Le chef attend une phrase, pas une table. Dix minutes. Octavine relit par-dessus ton épaule, et ne laissera rien passer.
--- apres ---
7 h 58. « Mieux que la mienne, répond ton chef. Au moins, on sait ce que l'on croit en payant $30$. » Octavine éteint la cafetière. Affaire classée.
:::

:::travail duree=30 titre="La demi-page du lundi"
Écris la demi-page qui accompagne ta phrase. Trois méthodes t'ont donné des nombres sur Astrévane : le DCF ($25{,}15$ €), les comparables (de $19{,}20$ à $26{,}00$ €) et le cours ($30$ €), qui suppose quelque chose. Dis ce que tu sais, ce que tu supposes, et ce qu'il faudrait aller chercher.
--- grille ---
- Les trois nombres y sont, chacun avec sa fourchette ou avec ce qu'il suppose.
- Je nomme les deux hypothèses qui pèsent le plus, avec leur effet en euros par action.
- J'écris « le cours suppose », et je dis « par exemple ».
- Je cite une donnée à aller chercher, et l'endroit où la trouver.
- On n'y lit ni « acheter », ni « vendre ».
- Elle tient en quinze lignes.
:::

:::recap refs=P5,K26,K20 kp=FIN-201.C6:vraisemblance titre="Avant de redescendre"
:::

## Comme en entretien {#S6}

:::carte ref=K30 kp=FIN-201.C6:sensibilite titre="« Dans quel sens est-ce le plus grave ? »"
Une salle claire, une carafe d'eau, une examinatrice qui ne prend pas de notes. « Votre CMPC est faux d'un point. » Elle attend un nombre, puis une nuance.
:::

:::carte ref=K31 kp=FIN-201.C6:sensibilite titre="Sans dessiner la formule"
Elle retourne ta feuille. « La formule, je la connais. Expliquez-moi pourquoi elle s'emballe. » Deux petites divisions vont te donner la phrase.
:::

:::carte ref=K32 kp=FIN-201.C6:table titre="Une table bien trop calme"
Neuf cases glissent vers toi. Neuf valeurs presque égales. « Mon analyste est très fier. C'est solide, non ? » Lis les bords de la table avant de répondre.
:::

:::carte ref=K33 kp=FIN-201.C6:scenarios titre="Vingt-deux euros quatre-vingts"
« Trois histoires, une moyenne sous le cours. Que dites-vous au client ? » Elle ne veut pas d'un conseil. Elle veut savoir de quoi il faut parler.
:::

:::carte ref=K34 kp=FIN-201.C6:cours-inverse titre="Cinq minutes, un seul cours"
« Dernière question. » Une feuille blanche, un prix, un silence. Tu as fait avouer $30$ €, $24$ € et une bouillotte. Celui-ci ne tiendra pas longtemps.
:::
