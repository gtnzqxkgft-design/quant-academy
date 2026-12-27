## Un kilo d'essence {#S1}

:::presentation
Une marque de baskets annonce une belle baisse de ses émissions. Tous ses pourcentages sont exacts. Permettent-ils le titre qu'on veut en tirer ? Pour répondre, il faut quatre questions : d'où sort ce nombre de tonnes, qui a émis, par paire ou en tout, et qu'est-ce qui manque ? Aucune connaissance du climat n'est demandée : une multiplication, deux pourcentages et un peu de méfiance dans les deux sens suffisent.
:::

:::objectifs
- Calculer une émission à partir d'une quantité relevée et d'un facteur, dans la bonne unité.
- Ranger une émission dans l'un des trois périmètres, et repérer une tonne comptée deux fois.
- Choisir entre un total et une intensité, et trouver la croissance qui efface une baisse.
- Comparer deux années à contour constant, et chiffrer ce qu'une déclaration laisse vide.
:::

Toutes les entreprises de ce chapitre sont des exemples fictifs. Les facteurs d'émission sont inventés et arrondis pour l'exercice. Une seule exception : la combustion, qui se calcule avec de vraies masses.

Brûle un kilo d'essence. On s'attend à voir sortir un kilo de $\mathrm{CO_2}$, au plus. Il en sort environ trois, sans compter la vapeur d'eau. L'essence contient surtout du carbone ; en brûlant, chaque atome de carbone repart avec deux atomes d'oxygène, pris dans l'air.

:::exemple titre="D'où viennent les deux kilos de plus"
On prend l'octane, $\mathrm{C_8H_{18}}$, comme modèle de l'essence, et on suppose qu'il brûle entièrement. Masses molaires, en g/mol : carbone $12$, hydrogène $1$, oxygène $16$. Combien de $\mathrm{CO_2}$ pour un kilo ?

--- solution ---
1. Une mole d'octane pèse $8 \times 12 + 18 \times 1 = 114$ g.
2. Ses huit carbones donnent huit moles de $\mathrm{CO_2}$, de $12 + 2 \times 16 = 44$ g chacune : $352$ g.
3. Par gramme brûlé, comme par kilo : $352 / 114 \approx 3{,}09$. Un kilo d'octane donne $3{,}09$ kg de $\mathrm{CO_2}$.
4. Vérification : la différence, $2{,}09$ kg, est de l'oxygène de l'air, moins un peu d'hydrogène parti en vapeur d'eau.
:::

Personne ne pèse la fumée d'une usine. On relève ce qu'elle a brûlé, et on multiplie.

:::definition id=def-facteur titre="Émission = activité × facteur"
L'**activité** $q$ est une quantité que l'on relève : des litres, des kWh, des kilomètres. Le **facteur d'émission** $f$ dit combien de gaz part dans l'air pour une unité d'activité. L'émission totale est
$$T = q \times f.$$
Les autres gaz sont convertis en la quantité de $\mathrm{CO_2}$ qui aurait le même effet : on parle de **tonne de CO₂ équivalent**, notée CO₂e. Dans la suite, « tonne » ou « t » veut dire cela.
:::

Deux pièges d'unité reviennent sans cesse. Le facteur est souvent en grammes ou en kilos, alors que les rapports parlent en tonnes : $1$ t $= 1\,000$ kg $= 1\,000\,000$ g. Et pour un transport, l'activité compte deux choses à la fois. Une tonne portée sur un kilomètre fait une tonne-kilomètre, notée t·km.

:::exemple titre="Le même carton, par la route ou par les airs"
Une usine envoie $500$ t de baskets à $1\,200$ km. Facteurs inventés : camion, $0{,}1$ kg par t·km ; avion, $1$ kg par t·km. Que devient l'émission si l'on change de moyen de transport ?

