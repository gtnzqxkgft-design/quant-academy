## Une machine sans nom {#S1}

:::presentation
Ce chapitre ouvre l'atelier. On y voit comment se fabrique un mot, avec des pièces que tu connais déjà. On le teste à voix haute. On regarde qui l'a poussé : un homme avec une lettre, des fermiers en colère, une commission. Puis on se demande combien de temps il vivra, et si la machine qui compte sait reconnaître une faute d'impression.
:::

:::objectifs
- Nommer quatre recettes, et compter les mots qu'elles donnent.
- Tester un mot avant de le proposer.
- Expliquer qui fait vivre un mot, et calculer une propagation simple.
- Estimer une durée de vie, et repérer les fausses naissances.
:::

## Des recettes pour un mot neuf {#S2}

:::definition id=def-recettes titre="Quatre recettes"
La **dérivation** ajoute un préfixe ou un suffixe : « relire ». La **composition** réunit deux mots : « porte-clés ». Le **mot-valise** les fond en perdant des morceaux : « pourriel ». Le **nom propre** devient un nom ou un verbe : « boycotter ».
:::

:::exemple titre="Le 16 avril 1955"
IBM France cherche un nom français pour sa machine. Jacques Perret, à qui l'on demande conseil, répond par une lettre. Il propose « ordinateur ». A-t-il inventé le mot ?

--- solution ---

Pas tout à fait. Le dictionnaire de Littré le donnait comme adjectif, pour Dieu qui met de l'ordre dans le monde. Il lui a donné un nouveau travail. C'est une cinquième recette, et la moins chère : reprendre un mot qui dort. L'entreprise l'a d'abord gardé pour elle, puis elle l'a laissé à tous, après quelques mois.
:::

:::python
```python
def valise(a, b):
    for k in range(len(b), 0, -1):
        if a.endswith(b[:k]):
            return a + b[k:]
    return a + b

print(valise("motel", "elan"))
print(valise("bus", "usine"))
print(valise("pain", "chat"))
```
```sortie
motelan
busine
painchat
```
:::

:::exemple titre="Lire la sortie"
Le programme cherche les lettres communes, et ne les écrit qu'une fois. Que lui manque-t-il pour inventer un bon mot ?

--- solution ---

Une raison de l'inventer. Il ne sait pas ce qu'est un motel, ni un élan. Il emboîte. Un « motélan » pourrait être un hôtel pour élans, et c'est nous qui venons d'y penser.
:::

:::attention
Une recette ne garantit rien. Presque tous les mots possibles ne seront jamais dits.
:::

:::point id=P1 type=nombre unite="mots" reponse="90"
Un atelier fictif a 4 préfixes, 6 bases et 2 suffixes. Un mot prend une base, avec ou sans préfixe, avec ou sans suffixe. Combien de mots possibles ?
:::

## Un bon mot se teste {#S3}

:::definition id=def-tests titre="Quatre tests"
**Se dit-il** facilement ? **S'écrit-il** sans hésiter ? **A-t-il un verbe**, un pluriel, des enfants ? **Que fait-il entendre** d'autre ? Ce sont les questions de ce cours, et non une règle officielle.
:::

:::exemple titre="Combinateur, le recalé"
Jacques Perret avait aussi pensé à « systémateur » et à « combinateur ». Il écarte le second à cause de sous-entendus familiers. Était-ce sérieux ?

--- solution ---

Oui. Un nom de machine sera dit mille fois par jour, dans des bureaux, par des gens fatigués. S'il fait rire de travers une seule fois, on ne retiendra que cela. Un bon mot se teste sur ce qu'il veut dire, et aussi sur ce qu'il ne veut pas dire.
:::

:::exemple titre="L'atelier du dernier bus"
Il n'y a pas de mot pour « la peur de rater le dernier bus ». Essaie une recette, puis une autre.

--- solution ---

Avec un suffixe : « derbussite ». Cela se dit, et cela ressemble à une maladie. En mot-valise : « angoibus », fait d'angoisse et de bus. Il n'a pas de verbe, mais on le comprend presque. Le meilleur essai est de le placer dans une phrase, ce soir, devant quelqu'un qui regarde sa montre.
:::

:::attention
Demander « est-ce que tu aimes ce mot ? » mesure la politesse. L'employer sans prévenir mesure le mot.
:::

:::point id=P2 type=nombre unite="mots" reponse="30"
250 idées de mots, fictives. 60 % se disent bien. Parmi ceux-là, 20 % ont un verbe facile. Combien passent les deux tests ?
:::

## Qui le pousse ? {#S4}

:::definition id=def-adopte titre="Un mot adopté"
Un mot existe quand **des gens l'emploient entre eux et se comprennent**. Le dictionnaire le **constate** ensuite. Une autorité peut **recommander** un mot, et l'imposer seulement à ses propres services.
:::

:::exemple titre="L'homme devenu verbe"
Irlande, comté de Mayo, septembre 1880. Les fermiers demandent une baisse de loyer. Le régisseur, Charles Boycott, refuse. Tout le monde cesse de lui parler et de travailler pour lui. 57 volontaires viennent récolter, protégés par 900 soldats. Qui a fabriqué le verbe ?

