## Vingt articles, deux heures {#S1}

:::mission ref=K01 kp=IA-601.C1:passes retour=S2 titre="Vingt articles, deux heures"
Ton équipe doit choisir une méthode ce soir. La pile est sur la table.
--- apres ---
**On ne lit pas un article une fois, on le lit par passes.** La première trie. La deuxième ouvre la preuve. La troisième refait le raisonnement. Chacune répond à d'autres questions, et la plupart des articles s'arrêtent à la première.
:::

:::predire ref=K02 kp=IA-601.C1:resume titre="Nettement"
Tu ouvres le premier de la pile.
--- apres ---
**Une affirmation n'est pas une preuve.** Note-la avec un point d'interrogation, puis cherche le tableau qui pourrait la contredire.
:::

## Dix minutes d'abord {#S2}

:::predire ref=K09 kp=IA-601.C1:passes titre="Tout survoler ?"
Sans calculatrice, à la louche.
--- apres ---
Même le survol a un prix. S. Keshav, qui décrit une lecture en trois passes, lui donne **cinq à dix minutes**. La deuxième passe peut prendre une heure.
:::

:::exemple ref=K03/3 kp=IA-601.C1:passes pourquoi_apres=1 titre="Le prix d'un tri"
24 articles survolés, 5 minutes chacun. 3 sont gardés, à 60 minutes.
--- etape but="Les survols" ---
$24 \times 5 = 120$ minutes.
--- etape but="Les lectures" ---
$3 \times 60 = 180$ minutes. En tout, 300 minutes. Tout lire sans trier aurait pris $24 \times 60 = 1\,440$ minutes.
:::

:::carte ref=K04 kp=IA-601.C1:passes titre="Le premier survol"
Un chronomètre, une feuille, dix minutes.
:::

:::classer ref=K10 kp=IA-601.C1:passes titre="Quelle passe ?"
Trois questions d'un collègue, sur le même article.
:::

:::estompe ref=K06 kp=IA-601.C1:passes montrer=0 titre="Quand trier fait perdre du temps"
**L'idée** : comparer le coût d'un article, avec et sans tri.
--- etape but="Le coût moyen" ---
Le survol est pour tous, la lecture pour quelques-uns.
--- etape but="Le point d'équilibre" ---
Les deux coûts sont égaux.
--- etape but="Le cas où la règle échoue" ---
La pile était déjà bien choisie.
:::

:::carte ref=K05 kp=IA-601.C1:passes lire=prop-tri titre="Le temps gagné, en code"
Quatre nombres décrivent ta pile.
:::

:::manipuler ref=K07 kp=IA-601.C1:passes modele=fonction famille=affine m=6 p=120 x=5 x_min=0 x_max=50 x_pas=1 y_min=0 y_max=420 niveau=300 nom_x="articles survolés" nom_y="minutes" sans=formule masquer=antecedent titre="Cinq heures devant toi"
Ajoute des articles. Où finissent les cinq heures ?
--- apres ---
La droite ne part pas de zéro : **les lectures complètes se réservent avant les survols.** Sinon, on trie toute la journée, et on ne lit rien.
:::

:::piege ref=K08 kp=IA-601.C1:passes confiance=oui titre="« Dix minutes me suffisent »"
Il a lu des centaines d'articles.
--- apres ---
Keshav le dit pour les relecteurs : une vraie relecture demande **trois passes**. C'est un avis d'expérience, pas une mesure.
:::

:::recap refs=P1,K03/1 kp=IA-601.C1:passes titre="Le tri"
:::

## Question, réponse, preuve {#S3}

:::predire ref=K12 kp=IA-601.C1:preuve titre="Une phrase que l'on peut contredire"
Trois phrases surlignées dans la même introduction.
--- apres ---
**Une affirmation utile prend un risque.** Elle nomme ce qui est comparé, sur quoi, et de combien. Les autres phrases donnent le contexte.
:::

:::carte ref=K15 kp=IA-601.C1:preuve lire=def-article titre="Première passe : à toi"
Ouvre l'article inventé de la leçon. Règle un chronomètre sur dix minutes. Écris quatre lignes : sa question, sa réponse, sa preuve, ce que tu ne sais pas encore. Puis ferme-le.
:::

:::classer ref=K13 kp=IA-601.C1:preuve titre="Ton bilan, ligne par ligne"
Garde ta feuille sous les yeux. Corrige-la au fur et à mesure.
:::

:::exemple ref=K11/3 kp=IA-601.C1:preuve pourquoi_apres=1 titre="Combien pèse la preuve ?"
150 questions. L'exactitude passe de 80 % à 84 %.
--- etape but="L'écart en points" ---
$84 - 80 = 4$ points.
--- etape but="L'écart en questions" ---
$150 \times 4 / 100 = 6$. Toute la preuve tient dans six questions de plus. C'est ce nombre qu'il faut noter à côté du pourcentage.
:::

:::carte ref=K14 kp=IA-601.C1:preuve lire=def-tableaux titre="Deuxième passe : le tableau"
Ouvre maintenant les tableaux de « Deux lecteurs à la suite ». Cherche la ligne qui pourrait démentir le résumé.
:::

:::piege ref=K16 kp=IA-601.C1:preuve confiance=oui titre="« 88 contre 87 »"
La case de B est en gras.
--- apres ---
Le gras indique le plus grand nombre de la colonne. **Il ne dit pas si l'écart compte.** Refais le calcul en questions avant de regarder la mise en forme.
:::