--- solution ---
1. Activité : $500 \times 1\,200 = 600\,000$ t·km. Elle ne dépend pas du moyen choisi.
2. En camion : $600\,000 \times 0{,}1 = 60\,000$ kg, soit $60$ t.
3. En avion : $600\,000 \times 1 = 600\,000$ kg, soit $600$ t.
4. Les baskets n'ont pas changé, le trajet non plus. Seul le facteur a été multiplié par dix.
:::

:::attention
Un même compteur peut donner deux résultats justes. Pour l'électricité, le **facteur du réseau** décrit les centrales de la région, et le **facteur du contrat** décrit le producteur choisi. Avec $3\,000\,000$ kWh, un réseau à $300$ g et un contrat à $20$ g, l'atelier déclare $900$ t ou $60$ t. Personne ne se trompe, à condition d'écrire lequel on a pris, et de garder le même d'une année à l'autre.
:::

:::point id=P1 type=nombre reponse="140" unite="t"
Exemple fictif. Une piscine brûle $70\,000$ m³ de gaz dans l'année. Facteur inventé : $2$ kg par m³. Combien de tonnes émet-elle ?
:::

## Qui a émis ? {#S2}

Un camion peint aux couleurs d'une marque passe dans la rue. Sa fumée est-elle celle de la marque ? La peinture ne répond pas. Il faut savoir qui l'exploite. La règle de calcul la plus répandue, le *GHG Protocol* (protocole des gaz à effet de serre), range tout en trois cases à partir de cette question.

:::definition id=def-perimetres titre="Les trois périmètres"
Pour une entreprise donnée :

- **périmètre 1** (*scope 1*) : les émissions directes, ce qui brûle ou s'échappe de ce qu'elle **exploite** ;
- **périmètre 2** : la production de l'**énergie qu'elle achète**, électricité ou chaleur ;
- **périmètre 3** : toutes les autres émissions indirectes, chez ses fournisseurs avant elle, chez ses clients après elle, et autour d'elle, comme les trajets de ses salariés.
:::

Une seule entreprise, trois cases. Le périmètre 3 l'entoure : il va des matières premières à la fin de vie du produit.

Deux questions suffisent pour classer. Est-ce que cela brûle, ou fuit, chez elle ? Alors c'est le périmètre $1$ : la chaudière, la camionnette, mais aussi le gaz réfrigérant qui s'échappe d'une climatisation sans brûler. Sinon, est-ce une énergie qu'elle achète ? Alors c'est le périmètre $2$. Tout le reste va dans le $3$.

:::exemple titre="Dix camions changent de propriétaire"
Une marque de bottes déclare $2\,600$ t en périmètre $1$, dont $900$ pour ses camions, et $31\,000$ t en périmètre $3$. Elle vend les camions à un transporteur, qui fait pour elle les mêmes trajets. Que deviennent ses nombres ?

--- solution ---
1. Elle n'exploite plus les camions : périmètre $1$, $2\,600 - 900 = 1\,700$ t.
2. Le transporteur est devenu un fournisseur : périmètre $3$, $31\,000 + 900 = 31\,900$ t.
3. La somme des deux ne bouge pas : $33\,600$ t avant, $33\,600$ t après.
4. L'affiche « émissions directes : $-35$ % » serait vraie, car $900 / 2\,600 \approx 34{,}6$ %. L'air, lui, reçoit autant qu'avant.
:::

Un inventaire dit à quelles émissions une entreprise est **liée**. Il ne partage pas les tonnes du monde entre les entreprises comme on partage un gâteau. La même fumée peut donc apparaître chez plusieurs.

:::exemple titre="Une cheminée, deux déclarations de plus"
Une centrale vend tout son courant à deux usines, qui n'en achètent pas ailleurs. Les usines déclarent $600\,000$ t et $250\,000$ t en périmètre $2$. On néglige les pertes dans les câbles. Combien de tonnes sont vraiment parties dans l'air, et combien en trouve-t-on en additionnant les trois sociétés ?

