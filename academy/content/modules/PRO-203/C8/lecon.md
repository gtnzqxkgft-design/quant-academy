## Une décision, un hasard {#S1}

:::presentation
Une maraîchère peut creuser pour trouver de l'eau chaude, ou payer 60 k€ pour en savoir plus avant de creuser. Faut-il payer ? Ce chapitre apprend à dessiner une décision, à la lire à l'envers, puis à donner un prix à ce que l'on ne sait pas encore. Tu découvriras qu'une étude juste, sérieuse et presque gratuite peut ne rien valoir, et qu'un projet très rentable en moyenne peut être une folie pour celui qui ne le tente qu'une fois.
:::

:::objectifs
- Dessiner un arbre de décision dans l'ordre où l'on apprend les choses.
- Remonter l'arbre : moyenne sur un rond, meilleure branche sur un carré.
- Calculer le prix d'une certitude, puis celui d'une étude qui se trompe parfois.
- Reconnaître une information qui ne changera aucune décision.
- Choisir quand on ne joue qu'une fois et que l'échec peut tout arrêter.
:::

Les terrains, projets, prix et probabilités de ce chapitre sont des exemples fictifs. On ignore les impôts, ainsi que le fait qu'un euro reçu plus tard vaut un peu moins qu'un euro reçu aujourd'hui. Les montants sont en milliers d'euros (k€), tous frais payés.

Notre maraîchère a $40$ % de chances de trouver de l'eau chaude. Si elle en trouve, elle gagne $300$ k€. Sinon, elle perd $150$ k€.

:::definition id=def-arbre titre="Arbre de décision"
Un **arbre de décision** (*decision tree* en anglais) se dessine de gauche à droite, dans l'ordre où l'on apprend les choses.

- Un **carré** est un choix : c'est moi qui décide.
- Un **rond** est un hasard : ses branches portent des probabilités dont la somme vaut $1$.
- Au bout de chaque branche, on écrit un montant. Ne rien faire a aussi sa branche, souvent $0$.
:::

L'arbre se dessine à l'endroit et se calcule à l'envers, en partant du bout des branches. Sur un rond, on prend la moyenne pondérée : c'est la **valeur attendue**, l'espérance des cours de probabilités (*expected value* en anglais). Sur un carré, on garde la meilleure branche. Faire la moyenne des branches d'un carré serait faire comme si l'on tirait sa décision au sort.

:::exemple titre="Forer, ou ne rien faire"
Que vaut le terrain de la maraîchère, si elle décide au mieux en regardant la moyenne ?

--- solution ---
1. Le rond « forer » : $0{,}4 \times 300 - 0{,}6 \times 150 = 120 - 90 = 30$ k€.
2. L'autre branche : ne pas forer, $0$.
3. Le carré garde la meilleure : $30$ k€. Elle fore.
:::

:::propriete id=prop-bascule titre="La bascule"
Un projet qui rapporte $G$ ou fait perdre $L$ a une valeur attendue nulle quand la chance de réussite vaut
$$p = \frac{L}{G + L}.$$
Au-dessus de cette chance, agir vaut mieux que ne rien faire, en moyenne.
:::

:::demonstration de=prop-bascule
**Idée.** Écrire que les gains et les pertes se compensent.

1. La valeur attendue vaut $pG - (1 - p)L$.
2. Elle est nulle si $pG = L - pL$, donc si $p(G + L) = L$.
3. On divise par $G + L$, qui est positif. La valeur attendue augmente avec $p$ : au-dessus de la bascule, elle est positive.
:::

Pour la maraîchère, la bascule est à $\frac{150}{450}$, un peu plus de $33$ %. Avec $40$ %, elle est au-dessus, mais de peu.

:::point id=P1 type=nombre reponse="20" unite="%"
Un hasard a trois issues possibles. La première a $45$ % de chances d'arriver, la deuxième $35$ %. Quelle est la chance de la troisième, en % ?
:::

