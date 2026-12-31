## Zéro résultat {#S1}

:::mission ref=K01 kp=IA-602.C2:refaire retour=S2 titre="Zéro résultat"
Il est vingt heures. Tu tiens une idée, et l'écran est vide.
--- apres ---
**« Je n'ai rien trouvé » décrit une requête, pas le monde.** Une absence ne vaut que par la recherche qui la soutient : des synonymes, une base, une date, un total, des critères de tri. Avec ces lignes, quelqu'un d'autre peut la contester.
:::

:::predire ref=K02 kp=IA-602.C2:manquer titre="Deux filets, un étang"
Ils posent leurs listes côte à côte.
--- apres ---
**Les doublons renseignent sur ce que personne n'a vu.** Avec 18 communs, on estime l'étang à $20 \times 20 / 18$, environ 22. Avec 2 communs, à 200. Mais un seul commun de plus donne 133, un de moins 400. Avec si peu de doublons, on retient « beaucoup », pas « 200 ».
:::

## Une recherche que l'on peut refaire {#S2}

:::exemple ref=K03/3 kp=IA-602.C2:refaire pourquoi_apres=1 titre="Deux synonymes"
« compact » : 150 articles. « petit » : 60. Les deux : 50.
--- etape but="La somme" ---
$150 + 60 = 210$. Les 50 communs y sont deux fois.
--- etape but="Retirer le double compte" ---
$210 - 50 = 160$. Le synonyme n'apporte que 10 articles nouveaux. Il fallait l'essayer pour le savoir.
:::

:::carte ref=K05 kp=IA-602.C2:refaire lire=def-requete titre="OU dedans, ET entre"
Un petit moteur de recherche, écrit par toi.
:::

:::carte ref=K04 kp=IA-602.C2:refaire titre="De la question à la liste"
Dans beaucoup de bases, on tape en anglais : OU s'écrit `OR`, ET s'écrit `AND`.
:::

:::classer ref=K06 kp=IA-602.C2:refaire titre="Garder ou écarter ?"
Trois résumés, et deux critères écrits hier.
:::

:::classer ref=K07 kp=IA-602.C2:refaire titre="La ligne oubliée"
Trois journaux, trois listes introuvables.
:::

:::piege ref=K08 kp=IA-602.C2:refaire confiance=oui titre="Une sur cent"
Le chiffre vient d'une étude de Rethlefsen et ses coauteurs, parue en 2023.
--- apres ---
« À 10 % près » : si le journal annonce 100 résultats, on accepte de 90 à 110. **La tolérance change le verdict.** À 5 % près, aucune revue ne passe. À 50 % près, deux. Choisis la tienne avant de relancer, et écris-la.
:::

:::recap refs=P1,K03/1 kp=IA-602.C2:refaire titre="La requête et son journal"
:::

## Combien d'articles manquent ? {#S3}

:::carte ref=K09 kp=IA-602.C2:manquer titre="Seize témoins"
Des connus et des peu cités, réunis avant d'écrire la requête.
:::

:::exemple ref=K10/3 kp=IA-602.C2:manquer pourquoi_apres=1 titre="Compter ce que l'on n'a pas vu"
A trouve 50 articles, B en trouve 40, dont 25 communs.
--- etape but="La part attrapée par A" ---
Dans la liste B, A en a retrouvé $25 / 40 = 0{,}625$.
--- etape but="Le total" ---
Si A attrape la même part de tout, $50 / 0{,}625 = 80$. On en a vu 65 : il en manquerait une quinzaine.
:::

:::estompe ref=K11 kp=IA-602.C2:manquer montrer=0 titre="D'où vient la règle"
**L'idée** : la liste B sert d'échantillon pour juger A.
--- etape but="Juger A sur la liste B" ---
Combien de B sont aussi dans A ?
--- etape but="Étendre à tous les articles" ---
45 est une part de $N$. Laquelle ?
--- etape but="Retirer ce qui est vu" ---
Compte chaque article vu une seule fois.
--- etape but="Nommer l'hypothèse" ---
Un passage du calcul n'était pas gratuit.
:::

:::manipuler ref=K12 kp=IA-602.C2:manquer modele=fonction famille=exponentielle u0=200 taux=-0.5 x=0 x_min=0 x_max=6 x_pas=1 y_min=0 y_max=200 niveau=25 nom_x="requêtes" nom_y="articles manquants" sans=formule masquer=antecedent titre="Encore une requête ?"
Ajoute des requêtes, une par une. Regarde ce que chacune rapporte.
--- apres ---
**Dans ce modèle, chaque requête rapporte moins que la précédente.** En vrai, un bon synonyme ou une autre base peut relancer la récolte. Une seule requête pauvre ne suffit donc pas pour s'arrêter : on attend que plusieurs recherches différentes n'apportent presque plus rien.
:::

:::estompe ref=K13 kp=IA-602.C2:manquer montrer=0 titre="Quand la règle échoue"
**L'idée** : cette fois, on connaît la vérité. On regarde si la règle la retrouve.
--- etape but="Ce que trouve A" ---
Compte les deux groupes à part.
--- etape but="Ce que trouvent les deux" ---
Dans chaque groupe, les deux chances se multiplient.
--- etape but="Ce que dit la règle" ---
Les deux tailles, puis les communs.
--- etape but="L'hypothèse cassée" ---
Qu'ont en commun les articles trouvés deux fois ?
:::

:::carte ref=K14 kp=IA-602.C2:manquer lire=prop-total titre="Les absents, en code"
Deux ensembles de numéros d'articles entrent.
:::