--- solution ---
1. Les usines se partagent la fumée de la centrale : $600\,000 + 250\,000 = 850\,000$ t. C'est aussi le périmètre $1$ de la centrale.
2. La somme des trois déclarations vaut $850\,000 + 850\,000 = 1\,700\,000$ t.
3. Chaque tonne y figure deux fois. Dans les comptes d'un groupe, on efface les ventes entre filiales. Ici, personne n'a rien effacé.
:::

Une seule fumée, comptée une fois en périmètre 1 et une fois en périmètre 2. Aucune des trois sociétés ne se trompe ; c'est l'addition qui ne dit pas ce que l'air a reçu.

:::point id=P2 type=ensemble forme=numeros reponse="{2 ; 6}"
Exemple fictif, inventaire d'une marque de chaussures. 1 : le gazole de ses camionnettes. 2 : l'électricité de son siège. 3 : la fabrication de la colle achetée. 4 : le fioul de la chaudière d'un atelier. 5 : les vols de ses acheteurs. 6 : la chaleur achetée au réseau de la ville. Quelles lignes vont dans son périmètre $2$ ? Écris les numéros.
:::

## Par paire, ou en tout ? {#S3}

La marque A déclare $60\,000$ t, la marque B $9\,000$ t. Laquelle vend la paire qui émet le moins ? On ne peut pas répondre : il manque le nombre de paires. Si A en vend $6$ millions et B un demi-million, une paire de A émet $10$ kg et une paire de B en émet $18$.

:::definition id=def-intensite titre="Total et intensité"
Le **total** $T$ répond à « combien part dans l'air ? ». L'**intensité** répond à « combien pour une unité ? » :
$$I = \frac{T}{\text{volume}}.$$
Une intensité s'annonce toujours avec son diviseur : par paire, par tonne produite, par euro de ventes.
:::

Le total sert à dire ce que l'air reçoit, ou à vérifier une promesse faite en tonnes. L'intensité sert à comparer deux produits, ou deux façons de fabriquer. Entre un chausseur et un brasseur, qui n'ont ni paire ni bouteille en commun, il reste l'intensité par euro de ventes : des investisseurs s'en servent pour comparer des métiers différents. Aucun de ces nombres n'est la « vraie » mesure : chacun répond à une question.

:::attention
L'intensité **par euro** bouge dès que les prix bougent. Une marque émet $48\,000$ t pour $400$ M€ de ventes, soit $120$ t par M€, ou $120$ g par euro : c'est le même nombre. Elle augmente ses prix de $20$ %, vend les mêmes paires et émet les mêmes tonnes. Son intensité par euro tombe à $48\,000 / 480 = 100$ t par M€, soit $-16{,}7$ %. Pas une tonne de moins.
:::

Voici la question centrale du chapitre. Chaque paire émet moins, mais on en vend plus : qui gagne ?

:::propriete id=prop-seuil titre="La règle du seuil"
L'intensité baisse de la part $x$, avec $0 < x < 1$, et le volume augmente de la part $g$, avec $g \geq 0$. Le total baisse si, et seulement si,
$$g < \frac{x}{1 - x}.$$
:::

:::demonstration de=prop-seuil
**Idée.** On regarde par quel nombre le total est multiplié, et on cherche quand ce nombre passe sous $1$.

1. Le total est un produit : volume fois intensité. Le volume est multiplié par $1 + g$, l'intensité par $1 - x$. Le total est donc multiplié par $(1 - x)(1 + g)$.
2. Il baisse exactement quand ce multiplicateur est plus petit que $1$ : $(1 - x)(1 + g) < 1$.
3. Une baisse reste sous $100$ % : $1 - x$ est positif. On divise les deux membres par ce nombre sans changer le sens de l'inégalité : $1 + g < \dfrac{1}{1 - x}$.
4. On retire $1$ de chaque côté : $g < \dfrac{1}{1 - x} - 1 = \dfrac{1 - (1 - x)}{1 - x} = \dfrac{x}{1 - x}$.
5. Chaque étape peut se lire dans l'autre sens. Les deux phrases disent donc la même chose.
:::

