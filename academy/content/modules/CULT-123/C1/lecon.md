## Le même article, deux fois {#S1}

:::presentation
En 1951, deux groupes lisent le même article. On leur dit seulement qu'il ne vient pas du même journal. Ils n'en pensent pas la même chose. Ce chapitre démonte ce qui nous fait croire quelqu'un : la confiance, l'émotion et la preuve. Il ne dit pas quelles idées sont justes. Il montre comment elles entrent.
:::

:::objectifs
- Trouver les trois appuis dans un discours réel.
- Distinguer une émotion honnête d'une émotion empruntée.
- Reconnaître une preuve que l'on peut vérifier.
- Dire lequel des trois appuis manque, et ce que cela change.
:::

## Qui le dit {#S2}

:::definition id=def-confiance titre="La confiance"
Ce que la salle **croit de celui qui parle**. Aristote l'appelait le **caractère**. Pour lui, elle doit venir **du discours lui-même** : de la façon dont on parle, dont on avoue une limite, dont on traite l'adversaire.
:::

:::exemple titre="Pravda ou Fortune"
Hovland et Weiss donnent à lire un article sur les sous-marins nucléaires. Un groupe croit qu'il vient de la Pravda, l'autre de la revue Fortune. Qu'observent-ils ?

--- solution ---

La source jugée fiable fait davantage changer d'avis, avec exactement les mêmes mots. Nous sommes dans les États-Unis de 1951 : la confiance dépend aussi de l'époque et du camp. Ailleurs, les deux noms auraient pu échanger leurs rôles.
:::

:::attention
On fait confiance à quelqu'un **pour un sujet**. Une grande compétence en géographie n'en donne aucune en cuisine.
:::

:::point id=P1 type=nombre unite="personnes" reponse="75"
Dans une salle fictive de 300 personnes, 45 % te croient avec une source fiable, 20 % avec une source douteuse. Combien de personnes de plus, grâce au nom ?
:::

## Un visage, ou un nombre {#S3}

:::definition id=def-emotion titre="L'émotion"
Ce que **ressent celui qui écoute**. Elle donne envie d'agir. Elle est **honnête** quand elle montre le vrai sujet, et **empruntée** quand elle vient d'ailleurs.
:::

:::exemple titre="Rokia"
En 2007, des chercheurs remettent cinq dollars à des passants, puis leur demandent un don contre la faim. Les uns voient le portrait d'une enfant, Rokia. Les autres lisent des chiffres. Qui reçoit le plus ?

--- solution ---

Rokia. Et quand on explique aux gens leur penchant pour les visages, ils donnent moins à Rokia, sans donner plus aux autres. Mais en 2023, un nouvel essai, annoncé à l'avance, ne retrouve pas l'effet du portrait. Ses dons étaient imaginaires, ceux de 2007 étaient réels. On peut donc dire : l'émotion aide souvent, et l'on ne sait pas exactement quand.
:::

:::methode titre="Toucher sans tricher"
1. Choisis une scène vraie, sur le vrai sujet.
2. Demande la permission à la personne concernée.
3. Dis combien de gens vivent la même chose.
4. Dis ce que tu proposes.
:::

:::attention
Un visage ne dit pas combien ils sont. Donne aussi le nombre.
:::

:::point id=P2 type=nombre unite="euros" reponse="120"
Une lettre avec un seul portrait rapporte 8 400 euros. 70 enfants sont dans le même cas. Combien d'euros pour chacun, si l'on partage ?
:::

## Où est la preuve {#S4}

:::definition id=def-preuve titre="La preuve"
Ce que l'on peut **vérifier sans toi** : un comptage, une date, un lieu, un document. Elle doit convaincre même quelqu'un qui ne t'aime pas.
:::

:::exemple titre="Pretoria, 20 avril 1964"
Accusé de sabotage, Nelson Mandela parle près de trois heures devant le tribunal. L'enregistrement dure 176 minutes. Comment ce discours est-il construit ?

--- solution ---

Voici une lecture possible. Presque tout est preuve : des lois, des salaires, des dates, des choix expliqués un à un. Le risque qu'il prend donne la confiance : il sait qu'il peut être condamné à mort, et il ne se dédit pas. L'émotion tient surtout dans la dernière phrase, où il parle d'un idéal pour lequel il est prêt à mourir. Elle dure quelques secondes.
:::

