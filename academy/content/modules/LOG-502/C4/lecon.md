## Parlez-moi de votre projet {#S1}

:::presentation
C'est le dernier chapitre du parcours. Ton étude existe. Il reste à la raconter à quelqu'un qui ne l'a pas lue, en deux minutes, puis à répondre à ce qui dérange. On s'entraîne ici à dire vrai sans se cacher. Cela ne garantit aucun poste. Cela évite de perdre, en deux minutes, ce que l'on a mis des mois à construire. Les exemples sont fictifs.
:::

:::objectifs
- Raconter un projet autour d'une décision.
- Choisir un chiffre, et dire quelle est ta part.
- Annoncer tes limites avant qu'on ne les trouve.
- Répondre à six questions difficiles.
:::

## Deux minutes, une décision {#S2}

:::definition id=def-recit titre="Récit en quatre parties"
La **situation**, ta **tâche**, tes **actes**, le **résultat**. Le service carrière du MIT propose des proportions : environ 20 %, 10 %, 60 % et 10 %. Ce que tu as fait prend donc plus de place que tout le reste réuni. On y dit « je », et non « on ».
:::

:::exemple titre="Le récit, en entier"
Raconte un projet de tournées en deux minutes. Par quoi commences-tu ?

--- solution ---

« Une chaîne de boulangeries hésitait entre cinq livraisons par semaine et trois. On m'a demandé de trancher pour six entrepôts. Le premier fichier était faux : un entrepôt notait l'heure de départ à la place de l'arrivée. Je l'ai découvert en les appelant. J'ai reconstruit les données, puis comparé les deux rythmes dans dix magasins, avec dix autres sans changement. Trois livraisons coûtent un tiers de moins. Les retards n'ont pas bougé. Je n'ai mesuré que le printemps. Je referais l'essai en décembre. » Un peu plus de quatre-vingts mots. Il reste de la place pour un souvenir, et pour respirer.
:::

:::attention
Apprends quatre repères, pas un texte. Un texte oublié s'arrête. Un repère oublié se contourne.
:::

:::python
```python
def mots(minutes, debit, part):
    return minutes * debit * part

print(mots(2, 130, 0.2))
print(mots(2, 130, 0.6))
print(mots(2, 130, 0.1))
```
```sortie
52.0
156.0
26.0
```
:::

:::point id=P1 type=nombre unite="mots" reponse="52"
Tu parles deux minutes, à 130 mots par minute. La situation prend 20 % du récit. Combien de mots lui donnes-tu ?
:::

## Un chiffre, et ta part {#S3}