## Le prix d'une certitude {#S2}

Avant de juger une étude, imagine une étude qui ne se trompe pas. Elle n'existe pas, mais son prix est facile à calculer, et aucune étude réelle ne peut valoir plus.

:::definition id=def-plafond titre="Prix d'une certitude"
Le **prix d'une certitude** est la différence entre deux valeurs attendues :

- celle que l'on obtient en connaissant le résultat **avant** de choisir ;
- celle de la meilleure décision possible **sans** rien savoir de plus.

C'est le prix maximal de n'importe quelle étude sur ce projet.
:::

Dans l'arbre, la certitude change l'ordre : le rond passe avant le carré. La maraîchère apprend s'il y a de l'eau, puis choisit.

:::exemple titre="Un devin infaillible"
Combien la maraîchère peut-elle payer, au plus, un devin qui ne se trompe pas ?

--- solution ---
1. Sur $100$ terrains, il en montre $40$ bons : $40 \times 300 = 12\,000$ k€.
2. Il en écarte $60$. Elle n'y creuse pas : $0$.
3. Avec lui, un terrain vaut $120$ k€ en moyenne. Sans lui, $30$ k€.
4. Prix maximal : $120 - 30 = 90$ k€. Une étude à $95$ k€ se refuse sans regarder sa précision.
:::

:::attention
« Sans étude » veut dire « avec la meilleure décision possible ». Sur un terrain à $25$ % de chances, forer perdrait $37{,}5$ k€ en moyenne : on ne forerait pas, et l'on part de $0$. Le devin vaut alors $75$ k€, et non $112{,}5$.
:::

Le devin rend l'un de deux services. Si l'on comptait renoncer, il montre les bons terrains. Si l'on comptait forer, il évite les trous à sec. Son prix est le plus haut à la bascule, là où l'on hésite le plus.

:::point id=P2 type=nombre reponse="20" unite="k€"
Exemple fictif. Un musicien prépare une tournée : $60$ % de chances de gagner $70$ k€, sinon $50$ k€ de perte. Quel est le prix maximal d'une réponse certaine, donnée avant de décider, en k€ ?
:::

## Le prix d'un indice {#S3}

Une vraie étude se trompe parfois. Celle de la géologue dit « favorable » $80$ fois sur $100$ quand l'eau est là, et $30$ fois sur $100$ quand elle n'y est pas.

:::definition id=def-indice titre="Prix maximal d'une étude"
Le **prix maximal d'une étude** est la valeur attendue avec l'étude, avant de la payer, moins la valeur attendue de la meilleure décision sans elle.

Avec l'étude, on choisit **de nouveau après chaque avis** : agir, ou renoncer.
:::

Le plus sûr est de compter sur cent terrains. Parmi les $40$ qui ont de l'eau, $32$ reçoivent un avis favorable et $8$ un avis défavorable. Parmi les $60$ secs, $18$ et $42$. Après un avis favorable, la chance d'eau est donc de $\frac{32}{50} = 64$ %, et non de $80$ %.

:::exemple titre="L'étude à 60 k€"
La géologue demande $60$ k€. Faut-il accepter ?

--- solution ---
1. Avis favorable : $32$ terrains avec de l'eau, $18$ sans. Forer rapporte $32 \times 300 - 18 \times 150 = 6\,900$ k€.
2. Avis défavorable : $8$ avec, $42$ sans. Forer donnerait $8 \times 300 - 42 \times 150 = -3\,900$ k€. On renonce : $0$.
3. Par terrain : $\frac{6\,900 + 0}{100} = 69$ k€.
4. Sans étude : $30$ k€. Prix maximal : $69 - 30 = 39$ k€. À $60$, c'est non.
:::

:::propriete id=prop-raccourci titre="Échecs évités, occasions manquées"
Si l'on aurait agi sans étude, et si l'on renonce après un avis défavorable, le prix maximal de l'étude vaut
$$\frac{e \times L - m \times G}{100},$$
où $e$ est le nombre d'échecs évités et $m$ le nombre de réussites manquées, sur cent cas.
:::

