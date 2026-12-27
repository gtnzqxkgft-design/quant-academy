## Une information réduit l'univers {#S1}

:::mission ref=K01 kp=PROB-101.C4:taux-de-base retour=S5 titre="L'alerte krach a sonné. Tu vends ?"
Ton modèle vient de sonner. Tout le monde te regarde. Choisis une réponse et indique ta confiance : tu la calculeras en deux lignes à la fin du chapitre.
--- apres ---
Sur $1\,000$ jours : $10$ krachs, dont $9$ signalés, et $990$ jours calmes, dont $89$ fausses alertes. Une alerte sur onze est vraie : $\dfrac{9}{98} \approx 9$ %. Le modèle n'est pas mauvais, il multiplie la probabilité par neuf. L'événement est rare, voilà tout.
:::

:::predire ref=K02 kp=PROB-101.C4:sachant confiance=oui titre="Les dés sont jetés, l'information arrive"
Les dés ne bougent plus. Seule ton information change.
--- apres ---
Six couples restent possibles sur trente-six, et deux sont des doubles : $\dfrac13$ au lieu de $\dfrac16$. Une information enlève des issues. On recompte parmi celles qui restent.
:::

:::carte ref=K03 kp=PROB-101.C4:sachant lire=def-conditionnelle titre="Changer de total"
$P(A \mid B)$ se lit « probabilité de $A$ **sachant** $B$ ». On ne garde que les cas où $B$ est réalisé, et on compte $A$ parmi eux :
$$P(A \mid B) = \dfrac{P(A \cap B)}{P(B)}.$$
Avec un tableau d'effectifs, c'est une ligne ou une colonne qui devient le nouveau total.
:::

:::exemple ref=K04 kp=PROB-101.C4:sachant pourquoi_apres=1 titre="Ton action suit-elle l'indice ?"
L'indice monte $60$ % des jours. L'indice et ton action montent ensemble $45$ % des jours. L'indice monte aujourd'hui : quelle est la probabilité que ton action monte aussi ?
--- etape but="Écrire ce qu'on sait" ---
$P(\text{indice}) = 0{,}6$ et $P(\text{indice} \cap \text{action}) = 0{,}45$. On cherche $P(\text{action} \mid \text{indice})$.
--- etape but="Diviser par ce qui est connu" ---
$\dfrac{0{,}45}{0{,}6} = 0{,}75$.
--- etape but="Contrôler" ---
$0{,}75$ est plus grand que $0{,}45$ : on compte les mêmes jours, dans un total plus petit.
:::

:::estompe ref=K05 kp=PROB-101.C4:sachant montrer=1 titre="Deux questions, un seul numérateur"
Le même croisement, lu dans les deux sens. Attention au total.
--- etape but="Écrire ce qu'on sait" ---
$P(\text{variable}) = 0{,}2$ ; $P(\text{retard}) = 0{,}1$ ; $P(\text{variable} \cap \text{retard}) = 0{,}06$.
--- etape but="Sachant qu'il est à taux variable" ---
$\dfrac{0{,}06}{0{,}2} = 0{,}3$.
--- etape but="Sachant qu'il est en retard" ---
$\dfrac{0{,}06}{0{,}1} = 0{,}6$.
:::

:::piege ref=K06 kp=PROB-101.C4:sachant confiance=oui titre="Se lever tôt pour réussir"
--- apres ---
$P(A \mid B)$ et $P(B \mid A)$ sont deux nombres différents. Les confondre est l'erreur la plus fréquente du chapitre, et celle des gros titres.
:::

:::python kp=PROB-101.C4:sachant titre="« Sachant », c'est un if"
```python
signal = [1, 0, 1, 1, 0, 1, 1]
hausse = [1, 1, 0, 1, 0, 1, 0]
n = 0
k = 0
for i in range(7):
    if signal[i] == 1:
        n = n + 1
        k = k + hausse[i]
print(k, n, k / n)
```
```sortie
3 5 0.6
```
--- apres ---
Le `if` réduit l'univers : seuls comptent les `n` $= 5$ jours avec signal, et le cours a monté `k` $= 3$ fois. C'est $P(\text{hausse} \mid \text{signal})$, mesurée sur des données.
:::

