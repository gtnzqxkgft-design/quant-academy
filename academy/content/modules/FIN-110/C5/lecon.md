## La moyenne ne signe pas {#S1}

:::presentation
Oriane photographie des ours. Son matériel vaut $12\,500$ €, et elle a une chance sur cinq de tout casser. Ce risque lui coûte $2\,500$ € en moyenne ; l'assurance en demande $2\,800$. Une calculatrice répond « non ». Beaucoup de gens répondent « oui », et ils ont peut-être raison. Ce chapitre explique pourquoi, et surtout jusqu'à quel prix.
:::

:::objectifs
- Calculer une espérance, et dire ce qu'elle ne montre pas.
- Calculer une espérance d'utilité et un équivalent certain.
- Mesurer une prime de risque, et la lire sur une courbe.
- Expliquer pourquoi on s'assure, à quel prix, et quels risques on garde.
:::

Tous les personnages et tous les montants sont fictifs. On néglige l'impôt et l'attente : un euro reçu dans un an compte ici comme un euro d'aujourd'hui.

:::definition id=def-esperance titre="Espérance"
L'**espérance** d'un montant incertain est la somme de chaque montant multiplié par sa probabilité. Si une perte $L$ arrive avec la probabilité $p$, et rien sinon, l'espérance de la perte est
$$(1 - p) \times 0 + p \times L = pL.$$
:::

C'est le nombre dont s'approche la moyenne d'un grand nombre d'essais. Avec une chance sur cinq de perdre $12\,500$ €, l'espérance de la perte est de $2\,500$ €. Cette somme-là ne tombera pourtant aucun soir : Oriane perdra tout son matériel, ou rien.

:::exemple titre="Trois risques, une seule moyenne"
Oriane possède $22\,500$ €. Compare : perdre $2\,500$ € à coup sûr ; perdre $12\,500$ € une fois sur cinq ; perdre $25\,000$ € une fois sur dix.

--- solution ---

1. Espérance de la perte : $2\,500$ € dans les trois cas.
2. Pire cas : il lui reste $20\,000$ €, puis $10\,000$ €, puis $-2\,500$ €.
3. Le dernier risque peut la laisser endettée. La moyenne n'en dit rien.
:::

:::point id=P1 type=nombre reponse="360" unite="€"
Exemple fictif. Un stand de bois flotté gagne $600$ € les jours de beau temps, sept jours sur dix. Les jours de pluie, il perd $200$ €. Quelle est l'espérance de son gain, en € par jour ?
:::

## Combien pèse un euro de plus {#S2}

Oriane a $2\,500$ €. On lui propose une pièce : $+1\,000$ € ou $-900$ €. En moyenne, elle y gagne $50$ €. Elle refuse. Pour comprendre, il faut noter ses **richesses**, pas ses gains.

:::definition id=def-utilite titre="Satisfaction, ou utilité"
La fonction $u$ associe à chaque richesse $x$ une note, la **satisfaction** $u(x)$. Les livres disent « utilité » (*utility*). Elle s'applique à **tout** ce que la personne possède à la fin, pas au gain ou à la perte seuls.
:::

Dans presque tout le chapitre, on suppose $u(x) = \sqrt{x}$, avec $x$ en euros. C'est un choix commode, pas une découverte sur l'être humain. Avec elle, $1\,600$ € reçoivent la note $40$, $2\,500$ € la note $50$, $3\,600$ € la note $60$. Passer de $40$ à $50$ coûte $900$ € ; de $50$ à $60$, $1\,100$ €. Chaque point coûte plus cher que le précédent.

Voilà le refus d'Oriane. Perdre $900$ € lui retire $10$ points. Gagner $1\,000$ € la mène à $\sqrt{3\,500} \approx 59{,}2$ : elle ne gagne que $9{,}2$ points.

:::definition id=def-concave titre="Concave, droite, convexe"
- Satisfaction **concave** : la pente diminue quand la richesse augmente. La personne a une **aversion au risque** (*risk aversion*).
- Satisfaction en **ligne droite** : la pente est constante. La personne est **neutre** : seule la moyenne compte.
- Satisfaction **convexe** : la pente augmente. La personne a le **goût du risque**.
:::

