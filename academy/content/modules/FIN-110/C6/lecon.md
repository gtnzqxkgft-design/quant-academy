## Cherche le tricheur {#S1}

:::presentation
Une mutuelle assure des instruments de musique et perd de l'argent. Son trésorier cherche un tricheur. Il n'y en a pas : tout le monde a dit la vérité, et suivi son intérêt. Le problème vient de ce qu'un côté sait et que l'autre ignore. Ce chapitre montre ce que cette ignorance détruit, et comment un contrat bien écrit peut la contourner.
:::

:::objectifs
- Suivre un prix qui chasse ses clients les moins risqués, et dire où il s'arrête.
- Expliquer pourquoi une banque refuse un prêt au lieu de monter son taux.
- Distinguer ce qui est caché avant la signature de ce qui l'est après.
- Régler une franchise ou une garantie pour qu'elle change une décision.
- Reconnaître un signal, et lire le choix d'un client dans un menu de contrats.
:::

Tous les personnages et tous les montants sont fictifs. Les prêts durent un an. On néglige l'impôt et l'attente.

Trois groupes de même taille assurent des flûtes de $1\,000$ €. Leur risque de vol est de $10$, $20$ ou $30$ % par an. Ils coûtent donc $100$, $200$ et $300$ € en moyenne : c'est la **prime juste** de chacun. La mutuelle ne sait pas qui est qui. Elle affiche la moyenne, $200$ €. Chacun paie jusqu'à $1{,}2$ fois ce qu'il coûte : $120$, $240$ ou $360$ €.

Le premier groupe refuse. Les deux autres coûtent $250$ € en moyenne : il manque $50$ € par contrat. La mutuelle monte à $250$ €. Le deuxième groupe, qui s'arrête à $240$, part à son tour. Il reste un groupe qui coûte $300$ €, et il manque encore $50$ €.

:::definition id=def-antiselection titre="Antisélection"
Il y a **antisélection** (*adverse selection*) quand, **avant** l'accord, un côté connaît une caractéristique que l'autre ignore, et que les conditions offertes attirent surtout les cas les moins favorables à celui qui ignore.
:::

La méthode tient en deux questions, répétées jusqu'à ce que plus personne ne parte. À ce prix, qui signe ? Et ceux-là, combien coûtent-ils en moyenne ?

:::exemple titre="Où le prix s'arrête-t-il ?"
Trois groupes de même taille coûtent $50$, $90$ et $130$ €. Chacun paie jusqu'à $1{,}6$ fois ce qu'il coûte. À quel prix le contrat tient-il ?

--- solution ---

1. Premier prix : $(50 + 90 + 130) / 3 = 90$ €. Limites : $80$, $144$ et $208$ €. Le premier groupe part.
2. Nouveau coût moyen : $(90 + 130) / 2 = 110$ €. Le deuxième va jusqu'à $144$ € : il reste.
3. Le prix se fixe à $110$ €. Un groupe sur trois n'est plus couvert.
:::

:::attention
Ajouter au prix le montant du trou ne suffit pas : la hausse fait partir d'autres clients, et le trou peut se rouvrir. Le prix ne tient que lorsque plus personne ne part. La chute ne va pas toujours jusqu'au dernier groupe. Si les groupes se ressemblent, ou s'ils craignent beaucoup le risque, le prix moyen peut tenir du premier coup.
:::

:::point id=P1 type=nombre reponse="60" unite="€"
Exemple fictif. Deux groupes de même taille coûtent $40$ et $160$ € par an à un assureur. Chacun paie jusqu'à $1{,}5$ fois ce qu'il coûte. L'assureur affiche la moyenne des deux. Combien perd-il en moyenne par contrat signé, en € ?
:::

## Basile monte le taux {#S2}

Le même mécanisme touche les prêts. Une mutuelle prête $10\,000$ €. Huit emprunteurs sur dix ont un projet sûr, qui rapportera $12\,000$ €. Deux tentent un gros coup : $14\,000$ € quatre fois sur cinq, rien sinon.

À partir de $20$ %, le projet sûr ne laisse plus rien à celui qui l'a monté : ces emprunteurs s'en vont. Les autres restent, car ils ne rendent rien quand ils échouent. À $19$ %, le prêteur encaisse $11\,424$ € par prêt en moyenne. À $25$ %, seulement $10\,000$ €.