Cette formule est déjà connue : c'est la hausse qui ramène une action à son prix de départ après une baisse. Le problème est le même, avec des paires à la place d'un cours.

:::python
```python
for baisse in [5, 15, 20, 50, 80]:
    x = baisse / 100
    print(f"{baisse} % de moins par paire : seuil {100 * x / (1 - x):.1f} %")
```

```sortie
5 % de moins par paire : seuil 5.3 %
15 % de moins par paire : seuil 17.6 %
20 % de moins par paire : seuil 25.0 %
50 % de moins par paire : seuil 100.0 %
80 % de moins par paire : seuil 400.0 %
```
:::

Pour une petite baisse, le seuil vaut presque la baisse. Pour une grande, il s'envole : passer de $75$ à $80$ % de baisse fait passer la croissance permise de $300$ à $400$ %. La règle se lit aussi à l'envers : pour vendre quatre fois plus de paires, soit $+300$ %, sans émettre davantage, chaque paire doit émettre $75$ % de moins.

:::exemple titre="Le total de Trottival"
Trottival émet $16$ % de moins par paire et vend $25$ % de paires en plus. Son total baisse-t-il ?

--- solution ---
1. Seuil : $\dfrac{0{,}16}{0{,}84} \approx 0{,}190$, soit $19{,}0$ %.
2. La croissance, $25$ %, dépasse ce seuil : le total monte.
3. De combien ? $0{,}84 \times 1{,}25 = 1{,}05$, soit $+5$ %.
4. Vérification en tonnes : $4$ millions de paires à $12{,}5$ kg font $50\,000$ t ; $5$ millions à $10{,}5$ kg font $52\,500$ t.
:::

:::point id=P3 type=nombre reponse="38.9" unite="%" tolerance="0.05"
Exemple fictif. Une marque de robes réduit de $28$ % l'émission de chaque robe. En dessous de quelle hausse du nombre de robes son total baisse-t-il, en % ? Arrondis au dixième.
:::

## Ce que le rapport ne dit pas {#S4}

Une marque de bottes affiche « $-42{,}5$ % dans nos ateliers et nos bureaux » : $8\,000$ t, puis $4\,600$ t. Une note, page 84, précise qu'un atelier a été vendu entre les deux. Il émettait $3\,000$ t.

:::definition id=def-contour titre="Contour, et comparaison à contour constant"
Le **contour** d'un inventaire est la liste des sites et des filiales que l'on compte. Comparer deux années **à contour constant**, c'est compter les mêmes sites les deux années. Les rapports écrivent « à périmètre constant ». On garde ici le mot contour, pour ne pas le confondre avec les périmètres $1$, $2$ et $3$.
:::

On ne compare que les sites comptés les deux années. Un site vendu fait baisser le nombre publié pour « nos ateliers et nos bureaux », même si les sites gardés n'ont rien changé. S'il travaille encore pour la marque, ses tonnes passent dans le périmètre $3$.

:::exemple titre="Le retirer, ou le remettre"
L'atelier vendu coud toujours pour la marque. En 2025, chez son nouveau propriétaire, il a émis $2\,800$ t. Quelle est la baisse à contour constant ?

--- solution ---
1. Première façon, retirer l'atelier des deux années : $8\,000 - 3\,000 = 5\,000$ t, puis $4\,600$ t. Variation : $-400 / 5\,000 = -8$ %.
2. Seconde façon, le remettre dans la seconde année : $8\,000$ t, puis $4\,600 + 2\,800 = 7\,400$ t. Variation : $-600 / 8\,000 = -7{,}5$ %.
3. Les deux comparaisons sont justes. Elles ne comptent pas les mêmes sites : il faut écrire laquelle on a faite.
4. Aucune ne redonne les $42{,}5$ % de l'affiche, qui comptait une vente comme une économie.
:::

