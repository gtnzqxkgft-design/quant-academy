## Le prêt de 1750 {#S1}

:::presentation
« On mourait à 25 ans », « nous vivrons tous 120 ans » : deux phrases construites sur un nombre mal lu. Ce chapitre donne quatre réflexes : chercher qui se cache dans une moyenne, lire une courbe de survie, repartir de l'âge déjà atteint, et ne pas confondre un record avec ce qui arrive à la foule. Les villages, pays et contrats sont inventés, sauf quand une source est citée.
:::

:::objectifs
- Expliquer pourquoi une espérance de vie peut ne décrire presque personne, et pourquoi elle n'est pas une prévision.
- Lire une hauteur, une baisse et un âge médian sur une courbe de survie.
- Choisir le bon nombre pour une personne qui a déjà un certain âge.
- Répondre à une promesse de très longue vie avec une part, pas avec un record.
:::

## La moyenne et ceux qu'elle cache {#S2}

:::definition id=def-esperance titre="Espérance de vie à la naissance"
La durée de vie moyenne d'un groupe de nouveau-nés soumis, à chaque âge, à des risques de mourir donnés. Elle compte tout le monde, y compris ceux qui meurent bébés. Tout dépend donc des risques que l'on utilise.
:::

:::propriete id=prop-fictive titre="Génération suivie, génération fictive"
On peut suivre une vraie génération jusqu'au dernier décès : on obtient sa durée de vie moyenne réelle, mais il faut attendre très longtemps. Le nombre publié pour une année est en général calculé autrement. On imagine des bébés qui connaîtraient, toute leur vie, les risques de cette seule année.
:::

:::attention
« 80 ans cette année » n'est donc pas une prévision pour les bébés de l'année. C'est leur durée de vie moyenne si les risques ne changeaient plus. Si les risques baissent, ils vivront plus longtemps en moyenne ; s'ils montent, moins longtemps.
:::

:::exemple titre="La France vers 1750"
L'espérance de vie à la naissance est d'environ 25 ans. À 20 ans, il reste pourtant en moyenne environ 35 ans à vivre. Comment les deux nombres peuvent-ils être justes ?

--- solution ---

Beaucoup d'enfants mouraient très tôt : avant 1 an, un nouveau-né sur trois selon une source, un sur quatre selon une autre. La moitié des enfants avait disparu à 10 ou 11 ans. Ces vies très courtes tirent la moyenne vers le bas. Ceux qui atteignaient 20 ans mouraient en moyenne vers 55 ans.
:::

:::attention
Une moyenne qui monte ne dit pas qui vit plus longtemps. Si l'on sauve des enfants, elle peut gagner vingt ans sans qu'un seul adulte meure plus tard.
:::

:::point id=P1 type=nombre reponse="42" unite="ans"
Sur 10 naissances, 3 bébés meurent, comptés à 0 an. Les 7 autres personnes meurent à 60 ans. Quelle est la durée de vie moyenne ?
:::

## Lire une courbe de survie {#S3}

:::definition id=def-survie titre="Courbe de survie"
En bas, l'âge. En hauteur, le nombre de personnes encore en vie à cet âge, parmi un groupe pris à la naissance. Ce groupe peut être une vraie génération que l'on a suivie, ou une génération fictive soumise aux risques d'une seule année. Dans les deux cas, la courbe descend ou reste plate : personne ne revient dans le groupe.
:::

:::definition id=def-mediane titre="Âge médian de décès"
L'âge où la courbe passe par la moitié de son départ. Une personne sur deux est encore en vie.
:::

:::methode titre="Lire une courbe"
1. Le groupe : une vraie génération, ou les risques d'une seule année ?
2. Une hauteur : combien sont encore là.
3. Une baisse entre deux âges : combien sont morts entre les deux.
4. Une chance pour une personne d'un âge donné : la hauteur d'arrivée, divisée par la hauteur à son âge, et non par le nombre de naissances.
:::

:::exemple titre="La forme avant les nombres"
Une première courbe tombe d'un coup au début, puis descend doucement. Une seconde reste presque plate, puis tombe très vite vers la fin. Que racontent-elles ?

--- solution ---

Dans la première, beaucoup meurent dans l'enfance, et les autres décès s'étalent. Dans la seconde, la plupart meurent vieux, à des âges proches. Une moyenne seule ne montre pas cette différence.
:::

:::point id=P2 type=nombre reponse="110" unite="personnes"
Une courbe de survie vaut 800 à 30 ans et 690 à 60 ans. Combien de personnes sont mortes entre ces deux âges ?
:::

## Ce qu'il reste à vivre {#S4}

:::definition id=def-restante titre="Espérance de vie à un âge donné"
Le nombre moyen d'années qui restent à ceux qui ont atteint cet âge, avec les risques utilisés dans le calcul. Pour obtenir un âge moyen de décès, on l'ajoute à l'âge atteint.
:::