:::definition id=def-chiffre titre="Chiffre porteur"
Le nombre que tu veux voir rester. Il est **comparé** (à l'ancienne méthode), **daté** (sur trois mois) et **vérifiable** (on peut te demander comment). Il s'accompagne de ta part du travail, dite exactement.
:::

:::propriete id=prop-part titre="Points et part"
Un taux passe de $a$ à $b$. Il a baissé de $a - b$ points, et de la part $\tfrac{a-b}{a}$. Si $a$ est plus petit que 100 %, la part est toujours un nombre plus grand que le nombre de points, une fois les deux écrits en pour cent.
:::

:::demonstration de=prop-part
Écrivons les taux comme des nombres entre 0 et 1, avec $b < a < 1$. La baisse en points est $a - b$. La baisse relative est $(a - b) \div a$. Diviser un nombre positif par $a$, qui est plus petit que 1, l'agrandit. Donc $(a-b) \div a > a - b$. C'est pour cela que les publicités préfèrent la part, et les adversaires, les points. Dis les deux : tu n'auras rien à expliquer.
:::

:::exemple titre="Nous, et moi"
Ton équipe a économisé 90 000 €. Tu as tenu le tableau. Comment le dire sans te vanter, et sans disparaître ?

--- solution ---

« L'équipe a économisé 90 000 €. Mon travail, c'était le tableau. J'y ai trouvé que trois services ne comptaient pas la même chose. C'est là que tout a commencé. » Tu n'as pris la place de personne. Et l'on voit très bien ce que tu sais faire : chercher pourquoi deux nombres ne sont pas d'accord. Beaucoup d'équipes cherchent cela.
:::

:::attention
Un nombre arrangé doit être défendu pendant tout l'entretien. Un nombre vrai se défend tout seul.
:::

:::point id=P2 type=nombre unite="%" reponse="25"
Les ruptures passent de 12 % à 9 %. De quelle part ont-elles baissé ?
:::

## Dire ce que l'on ne sait pas {#S4}

:::definition id=def-bords titre="Bords d'une étude"
Ce que l'on a regardé, comparé à tout ce qu'il y avait à regarder : des mois sur une année, des sites sur une entreprise, des commandes sur un total. Les dire, c'est donner la carte avec l'échelle.
:::

:::exemple titre="L'assurance, et la chute"
On te demande la source d'un nombre. Tu ne t'en souviens plus. Trois réponses te viennent. Laquelle choisis-tu ?

--- solution ---

La première : « C'est bien connu. » Faux, et un peu vexant. La deuxième : « Une étude de 2019. » Inventée, donc fragile. La troisième : « Je ne l'ai plus en tête. Je vous l'envoie ce soir. » Et tu l'envoies. Des chercheurs de l'université Purdue ont interrogé des candidats : plus de neuf sur dix disent avoir arrangé au moins une réponse. C'est donc une tentation ordinaire. Ce qui l'est moins, c'est le message qui arrive à vingt heures, avec le lien.
:::

:::attention
« Je ne sais pas » ne suffit pas. Ajoute comment tu chercherais. C'est là que l'on voit ton métier.
:::

:::point id=P3 type=nombre unite="€" reponse="34000"
Tu estimes un gain à 40 000 €, à 15 % près. Combien au plus bas ?
:::

## Six questions difficiles {#S5}

:::definition id=def-six titre="Les six questions"
1. Pourquoi cette question, et pas une autre ?
2. Qu'as-tu fait, toi ?
3. D'où viennent tes données, et que leur manque-t-il ?
4. Comment sais-tu que c'est vrai ?
5. Qu'est-ce qui te ferait changer d'avis ?
6. Que ferais-tu autrement, aujourd'hui ?
:::

:::methode titre="Une réponse en trente secondes"
1. Laisse finir la question, et respire.
2. Réponds en une phrase.
3. Donne une raison, avec un fait.
4. Dis où s'arrête ce que tu sais.
:::

:::exemple titre="Pourquoi les mêmes questions à tout le monde"
Certains recruteurs lisent leurs questions sur une feuille, les mêmes pour chacun. Est-ce froid ?

--- solution ---

C'est surtout plus juste. Une grande synthèse de 2022 compare les méthodes de sélection. Les entretiens préparés, avec des questions identiques et une grille de notes, y arrivent en tête pour prévoir le travail à venir, avec de fortes différences d'un cas à l'autre. Cela change ta préparation : ne cherche pas à plaire, cherche à donner des faits que l'on puisse noter. Et si la personne en face lit sa feuille sans sourire, ce n'est pas contre toi. C'est peut-être pour toi.
:::

:::attention
Une question qui fait mal a souvent raison. « Vous avez raison » est une phrase complète.
:::

:::point id=P4 type=nombre unite="min" reponse="6.5"
Ton récit dure deux minutes. Tu réponds ensuite à six questions, en 45 secondes chacune. Combien de minutes en tout ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Deux minutes"
Le jour du mariage de ma sœur, on m'a tendu le micro. J'avais quatre feuilles. J'ai vu son visage. Qu'ai-je fait des feuilles ?

--- solution ---

Je les ai pliées. J'ai dit : « Quand j'avais six ans, j'ai cassé la fenêtre du salon. Elle a dit que c'était elle. Elle a été punie une semaine. Je ne l'ai jamais avoué. Maman, c'était moi. » Il y a eu un silence, puis toute la salle a ri. Maman aussi, avec les yeux mouillés. Ma sœur a traversé la piste en robe blanche. Elle m'a glissé à l'oreille : « Elle le sait depuis le premier jour. C'est pour ça que j'ai eu du dessert. » Je n'ai plus jamais préparé quatre feuilles.
:::

## Récapitulatif {#S7}

:::resume
Le récit part d'une hésitation et donne la plus grande place à ce que tu as fait. Il porte un seul chiffre, comparé et vérifiable, avec ta part exacte. Il annonce ses bords. Face à une question difficile, on écoute, on répond en une phrase, on donne un fait, on dit où s'arrête ce que l'on sait.
:::

:::references
- [mit-star] couvre : les quatre parties d'un récit, et leurs proportions.
- [harvard-questions-entretien] couvre : des questions pour s'entraîner.
- [purdue-entretien-arrange] couvre : les réponses arrangées, avouées par les candidats.
- [siop-entretien-structure] couvre : ce que valent les entretiens préparés.
- [mit-scm-catalogue] couvre : les sujets du parcours.
:::