L'erreur marche aussi dans l'autre sens. Une marque de bottines rachète son teinturier, qui ne travaillait que pour elle. Ses émissions directes passent de $5\,000$ à $11\,000$ t. Rien de nouveau ne part dans l'air : $6\,000$ t sont passées du périmètre $3$ au périmètre $1$.

:::point id=P4 type=nombre reponse="-8.9" unite="%" tolerance="0.05"
Exemple fictif. Les sites d'un fabricant de gants ont émis $7\,200$ t, puis $5\,100$ t l'année suivante. Entre les deux, il a vendu un entrepôt qui comptait pour $1\,600$ t la première année. À contour constant, sur les sites gardés, de combien ses émissions varient-elles, en % ? Arrondis au dixième, avec le signe.
:::

Reste la donnée la plus discrète : celle qui n'est pas là. Dans un tableau, une case peut dire « non évalué ». Ce n'est pas un zéro. C'est une émission qui existe, et dont personne n'a donné la taille.

:::definition id=def-manque titre="Une case « non évalué »"
Quand une catégorie n'est pas évaluée, la somme des autres est un **minimum**. On écrit « au moins », et on nomme la catégorie absente. Pour comparer deux années, on garde seulement les catégories remplies **les deux** fois.
:::

:::exemple titre="La baisse qui venait d'une ligne effacée"
Le périmètre $3$ d'une marque passe de $50\,000$ t à $45\,000$ t. L'an dernier, il comptait $8\,000$ t de transport ; cette année, le transport est « en cours d'évaluation, non compté ». Que s'est-il passé sur le reste ?

--- solution ---
1. Le total publié baisse de $5\,000 / 50\,000 = 10$ %.
2. Sans le transport, l'an dernier : $50\,000 - 8\,000 = 42\,000$ t.
3. Cette année, le transport n'y est déjà pas : $45\,000$ t.
4. À catégories égales : $45\,000 / 42\,000 \approx 1{,}071$, soit $+7{,}1$ %. La baisse affichée cachait une hausse.
:::

On peut parfois estimer ce qui manque. Des fournisseurs qui pèsent $60$ % des achats ont répondu, pour $24\,000$ t. Si les autres émettent autant par euro acheté, l'ensemble fait $24\,000 / 0{,}6 = 40\,000$ t. Ce « si » doit suivre le nombre partout où il va.

:::definition id=def-cinq titre="Cinq questions avant de croire, ou de rejeter"
1. Quelles catégories **manquent** ?
2. Même **contour** et même méthode que l'an dernier ?
3. Mesuré, ou **estimé** ?
4. Facteur du **réseau**, ou du **contrat** ?
5. Avant, ou après des **crédits de compensation** ? (L'entreprise paie un projet ailleurs, puis soustrait ses tonnes. L'inventaire se lit avant cette soustraction.)
:::

:::attention
Ces questions servent dans les deux sens. Un inventaire qui se complète grossit : ajouter une catégorie fait monter le total, sans qu'une machine de plus ait tourné. Une entreprise qui publie davantage de lignes peut donc paraître plus émettrice que sa voisine, qui en a laissé la moitié vide.
:::

:::finance sans_donnees="exercice de lecture d'un rapport au choix, aucune donnée chiffrée reprise ici"
Un analyste lit la déclaration d'une société avant de chiffrer ce qu'elle pourrait lui coûter. Il note trois totaux et leur année, les catégories absentes, la phrase sur les sites achetés ou vendus. Le site info-financiere.gouv.fr rassemble les rapports publiés par les sociétés cotées en France. On compare une société à elle-même avant de la comparer à une autre : deux entreprises remplissent rarement les mêmes lignes.
:::

:::point id=P5 type=nombre reponse="36000" unite="t"
Exemple fictif. Les fournisseurs qui ont répondu pèsent $75$ % des achats d'une marque et ont émis $27\,000$ t pour elle. En supposant que les autres émettent autant par euro acheté, combien de tonnes pour l'ensemble de ses fournisseurs ?
:::

