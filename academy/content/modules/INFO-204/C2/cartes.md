## Vingt amis et une pièce {#S1}

:::mission ref=K01 kp=INFO-204.C2:conclure retour=S5 titre="Vingt amis et une pièce"
L'un d'eux arrive au dîner avec une montre neuve.
--- apres ---
**Un seuil de 5 % laisse passer un essai sans valeur sur vingt.** On compte donc tous les essais, on durcit le seuil, et l'on garde des données neuves pour la fin.
:::

:::predire ref=K02 kp=INFO-204.C2:deux titre="Les mêmes dix jours"
Lundi, tout baisse. Mardi, tout remonte.
--- apres ---
**Des paires, donc une différence par paire.** Ce que les deux séries vivent ensemble disparaît, et l'écart entre elles devient visible.
:::

## Une moyenne, ou du hasard ? {#S2}

:::exemple ref=K03/3 kp=INFO-204.C2:moyenne pourquoi_apres=1 titre="La moyenne, en erreurs types"
225 jours, 0,3 % en moyenne, 1,5 % d'écart type.
--- etape but="L'erreur type" ---
$1{,}5 / \sqrt{225} = 1{,}5 / 15 = 0{,}1$ %.
--- etape but="La statistique" ---
$0{,}3 / 0{,}1 = 3$. La moyenne est à trois erreurs types de zéro. `ttest_1samp(x, 0)` fait ce calcul, puis cherche la p-valeur dans la loi de Student.
:::

:::carte ref=K04 kp=INFO-204.C2:moyenne lire=def-pvaleur titre="pvalue=0.03"
Le nombre le plus mal lu de toutes les statistiques.
:::

:::carte ref=K06 kp=INFO-204.C2:moyenne titre="Trois nombres sages"
Un de trop, un de moins, et un au milieu.
:::

:::carte ref=K05 kp=INFO-204.C2:moyenne titre="Gagner, en code"
La machine ne sait pas que tu espères une hausse.
:::

:::carte ref=K07 kp=INFO-204.C2:moyenne titre="Combien de jours ?"
Une petite avance se cache longtemps dans le bruit.
:::

:::piege ref=K08 kp=INFO-204.C2:moyenne confiance=oui titre="« Donc c'est nul »"
La p-valeur est grande. La phrase suivante arrive trop vite.
--- apres ---
Comment distinguer « rien » de « pas assez de données » ? **Regarde l'intervalle de confiance.** S'il va de −0,3 à +0,5 %, tu ne sais presque rien : `r.confidence_interval()` le donne.
:::

:::recap refs=P1,K03/1 kp=INFO-204.C2:moyenne titre="Une moyenne"
:::

## Comparer deux séries {#S3}

:::exemple ref=K09/3 kp=INFO-204.C2:deux pourquoi_apres=1 titre="Les variances s'ajoutent"
Écarts types de 5 % et 12 %, cent jours chacun.
--- etape but="Les variances" ---
$25 + 144 = 169$.
--- etape but="La racine" ---
$\sqrt{169 / 100} = 1{,}3$ %. Ajouter les écarts types donnerait 1,7 % : trop, car les deux hasards se compensent parfois.
:::

:::classer ref=K10 kp=INFO-204.C2:deux titre="Quel test ?"
Trois questions, trois fonctions.
:::

:::carte ref=K13 kp=INFO-204.C2:deux titre="L'écart et son bruit"
Toutes les statistiques t se lisent de la même façon.
:::

:::carte ref=K12 kp=INFO-204.C2:deux titre="Vrai, ou faux ?"
Les mêmes nombres, deux tests, deux réponses.
:::

:::estompe ref=K11 kp=INFO-204.C2:deux montrer=2 titre="Des paires, en code"
**L'idée** : deux séries reliées jour par jour n'en font plus qu'une.
--- etape but="La différence" ---
Un écart par jour.
--- etape but="Le test" ---
Sa moyenne est-elle nulle ?
--- etape but="Le résultat" ---
La p-valeur, arrondie.
:::

:::piege ref=K14 kp=INFO-204.C2:deux confiance=oui titre="« Pas grave »"
Une année calme, et trois semaines de tempête.
--- apres ---
Pourquoi SciPy ne le fait-il pas tout seul ? **Par histoire** : le test d'origine supposait des écarts types égaux. La valeur par défaut d'une fonction n'est pas un conseil.
:::

:::recap refs=P2,K09/1 kp=INFO-204.C2:deux titre="Deux séries"
:::

## Est-ce une loi normale ? {#S4}

:::classer ref=K17 kp=INFO-204.C2:forme titre="La forme, en deux nombres"
Le côté, puis les bords.
:::