:::carte ref=K07 kp=PROB-101.C4:sachant titre="À toi, avec la formule"
Pas de tableau cette fois : trois probabilités, dont une ne sert à rien.
:::

:::recap refs=K03,P1 titre="Sans regarder"
:::

## L'arbre : multiplier puis additionner {#S2}

:::predire ref=K08 kp=PROB-101.C4:arbre titre="Deux filtres de suite"
Le second filtre ne voit que ce que le premier a laissé passer.
--- apres ---
On prend la moitié de $80$ %. Deux étapes qui se suivent se **multiplient**, parce que la seconde porte sur ce qui reste.
:::

:::carte ref=K09 kp=PROB-101.C4:arbre figure=arbre lire=prop-chemin titre="Un chemin est un produit"
Chaque branche porte une probabilité **sachant** le chemin déjà fait. Depuis un même point, les branches totalisent $1$. Le long d'un chemin, on multiplie :
$$P(A \cap B) = P(B) \times P(A \mid B).$$
:::

:::estompe ref=K11 kp=PROB-101.C4:totales montrer=1 titre="Pourquoi on additionne les chemins"
L'idée d'abord : couper $A$ en deux morceaux faciles à calculer. À toi de justifier les deux étapes.
--- etape but="Couper en deux" ---
Quand $A$ se réalise, c'est soit avec $B$, soit sans $B$. Il n'y a pas d'autre cas.
--- etape but="Additionner les morceaux" ---
$P(A) = P(A \cap B) + P(A \cap \overline{B})$ : les morceaux ne se recouvrent pas.
--- etape but="Remplacer chaque morceau par un chemin" ---
$P(A) = P(B)\,P(A \mid B) + P(\overline{B})\,P(A \mid \overline{B})$. C'est la **formule des probabilités totales**.
:::

:::predire ref=K12 kp=PROB-101.C4:totales confiance=oui titre="Où tombe le mélange ?"
Une estimation avant le calcul : elle t'évitera une erreur sur deux.
--- apres ---
$58$ %. Une probabilité totale est un mélange : elle reste entre les deux taux, tirée vers le cas le plus fréquent.
:::

:::estompe ref=K13 kp=PROB-101.C4:totales montrer=1 parties=b,c titre="Le jour des résultats"
Deux chemins mènent à une hausse. Le premier est fait.
--- etape but="Bons résultats, puis hausse" ---
$0{,}6 \times 0{,}7 = 0{,}42$.
--- etape but="Résultats décevants, puis hausse" ---
$0{,}4 \times 0{,}2 = 0{,}08$.
--- etape but="Additionner" ---
$0{,}42 + 0{,}08 = 0{,}5$.
:::

:::manipuler modele=fonction famille=affine ref=K10 kp=PROB-101.C4:totales titre="Combien de jours dangereux ?" m=0.7 p=-0.14 x=0 x_min=0 x_max=1 x_pas=0.05 y_min=-0.2 y_max=0.6 nom_x="jours dangereux" nom_y="écart" masquer=racines
En abscisse, une part supposée de jours dangereux. En ordonnée, l'écart entre les alertes qu'elle donnerait et les $24$ % observés. Cherche la part qui annule l'écart.
--- apres ---
Sans aucun jour dangereux, il sonnerait encore $10$ % du temps : ce sont les fausses alertes. Régler un modèle pour qu'il redonne ce qu'on observe s'appelle le **calibrer** : un quant le fait chaque jour avec les prix du marché.
:::

:::piege ref=K14 kp=PROB-101.C4:totales confiance=oui titre="Meilleure partout, moins bonne au total ?"
--- apres ---
Avant de comparer deux taux globaux, regarde la composition de chaque groupe. Un taux global mélange la performance et le choix des cas.
:::