Il a donc intérêt à rester sous ce seuil, quitte à refuser des demandes. C'est le **rationnement du crédit** : on n'obtient pas le prêt, même en offrant de payer plus. L'offre de payer plus est justement ce qui inquiète.

:::point id=P2 type=nombre reponse="5320" unite="€"
Exemple fictif. Dix emprunteurs doivent chacun rendre $5\,600$ €. Neuf le feront à coup sûr. Le dixième rendra tout une fois sur deux, rien sinon. Combien le prêteur encaisse-t-il en moyenne par prêt, en € ?
:::

## Avant la signature, et après {#S3}

Ton saxophone de $2\,000$ € est assuré en entier. Un casier à $45$ € par an ferait tomber le risque de vol de $20$ à $5$ %. Sans assurance, tu le louerais : il évite $300$ € de perte moyenne. Avec elle, il te coûte $45$ € et ne te rapporte rien.

:::definition id=def-alea-moral titre="Aléa moral"
Il y a **aléa moral** (*moral hazard*) quand, **après** l'accord, un côté choisit des actes que l'autre ne voit pas, et dont l'autre supporte une partie des conséquences.
:::

« Moral » est un mot trompeur. Personne n'est malhonnête : chacun répond à ce que le contrat lui fait perdre ou gagner. Le mot vaut pour l'assurance, les prêts, les salaires, les travaux payés à l'heure.

| | Antisélection | Aléa moral |
|---|---|---|
| Quand ? | avant l'accord | après l'accord |
| Ce qui est caché | qui il est | ce qu'il fait |
| Ce que l'on tente | trier, vérifier, se signaler | laisser une part de la perte, surveiller |

:::exemple titre="Studio ou tournée ?"
Un prêt de $10\,000$ € à $10$ %. L'emprunteur peut construire un studio, qui rapportera $12\,000$ € à coup sûr, ou partir en tournée : $18\,000$ € une fois sur deux, rien sinon.

--- solution ---

1. Le studio lui laisse $12\,000 - 11\,000 = 1\,000$ €.
2. La tournée lui laisse $0{,}5 \times (18\,000 - 11\,000) = 3\,500$ € en moyenne : il part.
3. Le prêteur n'encaisse plus que $0{,}5 \times 11\,000 = 5\,500$ € en moyenne.
4. La tournée rapporte pourtant $9\,000$ € en moyenne, moins que le studio. Il la préfère parce que l'échec est pour le prêteur.
:::

:::attention
Des clients mieux couverts qui sont volés plus souvent ne prouvent aucun des deux mécanismes. Ils étaient peut-être plus exposés **avant**. Ils ont peut-être changé **après**. Pour séparer, on cherche un changement que les clients n'ont pas choisi, par exemple un même contrat imposé aux deux groupes. Si l'écart demeure, ils étaient différents avant ; s'il disparaît, c'étaient leurs actes.
:::

:::point id=P3 type=nombre reponse="48" unite="€"
Exemple fictif. Un contrat rembourse en entier la réparation d'un téléphone, $240$ €. Son prix suppose un accident pour $5$ % des clients. Une fois couverts, ils font moins attention : $25$ %. Combien l'assureur perd-il en moyenne par contrat, en € ?
:::

## Qui paiera le casier ? {#S4}

:::definition id=def-franchise titre="Franchise"
La **franchise** (*deductible*) est la somme qui reste à la charge de l'assuré quand la perte arrive. Pour une perte $L$, une probabilité $p$ et une franchise $F$ inférieure à $L$, la prime juste devient
$$p \times (L - F).$$
:::

C'est la forme la plus simple : une somme fixe, retirée de chaque remboursement. D'autres existent, selon le contrat.

La franchise fait deux choses. Elle baisse le prix du contrat. Et elle rend sa valeur à la prudence. Si un effort coûte $c$ et fait baisser le risque de $p_2$ à $p_1$, il rapporte au client $(p_2 - p_1) \times F$ en moyenne. Celui qui ne regarde que la moyenne le fait dès que
$$F > \frac{c}{p_2 - p_1}.$$
Si ce seuil dépasse la valeur de l'objet, aucune franchise n'y suffit.

:::exemple titre="Le casier du saxophoniste"
Le casier coûte $45$ € et fait baisser le risque de $20$ à $5$ %. Quelle franchise suffit, et qui en profite ?

--- solution ---

