## Un virgule deux point d'écart {#S1}

:::mission ref=K01 kp=IA-601.C2:tolerance retour=S3 titre="73 contre 71,8"
Ton équipe veut utiliser la méthode d'un article. Tu as refait sa figure 2 en une semaine. On attend ton verdict.
--- apres ---
**Un écart seul ne dit rien.** On le compare au bruit des essais, avec une tolérance écrite avant. Puis on regarde si l'affirmation de l'article tient, ce qui n'est pas la même question.
:::

:::predire ref=K02 kp=IA-601.C2:manque titre="« Jusqu'à convergence »"
La figure 2 est claire. Tu cherches comment elle a été faite.
--- apres ---
**Une phrase peut sembler précise et ne rien fixer.** Même chose pour « réglé avec soin » ou « valeurs habituelles ». Pour chaque phrase, demande-toi : quel nombre taperais-tu ?
:::

## Ce qui manque à la figure {#S2}

:::estompe ref=K04 kp=IA-601.C2:manque montrer=0 titre="Une méthode, ligne par ligne"
**L'idée** : six points à vérifier, un par un.
--- etape but="Les données" ---
Lesquelles, exactement ?
--- etape but="L'entraînement" ---
Quel nombre ne peux-tu pas taper ?
--- etape but="Le hasard et les outils" ---
Cherche ce qui est écrit.
--- etape but="La mesure" ---
Où lit-on le score ?
--- etape but="Le dessin" ---
Que représente la bande ?
:::

:::exemple ref=K03/3 kp=IA-601.C2:manque pourquoi_apres=1 titre="Trois trous, combien de versions ?"
Quatre valeurs pour le premier détail, cinq pour le deuxième, trois pour le dernier.
--- etape but="Les deux premiers" ---
$4 \times 5 = 20$.
--- etape but="Le troisième" ---
$20 \times 3 = 60$. Chaque version respecte le texte de l'article. Ton écart peut venir du choix d'une seule.
:::

:::carte ref=K05 kp=IA-601.C2:manque titre="Avant de coder"
L'éditeur est ouvert. Tu le refermes.
:::

:::carte ref=K06 kp=IA-601.C2:manque lire=def-manque titre="Quel trou compte le plus ?"
Tu ne peux poser qu'une question aux auteurs.
:::

:::classer ref=K07 kp=IA-601.C2:manque titre="Trois équipes, un article"
Elles disent toutes « on l'a refait ».
:::

:::piege ref=K08 kp=IA-601.C2:manque confiance=oui titre="« Le code est publié »"
Un lien, en bas de la première page.
--- apres ---
Edward Raff, qui a essayé de recoder 255 articles, juge le code important mais insuffisant. Que demander de plus ? **Une commande par figure**, les versions des outils, et les données.
:::

:::recap refs=P1,K03/1 kp=IA-601.C2:manque titre="Les détails absents"
:::

## Une tolérance fixée avant {#S3}

:::predire ref=K09 kp=IA-601.C2:tolerance titre="Avant, ou après ?"
Le calcul finit dans une heure. Ton carnet est ouvert.
--- apres ---
**La tolérance s'écrit avant l'essai, avec la date.** Elle vient du bruit : la variation du score quand seule change la graine, le nombre qui fixe les tirages au hasard.
:::

:::exemple ref=K10/3 kp=IA-601.C2:tolerance pourquoi_apres=1 titre="Du bruit à la tolérance"
Écart-type d'un essai : 2 points. Cinquante essais de chaque côté.
--- etape but="Une moyenne" ---
Sa variance vaut $2^2 / 50 = 0{,}08$.
--- etape but="La différence" ---
Deux bruits s'ajoutent : $0{,}08 + 0{,}08 = 0{,}16$.
--- etape but="La tolérance" ---
$2 \times \sqrt{0{,}16} = 0{,}8$ point.
:::

:::estompe ref=K11 kp=IA-601.C2:tolerance montrer=0 titre="Neuf essais contre trois"
**L'idée** : chaque camp apporte son bruit.
--- etape but="Ta moyenne" ---
On travaille avec des carrés.
--- etape but="Les deux camps" ---
Ajoute le bruit des auteurs.
--- etape but="La tolérance" ---
Reviens à des points.
--- etape but="Le verdict" ---
Compare, puis pèse tes mots.
:::

:::carte ref=K12 kp=IA-601.C2:tolerance lire=prop-tol titre="La tolérance, en code"
Trois nombres suffisent, et ils sont rarement tous dans l'article.
:::

:::estompe ref=K13 kp=IA-601.C2:tolerance montrer=0 titre="Deux scores passent"
**L'idée** : l'article affirme un gain, pas deux scores.
--- etape but="Le gain" ---
Calcule-le de chaque côté.
--- etape but="Sa tolérance" ---
Compte les moyennes qui apportent du bruit.
--- etape but="Le verdict" ---
Compare l'écart entre les gains à cette tolérance.
:::

:::carte ref=K14 kp=IA-601.C2:tolerance lire=prop-gain titre="Un contrôle très accueillant"
Le résultat est accepté. Personne n'est surpris.
:::

:::piege ref=K15 kp=IA-601.C2:tolerance confiance=oui titre="« Seulement 0,3 point »"
L'écart se voit à peine sur la figure.
--- apres ---
Faut-il tout arrêter ? **Compare l'écart au gain annoncé.** Pour un gain de 5 points, note l'écart et continue. Pour un gain de 0,4, trouve d'abord la cause.
:::

