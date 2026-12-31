## Vingt articles, deux heures {#S1}

:::presentation
Un article se lit en plusieurs passes. La première te dit s'il faut continuer. Les suivantes relient chaque affirmation à sa preuve, puis refont le raisonnement. Tu fais les trois sur un article inventé, et tu écris ce qu'il ne montre pas.
:::

:::objectifs
- Trouver la question, la réponse et la preuve en dix minutes.
- Calculer quand un tri fait gagner du temps.
- Traduire un pourcentage de résumé en nombre d'exemples.
- Refaire un calcul d'article, et trouver son hypothèse cachée.
- Écrire ce que l'article ne montre pas.
:::

## Dix minutes d'abord {#S2}

:::definition id=def-passes titre="Les trois passes"
Le **survol** lit le titre, le résumé, l'introduction, les intertitres et la conclusion, en cinq à dix minutes. La **lecture attentive** s'arrête sur le texte, les figures et les tableaux ; elle peut prendre une heure. La **reconstruction** refait le raisonnement à partir des mêmes hypothèses.
:::

:::methode titre="Le bilan du survol"
Écris quatre lignes, sans recopier le résumé.

1. La question : que cherchent les auteurs ?
2. La réponse : que disent-ils avoir trouvé ?
3. La preuve : quel tableau ou quelle figure la porte ?
4. L'inconnu : que ne sais-tu pas encore ?
:::

:::propriete id=prop-tri titre="Quand le tri fait gagner du temps"
Un survol dure $s$ minutes, une lecture complète $t$ minutes de plus. On garde une part $p$ des articles. Le tri est plus court que la lecture directe de tous les articles si, et seulement si, $p < 1 - \frac{s}{t}$.
:::

:::demonstration de=prop-tri
Avec $n$ articles, le tri coûte $ns + pnt$ minutes. Tout lire directement coûte $nt$ minutes. Le tri est plus court si $ns + pnt < nt$. On divise par $n$, qui est positif : $s + pt < t$. On retire $s$, puis on divise par $t$, positif lui aussi : $p < 1 - \frac{s}{t}$.
:::

Avec un survol de 10 minutes et une lecture de 50, la limite est de 80 %. Si la pile vient d'un collègue qui l'a déjà bien triée, tu garderas peut-être neuf articles sur dix. Le survol coûte alors plus qu'il ne rapporte : 55 minutes par article, contre 50.

Ce calcul suppose que le survol n'abrège pas la lecture qui suit. S'il t'aide à lire plus vite, la limite monte.

:::point id=P1 type=nombre reponse="7" unite="h"
Tu survoles 30 articles, 6 minutes chacun. Tu en gardes 4, que tu lis 60 minutes chacun. Combien d'heures en tout ?
:::

## Question, réponse, preuve {#S3}

:::definition id=def-preuve titre="Affirmation et preuve"
Une **affirmation** est une phrase que des mesures pourraient contredire. Sa **preuve** est la mesure, ou le raisonnement, qui la soutient. Une preuve convient si elle porte sur les mêmes choses que l'affirmation : mêmes méthodes, même tâche, mêmes conditions.
:::

:::definition id=def-article titre="Un article inventé, à survoler"
**Titre.** Deux lecteurs à la suite : classer des messages à moindre coût.

**Résumé.** Classer les messages des clients avec un grand modèle coûte cher. Nous cherchons si un petit modèle peut faire une partie du travail. Le petit modèle lit tout, garde les messages dont il est sûr, et transmet les autres au grand. Cette chaîne est aussi exacte que le grand modèle seul, pour plus de trois fois moins cher. Elle convient à tous les textes d'une entreprise.

**Introduction.** Une entreprise reçoit chaque jour des milliers de messages : réclamations, factures, questions. Un grand modèle les classe bien, mais chacune de ses lectures coûte dix fois celle d'un petit modèle. Peut-on garder son exactitude sans payer ce prix ? Beaucoup de messages sont faciles, et un petit modèle devrait y suffire. Nous mesurons l'exactitude et le coût de la chaîne dans le tableau 1. La partie 3 explique par un calcul pourquoi l'exactitude est conservée.

**Intertitres.**

- 1. Travaux voisins
- 2. La chaîne : garder ou transmettre
- 3. Pourquoi l'exactitude est conservée
- 4. Résultats sur les messages (tableau 1)
- 5. Coût sur les documents longs (tableau 2)
- 6. Limites

**Conclusion.** Une chaîne de deux modèles garde l'exactitude du grand et divise le coût par plus de trois. Nous la recommandons pour tous les textes d'une entreprise.
:::

:::exemple titre="Ton bilan de « Deux lecteurs à la suite »"
Survole l'article ci-dessus en dix minutes. Écris les quatre lignes du bilan avant de lire la suite.

--- solution ---

Un bilan possible :

1. La question : peut-on garder l'exactitude du grand modèle en payant moins ?
2. La réponse des auteurs : oui, avec une chaîne qui transmet au grand les seuls messages douteux.
3. La preuve annoncée : le tableau 1, et le calcul de la partie 3.
4. L'inconnu : l'écart mesuré entre les deux exactitudes, le nombre de messages du test, et ce que devient l'exactitude sur les documents longs.