1. Seuil : $45 / 0{,}15 = 300$ €. On choisit $400$ €.
2. Prime juste sans franchise, donc sans casier : $0{,}2 \times 2\,000 = 400$ €.
3. Avec franchise : $0{,}05 \times 1\,600 = 80$ €.
4. Le client paie en moyenne $80 + 45 + 20 = 145$ €, au lieu de $400$. C'est lui qui y gagne.
:::

Une franchise sert même quand la prudence ne change rien. L'assureur ajoute un **chargement** à la prime juste pour ses frais. Une contrebassiste a $8\,100$ € de côté. Son instrument est loué : une fois sur cinq, il est volé, et elle doit $6\,500$ €. Avec une satisfaction $\sqrt{x}$ et un chargement de $25$ %, sa note moyenne est $80$ sans contrat, $80{,}47$ en couvrant tout, et $81$ avec $3\,000$ € de franchise. Elle paie pour la perte qui ferait mal, et garde le reste.

La **garantie** (*collateral*) joue le même rôle dans un prêt : l'emprunteur perd un bien s'il ne rembourse pas. Si la tournée lui laisse $7\,000$ € une fois sur deux et qu'il perd un bien de valeur $G$ l'autre fois, elle vaut $3\,500 - 0{,}5\,G$ pour lui. À partir de $5\,000$ €, le studio à $1\,000$ € reprend l'avantage.

:::attention
La franchise ne compte que les jours de malheur. Une franchise de $45$ € ne paie pas un casier de $45$ € : le casier évite le vol $15$ fois sur $100$, pas à chaque fois. À l'inverse, une franchise énorme supprime l'assurance elle-même.
:::

:::finance sans_donnees="mécanisme général, aucun chiffre de marché"
Quand un fonds achète une entreprise, il demande souvent à la dirigeante d'y placer une partie de ses économies. Une banque qui revend ses prêts peut être tenue d'en garder une part, selon le pays. Dans les deux cas, celui qui décide sans être vu garde quelque chose à perdre.
:::

:::point id=P4 type=nombre reponse="600" unite="€"
Exemple fictif. L'entretien d'une chaudière coûte $90$ € par an. Il fait passer le risque de panne de $25$ à $10$ %. Un contrat paie la réparation, moins une franchise. À partir de quelle franchise le client fait-il l'entretien, s'il ne regarde que la moyenne, en € ?
:::

## Se faire reconnaître {#S5}

Dans un dépôt-vente, la moitié des guitares sont bonnes. Un acheteur les paierait $1\,000$ €, et leur vendeur en veut au moins $800$. Les autres valent $400$ € pour un acheteur, $300$ € pour leur vendeur. L'acheteur ne distingue rien : il offre la moyenne, $700$ €. Les bons vendeurs partent, et le prix tombe à $400$ €. Des échanges utiles aux deux côtés n'ont pas lieu.

Dire « ma guitare est bonne » ne change rien : tout le monde peut le dire. Il faut un geste que l'autre vendeur ne veut pas imiter.

:::definition id=def-signal titre="Signal"
Un **signal** est un geste volontaire, visible, fait par celui qui sait. Il informe s'il coûte assez peu à celui qui a la qualité pour qu'il le fasse, et trop à celui qui ne l'a pas.
:::

:::exemple titre="« Je vous rends votre argent »"
Le vendeur promet de rendre les $1\,000$ € si la guitare casse dans l'année. Une bonne guitare casse $5$ fois sur $100$, une guitare abîmée $70$ fois sur $100$.

--- solution ---

1. Bon vendeur : il garde $1\,000 - 0{,}05 \times 1\,000 = 950$ € en moyenne. C'est plus que $800$ : il promet.
2. Mauvais vendeur : $1\,000 - 0{,}7 \times 1\,000 = 300$ €. En se taisant, il touche $400$ : il se tait.
3. La promesse sépare les deux. Une promesse de $200$ € n'y suffirait pas : le mauvais vendeur garderait $860$ €.
:::

:::attention
Un geste cher n'est pas forcément un signal. Une place en vitrine à $100$ € coûte autant au bon vendeur qu'au mauvais : elle n'apprend rien. Une affirmation gratuite, encore moins. Et un signal n'est pas une preuve : celui qui l'envoie peut se tromper de bonne foi.
:::

:::point id=P5 type=nombre reponse="900" unite="€"
Exemple fictif. Un appareil photo d'occasion se vend $560$ € si l'acheteur est convaincu, $200$ € sinon. Un mauvais appareil tombe en panne $40$ fois sur $100$ dans l'année. Le vendeur promet une somme fixe en cas de panne. Au-dessus de quelle somme le mauvais vendeur préfère-t-il se taire, en € ?
:::