:::exemple ref=K15/3 kp=INFO-204.C2:forme pourquoi_apres=1 titre="Jarque-Bera, à la main"
600 jours, aucune asymétrie, un aplatissement de 2.
--- etape but="La parenthèse" ---
$0 + 4 / 4 = 1$.
--- etape but="Le nombre de jours" ---
$600 / 6 = 100$, donc 100 en tout. Très loin de 5,99 : la loi normale est rejetée. Une asymétrie nulle ne suffit pas.
:::

:::carte ref=K16 kp=INFO-204.C2:forme titre="pvalue=0.001"
Attention à ce que l'on suppose au départ.
:::

:::carte ref=K18 kp=INFO-204.C2:forme titre="Continuer, ou non"
Un seul test, avant tout le reste.
:::

:::carte ref=K20 kp=INFO-204.C2:forme titre="D'où vient 5,99 ?"
Un nombre appris par cœur dans tous les cours.
:::

:::carte ref=K19 kp=INFO-204.C2:forme titre="Dix fois plus de jours"
La même forme, vue de plus près.
:::

:::piege ref=K21 kp=INFO-204.C2:forme confiance=oui titre="« Douze suffisent »"
Une année, douze points sur un graphique.
--- apres ---
Alors, combien de données ? **Assez pour voir des extrêmes.** La loi du khi-deux, sur laquelle ce test s'appuie, n'est elle-même exacte que pour de grands échantillons.
:::

:::recap refs=P3,K15/1 kp=INFO-204.C2:forme titre="La forme"
:::

## Combien d'essais ? {#S5}

:::exemple ref=K22/3 kp=INFO-204.C2:conclure pourquoi_apres=1 titre="Trois cents idées"
Aucune n'a de valeur. Le seuil est à 1 %.
--- etape but="La part" ---
1 % des essais passent par hasard.
--- etape but="Le nombre" ---
$300 \times 0{,}01 = 3$. Un seuil plus sévère ne suffit pas, si l'on essaie davantage pour compenser.
:::

:::manipuler modele=fonction famille=affine ref=K24 kp=INFO-204.C2:conclure titre="Essayer encore" m=0.05 p=0 x=20 x_min=0 x_max=100 x_pas=5 y_min=0 y_max=5 nom_x="essais" nom_y="faux succès" niveau=3 sans=formule,racines masquer=antecedent
Ajoute des essais. Quand attends-tu trois faux succès ?
--- apres ---
**Une machine fait mille essais pendant ton café.** C'est pourquoi un chercheur note chaque essai, y compris ceux qui n'ont rien donné.
:::

:::carte ref=K23 kp=INFO-204.C2:conclure titre="Au moins un"
Le contraire est plus facile à calculer.
:::

:::carte ref=K25 kp=INFO-204.C2:conclure titre="Un seuil qui se partage"
Quatre idées, un seul budget d'erreur.
:::

:::estompe ref=K26 kp=INFO-204.C2:conclure montrer=0 titre="Vrai, mais petit"
**L'idée** : on sépare « est-ce réel ? » de « est-ce assez ? ».
--- etape but="Le gain net" ---
Ce qui entre, moins ce qui sort.
--- etape but="L'année" ---
250 jours de bourse.
--- etape but="La décision" ---
Que faire d'un effet réel et minuscule ?
:::

:::piege ref=K27 kp=INFO-204.C2:conclure confiance=oui titre="« Le meilleur de 40 »"
Trente-neuf fichiers à la corbeille, et un sourire.
--- apres ---
Combien de faux succès à 0,03, sur 40 essais ? $40 \times 0{,}03 = 1{,}2$. **Son résultat est exactement ce que donne le hasard.**
:::

:::recap refs=P4,K22/1 kp=INFO-204.C2:conclure titre="Conclure"
:::

## Comme un quant {#S6}

:::predire ref=K28 kp=INFO-204.C2:moyenne titre="« En une phrase »"
Il a posé la question à tous les candidats de la semaine.
--- apres ---
Entraîne-toi à commencer par **« si »**. Une explication de la p-valeur qui ne commence pas par une supposition est presque toujours fausse.
:::

:::predire ref=K29 kp=INFO-204.C2:deux titre="« Comment le testez-vous ? »"
Deux courbes au tableau, la tienne un peu plus haut.
--- apres ---
Ajoute une réserve : les jours se ressemblent parfois d'un jour à l'autre, et le test les croit **indépendants**. Il est alors trop optimiste.
:::

:::carte ref=K31 kp=INFO-204.C2:forme titre="« Normaux, vraiment ? »"
Il connaît la réponse. Il veut entendre comment tu l'as trouvée.
:::

:::carte ref=K30 kp=INFO-204.C2:conclure titre="« t = 2,5 »"
Cette fois, c'est toi qui poses la question.
:::

:::recap refs=K09/2,K13/2 kp=INFO-204.C2:deux titre="Avant de partir"
:::