La pente $u'(x)$ dit ce que vaut, à peu près, un euro de plus. Pour $\sqrt{x}$, elle vaut $\dfrac{1}{2\sqrt{x}}$ : à $14\,400$ €, l'euro de plus compte trois fois moins qu'à $1\,600$ €, pour la même personne. Les notes de deux personnes différentes, elles, ne se comparent pas.

:::attention
Ne note pas la perte. « $\sqrt{900} = 30$, donc elle perd $30$ points » est faux : la chute de $2\,500$ à $1\,600$ € retire $50 - 40 = 10$ points. Le même billet de $900$ € pèserait beaucoup moins sur une grosse fortune.
:::

On peut multiplier toutes les notes par un même nombre positif, ou les décaler toutes d'autant : les choix ne changent pas. En revanche, on ne peut pas courber l'échelle. Entre deux paniers de biens certains, seul l'ordre des notes comptait. Face au hasard, c'est la forme de la courbe.

:::point id=P2 type=nombre reponse="20"
Exemple fictif. Le propriétaire d'une laverie possède $8\,100$ €. Une fuite lui coûte $3\,200$ €. Sa satisfaction est la racine carrée de sa richesse. De combien baisse-t-elle ?
:::

## Le montant sûr qui fait hésiter {#S3}

:::definition id=def-ec titre="Espérance d'utilité et équivalent certain"
L'**espérance d'utilité**, ou utilité espérée (*expected utility*), est la moyenne des satisfactions, pondérée par les probabilités. L'**équivalent certain** $EC$ (*certainty equivalent*) est la richesse sûre qui donne la même satisfaction :
$$u(EC) = \text{espérance d'utilité}.$$
Au-dessus de $EC$, la personne préfère la somme sûre. Au-dessous, elle préfère le risque.
:::

Quatre gestes suffisent, et dans cet ordre.

1. Écrire la richesse **finale** dans chaque cas.
2. Noter chacune.
3. Faire la moyenne des notes.
4. Revenir en euros.

:::exemple titre="Vendre le reportage tout de suite ?"
Oriane possède $1\,600$ €. Un magazine lui paiera $2\,000$ €, ou rien, à pile ou face. Une agence offre une somme fixe. À partir de combien l'accepte-t-elle ?

--- solution ---

1. Richesses finales : $3\,600$ ou $1\,600$ €.
2. Notes : $60$ et $40$.
3. Moyenne : $50$.
4. Retour : $50^2 = 2\,500$ €. Elle en a déjà $1\,600$ : elle accepte à partir de $900$ €, soit moins que les $1\,000$ € du pari moyen.
:::

Dans ce chapitre, l'équivalent certain compte toujours la richesse **entière** : ici $2\,500$ €. Certains livres donnent celui du pari seul, $900$ €. La prime de risque est la même dans les deux cas : $2\,600 - 2\,500$, ou $1\,000 - 900$.

:::attention
L'erreur la plus courante est de noter la moyenne au lieu de faire la moyenne des notes. Ici, $\sqrt{2\,600} \approx 51$, et le retour en euros redonne $2\,600$ : le hasard semble ne rien coûter.
:::

:::definition id=def-prime-risque titre="Prime de risque"
La **prime de risque** (*risk premium*) est l'écart entre la richesse moyenne et l'équivalent certain :
$$\text{prime de risque} = E - EC.$$
Face à un vrai risque, elle est positive si la satisfaction est strictement concave, nulle si c'est une droite, négative si elle est strictement convexe.
:::

Dans l'exemple, $E = 2\,600$ € et $EC = 2\,500$ € : la prime de risque vaut $100$ €. C'est ce qu'Oriane abandonne en moyenne pour ne plus dépendre du magazine.

Rien n'oblige à prendre une racine. Avec $u(x) = x^2$, et une richesse de $1$ ou $7$ k€ à pile ou face, la note moyenne est $25$ et l'équivalent certain $5$ k€, au-dessus de la moyenne de $4$ k€. Cette personne aime jouer : il faudrait la payer pour qu'elle s'arrête.

:::point id=P3 type=nombre reponse="2601" unite="€"
Exemple fictif. Une personne finira l'année avec $10\,000$ € (trois chances sur dix) ou $900$ € (sept chances sur dix). Sa satisfaction est la racine carrée de sa richesse. Quel est l'équivalent certain, en € ?
:::

## Le prix de l'assurance {#S4}

:::definition id=def-prime-juste titre="Prime juste et prime chargée"
Une assurance complète rembourse toute la perte $L$, qui arrive avec la probabilité $p$. Sa **prime juste** est $pL$ : ce que l'assureur rembourse en moyenne sur ce contrat. Les assureurs l'appellent aussi « prime pure ». Le **chargement** est ce qu'il ajoute pour ses frais et son gain. Le prix affiché est la **prime chargée**.
:::

Pourquoi l'assureur accepte-t-il un risque qu'Oriane ne veut pas ? Parce qu'il signe des milliers de contrats : c'est la **mutualisation**. Si les accidents n'ont pas de lien entre eux, son gain moyen par contrat ne bouge presque plus. Avec un seul contrat, il serait dans la même situation qu'elle. Et si tous les accidents arrivaient le même jour, la moyenne ne le sauverait pas non plus.

:::definition id=def-prime-max titre="Prime maximale"
La **prime maximale** est le prix qui laisse la personne hésitante. Si elle possède $x$ au départ :
$$\text{prime maximale} = x - EC = pL + \text{prime de risque}.$$
:::

:::exemple titre="Le contrat d'Oriane"
Oriane possède $22\,500$ € et a une chance sur cinq d'en perdre $12\,500$. Jusqu'où peut-elle payer une assurance complète ?

--- solution ---

1. Richesses : $22\,500$ ou $10\,000$ €. Notes : $150$ et $100$.
2. Moyenne : $0{,}8 \times 150 + 0{,}2 \times 100 = 140$. Équivalent certain : $19\,600$ €.
3. Prime maximale : $22\,500 - 19\,600 = 2\,900$ €. Prime juste : $2\,500$ €. Prime de risque : $400$ €.
4. À $2\,800$ €, elle signe. À $3\,000$ €, elle refuse. Le chargement peut monter jusqu'à $400 / 2\,500 = 0{,}16$, soit $16$ %.
:::

:::attention
« Prime » a deux sens. La prime **d'un contrat** est un prix. La prime **de risque** est ce que coûte le hasard. Répondre « $400$ € » à « combien paierait-elle au plus ? », c'est oublier les $2\,500$ € que le risque lui coûte déjà en moyenne.
:::

:::propriete id=prop-prime-juste titre="À la prime juste, on s'assure"
Si $u$ est concave, payer $pL$ pour une assurance complète vaut au moins autant que garder le risque :
$$u(x - pL) \geq (1 - p)\,u(x) + p\,u(x - L).$$
L'inégalité est stricte si $u$ est strictement concave, $0 < p < 1$ et $L > 0$.
:::

:::demonstration de=prop-prime-juste
Une fonction est concave quand sa courbe passe au-dessus de ses cordes : pour deux richesses $a$ et $b$ et un nombre $t$ entre $0$ et $1$,
$$u\big((1 - t)a + t b\big) \geq (1 - t)\,u(a) + t\,u(b).$$

On prend $a = x$ (pas de perte), $b = x - L$ (perte) et $t = p$. À gauche apparaît
$$(1 - p)x + p(x - L) = x - pL,$$
la richesse d'une personne assurée à la prime juste. À droite, on lit exactement l'espérance d'utilité de celle qui garde le risque. L'inégalité voulue est donc celle de la corde. Si $u$ est strictement concave et si les deux richesses sont différentes, la courbe est strictement au-dessus entre les deux points.
:::

Un petit risque ne se traite pas comme un gros. Oriane possède $22\,500$ €. Son téléphone de $500$ € est détruit une fois sur vingt-cinq : prime juste $20$ €, prime maximale $20{,}11$ €. Il reste onze centimes pour s'entendre. Sur un si petit pas, la courbe est presque droite, et la personne presque neutre. D'où une règle pratique : **on assure ce qui changerait la vie, on garde le reste**. La fréquence, elle, est déjà dans la prime juste.

:::finance sans_donnees="exemple fictif, aucun chiffre de marché"
Le même calcul donne le prix d'un placement risqué. Une créance rendra $10\,000$ ou $14\,400$ € dans un an, à pile ou face. Pour un acheteur dont ce serait toute la richesse, avec $u(x) = \sqrt{x}$, l'équivalent certain est $110^2 = 12\,100$ €. Il recevra $12\,200$ € en moyenne : il exige donc un rendement moyen d'environ $0{,}83$ %, alors que l'exemple suppose qu'un placement sûr ne rapporte rien. Les financiers appellent aussi « prime de risque » ce supplément de rendement.
:::

:::point id=P4 type=nombre reponse="471" unite="€"
Exemple fictif. Une personne possède $6\,400$ € et a une chance sur dix d'en perdre $3\,900$. Sa satisfaction est la racine carrée de sa richesse. Quelle est la prime maximale qu'elle paierait pour une assurance complète, en € ?
:::

:::point id=P5 type=nombre reponse="1225" unite="€"
Exemple fictif. Un prêt remboursera $8\,100$ € ou seulement $400$ €, à pile ou face. Le prêteur n'a rien d'autre. Sa satisfaction est la racine carrée de sa richesse. Quelle est sa prime de risque, en € ?
:::

## Comme en entretien {#S5}

Une question de risque se traite en trois phrases : ce qu'il reste dans chaque cas, le montant sûr équivalent, puis la décision en français. Le recruteur attend aussi que tu dises où le modèle s'arrête.

:::exemple titre="« Pourquoi refuse-t-elle, maintenant qu'elle est riche ? »"
Oriane possède maintenant $396\,900$ €. Le risque est le même : perdre $12\,500$ € une fois sur cinq. Le contrat coûte toujours $2\,800$ €.

--- solution ---

1. **Comment y penser.** Notes $630$ et $620$, moyenne $628$, équivalent certain $394\,384$ €. Prime maximale : $2\,516$ €.
2. La prime juste n'a pas bougé. La prime de risque est passée de $400$ à $16$ €.
3. **À voix haute.** « Le risque est le même, mais il n'est plus qu'une petite part de sa richesse. Elle peut se servir d'assureur à elle-même. »
:::

:::finance faits="roulette_esperance_pct"
À la roulette à un seul zéro, l'espérance est de $-2{,}70$ % de la mise. Une satisfaction concave refuse ce pari. Pourtant, des gens s'assurent et jouent la même semaine. Le modèle ne sait pas l'expliquer avec une seule courbe concave. Il reste utile pour comparer des prix ; il ne prétend pas décrire tout le monde, et personne n'a jamais lu une satisfaction sur un cadran.
:::

Reste une question. L'assureur a calculé son prix pour un risque moyen. Et si chaque client connaît mieux son propre risque que lui ? Ceux qui cassent peu trouveront le contrat trop cher. Le chapitre suivant commence là.

:::resume
- L'espérance pondère chaque montant par sa probabilité. Elle cache le pire cas.
- La satisfaction note la richesse finale, pas le gain. Concave : aversion au risque.
- Équivalent certain : noter, faire la moyenne des notes, revenir en euros.
- Prime de risque : $E - EC$. Prime juste : $pL$. Prime maximale : $x - EC$, la somme des deux.
- Une personne averse au risque signe tant que la prime chargée reste sous la prime maximale.
- On assure les pertes grosses par rapport à ce que l'on possède. Les petites, on les garde.
:::

:::references
- [bkm-investments] couvre : l'aversion au risque, les fonctions d'utilité et la prime de risque appliquées aux placements ; en anglais, à un niveau plus avancé que ce chapitre.
- [cfa-programme] couvre : le thème Economics du niveau I ; la page décrit les thèmes, pas leur contenu ; en anglais.
:::