:::carte ref=K15 kp=PROB-101.C4:arbre titre="À toi : exactement une hausse"
Dessine l'arbre, garde les bons chemins, additionne.
:::

:::pont ref=K16 kp=PROB-101.C4:totales domaine=finance titre="Ce que cache une moyenne de 5 %"
Un prêteur ne se contente pas du taux de défaut moyen. Il veut savoir ce qui se passe quand tout va mal.
--- apres ---
$23$ % en récession contre $3$ % sinon. Le taux moyen de $5$ % ne se produit presque jamais. Regarder un portefeuille dans le pire scénario s'appelle un **test de résistance**.
:::

:::recap refs=K09,P2 titre="Sans regarder"
:::

## Remonter l'arbre {#S3}

:::predire ref=K17 kp=PROB-101.C4:taux-de-base confiance=oui titre="Un test fiable, un résultat positif"
Exemple fictif. L'arbre se lit d'habitude de la cause vers le résultat. Ici tu connais le résultat et tu cherches la cause.
--- apres ---
Un test qui se trompe rarement, appliqué à presque tout le monde, produit beaucoup d'erreurs. La carte suivante les compte.
:::

:::exemple ref=K18 kp=PROB-101.C4:taux-de-base figure=mille-cas pourquoi_apres=1 titre="Compter sur 1 000 personnes"
Maladie : $2$ % des gens. Test positif chez $95$ % des malades et chez $5$ % des autres. Un test est positif : quelle est la probabilité d'être malade ?
--- etape but="Le petit groupe" ---
$20$ malades sur $1\,000$, dont $95$ % ont un test positif : $19$.
--- etape but="Le grand groupe" ---
$980$ personnes en bonne santé, dont $5$ % ont un test positif : $49$.
--- etape but="Ne garder que les tests positifs" ---
$\dfrac{19}{19 + 49} = \dfrac{19}{68} \approx 28$ %.
:::

:::estompe ref=K19 kp=PROB-101.C4:taux-de-base montrer=1 parties=b,c titre="Régler un signal de marché"
La même méthode, à l'envers : tu fixes la qualité voulue, et tu cherches le réglage.
--- etape but="Les signaux justes" ---
$1\,000 \times 0{,}05 = 50$ anomalies, dont $90$ % signalées : $45$ signaux justes.
--- etape but="Les fausses alertes permises" ---
Au moins trois justes pour une fausse : $45 \div 3 = 15$.
--- etape but="Le réglage" ---
$15$ sur $950$ séances normales : $\dfrac{15}{950} \approx 1{,}6$ %.
:::

:::exemple ref=K20 kp=PROB-101.C4:bayes pourquoi_apres=1 titre="La même idée, en une formule"
L'idée : un chemin de l'arbre est le même, qu'on le lise en partant de $B$ ou de $A$. On écrit les deux lectures et on les égale.
--- etape but="Lire en partant de B" ---
$P(A \cap B) = P(B) \times P(A \mid B)$.
--- etape but="Lire en partant de A, puis égaler" ---
$P(A)\,P(B \mid A) = P(B)\,P(A \mid B)$.
--- etape but="Isoler" ---
$P(B \mid A) = \dfrac{P(B)\,P(A \mid B)}{P(A)}$. C'est la **formule de Bayes** : le chemin voulu, divisé par la somme de tous les chemins qui mènent à $A$.
:::

:::carte ref=K21 kp=PROB-101.C4:bayes lire=prop-bayes titre="À toi : qui a fait l'erreur ?"
Le chemin voulu en haut, tous les chemins possibles en bas. Une estimation d'abord : l'équipe A est-elle plus ou moins suspecte que sa part du travail ?
:::

:::piege ref=K22 kp=PROB-101.C4:taux-de-base confiance=oui titre="Un détecteur fiable à 99 %"
--- apres ---
Un ordre de grandeur suffit : si l'événement est cent fois plus rare que l'erreur du détecteur, une alerte sur cent environ est vraie. Le même appareil devient utile dans un groupe où la fraude est fréquente.
:::