:::piege ref=K15 kp=IA-602.C2:manquer confiance=oui titre="« 2 000 résultats »"
Il fait défiler la liste avec fierté.
--- apres ---
Et le coût ? **À une minute par résumé, 2 000 résultats font plus de 33 heures.** Vérifie d'abord la requête sur tes témoins. Mets-y des articles peu cités : retrouver seulement les célèbres ne prouve pas grand-chose.
:::

:::recap refs=P2,K10/1 kp=IA-602.C2:manquer titre="Ce qui manque"
:::

## Suivre les citations {#S4}

:::predire ref=K16 kp=IA-602.C2:citer titre="De fil en aiguille"
Une bibliographie, puis une autre, puis une autre.
--- apres ---
**Cette méthode s'appelle la boule de neige.** En arrière, on suit ce qu'un article cite. En avant, on cherche ceux qui le citent. Il faut les deux, et une recherche par mots pour les groupes qui s'ignorent.
:::

:::carte ref=K17 kp=IA-602.C2:citer titre="La boule de neige, en code"
Elle grossit pendant qu'elle roule.
:::

:::exemple ref=K18/3 kp=IA-602.C2:citer pourquoi_apres=1 titre="Qui est cité ?"
12 favorables : 96 citations. 5 défavorables : 10 citations.
--- etape but="Par article" ---
Favorables : $96 / 12 = 8$. Défavorables : $10 / 5 = 2$.
--- etape but="Le rapport" ---
$8 / 2 = 4$. Peut-être les favorables sont-ils mieux faits. Peut-être cite-t-on ce qui arrange. Le rapport signale le déséquilibre, il ne dit pas sa cause.
:::

:::carte ref=K19 kp=IA-602.C2:citer titre="Les autres, de tête"
Steven Greenberg a suivi ces citations une par une, dans une étude parue en 2009.
:::

:::classer ref=K21 kp=IA-602.C2:citer titre="En arrière, en avant, à côté"
Le même article, trois besoins.
:::

:::piege ref=K20 kp=IA-602.C2:citer confiance=oui titre="Quarante fois la même phrase"
Quarante onglets ouverts, tous d'accord.
--- apres ---
Que noter sur ta carte ? **Une ligne par mesure, pas une ligne par article.** Les quarante tiennent alors sur une seule ligne, et la solidité du domaine se voit mieux.
:::

:::recap refs=P3,K18/1 kp=IA-602.C2:citer titre="Les citations"
:::

## La carte et la lacune {#S5}

:::predire ref=K22 kp=IA-602.C2:carte titre="Une case blanche"
Le tableau est presque plein. Ton œil va droit au trou.
--- apres ---
**Une case vide a plusieurs causes** : essai jamais fait, essai raté et non publié, requête mal écrite, question sans intérêt. On relance une recherche ciblée sur cette case avant d'y mettre un mois.
:::

:::carte ref=K23 kp=IA-602.C2:carte lire=def-carte titre="Des fiches à la carte"
Une fiche par article lu. À toi de les ranger.
:::

:::estompe ref=K24 kp=IA-602.C2:carte montrer=0 titre="Quatre « non » font-ils un « non » ?"
**L'idée** : comparer le vote des articles et la réunion de leurs mesures.
--- etape but="Le vote" ---
Prends le plus favorable des quatre.
--- etape but="La moyenne" ---
Les quatre comptent autant.
--- etape but="Le flou de la moyenne" ---
Les erreurs se compensent en partie.
--- etape but="Le verdict réuni" ---
Compare la moyenne à son propre flou.
:::

:::exemple ref=K25/3 kp=IA-602.C2:carte pourquoi_apres=1 titre="Les échecs dans le tiroir"
9 succès par hasard, 110 échecs, dont 10 % publiés.
--- etape but="Les échecs publiés" ---
$110 \times 0{,}1 = 11$.
--- etape but="Ce que montre la carte" ---
$9 / (9 + 11) = 45\,\%$ d'articles favorables. Parmi tous les essais, c'est moins de 8 %. La méthode ne sert à rien, et la carte donne l'image d'un débat serré.
:::

:::piege ref=K26 kp=IA-602.C2:carte confiance=oui titre="« Personne ne l'a fait »"
Il a déjà écrit la première phrase de l'introduction.
--- apres ---
Essaie cette phrase à trous : **« On sait que…, on ignore si…, et selon la réponse, on ferait… »** Si le dernier trou reste vide, cherche une autre case.
:::

:::recap refs=P4,K25/1 kp=IA-602.C2:carte titre="La carte"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-602.C2:refaire titre="« Personne, vraiment ? »"
Elle a souligné la phrase au stylo rouge.
--- apres ---
Dans le texte, écris : **« À notre connaissance »**, suivi de la requête et des critères de tri en annexe. Sans eux, cette formule ne prouve rien.
:::

:::predire ref=K28 kp=IA-602.C2:manquer titre="« Pourquoi s'arrêter là ? »"
La question paraît simple. Le silence dure.
--- apres ---
Donne aussi la faiblesse : **deux recherches qui voient les mêmes articles célèbres se rassurent l'une l'autre.** Dis ce que tu as fait pour atteindre les peu cités.
:::

:::carte ref=K29 kp=IA-602.C2:citer titre="« 3 000 citations »"
L'auteur de l'article est peut-être dans la salle.
:::

:::carte ref=K30 kp=IA-602.C2:carte titre="« Dix succès »"
Dix cases vertes, sans une seule rouge.
:::

:::recap refs=K10/2,K25/2 kp=IA-602.C2:manquer titre="Avant de partir"
:::
