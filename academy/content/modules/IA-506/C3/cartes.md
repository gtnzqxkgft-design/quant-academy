## Une règle posée sur la couche {#S1}

:::mission ref=K01 kp=IA-506.C3:usage retour=S4 titre="L'âge du client"
Cas inventé. La réunion commence dans cinq minutes, et la directrice veut une phrase claire.
--- apres ---
**Lire n'est pas utiliser.** La règle montre que l'âge est lisible dans la couche. Pour savoir si la décision en dépend, on change l'âge seul, sans toucher à ce qui lui est lié, comme le revenu. Puis on regarde si la réponse suit.
:::

:::predire ref=K02 kp=IA-506.C3:temoin titre="Des étiquettes sans aucun sens"
Pile, face, pile : tout le dictionnaire y passe.
--- apres ---
**Une bonne note peut venir de celui qui lit, pas de ce qui est lu.** Avant de croire une note, on demande donc ce que le même programme réussit quand il n'y a rien à comprendre.
:::

## Entraîner une sonde {#S2}

:::exemple ref=K03/3 kp=IA-506.C3:sonde pourquoi_apres=1 titre="Un score, à la main"
La couche vaut $(3, 2)$. La sonde a les poids $(5, -6)$ et le seuil 4.
--- etape but="Les produits" ---
$3 \times 5 = 15$ et $2 \times (-6) = -12$.
--- etape but="Le score" ---
$15 - 12 + 4 = 7$. Il est positif : la sonde répond oui. Sa liste de poids est une direction, et elle mesure où se trouve la couche le long de cette direction.
:::

:::carte ref=K04 kp=IA-506.C3:sonde lire=def-sonde titre="Qui a le droit de bouger ?"
Le modèle a mis des semaines à apprendre. La sonde, quelques secondes.
:::

:::carte ref=K05 kp=IA-506.C3:sonde titre="Cinq gestes"
Tu as des phrases, et la nature de chaque mot.
:::

:::carte ref=K06 kp=IA-506.C3:sonde titre="Un pas d'apprentissage"
La couche h est donnée. Seuls les poids w et le seuil b bougent.
:::

:::estompe ref=K07 kp=IA-506.C3:sonde montrer=0 titre="90 %, est-ce beaucoup ?"
**L'idée** : une note se compare à celle d'une règle qui ne regarde rien.
--- etape but="Le point de départ" ---
Que réussit-on les yeux fermés ?
--- etape but="Les erreurs supprimées" ---
Compte les erreurs avant, puis après.
--- etape but="La phrase" ---
Que faut-il dire à côté de la note ?
:::

:::piege ref=K08 kp=IA-506.C3:sonde confiance=oui titre="« Il n'y a rien ici »"
Le tableau affiche 50 %, sur mille exemples.
--- apres ---
Quand « oui » veut dire « les deux nombres sont différents », **aucune sonde droite ne réussit les quatre cas**. Pourtant, la couche contient toute l'information. Un échec parle du couple formé par la sonde et la couche.
:::

:::recap refs=P1,K03/1 kp=IA-506.C3:sonde titre="La sonde"
:::

## La tâche témoin {#S3}

:::exemple ref=K09/3 kp=IA-506.C3:temoin pourquoi_apres=1 titre="La note, moins la mémoire"
800 mots. Vraie tâche : 760 justes. Témoin : 440.
--- etape but="Les deux taux" ---
$760 / 800 = 95\,\%$ et $440 / 800 = 55\,\%$.
--- etape but="La sélectivité" ---
$95 - 55 = 40$ points. La même sonde, réglée de la même façon, échoue presque quand il faut seulement retenir. Sa réussite sur la vraie tâche doit donc peu à sa mémoire.
:::

:::carte ref=K10 kp=IA-506.C3:temoin lire=def-temoin titre="Fabriquer le témoin"
Le mot « chat » apparaît dans quarante phrases.
:::

:::carte ref=K11 kp=IA-506.C3:temoin titre="La même sonde, deux tâches"
Quatre mots, deux nombres par mot. Cette fois, la sonde apprend du début à la fin.
:::

:::estompe ref=K12 kp=IA-506.C3:temoin montrer=0 titre="97,3 contre 97,2"
**L'idée** : chaque sonde se compare d'abord à son propre témoin. Ces chiffres viennent d'une page de synthèse.
--- etape but="La grande" ---
Sa note, moins celle de son témoin.
--- etape but="La petite" ---
Le même calcul.
--- etape but="Le choix" ---
Laquelle a le moins de place pour retenir ?
:::

:::manipuler ref=K13 kp=IA-506.C3:temoin modele=fonction famille=affine m=-0.05 p=40 x=200 x_min=0 x_max=800 x_pas=50 y_min=0 y_max=50 niveau=10 nom_x="places ajoutées" nom_y="sélectivité" sans=formule,racines masquer=antecedent titre="Une sonde trop grande"
Ajoute des places à la sonde. Où la sélectivité rejoint-elle la ligne ?
--- apres ---
**Plus la sonde est puissante, moins sa réussite parle de la couche.** Dans la réalité, la baisse n'est pas une droite. On essaie donc plusieurs tailles, et on montre la courbe.
:::

:::carte ref=K14 kp=IA-506.C3:temoin titre="Combien de place pour retenir ?"
Sans papier. Seul l'ordre de grandeur compte.
:::

