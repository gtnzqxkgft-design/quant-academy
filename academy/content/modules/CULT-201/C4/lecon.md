## Un seul message à envoyer {#S1}

:::presentation
Trouver un emploi semble une affaire de talent ou de chance. C'est aussi une affaire de place : qui connais-tu, et qui ces gens connaissent-ils ? Ce chapitre apprend à dessiner un petit réseau, à expliquer pourquoi une simple connaissance peut aider à découvrir une offre, à relier confiance et réputation, puis à vérifier ce que les enquêtes prouvent.
:::

:::objectifs
- Lire un petit réseau : liens, chemins, ponts.
- Expliquer la force d'un lien faible, et ses limites.
- Expliquer la confiance par ce qui circule entre les gens.
- Dire ce qu'un tirage au sort ajoute à des entretiens.
:::

## Lire un petit réseau {#S2}

:::definition id=def-reseau titre="Réseau, lien, chemin"
Un réseau se dessine avec des points, les personnes, et des traits, les liens. Un chemin est une suite de liens qui mène d'une personne à une autre. Il faut dire quelle relation on dessine : se parler, déjeuner ensemble, se demander conseil.
:::

:::propriete id=prop-liens titre="Nombre de liens possibles"
Entre $n$ personnes, il y a au plus $n(n-1) \div 2$ liens. La part de ces liens qui existe vraiment s'appelle la densité.
:::

:::exemple titre="La densité d'une équipe"
Une équipe inventée de 10 personnes compte 18 liens. Quelle est sa densité ?

--- solution ---

Liens possibles : $10 \times 9 \div 2 = 45$. Densité : $18 \div 45 = 40$ %. Plus d'un lien possible sur deux n'existe pas.
:::

:::point id=P1 type=nombre reponse="10" unite="liens"
Cinq personnes se connaissent toutes. Combien y a-t-il de liens ?
:::

## La force d'un lien faible {#S3}

:::definition id=def-faible titre="Lien fort, lien faible, pont"
Un lien est fort quand on passe beaucoup de temps ensemble et que l'on se confie. Il est faible quand on se connaît, mais que l'on se voit peu. Un pont est un lien sans lequel deux groupes ne seraient plus reliés.
:::

:::definition id=def-these titre="La thèse de Granovetter"
On appelle « force des liens faibles » l'explication proposée par le sociologue Granovetter. Selon lui, deux amis proches de la même personne finissent souvent par se connaître : les liens forts forment des cercles où l'on sait les mêmes choses. Les ponts entre ces cercles seraient donc plutôt des liens faibles, et les nouvelles passeraient par eux. C'est une thèse sur la société, pas un théorème : elle se teste.
:::