:::demonstration de=prop-raccourci
**Idée.** Les deux chemins ne diffèrent que sur les avis défavorables.

1. Après un avis favorable, on agit dans les deux cas : le résultat est le même.
2. Après un avis défavorable, on n'agit plus. On ne subit plus les échecs, chacun à $L$, et l'on perd les réussites, chacune à $G$.
3. La différence, partagée entre cent cas, est le prix maximal. Ici : $\frac{42 \times 150 - 8 \times 300}{100} = 39$ k€.
:::

:::attention
Comparer le prix de l'étude à **une** perte évitée est trompeur. L'étude se paie à chaque fois. Le trou n'est évité que $42$ fois sur $100$.
:::

:::point id=P3 type=nombre reponse="10.2" unite="k€" tolerance="0.05"
Exemple fictif. Un projet a une chance sur deux de rapporter $90$ k€, sinon il en coûte $60$. Sans enquête, on se lance : $15$ k€ en moyenne. Sur $100$ projets, une enquête donne un avis favorable à $36$ bons et à $12$ mauvais. Après un avis défavorable, on renonce. Quel est le prix maximal de l'enquête, en k€ ?
:::

## L'avis qui ne change rien {#S4}

Prenons un terrain bien meilleur, à $80$ % de chances, et la même étude. Sur cent terrains, $30$ reçoivent un avis défavorable : $16$ avec de l'eau, $14$ sans. Forer quand même y rapporte $\frac{16 \times 300 - 14 \times 150}{30} = 90$ k€ en moyenne. On fore donc après un avis favorable, et aussi après un avis défavorable. L'étude ne vaut rien, même si elle est sérieuse.

:::definition id=def-inutile titre="Information sans valeur pour décider"
Une information vaut $0$ pour une décision si, quelle que soit la réponse, on fait le même choix.

Deux questions suffisent. Que ferais-je si la réponse était bonne ? Que ferais-je si elle était mauvaise ?
:::

Une information arrive aussi trop tard quand la décision est déjà prise. Une étude livrée en mars ne peut rien pour un forage de février.

À l'inverse, une étude qui se trompe presque à chaque fois a de la valeur : il suffit de faire le contraire de ce qu'elle dit. Ce qui ne vaut rien, c'est un avis qui ne dépend pas de la réalité, ou que l'on n'écoutera pas.

:::finance sans_donnees="mécanisme d'un audit d'acquisition, avec des montants fictifs"
Avant de racheter une société, l'acheteur paie souvent un **audit d'acquisition** (*due diligence* en anglais). Exemple fictif : le rachat rapporte $6$ M€, sauf une fois sur dix, où les comptes cachent un trou et où il en coûte $30$. Sans audit, le rachat vaut $0{,}9 \times 6 - 0{,}1 \times 30 = 2{,}4$ M€. Avec un audit infaillible, on ne signe que les bons dossiers : $5{,}4$ M€. L'audit vaut donc au plus $3$ M€. Dans la réalité, il sert aussi à renégocier le prix ou à obtenir une garantie, ce que ce calcul ne compte pas.
:::

:::attention
« Mieux vaut trop d'informations que pas assez » est faux dès qu'elles coûtent de l'argent ou du temps. Avant d'en commander une, demande quelle réponse te ferait changer d'avis.
:::

:::point id=P4 type=nombre reponse="0" unite="k€"
Exemple fictif. Une boulangère va ouvrir une seconde boutique, car c'est rentable en moyenne. On lui propose un test de quartier. Après un **mauvais** test, il resterait une chance sur deux de gagner $90$ k€, sinon elle en perdrait $40$. Quel est le prix maximal de ce test pour sa décision, en k€ ?
:::

## Une seule fois {#S5}