:::recap refs=P2,K10/1 kp=IA-601.C2:tolerance titre="La tolérance"
:::

## D'où vient l'écart {#S4}

:::exemple ref=K16/3 kp=IA-601.C2:ecart pourquoi_apres=1 titre="Dix points à retrouver"
La découpe en rend 4, la mesure 5.
--- etape but="Les points regagnés" ---
$4 + 5 = 9$.
--- etape but="La part expliquée" ---
$9 / 10 = 90\,\%$. Le dernier point est peut-être du bruit : compare-le à ta tolérance avant de chercher plus loin.
:::

:::carte ref=K19 kp=IA-601.C2:ecart titre="Une courbe, deux lectures"
Le même programme, le même jour.
:::

:::carte ref=K17 kp=IA-601.C2:ecart titre="Neuf points trop bas"
Il est tard, et la liste des causes possibles est longue.
:::

:::manipuler ref=K18 kp=IA-601.C2:ecart modele=fonction famille=exponentielle u0=80 taux=-0.5 x=0 x_min=0 x_max=8 x_pas=1 y_min=0 y_max=80 niveau=5 nom_x="étapes" nom_y="suspects" sans=formule masquer=antecedent titre="Couper en deux"
Ajoute des étapes. Où la courbe atteint-elle le niveau demandé ?
--- apres ---
**Tester un groupe apprend plus que tester un suspect.** On remplace la moitié de ton programme par la leur, et on regarde si l'écart disparaît. La règle peut échouer avec deux coupables, ou quand le bruit cache l'écart : une mauvaise moitié écartée ne revient pas.
:::

:::carte ref=K20 kp=IA-601.C2:ecart titre="Combien d'étapes, au pire ?"
Tu veux annoncer une durée avant de commencer.
:::

:::piege ref=K21 kp=IA-601.C2:ecart confiance=oui titre="« Exactement leur chiffre »"
Même la décimale est la bonne.
--- apres ---
Des doublons dans le test ajoutent 2 points, un entraînement trop court en retire 2. Comment le voir ? **Compare plusieurs nombres** : la courbe entière, la méthode simple, le nombre d'exemples.
:::

:::recap refs=P3,K16/1 kp=IA-601.C2:ecart titre="La recherche de l'écart"
:::

## Compter et dire {#S5}

:::exemple ref=K22/3 kp=IA-601.C2:bilan pourquoi_apres=1 titre="Encore combien ?"
Seize affirmations, cinq déjà confirmées, un seuil de 75 %.
--- etape but="Le total demandé" ---
$0{,}75 \times 16 = 12$.
--- etape but="Ce qui reste" ---
$12 - 5 = 7$. Ce seuil est celui de Raff. Un autre se défend aussi, s'il est écrit avant les essais.
:::

:::estompe ref=K23 kp=IA-601.C2:bilan montrer=0 titre="Dix articles, deux règles"
**L'idée** : garder les essais, changer la règle.
--- etape but="Le seuil de Raff" ---
Compte ceux qui passent.
--- etape but="Le seuil le plus dur" ---
Recommence avec la même liste.
--- etape but="La vraie étude" ---
Que devient un taux quand la règle durcit ?
:::

:::carte ref=K24 kp=IA-601.C2:bilan lire=prop-seuil titre="Le taux, en code"
Une liste, un seuil, un pourcentage.
:::

:::carte ref=K25 kp=IA-601.C2:bilan titre="Un bilan, plusieurs taux"
Les mêmes cent études, et des titres de journaux différents.
:::

:::piege ref=K26 kp=IA-601.C2:bilan confiance=oui titre="« 36 % sont faux »"
La division est juste. La phrase, elle, est à examiner.
--- apres ---
Quelle phrase écrirais-tu à la place ? **« 93 articles sur 255 n'ont pas été refaits à partir du texte, par ce chercheur, avec ce seuil. »** Chaque morceau compte.
:::

:::recap refs=P4,K22/1 kp=IA-601.C2:bilan titre="Le bilan"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-601.C2:manque titre="« Testez toutes les versions »"
Elle attend un ordre de grandeur, sans calculatrice.
--- apres ---
Propose un premier tri : **« Un détail à la fois : 11 essais au lieu de 243. »** Puis sa limite : il ne voit pas deux détails qui n'agissent qu'ensemble, et un seul essai se confond avec le bruit. On répète donc avec plusieurs graines, puis on croise les détails suspects.
:::

:::predire ref=K28 kp=IA-601.C2:tolerance titre="« Alors, refait ou pas ? »"
Il veut un oui ou un non.
--- apres ---
En deux phrases : **« L'écart est plus petit que le bruit attendu. Mais avec un essai chacun, je ne verrais pas un vrai écart de 3 points. »**
:::

:::carte ref=K29 kp=IA-601.C2:ecart titre="« La vingtième tombe pile »"
Le recruteur sourit en posant la question.
:::

:::carte ref=K30 kp=IA-601.C2:bilan titre="« Imposons une liste »"
Le comité d'une conférence cherche une règle simple.
:::

:::recap refs=K10/2,K16/2 kp=IA-601.C2:tolerance titre="Avant de partir"
:::