:::exemple titre="L'enquête de Granovetter"
Granovetter interroge 100 cadres, techniciens et professionnels. 54 doivent leur emploi à un contact. Parmi eux, 16,7 % voyaient ce contact souvent, 55,6 % de temps en temps (plus d'une fois par an, moins de deux fois par semaine), 27,8 % rarement. Combien de personnes dans chaque groupe ?

--- solution ---

$54 \times 0{,}167 \approx 9$ ; $54 \times 0{,}556 \approx 30$ ; $54 \times 0{,}278 \approx 15$. Au total, 45 personnes sur 54 ne voyaient pas souvent celui ou celle qui les a aidées. Le groupe du milieu est large : un contact vu chaque semaine y entre.
:::

:::attention
Ces 45 emplois sur 54 ne prouvent pas qu'**un** lien faible aide plus qu'**un** lien fort. Il faudrait savoir combien de liens de chaque sorte ces personnes avaient : avec beaucoup plus de connaissances que d'amis, il est normal qu'elles apportent plus d'emplois en tout. Et un proche garde d'autres forces : il te soutient et peut se porter garant de toi.
:::

:::point id=P2 type=nombre reponse="27" unite="personnes"
Un ami proche connaît 40 personnes, dont 36 que tu connais déjà. Une connaissance en connaît 30, dont 3 que tu connais déjà. Combien de personnes nouvelles t'apporte la connaissance ?
:::

## Confiance et réputation {#S4}

:::definition id=def-reputation titre="Réputation"
Ce que les membres d'un groupe disent de quelqu'un entre eux. Elle circule par les liens entre les autres : sans ces liens, un bon ou un mauvais geste a peu de chances d'être connu.
:::

:::definition id=def-serre titre="Réseau serré, réseau ouvert"
Dans un réseau serré, tes contacts se connaissent entre eux. Dans un réseau ouvert, ils ne se connaissent pas.
:::

**Une hypothèse, à discuter.** Dans un réseau serré, la triche se saurait plus vite, donc elle coûterait plus cher et la confiance serait plus facile. Dans un réseau ouvert, on apprendrait plus de choses nouvelles, avec moins de protection. Ce chapitre n'en donne pas de preuve : ses exemples sont inventés et montrent seulement comment le raisonnement fonctionne.

:::attention
Le réseau serré a aussi un autre visage. Ses membres peuvent **couvrir** la triche de l'un des leurs, ou faire circuler une **fausse rumeur** que personne ne vient contredire. Une réputation qui circule vite n'est pas toujours une réputation juste.
:::

:::exemple titre="Le même geste, deux réseaux"
Exemple inventé. Un vendeur cache un défaut et gagne 300 €. Chaque client qui l'apprend lui coûte 100 €. Que se passe-t-il si 1 client l'apprend ? Et si 5 l'apprennent ?

--- solution ---

Un client : $300 - 100 = 200$ €, tricher rapporte encore. Cinq clients : $300 - 500 = -200$ €, tricher coûte. Le vendeur est le même ; ce qui change, c'est la circulation de la nouvelle.
:::

:::point id=P3 type=nombre reponse="9" unite="clients"
Tricher rapporte 90 €. Chaque client qui l'apprend te fait perdre 10 €. Combien de clients doivent l'apprendre pour que le gain tombe à zéro ?
:::

## Ce que prouve un tirage au sort {#S5}

:::propriete id=prop-hasard titre="Ce que le hasard apporte"
Si chacun choisit ses contacts, les plus actifs peuvent avoir à la fois plus de liens et plus d'emplois : on ne sait pas ce qui cause quoi. Si le hasard répartit les suggestions entre de grands groupes, ces groupes se ressemblent au départ. Un écart net à l'arrivée vient alors, très probablement, des suggestions.
:::

:::exemple titre="L'étude sur LinkedIn"
Des chercheurs ont fait varier au hasard les suggestions de contacts de plus de 20 millions de membres de LinkedIn, un site de contacts professionnels, sur cinq ans. Que peut-on en dire ?

--- solution ---

L'étude confirme que des liens faibles aident à changer d'emploi. Elle ajoute deux nuances. L'effet change selon le secteur. Et il n'est pas linéaire : un même écart de force du lien ne change pas toujours l'effet de la même quantité. Ce mot ne dit pas, à lui seul, quels liens aident le plus : il faut regarder la courbe dans l'article. L'étude ne dit rien non plus de ceux qui ne sont pas sur ce site.
:::

:::methode titre="Tester une phrase sur les réseaux"
1. Demander ce que l'on appelle un lien.
2. Demander combien de liens de chaque sorte les gens avaient.
3. Chercher ceux que l'on n'a pas interrogés, et comparer des parts.
4. Demander si les groupes comparés se ressemblaient au départ.
5. Dire à qui le résultat s'applique, et à qui on ne sait pas.
:::

:::point id=P4 type=nombre reponse="12" unite="emplois"
Deux groupes de 500 membres sont tirés au sort. L'un obtient 20 emplois, l'autre 14. Combien d'emplois de plus cela fait-il pour 1 000 membres ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Nous recrutons seulement par nos salariés. Qu'en pensez-vous ? »"
On reconnaît l'avantage, on montre la limite par le réseau, puis on propose un essai.

--- solution ---

« La recommandation apporte de la confiance : celui qui recommande engage sa réputation. Mais chacun propose des gens de son cercle, donc vous risquez de voir souvent les mêmes profils. Je garderais cette voie, j'en ouvrirais une seconde, et je comparerais les recrues à poste égal. » L'exemple est fictif.
:::

## Récapitulatif {#S7}

:::resume
- Un réseau se lit par ses liens, ses chemins et ses ponts.
- Granovetter : un lien faible apporte souvent des nouvelles d'un autre cercle.
- Pour comparer deux sortes de liens, compte combien chacun en a.
- Une réputation peut aider la confiance, ou être fausse.
- Le tirage au sort rend les groupes comparables.
:::

:::references
- [garcia-reseaux] couvre : les effectifs de Granovetter et la fréquence des rencontres. En anglais.
- [rajkumar-2022] couvre : l'étude au hasard sur LinkedIn, ses résultats et ses nuances. En anglais.
- [rajkumar-resume] couvre : un résumé de la même étude, à comparer avec l'article. En anglais.
:::