La valeur attendue décrit ce qui arrive en moyenne sur beaucoup de cas. La maraîchère ne fera qu'un forage. Si elle ne possède que $100$ k€ et doit payer $150$ k€ en cas d'échec, elle ferme six fois sur dix. La moyenne de $+30$ k€ est juste, et elle ne suffit pas.

:::definition id=def-survivre titre="Décider quand on ne joue qu'une fois"
1. **Écarter** les options dont le pire cas est insupportable.
2. **Transformer** : partager le projet, l'étaler, l'essayer en petit.
3. **Comparer** les valeurs attendues des options qui restent.
:::

Partager change beaucoup de choses. Cinquante forages sans lien entre eux, mis en commun, finissent en perte s'ils comptent $16$ réussites ou moins. La loi binomiale donne $15{,}6$ %, contre $60$ % pour un forage seul.

:::exemple titre="Trois parts égales"
La maraîchère a $100$ k€ et doit en garder $40$. Peut-elle prendre un tiers du grand forage ?

--- solution ---
1. Elle peut perdre au plus $100 - 40 = 60$ k€.
2. Un tiers du forage : $+100$ k€ ou $-50$ k€. Le pire cas est supportable.
3. Valeur attendue de sa part : $0{,}4 \times 100 - 0{,}6 \times 50 = 10$ k€, soit un tiers de $30$. C'est mieux que rien.
:::

:::attention
Mettre des projets en commun ne protège que si leurs hasards sont séparés. Cinquante forages au-dessus d'une même nappe réussissent ou échouent ensemble : la probabilité de perte remonte à $60$ %.
:::

:::point id=P5 type=nombre reponse="30" unite="%"
Exemple fictif. Un artisan peut perdre au plus $24$ k€. Un projet fait perdre $80$ k€ s'il échoue. Quelle part de ce projet peut-il prendre au plus, en % ?
:::

## Comme en entretien {#S6}

Devant une question de décision, dessine d'abord : un carré pour ce que tu choisis, un rond pour ce que tu subis. Donne ensuite un nombre, puis la phrase qui dit ce qu'il suppose. Un recruteur attaque souvent l'hypothèse, pas le calcul.

:::exemple titre="« D'où sortent vos 40 % ? »"
La maraîchère refuse l'étude à $60$ k€ en s'appuyant sur $40$ % de chances d'eau. Et si cette chance était fausse ?

--- solution ---
1. Une étude vaut le plus à la bascule, ici à $\frac13$, là où forer et renoncer valent tous deux $0$.
2. Sur $300$ terrains, $100$ ont de l'eau. Avis favorables : $80$ avec de l'eau, $0{,}3 \times 200 = 60$ sans.
3. Avec l'étude : $\frac{80 \times 300 - 60 \times 150}{300} = 50$ k€ par terrain. Sans elle : $0$.
4. L'étude vaut donc $50$ k€ au plus, quelle que soit la chance d'eau. À $60$, la réponse reste non.
:::

:::attention
Une valeur attendue positive n'oblige personne à accepter. Une banque qui prend des centaines de risques sans lien entre eux peut se fier à la moyenne. Une personne qui jouerait tout ce qu'elle possède sur un seul projet ne le peut pas.
:::

:::resume
- Carré : je choisis, je garde la meilleure branche. Rond : je subis, je fais la moyenne.
- Bascule : perte divisée par (gain plus perte).
- Prix d'une certitude : valeur en sachant tout, moins valeur sans rien savoir. C'est le plafond de toute étude.
- Prix maximal d'une étude : valeur avec elle, moins valeur sans elle. Raccourci, si l'on aurait agi : échecs évités moins occasions manquées.
- Une information qui ne change aucune décision, ou qui arrive trop tard, vaut $0$.
- Une seule fois : écarter l'insupportable, partager, puis comparer les moyennes.
:::

:::references
- [mit-15-060] couvre : les arbres de décision et la valeur d'une information, dans un cours de gestion fondé sur les données (en anglais).
:::