--- solution ---

Tous ceux qui racontaient l'histoire. En moins d'un an, son nom était un mot connu partout. Personne ne l'a décidé. Il y avait une chose nouvelle à nommer, un nom court, et beaucoup de gens qui en parlaient en même temps.
:::

:::exemple titre="Courriel, un mot recommandé"
« Courriel » est fait de courrier et d'électronique. En France, une liste de juin 2003 le recommande, et remplace celle de décembre 1997. Es-tu obligé de l'employer ?

--- solution ---

Non. L'obligation ne vaut que pour l'administration. Beaucoup de gens disent « mail ». Les deux mots vivent, et personne n'est puni. On ne sait pas exactement qui a trouvé « courriel » : il y a plusieurs hypothèses.
:::

:::attention
« L'Académie décide des mots » est une idée fausse, et tenace. Elle conseille, et elle enregistre. Ce sont les gens qui emploient, ou qui laissent tomber.
:::

:::point id=P3 type=nombre reponse="135"
5 personnes emploient un mot fictif. Chaque semaine, chacune en convainc 2 autres, et continue à l'employer. Combien de personnes après 3 semaines ?
:::

## Naître, vivre, mourir {#S5}

:::definition id=def-coquille titre="Une coquille"
C'est une **faute d'impression**, ou de lecture par une machine. Dans un compte de mots, elle a l'air d'un **mot nouveau**.
:::

:::propriete id=prop-stock titre="Combien de temps reste-t-on ?"
Dans un endroit où il entre autant qu'il sort, la durée moyenne de séjour est le nombre de présents, divisé par le nombre d'entrées par an.
:::

:::demonstration de=prop-stock
Supposons, pour simplifier, que chacun reste exactement $d$ années, et qu'il entre $b$ personnes par an. Ceux qui sont présents aujourd'hui sont entrés depuis moins de $d$ années. Il y en a donc $b \times d$. Si l'on compte $n$ présents, alors $n = b \times d$, et $d = n \div b$. Quand les durées varient d'une personne à l'autre, le même résultat reste vrai pour la durée moyenne, et c'est un peu plus long à démontrer.
:::

:::exemple titre="Quarante ans, et des coquilles"
En 2012, quatre chercheurs ont suivi des mots dans des livres de 1800 à 2008. L'usage des mots neufs varie le plus fort environ 40 ans après leur apparition. Que vaut ce résultat ?

--- solution ---

C'est une mesure sur un nombre immense de livres. Les auteurs y voient peut-être le temps d'une génération. Des linguistes ont répondu dans un billet au titre moqueur : « Naissance et mort des coquilles ». Une machine qui compte des mots compte aussi des fautes. Ce cours n'a lu que le titre et des extraits de ce billet. La prudence va donc dans les deux sens.
:::

:::attention
Une mort dans un livre n'est pas une mort dans une cuisine. Certains mots ne s'écrivent presque plus, et se disent encore tous les soirs.
:::

:::point id=P4 type=nombre unite="ans" reponse="12"
480 mots à la mode circulent, fictifs. Une machine en annonce 50 nouveaux par an, dont 20 % de coquilles. Il en meurt autant qu'il en naît. Combien d'années vit un vrai mot, en moyenne ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le nom que l'on te donne"
Ma fille est née sourde. Nous avons appris la langue des signes ensemble, elle avec ses mains rapides, et moi avec mes mains de bûcheron. Dans cette langue, on épelle son nom lettre à lettre, tant que l'on n'a pas un signe à soi. Et l'on ne choisit pas son signe. Ce sont les autres qui le donnent. Ma fille a eu le sien en une semaine. Moi, j'attendais depuis deux ans. Pourquoi si longtemps ?

--- solution ---

Je croyais que je signais trop mal. Un samedi, à l'association, un vieux monsieur a tapé sur la table pour que l'on regarde. Il a posé un doigt sous son œil, et il l'a fait glisser le long de sa joue. Puis il a tourné la main, et cela devenait un sourire. Tout le monde a hoché la tête. Ma fille m'a tiré par la manche. « C'est toi, a-t-elle signé. Le premier jour, tu pleurais et tu riais en même temps. » J'ai voulu refaire le geste. Je me suis trompé. Ils ont ri, et je me suis mis à pleurer. Le vieux monsieur m'a montré du doigt, très content, et il a refait le signe.
:::

## Récapitulatif {#S7}

:::resume
On fabrique un mot avec un préfixe, deux mots, une valise ou un nom propre. On le teste à voix haute. Il vit si des gens l'emploient entre eux, et aucune autorité ne peut le décider seule. Pour mesurer sa vie, il faut d'abord retirer les coquilles.
:::

:::references
- [formation-oqlf] couvre : les recettes, et « pourriel ».
- [ordinateur-perret] couvre : la lettre de 1955, et les mots écartés.
- [courriel-oqlf] couvre : « courriel », de 1997 à 2003.
- [boycott-jstor] couvre : l'histoire de Charles Boycott.
- [petersen-2012] couvre : les mots neufs dans deux siècles de livres.
- [typos-languagelog] couvre : la réponse de linguistes.
:::