:::python kp=PROB-101.C4:bayes titre="Quand faut-il croire l'alerte ?"
```python
# 80 % vus, 10 % à tort
for p in [0.01, 0.1, 0.5]:
    vrai = p * 0.8
    faux = (1 - p) * 0.1
    print(p, vrai > faux)
```
```sortie
0.01 False
0.1 False
0.5 True
```
--- apres ---
Le détecteur est le même sur les trois lignes. Seule la fréquence de départ change : à $0{,}1$, on compare $0{,}08$ à $0{,}09$, et les fausses alertes gagnent encore de peu.
:::

:::exemple ref=K23 kp=PROB-101.C4:bayes pourquoi_apres=2 titre="Deux signaux de suite, de tête"
Une forte hausse a $1$ chance contre $4$. Un signal est $3$ fois plus fréquent quand elle arrive. Il apparaît, puis un second. Hausse ou non, l'un ne change pas les chances de l'autre.
--- etape but="Écrire le rapport de départ" ---
$1$ contre $4$ : une chance sur cinq, soit $20$ %.
--- etape but="Premier signal" ---
Le chemin « hausse » est multiplié par $3$ de plus que l'autre : $3$ contre $4$, soit $\dfrac37 \approx 43$ %.
--- etape but="Second signal" ---
Encore $3$ fois : $9$ contre $4$, soit $\dfrac{9}{13} \approx 69$ %.
:::

:::pont ref=K24 kp=PROB-101.C4:bayes domaine=ia titre="Le filtre qui apprend mot après mot"
Un filtre de courrier met à jour son avis à chaque mot, exactement comme toi avec les signaux.
--- apres ---
Il suppose que, dans chaque sorte de courrier, les mots viennent sans lien entre eux. C'est faux, « compte » et « bancaire » vont souvent ensemble, mais l'erreur est souvent supportable. On parle de **classification naïve bayésienne**.
:::

:::recap refs=K21,P3 titre="Sans regarder"
:::

## Sans lien, vraiment ? {#S4}

:::predire ref=K25 kp=PROB-101.C4:independance confiance=oui titre="Après une hausse, une hausse ?"
$1\,761$ séances de bourse, dont la crise de 2008.
--- apres ---
$52{,}65$ % après une hausse, $57{,}21$ % après une séance sans hausse. Des fréquences passées, pas une prévision. Savoir ce qui s'est passé la veille ne change presque rien : c'est l'idée d'**indépendance**.
:::

:::carte ref=K26 kp=PROB-101.C4:independance lire=def-independance titre="Quand savoir ne change rien"
$A$ et $B$ sont **indépendants** si $P(A \mid B) = P(A)$. Il revient au même d'écrire :
$$P(A \cap B) = P(A) \times P(B).$$
C'est un **test**, pas une impression : on calcule les deux membres et on compare.
:::

:::classer ref=K27 kp=PROB-101.C4:independance titre="Liés ou indépendants ?"
L'intuition règle les deux premiers cas. Pour les deux autres, calcule.
--- apres ---
Deux événements tirés du même dé peuvent être indépendants, ou non. Seul le calcul le dit.
:::

:::piege ref=K28 kp=PROB-101.C4:independance confiance=oui titre="Jamais ensemble, donc sans lien ?"
--- apres ---
**Incompatibles** : jamais ensemble, on additionne. **Indépendants** : sans influence, on multiplie. Deux mots, deux règles.
:::

:::pont ref=K29 kp=PROB-101.C4:independance domaine=finance titre="Les tempêtes arrivent en groupe"
Le sens d'une séance ne dit presque rien du sens de la suivante. Et sa taille ?
--- apres ---
Deux fois et demie plus souvent, presque. La **direction** se prévoit mal, l'**agitation** se regroupe. Les modèles de risque en tiennent compte. Ces fréquences décrivent 2007 à 2013, elles ne promettent rien pour demain.
:::