## Comme en entretien {#S5}

En entretien, on te tend rarement un inventaire complet. On te tend une phrase et un pourcentage. La bonne réaction tient en trois mots : **de quoi ?** (un total, une intensité, et par quoi), **sur quel contour ?** (quels sites ; et les mêmes lignes sont-elles remplies ?), **comparé à quoi ?** (quelle année, quel concurrent, quelle situation sans).

:::exemple titre="Le dossier Trottival"
Trottival annonce « $-40$ % dans nos ateliers et nos bureaux » et « $-16$ % par paire, fournisseurs compris ». En tonnes, périmètres $1$, $2$ et $3$ : $6\,000$, $4\,000$ et $40\,000$ en 2023 ; $2\,500$, $3\,500$ et $46\,500$ en 2025. Un atelier vendu en 2024 travaille toujours pour elle : ses $3\,800$ t de 2025 sont dans le périmètre $3$. Le transport n'est évalué aucune des deux années. Que peut-on imprimer ?

--- solution ---
**Comment y penser.** Chaque pourcentage est exact ; on cherche à quelle question il répond.

1. $-40$ % : les périmètres $1$ et $2$ passent de $10\,000$ à $6\,000$ t. Mais un atelier est sorti du contour. Remis dans la seconde année : $6\,000 + 3\,800 = 9\,800$ t, soit $-2$ %.
2. $-16$ % : une paire passe de $12{,}5$ à $10{,}5$ kg. C'est exact, et c'est une intensité.
3. Total déclaré : $50\,000$ t, puis $52\,500$ t, soit $+5$ %.
4. Le transport manque : ces totaux sont des minimums.

**À voix haute.** « Chaque paire émet $16$ % de moins, mais Trottival en vend $25$ % de plus : le total déclaré monte de $5$ %, et le transport n'y figure pas. Les $40$ % viennent presque tous d'un atelier vendu. »
:::

Le communiqué montrait la petite part, celle qui rétrécit. La grande, chez les fournisseurs et les clients, a grandi davantage : de $40\,000$ à $46\,500$ t.

:::exemple titre="Quand le total monte, et que l'air y gagne"
Une paire de la marque A émet $10$ kg, une paire de B en émet $18$. Un million de clients quittent B pour A. Le total de A monte : faut-il s'en plaindre ?

--- solution ---
**Comment y penser.** Le total de A ne dit rien de ce que ses ventes remplacent. On compte les deux marques.

1. A : $+10\,000$ t. B : $-18\,000$ t. Ensemble : $-8\,000$ t.
2. Si les paires de A s'ajoutaient sans rien remplacer, on aurait $+10\,000$ t. Le même total de A raconte deux histoires.

**À voix haute.** « Le total de A monte parce que ses paires remplacent des paires qui émettent plus. Pour juger, il me faut savoir ce que ses ventes remplacent. »
:::

:::resume
- Émission $=$ activité $\times$ facteur, $T = q \times f$. Vérifie si le facteur est en grammes ou en kilos.
- Périmètre $1$ : ce qui brûle ou fuit chez elle. $2$ : l'énergie achetée. $3$ : tout le reste, avant et après elle. La même tonne peut figurer chez plusieurs.
- Le total dit ce que l'air reçoit, l'intensité compare des produits. Toujours dire « par quoi ».
- Le total baisse si $g < \dfrac{x}{1 - x}$.
- On compare les mêmes sites et les mêmes lignes. « Non évalué » n'est pas zéro.
- Un nombre exact peut répondre à une autre question que la tienne : ni le croire trop vite, ni le rejeter trop vite.
:::

:::references
- [info-financiere] couvre : où trouver le rapport annuel d'une société cotée en France, pour le travail à faire hors de l'écran.
- [cfa-programme] couvre : les thèmes du programme d'analyse financière, sans leur contenu.
- [openstax-finance] couvre : l'analyse des comptes d'une société, en anglais ; les émissions n'y sont pas traitées ici.
:::