:::recap refs=P2,K11/1 kp=IA-601.C1:preuve titre="La preuve"
:::

## Le résumé face au tableau {#S4}

:::exemple ref=K17/3 kp=IA-601.C1:resume pourquoi_apres=1 titre="Deux façons de dire la même baisse"
L'erreur passe de 4 % à 2 %.
--- etape but="En points" ---
$4 - 2 = 2$ points.
--- etape but="En part de l'ancienne erreur" ---
$2 / 4 = 50\,\%$. « Deux points » et « moitié moins » sont exacts tous les deux. Un résumé choisit souvent le plus frappant : retrouve l'autre.
:::

:::estompe ref=K20 kp=IA-601.C1:resume montrer=0 titre="Troisième passe : refaire leur calcul"
**L'idée** : couper les messages en deux groupes, et compter les réussites de chacun.
--- etape but="Les messages gardés par le petit" ---
Une part d'une part.
--- etape but="Le grand, sur les messages transmis" ---
Ce qui manque pour arriver au total.
--- etape but="Le grand, sur les messages gardés" ---
Le même raisonnement, avec l'autre total.
--- etape but="L'hypothèse cachée" ---
Compare tes nombres à ceux du calcul des auteurs.
:::

:::carte ref=K18 kp=IA-601.C1:resume titre="Un résumé peut-il changer un avis ?"
Les essais décrits n'avaient pas de résultat principal significatif. « Enjolivé » : le texte met en avant ce qui paraît favorable.
:::

:::carte ref=K19 kp=IA-601.C1:resume titre="Une deuxième expérience"
Même question, autre domaine.
:::

:::piege ref=K21 kp=IA-601.C1:resume confiance=oui titre="« Deux fois moins d'erreurs »"
La phrase est déjà dans la présentation de ton équipe.
--- apres ---
**Une phrase exacte peut donner une idée fausse.** Écris trois nombres à côté : l'erreur avant, l'erreur après, le nombre d'exemples.
:::

:::recap refs=P3,K17/1 kp=IA-601.C1:resume titre="Le résumé"
:::

## Ce que l'article ne montre pas {#S5}

:::predire ref=K25 kp=IA-601.C1:absent titre="En anglais seulement"
Tes clients, eux, écrivent en français.
--- apres ---
**Trois cases, pas deux : montré, démenti, non montré.** La troisième est souvent la plus longue, et personne ne l'écrit à ta place.
:::

:::exemple ref=K22/3 kp=IA-601.C1:absent pourquoi_apres=1 titre="Faire parler les tests cachés"
Gain moyen de 1 point sur 10 tests. L'article en montre 6, à 4 points en moyenne.
--- etape but="Les deux totaux" ---
Annoncé : $10 \times 1 = 10$. Montré : $6 \times 4 = 24$.
--- etape but="Ce qui reste" ---
$(10 - 24) / 4 = -3{,}5$. Les quatre tests absents perdent 3,5 points en moyenne. L'article ne l'écrit pas, mais ses nombres le disent.
:::

:::carte ref=K24 kp=IA-601.C1:absent lire=prop-caches titre="Les tests cachés, en code"
Le tableau s'arrête, et le texte donne une moyenne.
:::

:::estompe ref=K23 kp=IA-601.C1:absent montrer=0 titre="Une moyenne portée par un seul test"
**L'idée** : retirer un test, et regarder si le gain tient.
--- etape but="La moyenne annoncée" ---
Garde les signes.
--- etape but="Sans le premier test" ---
Il en reste quatre.
--- etape but="La phrase qui manque" ---
Compare tes deux moyennes.
:::

:::piege ref=K26 kp=IA-601.C1:absent confiance=oui titre="« Ils l'auraient écrit »"
La partie Limites fait quatre lignes.
--- apres ---
Pour chaque manque, écris **l'essai qui répondrait**. Si tu n'en trouves aucun, ta remarque est sans doute trop vague.
:::

:::recap refs=P4,K22/1 kp=IA-601.C1:absent titre="Ce qui manque"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-601.C1:passes titre="« Dix minutes »"
Elle pose l'article devant toi et regarde l'heure.
--- apres ---
En deux phrases : **« Voici ce qu'il affirme et le tableau qui le soutient. Je n'ai pas encore vérifié ce tableau, et voici ce que j'y chercherai. »**
:::

:::predire ref=K28 kp=IA-601.C1:preuve titre="« Où est la preuve ? »"
Il fait défiler les annexes, très vite.
--- apres ---
En deux phrases : **« L'affirmation compare deux méthodes, donc je cherche un tableau où les deux passent le même test. S'il n'existe pas, je le dis. »**
:::

:::carte ref=K29 kp=IA-601.C1:resume titre="« 30 % en moins »"
Le directeur veut signer cette semaine.
:::

:::carte ref=K30 kp=IA-601.C1:absent lire=def-tableaux titre="« Que ne montre-t-il pas ? »"
Rouvre les tableaux de « Deux lecteurs à la suite ». Écris trois manques, chacun avec l'essai qui y répondrait. Commence par le plus gênant. Réponds ensuite.
:::

:::recap refs=K03/2,K22/2 kp=IA-601.C1:absent titre="Avant de partir"
:::