Vérifie le tien. Ta question finit-elle par un point d'interrogation ? Ta réponse dit-elle qui l'affirme ? Ta preuve nomme-t-elle un endroit précis ? Ton inconnu peut-il se chercher dans la suite de l'article ?
:::

:::definition id=def-tableaux titre="La suite de l'article inventé"
Un coût de 1 est le prix d'une lecture du même texte par le petit modèle.

**Tableau 1.** 1 500 messages courts, en français.

- Petit modèle seul : exactitude 90 %, coût 1 par message.
- Grand modèle seul : exactitude 95 %, coût 10 par message.
- Chaîne : exactitude 94 %, coût 3 par message, 20 % des messages transmis.

**Tableau 2.** 200 documents longs, en français. L'exactitude n'est pas mesurée.

- Grand modèle seul : coût 10 par document.
- Chaîne : coût 8 par document, 70 % des documents transmis.

**Partie 3.** « Le petit modèle garde 80 % des messages, et en classe 96 % correctement. Le grand, exact à 95 %, reçoit les autres. L'exactitude attendue est donc $0{,}8 \times 96 + 0{,}2 \times 95 = 95{,}8\,\%$. »

**Limites.** « Nous n'avons essayé qu'un seul petit modèle. »
:::

:::methode titre="De l'affirmation au tableau"
1. Recopie l'affirmation la plus forte du résumé.
2. Demande-toi quel résultat lui donnerait tort.
3. Cherche le tableau où ce résultat aurait pu apparaître.
4. Traduis l'écart en nombre d'exemples.
:::

Ici, le résumé dit « aussi exacte ». Le tableau 1 donne 94 % contre 95 %, soit 15 messages de moins sur 1 500. Le coût, lui, tient sur les messages courts : $1 + 0{,}2 \times 10 = 3$, contre 10. Sur les documents longs, il devient $1 + 0{,}7 \times 10 = 8$ : le « plus de trois fois moins cher » a disparu.

:::attention
Le survol te dit où les auteurs placent leur preuve. Il ne te dit pas si elle tient : cela demande d'ouvrir le tableau.
:::

:::point id=P2 type=nombre reponse="12"
L'exactitude passe de 75 % à 78 %, sur les mêmes 400 questions. Combien de questions réussies en plus ?
:::

## Le résumé face au tableau {#S4}

:::definition id=def-baisse titre="Baisse en points, baisse relative"
L'erreur passe de $a$ % à $b$ %. La baisse **en points** vaut $a - b$. La baisse **relative** vaut $\frac{a - b}{a}$ : c'est la part de l'ancienne erreur qui a disparu.
:::

De 20 % à 15 %, ou de 0,4 % à 0,3 %, la baisse relative est la même : 25 %. Sur 1 000 exemples, la première évite 50 erreurs, la seconde une seule.

La troisième passe refait le raisonnement. La partie 3 de « Deux lecteurs à la suite » prévoit 95,8 %, et le tableau mesure 94 %. Refaire le calcul montre d'où vient l'écart.

:::propriete id=prop-chaine titre="Où la chaîne perd"
Le petit modèle transmet une part $p$ des messages au grand. Sur les messages gardés, le petit a une exactitude $e$, et le grand aurait une exactitude $g$. Alors l'exactitude de la chaîne, moins celle du grand seul, vaut $(1 - p)(e - g)$.
:::

:::demonstration de=prop-chaine
Soit $h$ l'exactitude du grand sur les messages transmis. La chaîne a pour exactitude $(1 - p)e + ph$. Le grand seul a pour exactitude $(1 - p)g + ph$. On soustrait : les deux termes $ph$ sont égaux et disparaissent. Il reste $(1 - p)(e - g)$.
:::

Avec les nombres de l'article, $p = 0{,}2$ et $e = 96$. La chaîne mesure 94, donc $h = (94 - 76{,}8) / 0{,}2 = 86$. Le grand seul mesure 95, donc $g = (95 - 17{,}2) / 0{,}8 = 97{,}25$. L'écart vaut $0{,}8 \times (96 - 97{,}25) = -1$ point, comme dans le tableau.

Les auteurs ont remplacé $h$ par 95, l'exactitude du grand sur **tous** les messages. Mais les messages transmis sont ceux dont le petit doute, et le grand n'y atteint que 86 %. Une moyenne sur l'ensemble ne vaut pas pour un groupe choisi parce qu'il est difficile.

Un résumé enjolivé met en avant ce qui paraît favorable, plus que les données ne le permettent. Une expérience de 2014 a réparti au hasard 300 cliniciens en deux groupes de 150. Les essais décrits portaient sur le cancer, et leur résultat principal n'était pas significatif. Après un résumé enjolivé, la note donnée au traitement montait de 0,71 point sur 10.