:::propriete id=prop-reste titre="Survivre change le groupe"
Si des personnes meurent entre deux âges, l'âge moyen de décès de ceux qui atteignent le second est plus élevé que celui de tous ceux qui avaient atteint le premier. On a retiré les vies les plus courtes.
:::

:::exemple titre="Une rente mal calculée"
Dans un pays inventé, l'espérance de vie à la naissance est de 81 ans. À 70 ans, il reste en moyenne 17 ans. Un assureur vend une rente à vie à des clients de 70 ans. Combien d'années doit-il prévoir ?

--- solution ---

17 ans en moyenne si les risques ne changent pas, et non $81 - 70 = 11$. Le nombre 81 compte aussi ceux qui sont morts avant 70 ans, et ceux-là ne seront pas ses clients. Se tromper de groupe lui coûterait six années de versements par personne. Si les risques baissent après 70 ans, il paiera encore plus longtemps.
:::

:::point id=P3 type=nombre reponse="84" unite="ans"
Dans un pays inventé, l'espérance de vie à la naissance est de 78 ans. À 60 ans, il reste en moyenne 24 ans à vivre. À quel âge meurent en moyenne ceux qui ont atteint 60 ans ?
:::

## Le record et la foule {#S5}

:::propriete id=prop-rare titre="Rare pour un, attendu dans une foule"
Si une personne sur $a$ atteint un âge, on en attend environ $b \div a$ parmi $b$ personnes. Un événement très rare pour chacun peut donc se produire quelque part.
:::

:::exemple titre="Jeanne Calment"
Elle meurt en 1997, à 122 ans et 165 jours selon une source, 164 jours selon une autre. Fin 2018, Nikolay Zak soutient que sa fille Yvonne avait pris son identité en 1934. La rareté de cet âge suffit-elle à lui donner raison ?

--- solution ---

Non. Une chance infime n'est pas une chance nulle, comme le rappelle la revue *médecine/sciences*. Une équipe genevoise et française a croisé l'épidémiologie, c'est-à-dire l'étude de la santé des populations, un modèle mathématique et une enquête historique. Elle confirme le record.
:::

:::exemple titre="Combien de centenaires ?"
En 2024, S. Jay Olshansky et ses collègues estiment que la part de personnes atteignant 100 ans ne devrait guère dépasser 15 % des femmes et 5 % des hommes. Une espérance de vie de 110 ans exigerait qu'environ 70 % des femmes y parviennent. Que peut-on en tirer ?

--- solution ---

Qu'une vie de 100 ans pour la plupart d'entre nous leur paraît improbable pendant ce siècle. Ce n'est pas une impossibilité démontrée : les auteurs réservent le cas où l'on ralentirait nettement le vieillissement.
:::

:::attention
Le record, la moyenne et la part de centenaires sont trois nombres différents. L'un peut bouger sans les autres.
:::

:::point id=P4 type=nombre reponse="20" unite="personnes"
Dans un pays inventé, une personne sur 300 atteint 100 ans. Combien de centenaires attends-tu pour 6 000 naissances ?
:::

## Comme en entretien {#S6}

:::exemple titre="« L'espérance de vie à la naissance augmente. Est-ce un problème pour nos rentes ? »"
Les clients ont 65 ans quand ils signent. On cherche d'abord à quels âges les risques ont baissé.

--- solution ---

On raisonne d'abord : si la hausse vient d'enfants sauvés, elle ne change pas la durée des rentes de clients qui ont déjà 65 ans. Si elle vient de risques plus faibles après 65 ans, chaque rente dure plus longtemps et coûte davantage. On le dit en deux phrases : « Cela dépend de l'âge où l'on gagne des années. Je regarderais ce qu'il reste à vivre à 65 ans, puis le coût d'une année de plus par client. »
:::

## Récapitulatif {#S7}

:::resume
- Une moyenne mélange des vies courtes et longues : elle peut ne décrire presque personne.
- L'espérance de vie d'une année n'est pas une prévision.
- Sur une courbe de survie, la hauteur compte les vivants, la baisse les morts.
- À un certain âge, on repart de ceux qui l'ont atteint.
- Une rareté se juge avec la taille de la foule.
:::

:::references
- [observation-mortalite-infantile] couvre : les morts d'enfants au milieu du XVIIIe siècle.
- [quotidien-masset] couvre : l'espérance de vie à la naissance et à 20 ans, vers 1750.
- [unige-calment] couvre : la confirmation du record de Jeanne Calment.
- [jdd-calment] couvre : la thèse de l'échange d'identité en 1934.
- [medsci-calment-2019] couvre : la discussion des arguments, dont celui de la probabilité.
- [olshansky-2024] couvre : la part de personnes qui pourraient atteindre 100 ans. En anglais.
:::