Celui qui ignore peut aussi agir.

:::definition id=def-tri titre="Tri par les contrats"
Le **tri par les contrats** (*screening*) consiste, pour celui qui ignore, à proposer un menu dont chaque ligne attire un type de client. Le choix révèle le type.
:::

Une cliente a $5\,100$ € de côté. Son violoncelle est loué : s'il est volé, elle doit $5\,000$ €. Contrat A : tout est remboursé, pour $1\,500$ €. Contrat B : $4\,000$ € de franchise, pour $200$ €. Avec une satisfaction $\sqrt{x}$, A donne $60$ à tout le monde. B donne $70$ sans vol et $30$ avec.

- À $30$ % de risque : $0{,}7 \times 70 + 0{,}3 \times 30 = 58$. Elle prend A.
- À $20$ % de risque : $0{,}8 \times 70 + 0{,}2 \times 30 = 62$. Elle prend B.

Chacune révèle son risque sans qu'on lui pose de question. Mais le menu est fragile. Si l'on ramène la franchise de B à $1\,000$ €, pour $800$ €, la cliente la plus exposée obtient environ $63{,}1$ avec B : elle y passe aussi, et l'assureur perd $400$ € sur elle en moyenne. La cliente la moins exposée doit donc rester mal couverte. C'est le prix du tri.

:::point id=P6 type=nombre reponse="48"
Exemple fictif. Une cliente a $10$ % de risque de vol. Avec un contrat à franchise, elle finira l'année avec $2\,500$ € sans vol, $900$ € avec. Avec un contrat complet, elle aura $2\,100$ € dans tous les cas, soit une satisfaction d'environ $45{,}83$. Sa satisfaction est la racine carrée de sa richesse. Combien vaut-elle en moyenne avec le contrat à franchise ?
:::

## Comme en entretien {#S6}

Trois questions suffisent pour ouvrir n'importe quel cas. Qui sait quelque chose que l'autre ignore ? Est-ce caché avant l'accord, ou après ? Qui perd de l'argent si cela tourne mal ?

Trois erreurs reviennent souvent.

- Confondre l'avant et l'après : « il a pris une assurance parce qu'il conduit mal » et « il conduit mal parce qu'il est assuré » n'appellent pas le même remède.
- Croire qu'il suffit de monter un prix ou un taux pour compenser un mauvais mélange de clients.
- Prendre une affirmation gratuite, ou un geste cher pour tous, pour un signal.

:::exemple titre="« L'assurance obligatoire règle-t-elle le problème ? »"
Deux groupes de même taille coûtent $80$ et $240$ €. Chacun paierait jusqu'à $1{,}4$ fois ce qu'il coûte. Une loi impose le contrat à tous, au prix moyen.

--- solution ---

1. **Comment y penser.** Le prix est de $160$ €, et plus personne ne peut partir : la moyenne ne bouge pas à cause des départs.
2. Le premier groupe paierait au plus $1{,}4 \times 80 = 112$ € : il perd $48$ €. Le second aurait payé $240$ € seul : il y gagne.
3. **À voix haute.** « L'obligation arrête l'antisélection, en faisant payer les moins exposés pour les autres. Elle ne fait rien contre l'aléa moral : je garderais une franchise. »
:::

Où ce modèle casse-t-il ? Il suppose une seule rencontre. Dans la vie, un assureur observe les années précédentes, une banque garde l'historique des paiements, un vendeur tient à sa réputation : l'ignorance se réduit avec le temps. Il suppose aussi que les plus exposés sont les plus demandeurs. Il arrive que ce soit l'inverse : les gens prudents peuvent s'assurer davantage **et** casser moins.

:::resume
- Antisélection : avant l'accord, on ne voit pas **qui**. Le prix moyen chasse les moins exposés.
- Prêt : un taux trop haut fait fuir les projets sûrs. Refuser peut valoir mieux que monter le taux.
- Aléa moral : après l'accord, on ne voit pas **ce qu'il fait**.
- Franchise, garantie : laisser une part de la perte à celui qui décide. Seuil : coût de l'effort divisé par la baisse du risque.
- Signal : un geste trop cher à imiter pour celui qui ment.
- Tri : un menu de contrats, où le choix de chacun dit ce qu'il est.
:::

:::references
- [cfa-programme] couvre : le thème Economics du niveau I ; la page décrit les thèmes, pas leur contenu ; en anglais.
:::
