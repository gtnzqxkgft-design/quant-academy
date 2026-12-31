## Vingt sur vingt {#S1}

:::presentation
Une machine a eu 20 à un examen célèbre. Que sait-elle faire ? Ce chapitre t'apprend à répondre : « cela dépend de l'examen ». Tu vas chercher les trois façons dont une note trompe : la question était déjà connue, la réponse venait d'un raccourci, ou tout le monde visait la note. Puis tu écriras un test plus dur, en une heure, sans être un savant. Les études citées sont vraies. Les machines, les hôpitaux et les écoles chiffrés sont inventés.
:::

:::objectifs
- Trouver pourquoi un score trompe.
- Débusquer un raccourci.
- Dire ce que devient une mesure que l'on vise.
- Écrire un test plus dur.
:::

## Ce que la note a mesuré {#S2}

:::definition id=def-vu titre="Une question déjà vue"
Une question est **déjà vue** quand elle, ou son corrigé, se trouvait dans ce que la machine a lu. Elle ne mesure plus la compréhension. Elle mesure un mélange de compréhension et de mémoire, sans dire combien il y a de chacune.
:::

:::exemple titre="Des problèmes d'école, tout neufs"
En 2024, des chercheurs écrivent à la main des problèmes du même niveau qu'un examen public très connu. Ils les gardent secrets. Que trouvent-ils ?

--- solution ---

Certaines familles de machines perdent plusieurs points : 8, 10 ou 13 au pire, selon la version de l'étude. Les meilleures ne perdent presque rien. Et même celles qui baissent savent résoudre une bonne part des problèmes neufs. La note était **gonflée**, pas **inventée**.
:::

:::point id=P1 type=nombre reponse="8" unite="points"
Une machine inventée réussit 176 problèmes connus sur 200, et 40 problèmes neufs sur 50. Combien de points d'écart ?
:::

## Bonne réponse, mauvaise raison {#S3}

:::exemple titre="Le cheval et l'hôpital"
Hans lisait le visage des gens. En 2018, un programme qui cherche les pneumonies reconnaît aussi, presque sans erreur, **de quel hôpital** vient la radio. Pourquoi est-ce un problème ?

--- solution ---

Dans un hôpital, 34 % des radios montraient une pneumonie. Dans un autre, 1 %. Reconnaître l'hôpital suffit donc à deviner souvent juste. Ailleurs, ce raccourci ne vaut plus rien : le programme a fait moins bien dans trois comparaisons sur cinq.
:::

:::definition id=def-raccourci titre="Un raccourci"
Un **raccourci** est un signe qui accompagne la bonne réponse là où l'on a appris, et pas ailleurs. La neige derrière le loup. Pour le trouver : change le décor, garde la question.
:::

:::point id=P2 type=nombre reponse="70" unite="%"
Hôpital A : 200 patients, 50 % malades. Hôpital B : 200 patients, 10 % malades. Un programme dit « malade » à tout A, « sain » à tout B. Quel pourcentage de bonnes réponses ?
:::

## La note que l'on vise {#S4}

:::propriete id=prop-cible titre="La cible et la mesure"
Quand une mesure devient une cible, elle cesse d'être une bonne mesure. L'idée porte le nom de Charles Goodhart, qui parlait de monnaie en 1975. La phrase est de Marilyn Strathern, en 1997.
:::

:::exemple titre="La prime aux appels courts"
Un centre d'appels inventé paie les appels courts. Les appels raccourcissent. Est-ce une réussite ?

--- solution ---

Le **chiffre** a réussi. On raccroche plus vite, et les clients rappellent. Il faut une deuxième mesure, que personne ne vise : ici, les clients qui **ne** rappellent **pas**.
:::

:::attention
Une moyenne cache qui réussit et qui échoue. Demande le détail par sorte de question.
:::

:::point id=P3 type=nombre reponse="94" unite="%"
Un test : 90 questions faciles, toutes réussies, et 10 dures, réussies à 40 %. Quel score affiche-t-on ?
:::

## Un test plus dur {#S5}

:::exemple titre="Une phrase de trop"
« Cinq pommes étaient un peu petites. » On ajoute des phrases de ce genre à des problèmes d'école. En 2024, des machines perdent beaucoup de points. Est-ce encore vrai ?

--- solution ---

**Dis toujours de quelle année tu parles.** Un essai plus récent retire les phrases ambiguës et ne trouve presque plus de baisse. Le procédé reste bon. Le résultat, lui, a vieilli.
:::

:::definition id=def-dur titre="Un test plus dur"
Un test **plus dur** ne demande pas de savoir plus de choses. Il retire ce qui aidait sans faire comprendre : la question connue, le raccourci, la chance.
:::

:::methode titre="Un test plus dur en une heure"
- Prends des questions **à toi**, jamais publiées.
- Change **les nombres**, puis **l'histoire**.
- Ajoute **un détail inutile**.
- Fais passer le même test à **quelques humains**.
- Retire **la part du hasard**.
:::

:::exemple titre="La pente, pas la hauteur"
En 2019, François Chollet écrit que mesurer ce que l'on sait faire ne suffit pas. Pourquoi ?

--- solution ---

Parce que l'on peut **acheter** un niveau, avec des exemples et du temps. Il propose de regarder à quelle **vitesse** on apprend quelque chose de neuf. D'autres préfèrent mesurer ce qui est utile, tout simplement. On en discute.
:::

:::point id=P4 type=nombre reponse="40" unite="%"
Un test à 4 choix. L'élève a 55 %. Il sait une part des réponses, et tire les autres au hasard. Quelle part sait-il ?
:::

## Comme en entretien {#S6}

:::exemple titre="« 99 % à l'heure »"
Les livraisons à l'heure passent de 82 % à 99 %, sans un camion de plus. Que demandes-tu ?

--- solution ---

« À l'heure de quelle promesse ? » On avait allongé le délai promis. Une bonne question vaut mieux qu'un reproche : souvent, celui qui montre le chiffre ne le savait pas.
:::

## Récapitulatif {#S7}

:::resume
- Une question déjà vue ne mesure plus la compréhension.
- Un raccourci marche ici, et casse ailleurs.
- Une mesure que l'on vise se gonfle.
- Un test plus dur : neuf, à toi, avec un détail inutile, comparé à des humains.
- Date chaque résultat.
:::

:::references
- [zhang-2024] couvre : les problèmes neufs et secrets.
- [wiki-hans] couvre : le cheval Hans.
- [zech-2018] couvre : les radios et l'hôpital.
- [wiki-goodhart] couvre : la cible et la mesure.
- [gsm-symbolic-2024] couvre : la phrase inutile.
- [revisiter-gsm] couvre : l'essai plus récent.
- [chollet-2019] couvre : la vitesse d'apprentissage.
:::
