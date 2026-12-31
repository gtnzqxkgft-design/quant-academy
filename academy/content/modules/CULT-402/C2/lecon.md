## Un pari de 1950 {#S1}

:::presentation
En 1950, Alan Turing propose un jeu. Un juge écrit à deux inconnus : une personne, une machine. S'il ne sait plus qui est qui, la machine a gagné. En 2025, un programme gagne, et même un peu trop. Alors, il pense ? Tu vas lire ce que Turing demandait vraiment, comparer un score à une pièce de monnaie, repérer trois ruses, et trouver ce que ce test ne verra jamais. Les études datées sont vraies. Les autres concours sont inventés.
:::

:::objectifs
- Dire ce que Turing proposait, et ce qu'il ne disait pas.
- Comparer un score au hasard.
- Reconnaître trois ruses.
- Trouver ce qu'un test laisse passer.
:::

## Le jeu de Turing {#S2}

:::exemple titre="Trente secondes de silence"
On demande une addition à la machine. Elle attend trente secondes, et donne un résultat **faux**. Est-elle en panne ?

--- solution ---

Non, elle joue. Un humain aurait mis du temps. Il se serait peut-être trompé. Dans ce jeu, il ne faut pas être **bonne**, il faut être **humaine**. C'est écrit dans l'article de Turing, et beaucoup de lecteurs passent dessus sans rien voir.
:::

:::definition id=def-test titre="Le test de Turing"
Un juge écrit à deux inconnus, un humain et une machine. Il doit trouver l'humain. La machine réussit s'il se trompe **assez souvent**, pour une **durée** fixée d'avance.
:::

:::point id=P1 type=nombre reponse="35" unite="%"
Sur 40 parties inventées, le juge se trompe 14 fois. Quel pourcentage d'erreurs ?
:::

## Contre une pièce de monnaie {#S3}

:::exemple titre="Plus humain que l'humain"
En 2025, dans un jeu à trois, un programme est pris pour l'humain **73 %** du temps. Est-ce qu'il égale l'humain ?

--- solution ---

Il fait mieux. « Égaler », ce serait **50 %** : le juge ne verrait aucune différence. À 73 %, il préfère le programme. L'humain assis en face n'est choisi que 27 % du temps.
:::

:::definition id=def-hasard titre="La ligne du hasard"
Le score qu'obtiendrait quelqu'un qui **ne regarde rien**. Avec deux inconnus dont un seul est humain, elle est à 50 %. Un score se lit toujours par rapport à elle, et avec le nombre de parties.
:::

:::point id=P2 type=nombre reponse="125" unite="parties"
Un juge répond à pile ou face, 250 fois. Combien de fois tombe-t-il juste, en moyenne ?
:::

## Les ruses {#S4}

:::exemple titre="ELIZA, 1966"
« Je suis triste. » « Pourquoi êtes-vous triste ? » Le programme tient en quelques pages. La secrétaire de son auteur lui demande de sortir, pour être seule avec lui. Que s'est-il passé ?

--- solution ---

ELIZA **retourne** la phrase. Elle ne comprend rien, et la secrétaire le sait. On se sent écouté quand même. Eugene, en 2014, **s'excuse** : il a 13 ans. D'autres **changent de sujet**.
:::

:::attention
Un personnage peut faire doubler le score. En 2025, le **même** programme passe de 36 % à 73 % quand on lui donne un rôle à jouer.
:::

:::point id=P3 type=nombre reponse="37" unite="points"
Un programme est choisi 73 % du temps avec un personnage, 36 % sans. De combien de points le personnage l'aide-t-il ?
:::

## Ce que le test laisse passer {#S5}

:::exemple titre="La mouette et l'hélicoptère"
Sur une île, seule la mouette vole. On décide : voler, c'est être **pris pour une mouette**. Un hélicoptère se pose. Que dit le test ?

--- solution ---

Qu'il ne vole pas. Le test mesure la **ressemblance**, pas le vol. De la même façon, le test de Turing cherche une intelligence **qui parle comme nous**. Il peut en refuser une autre. Il peut aussi laisser passer un bon acteur.
:::

:::propriete id=prop-deux titre="Deux erreurs, pas une"
Un test peut **laisser passer** ce qu'il devait arrêter, et **refuser** ce qu'il devait accepter. Un seul chiffre cache toujours l'un des deux.
:::

:::methode titre="Lire « il a réussi le test »"
- Quelle était la **règle** exacte ?
- Que ferait le **hasard** ?
- Combien de **temps**, combien de **parties** ?
- Jouait-il un **personnage** ?
- Qui le test a-t-il **refusé** à tort ?
:::

:::point id=P4 type=nombre reponse="15" unite="%"
Dans un concours inventé, 9 humains sur 60 sont pris pour des machines. Quel pourcentage ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Il est fait pour le poste »"
Cinq minutes d'entretien, tout le monde est conquis. Que proposes-tu ?

--- solution ---

« Il parle bien. Donnons-lui maintenant une heure, et un vrai dossier. » Tu viens de rallonger le test, et de le rapprocher du travail.
:::

## Récapitulatif {#S7}

:::resume
- Turing remplace « penser » par un jeu, avec une règle et une durée.
- La ligne du hasard est à 50 %, pas à zéro.
- Un personnage peut doubler un score.
- Le test mesure la ressemblance avec nous.
- « Il a réussi » veut dire : des juges ne l'ont pas distingué.
:::

:::references
- [turing-1950] couvre : le jeu, l'addition fausse et les objections.
- [sep-turing] couvre : le pari des cinquante ans et des 70 %.
- [jones-bergen-2025] couvre : 73 %, 36 %, et ELIZA à 23 %.
- [ieee-eliza] couvre : la secrétaire qui veut être seule.
- [wiki-goostman] couvre : le garçon de 13 ans.
- [shieber-1994] couvre : le concours de Boston.
- [french-1990] couvre : l'île aux mouettes.
:::
