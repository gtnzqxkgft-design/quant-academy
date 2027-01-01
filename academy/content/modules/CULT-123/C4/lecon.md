## Une ville qui n'existe pas {#S1}

:::presentation
Une étude de 2011 décrit une ville inventée, Addison. Tous les lecteurs reçoivent les mêmes chiffres. Un seul mot change, « bête » ou « virus », et leurs solutions changent aussi. Ce chapitre apprend à repérer les mots qui penchent : l'image, le mot doux, l'étiquette. Et il apprend à en écrire d'autres, que deux adversaires pourraient lire ensemble.
:::

:::objectifs
- Trouver la solution cachée dans une métaphore.
- Dire à qui sert un euphémisme.
- Lire la question d'un sondage avant son résultat.
- Réécrire une phrase avec des mots que les deux camps acceptent.
:::

## La bête et le virus {#S2}

:::definition id=def-metaphore titre="La métaphore"
Parler d'une chose avec **les mots d'une autre**. Elle éclaire un côté, et laisse l'autre dans l'ombre. Elle **suggère aussi quoi faire** : on chasse une bête, on soigne un virus.
:::

:::exemple titre="Addison, trois études"
En 2011, 71 % des lecteurs de la « bête » demandent plus de répression. Ceux du « virus » penchent vers des réformes sociales. Sur 485 lecteurs, 15 citent la métaphore. L'affaire est-elle réglée ?

--- solution ---

Non. En 2014, d'autres chercheurs refont l'expérience quatre fois, avec une version sans métaphore, et ne trouvent aucun effet. En 2015, les premiers répondent que l'opinion a changé entre-temps, et que l'effet reste visible quand on en tient compte. Tu peux citer l'étude, à condition de citer la dispute.
:::

:::attention
On ne peut pas parler sans images. Le but n'est pas de les interdire, mais d'en essayer une deuxième.
:::

:::point id=P1 type=nombre unite="%" reponse="7.5"
Un article fictif de 160 mots en contient 12 qui penchent. Quelle part de l'article ?
:::

## Le mot qui adoucit {#S3}

:::definition id=def-euphemisme titre="L'euphémisme"
Un mot **plus doux** à la place d'un mot dur. Il peut **ménager celui qui écoute**. Il peut aussi **arranger celui qui parle**. La question à poser : qui y gagne ?
:::

:::exemple titre="Trente-sept ans pour un mot"
La guerre d'Algérie se termine en 1962. Deux codes français parlent pourtant d'« opérations effectuées en Afrique du Nord ». Que fait la loi du 18 octobre 1999 ?

--- solution ---

Elle écrit « guerre d'Algérie ou combats en Tunisie et au Maroc ». Une réponse du gouvernement précise que les droits des anciens soldats n'ont pas changé pour autant. Seul le mot a changé. Ceux qui l'attendaient depuis trente-sept ans n'ont pas trouvé que c'était peu.
:::

:::python
```python
def clair(t):
    a = "incident"
    b = "accident"
    return t.replace(a, b)

print(clair("un incident de train"))
print(320 * 15 // 100)
print(round(15 * 100 / 485, 1))
```
```sortie
un accident de train
48
3.1
```
:::

:::attention
Le mot le plus dur n'est pas toujours le plus vrai. « Jeter à la rue » cache autant que « optimiser » : il ajoute ce que l'on n'a pas vérifié.
:::

:::point id=P2 type=nombre unite="personnes" reponse="54"
Une entreprise fictive de 900 salariés annonce un ajustement de 6 %. Combien de personnes perdent leur poste ?
:::

## L'étiquette {#S4}

:::definition id=def-etiquette titre="L'étiquette"
Un mot qui **classe et juge en même temps** : « assisté », « nanti ». Il fait gagner du temps, et il empêche de regarder.
:::

:::exemple titre="Aide aux pauvres, ou welfare"
Aux États-Unis, beaucoup plus de gens veulent dépenser pour « l'aide aux pauvres » que pour le « welfare », le mot courant pour l'aide sociale. Le mot les a-t-il trompés ?

--- solution ---