:::pont ref=K30 kp=PROB-101.C4:independance domaine=finance titre="Deux prêts, une même tempête"
Chaque prêt, pris seul, a $5$ % de risque. Et les deux à la fois ?
--- apres ---
$0{,}61$ % au lieu de $0{,}25$ % : plus du double. Les prêts ne se parlent pas, mais ils vivent la même récession. **Une cause commune lie des événements qui ne s'influencent pas.**
:::

:::carte ref=K31 kp=PROB-101.C4:independance titre="À toi : trois contrôles en série"
L'indépendance est donnée ici. Dans la vraie vie, demande-toi toujours si les trois contrôles n'ont pas le même angle mort.
:::

:::piege ref=K32 kp=PROB-101.C4:independance confiance=oui titre="Après cinq piles"
--- apres ---
Face n'est jamais « en retard ». Une série étonnante ne change pas la pièce ; elle peut seulement te faire douter que la pièce soit équilibrée. Tu calculeras ce doute dans la dernière section.
:::

:::recap refs=K26,P4 titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::manipuler modele=frequence famille=urne ref=K33 kp=PROB-101.C4:sachant titre="Changer de porte ?" confiance=oui boules=3 gagnantes=2 nom_a=gagné nom_b=perdu graine=36 n=0 n_min=0 n_max=900 n_pas=30 masquer=probabilite experience="trois portes, tu changes"
Chaque tirage rejoue une partie entière, avec un joueur qui **change toujours** de porte. Lance, observe, puis explique le nombre que tu vois approcher.
--- apres ---
Changer gagne quand ton premier choix était mauvais : deux fois sur trois. Une information vient toujours de quelqu'un qui l'a choisie. Demande-toi comment.
:::

:::carte ref=K34 kp=PROB-101.C4:sachant titre="À toi : deux enfants, deux informations"
Une question classique, où deux phrases presque identiques donnent deux réponses.
--- apres ---
« L'un au moins » laisse trois familles possibles, « l'aîné » n'en laisse que deux. La façon dont tu as appris quelque chose compte autant que ce que tu as appris.
:::

:::carte ref=K35 kp=PROB-101.C4:sachant confiance=oui titre="À toi : trois cartes, une face rouge"
Prends dix secondes pour décider ce que tu comptes.
--- apres ---
Le réflexe : compter des **faces**, pas des cartes. Trois faces rouges peuvent être visibles, deux sont sur la carte entièrement rouge. Avant de diviser, demande-toi toujours quelles issues sont vraiment équiprobables.
:::

:::carte ref=K36 kp=PROB-101.C4:totales titre="À toi : le premier pile gagne"
La partie peut durer longtemps. Cherche ce qui se répète au lieu d'additionner sans fin.
--- apres ---
L'astuce tient en une ligne : après un échec, la partie recommence, rôles échangés. Donc $p = \dfrac12 + \dfrac12(1 - p)$. Une équation remplace une somme sans fin.
:::

:::carte ref=K37 kp=PROB-101.C4:bayes titre="À toi : deux alertes au lieu d'une"
Un événement rare, un détecteur moyen, mais deux fois.
--- apres ---
En rapports : $1$ contre $49$, puis $8$ contre $49$, puis $64$ contre $49$. Une seule alerte ne prouve rien sur un événement rare ; deux alertes dont les erreurs sont sans lien changent tout. Les alertes, elles, sont liées : elles réagissent à la même panne.
:::

:::carte ref=K38 kp=PROB-101.C4:bayes titre="À toi : combien de piles pour douter ?"
Raisonne en rapports, de tête.
--- apres ---
De tête : $1$ contre $99$, et chaque pile double le rapport. Plus une explication est rare au départ, plus il faut de preuves pour y croire. C'est vrai d'une pièce truquée comme d'un gérant au palmarès étonnant.
:::