:::attention
Une longue liste se fait attaquer par son argument le plus faible. Garde les plus solides.
:::

:::point id=P3 type=nombre unite="s" reponse="84"
Ton exposé dure 4 minutes, et 35 % du temps va aux preuves. Combien de secondes ?
:::

## Celui qui manque {#S5}

:::definition id=def-trois-appuis titre="Les trois appuis"
**Confiance** : pourquoi t'écouter. **Émotion** : pourquoi s'en soucier. **Preuve** : pourquoi c'est vrai. Un discours peut les mélanger dans une même phrase. Il tient mal s'il en manque un.
:::

:::propriete id=prop-chaine titre="Une chaîne, et non une somme"
Si une part $a$ de la salle te fait confiance, et si une part $b$ **de ces personnes** suit ton argument, la part convaincue est $a \times b$.
:::

:::demonstration de=prop-chaine
Prends une salle de $n$ personnes. Celles qui te font confiance sont $a \times n$. Seules celles-là écoutent ton argument, et une part $b$ d'entre elles le suit : $b \times (a \times n)$. Rapporté à $n$, cela donne $a \times b$. Comme $a$ et $b$ sont plus petits que 1, le produit est plus petit que chacun des deux. Un seul maillon faible suffit à tout réduire. C'est un modèle simple : dans une vraie salle, certains suivent un argument sans aimer celui qui le donne.
:::

:::python
```python
def convaincus(n, a, b):
    return round(n * a * b)

print(convaincus(200, 0.6, 0.7))
print(convaincus(200, 0.9, 0.7))
print(convaincus(200, 0.6, 0.9))
```
```sortie
84
126
108
```
:::

:::exemple titre="Lire une lettre"
« J'ai conduit l'ambulance de ce canton pendant seize ans. Le 12 mars, j'ai tenu la main d'un garçon de huit ans. Onze accidents en trois ans, tous à ce carrefour. » Cette lettre est fictive. Que fait chaque phrase ?

--- solution ---

La première donne la confiance : on sait qui parle. La deuxième donne l'émotion : on est au bord de la route. La troisième donne la preuve : chacun peut ouvrir le registre. Trois phrases, trois appuis. Il manque encore une chose : ce que l'auteur demande.
:::

:::attention
Ces trois appuis disent pourquoi un discours **marche**. Ils ne disent pas qu'il a **raison**. Un menteur habile peut avoir les trois.
:::

:::point id=P4 type=nombre unite="personnes" reponse="120"
600 auditeurs. 50 % te font confiance. Parmi eux, 40 % suivent ton argument. Combien de convaincus ?
:::

## Comme face à un proche {#S6}

:::exemple titre="L'arrêt du quatre"
On voulait supprimer l'arrêt du bus numéro quatre, devant chez ma grand-mère. Elle avait quatre-vingt-un ans. Elle est allée à la réunion. Elle s'est levée, elle a tenu le dossier de la chaise devant elle, et elle a parlé une minute. Qu'a-t-elle dit ?

--- solution ---

« Je prends ce bus depuis 1971. Mardi, je me suis assise sur le banc, et j'ai compté trente et une personnes. » Puis elle a ouvert son sac. Elle en a sorti une petite liasse de tickets, tenue par un élastique, et elle l'a posée sur la table. « Ça, c'est quand mon mari était à l'hôpital. Il y en a deux cent douze. » Elle s'est rassise. Ils ont gardé l'arrêt. Elle ne prend presque plus le bus, maintenant. Mais l'après-midi, s'il fait beau, elle va sur le banc. Elle dit qu'elle compte.
:::

## Récapitulatif {#S7}

:::resume
On croit quelqu'un avant de croire un texte. Trois appuis portent un discours : la confiance, l'émotion, la preuve. Un visage touche souvent plus qu'un nombre, sans que ce soit sûr partout. Une preuve se vérifie sans toi. Les appuis se suivent comme une chaîne : travaille d'abord le plus faible.
:::

:::references
- [hovland-weiss-1951] couvre : le même article sous deux noms.
- [rhetorique-aristote-sep] couvre : les trois appuis d'Aristote.
- [rokia-small-2007] couvre : le portrait, les chiffres et l'avertissement.
- [rokia-maier-2023] couvre : l'essai qui ne retrouve pas l'effet.
- [mandela-rivonia-1964] couvre : le discours de Pretoria.
:::