L'intervalle à 95 % va de 0,07 à 1,35. C'est la fourchette des effets compatibles avec les données, selon une méthode qui contient la vraie valeur dans 95 % des expériences répétées. Le bord bas est proche de zéro : l'effet peut être très petit.

Une expérience en ligne, en psychologie clinique, n'a pas trouvé d'effet convaincant sur l'efficacité perçue. Les deux résultats se gardent ensemble, avec leurs conditions.

:::point id=P3 type=nombre reponse="60" unite="%"
L'erreur passe de 5 % à 2 %. Quelle est la baisse, en % de l'ancienne erreur ?
:::

## Ce que l'article ne montre pas {#S5}

:::propriete id=prop-caches titre="La moyenne des tests cachés"
Un article annonce un gain moyen $m$ sur $n$ tests, tous de même poids. Il en montre $k$, avec $k < n$, dont le gain moyen est $v$. Le gain moyen des autres vaut $\frac{nm - kv}{n - k}$.
:::

:::demonstration de=prop-caches
La somme des $n$ gains vaut $nm$. La somme des $k$ gains montrés vaut $kv$. La somme des gains cachés est donc $nm - kv$. Ils sont $n - k$ : on divise par ce nombre.
:::

La formule échoue si les tests n'ont pas le même poids, par exemple si la moyenne compte chaque question et que les tests sont de tailles différentes. Il faut alors connaître ces tailles. L'arrondi compte aussi : une moyenne arrondie à l'unité peut déplacer beaucoup le résultat.

:::methode titre="Écrire ce qui manque"
1. Prends la phrase la plus large du résumé.
2. Note les conditions exactes du tableau : langue, taille, données, adversaires.
3. Écris chaque écart entre les deux.
4. Pour chacun, propose l'essai qui répondrait.
:::

:::exemple titre="Trois manques à écrire"
Reprends « Deux lecteurs à la suite » : son résumé, puis ses deux tableaux. Écris trois manques. Pour chacun, ajoute l'essai qui y répondrait.

--- solution ---

Un corrigé possible :

1. « L'exactitude sur les documents longs n'est pas mesurée. » Essai : classer à la main les 200 documents du tableau 2, puis compter les réussites de la chaîne et du grand seul.
2. « Tous les textes sont en français, et le résumé dit *tous les textes*. » Essai : refaire le tableau 1 sur des messages dans une deuxième langue.
3. « La part transmise est fixée à 20 % sur les messages courts, sans dire ce que donnerait une autre part. » Essai : mesurer l'exactitude et le coût à 10 %, 20 % et 40 %.

Vérifie chacune de tes lignes avec quatre questions. Peut-on contrôler ce manque en ouvrant l'article ? Touche-t-il une phrase du résumé ? L'essai donnerait-il un nombre ? As-tu évité d'écrire que la méthode échoue ? Une ligne qui répond non à l'une d'elles est à réécrire. D'autres manques que ces trois-là peuvent être justes.
:::

:::attention
« Non montré » ne veut pas dire « faux ». Écris « l'article ne teste pas l'anglais », pas « la méthode échoue en anglais ».
:::

:::point id=P4 type=nombre reponse="2"
Un article annonce un gain moyen de 4 points sur 5 tests de même poids. Il en montre 2, dont le gain moyen est de 7 points. Quel est le gain moyen des 3 autres ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Faut-il adopter cette méthode ? »"
Un article inventé annonce : « 40 % d'erreurs en moins pour lire les factures. » Le tableau donne 5 % puis 3 %, sur 200 factures d'un seul fournisseur. Que réponds-tu ?

--- solution ---

Commence par vérifier la phrase : $(5 - 3) / 5 = 40\,\%$. Elle est exacte. Traduis-la : 10 erreurs, puis 6, donc quatre factures de différence. Cherche ensuite l'écart entre la phrase et le tableau : le résumé parle « des factures », le tableau d'un seul fournisseur.

En deux phrases : « Le résultat est exact, mais il repose sur quatre factures d'un seul fournisseur. Avant de décider, je ferais passer les deux méthodes sur un échantillon plus grand de nos propres factures. »
:::

## Récapitulatif {#S7}

:::resume
- Le survol trie. Il ne juge pas la preuve.
- Le tri aide si la part gardée reste sous $1 - \frac{s}{t}$.
- Un bilan : la question, la réponse, la preuve, l'inconnu.
- Un pourcentage se lit avec son point de départ et son nombre d'exemples.
- Refaire un calcul fait apparaître ses hypothèses cachées.
- Une moyenne peut cacher des pertes, ou se renverser quand on retire un seul test.
- Un manque s'écrit avec l'essai qui y répondrait. « Non montré » n'est ni vrai, ni faux.
:::

:::references
- [keshav-2016] couvre : la lecture en trois passes et la durée des deux premières. En anglais.
- [boutron-2014] couvre : l'effet d'un résumé enjolivé sur le jugement de cliniciens. En anglais.
- [spin-psychologie-rsos] couvre : une expérience voisine, sans effet convaincant sur l'efficacité perçue. En anglais.
:::