Peut-être en partie. Mais des chercheurs ont montré en 2013 que les deux noms ne font pas penser aux mêmes programmes. Les gens ne répondent donc pas deux fois à la même question. L'écart est réel. Sa cause, à elle seule, n'est pas prouvée.
:::

:::methode titre="Lire un sondage"
1. Cherche la question, mot pour mot.
2. Souligne les mots qui jugent.
3. Remplace-les, et demande-toi si tu répondrais pareil.
4. Lis le résultat.
:::

:::attention
Un écart de 20 points entre deux groupes de 400 personnes, ce sont 80 personnes, et non 20.
:::

:::point id=P3 type=nombre unite="personnes" reponse="60"
Deux groupes de 250 personnes. Un nom obtient 56 % de oui, l'autre 32 %. Combien de personnes d'écart ?
:::

## Le mot qui ne pousse pas {#S5}

:::definition id=def-neutre titre="Le mot neutre"
Un mot que **les deux camps accepteraient de lire** à voix haute. Il dit ce qui a été **vu, compté ou daté**. Il ne dit pas ce qu'il faut en penser.
:::

:::propriete id=prop-mille titre="Ramener à mille"
Une ville de $n$ habitants compte $c$ cas. Le nombre de cas pour mille habitants est $1\,000 \times c \div n$. Une ville plus grande peut avoir plus de cas, et un risque plus faible.
:::

:::demonstration de=prop-mille
Un habitant compte en moyenne $c \div n$ cas. Mille habitants en comptent mille fois plus : $1\,000 \times c \div n$. Prends 30 cas pour 12 000 habitants : 2,5 pour mille. Prends 9 cas pour 2 000 habitants : 4,5 pour mille. La première ville a plus de cas, et la seconde plus de risque.
:::

:::exemple titre="Les barbares"
« Les barbares ont envahi l'Empire. » « Les peuples du Nord ont migré. » Comment écrire une phrase que les deux manuels accepteraient ?

--- solution ---

« En 410, les Goths prennent Rome et la pillent. » Une date, un nom, un lieu, un fait. On peut ensuite discuter des causes. Une phrase neutre n'arrête pas la dispute : elle lui donne un sol.
:::

:::attention
Neutre ne veut pas dire vague. « Des événements regrettables ont eu lieu » ne dit rien à personne.
:::

:::point id=P4 type=nombre unite="cas" reponse="4"
Une ville fictive de 4 500 habitants compte 18 cas. Combien pour 1 000 habitants ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La chambre du fond"
Dans la maison de ma grand-mère, il y avait « la chambre du fond ». On disait : « Mets ça dans la chambre du fond. » On disait aussi : « N'y joue pas trop fort. » J'avais quarante ans quand j'ai demandé pourquoi la tapisserie avait des bateaux. Qu'a-t-elle répondu ?

--- solution ---

Elle a posé son éplucheur. « C'était la chambre de Paul », a-t-elle dit. Personne ne m'avait jamais parlé de Paul. Il avait eu six ans. Elle a dit son nom encore une fois, comme on essaie une clé. Puis elle a raconté les bateaux, qu'il avait choisis lui-même, et la fenêtre qu'il ouvrait tout seul. Ma mère épluchait de plus en plus lentement. Le dimanche suivant, mon fils a demandé où il devait dormir. Ma grand-mère a dit : « Dans la chambre de Paul. » Il a dit : « C'est qui, Paul ? » Et elle s'est levée pour lui montrer.
:::

## Récapitulatif {#S7}

:::resume
Une image suggère une solution, un mot doux peut cacher, une étiquette juge avant de regarder. Change l'image, demande à qui sert la douceur, lis la question du sondage. Puis écris ce qui a été vu, compté ou daté, avec des mots que ton adversaire accepterait. Ton avis vient après, et il sera plus clair.
:::

:::references
- [metaphore-crime-2011] couvre : la ville d'Addison, la bête et le virus.
- [metaphore-crime-2014] couvre : les quatre essais sans effet.
- [metaphore-crime-2015] couvre : la réponse des premiers chercheurs.
- [loi-guerre-algerie-1999] couvre : la loi qui change le mot.
- [aide-pauvres-huber-2013] couvre : « aide aux pauvres » et « welfare ».
:::