:::piege ref=K15 kp=IA-506.C3:temoin confiance=oui titre="« La deuxième couche gagne »"
Deux couches, deux mesures, deux gagnantes.
--- apres ---
Une explication possible, à tester : **si une couche garde mieux l'identité du mot, le témoin y est plus facile**. Sa sélectivité baisse alors, même si la nature des mots y est tout aussi lisible.
:::

:::recap refs=P2,K09/1 kp=IA-506.C3:temoin titre="Le témoin"
:::

## Lisible ne veut pas dire utilisé {#S4}

:::exemple ref=K16/3 kp=IA-506.C3:usage pourquoi_apres=1 titre="Pousser la couche"
La sortie a les poids $(6, -2)$. On fait 2 pas dans la direction $(3, 4)$.
--- etape but="Un pas" ---
$3 \times 6 + 4 \times (-2) = 10$.
--- etape but="Deux pas" ---
$2 \times 10 = 20$. Ce calcul ne dépend pas de la note de la sonde. Il dépend de l'accord entre deux directions : celle que l'on pousse, et celle que lit la sortie.
:::

:::estompe ref=K17 kp=IA-506.C3:usage montrer=0 titre="La sonde voit, la sortie non"
**L'idée** : pousser la couche une fois, et regarder deux lecteurs.
--- etape but="La sonde, avant" ---
Utilise ses poids à elle.
--- etape but="La sonde, après" ---
Écris d'abord la nouvelle couche.
--- etape but="La sortie" ---
Calcule-la avant et après.
--- etape but="Le sens" ---
Qui a remarqué ton geste ?
:::

:::carte ref=K18 kp=IA-506.C3:usage titre="L'effet, en code"
Deux passages dans le modèle, puis une comparaison.
:::

:::classer ref=K19 kp=IA-506.C3:usage titre="Que montre ce résultat ?"
Trois tableaux arrivent sur ton bureau. N'écris que ce que chacun prouve.
:::

:::piege ref=K20 kp=IA-506.C3:usage confiance=oui titre="« Sinon, il l'aurait effacée »"
L'argument semble plein de bon sens.
--- apres ---
Pense à un étage dont les poids sont **tirés au hasard**. S'il mélange les nombres sans en perdre, on peut défaire le mélange et tout relire. Il n'a pourtant rien appris, et n'a besoin de rien.
:::

:::recap refs=P3,K16/1 kp=IA-506.C3:usage titre="L'usage"
:::

## Effacer une direction {#S5}

:::exemple ref=K21/3 kp=IA-506.C3:effacer pourquoi_apres=1 titre="Retirer juste ce qu'il faut"
La sonde lit $(1, 3)$. La couche vaut $(8, 4)$.
--- etape but="Deux scores" ---
La couche a le score $8 + 12 = 20$. La direction elle-même a le score $1 + 9 = 10$.
--- etape but="Le nombre de retraits" ---
$20 / 10 = 2$. La couche devient $(6, -2)$, de score $6 - 6 = 0$. Chaque retrait enlève 10 au score : deux suffisent.
:::

:::estompe ref=K22 kp=IA-506.C3:effacer montrer=0 titre="De l'effacement à la sortie"
**L'idée** : suivre un effacement jusqu'à la sortie, puis en tirer la règle.
--- etape but="Les retraits" ---
Un score, divisé par un autre.
--- etape but="La vérification" ---
Écris la nouvelle couche.
--- etape but="La sortie" ---
Avant, puis après.
--- etape but="La règle" ---
Quel facteur peut être nul ?
:::

:::carte ref=K23 kp=IA-506.C3:effacer lire=prop-effacer titre="Effacer, en code"
Une couche entre, une couche ressort.
:::

:::carte ref=K24 kp=IA-506.C3:effacer titre="Écrit à deux endroits"
La sonde lit zéro, et le modèle continue presque comme avant.
:::

:::carte ref=K25 kp=IA-506.C3:effacer titre="Est-ce vraiment parti ?"
Ton programme dit que tout est propre.
:::

:::piege ref=K26 kp=IA-506.C3:effacer confiance=oui titre="« 12 points de moins »"
Cette fois, on a bien touché au modèle.
--- apres ---
Suppose que des directions au hasard coûtent 11 points, un chiffre inventé. **Il ne reste qu'un point propre à cette direction.** Et même un grand écart ne suffit pas : la sonde a pu suivre une information liée à la négation. On change alors la négation seule.
:::

:::recap refs=P4,K21/1 kp=IA-506.C3:effacer titre="L'effacement"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-506.C3:sonde titre="« Une sonde ? »"
Première question, ton neutre.
--- apres ---
Ajoute la limite dans la foulée : **« Elle dit ce qui est lisible, pas ce qui est utilisé. »** La question suivante portera souvent là-dessus.
:::

:::predire ref=K28 kp=IA-506.C3:temoin titre="« Convainquez-moi »"
Il a croisé les bras. Les chiffres sont inventés.
--- apres ---
Cite aussi la **taille** de la sonde. Un bon témoin avec une petite sonde se défend mieux qu'une note record avec une grande.
:::

:::carte ref=K29 kp=IA-506.C3:usage titre="« S'en sert-il ? »"
Elle attend une expérience, pas une opinion.
:::

:::carte ref=K30 kp=IA-506.C3:effacer titre="« Et si rien ne change ? »"
La dernière question vise ta prudence.
:::

:::recap refs=K09/2,K21/2 kp=IA-506.C3:temoin titre="Avant de partir"
:::
