## Presque le même nombre {#S1}

:::presentation
Ce chapitre apprend à vivre au-dessus d'une Terre qui bouge. Il compare deux séismes de même force, et cherche ce qui a fait la différence. Il raconte une histoire qui a sauvé une île. Il sépare une prédiction, que personne ne sait faire, et une probabilité. Enfin, il pose la question que l'on oublie : qui paie les murs.
:::

:::objectifs
- Distinguer le danger et le risque.
- Dire ce qui rend une comparaison juste, et ce qui lui manque.
- Calculer la chance d'un événement sur plusieurs périodes.
- Trier ce qui protège et ce qui rassure.
:::

## Ce n'est pas la Terre qui tombe {#S2}

:::definition id=def-risque titre="Danger et risque"
Le **danger** vient de la Terre. Le **risque** dépend aussi de **ce qui est exposé** et de sa **fragilité**. Un même séisme donne un petit risque dans un désert, et un très grand sous une ville mal construite.
:::

:::exemple titre="Haïti et Canterbury, 2010"
Haïti : magnitude 7,0, environ 230 000 morts. Canterbury, en Nouvelle-Zélande : magnitude 7,1, aucun mort. Peut-on dire que tout vient des murs ?

--- solution ---

Pas tout. Le second séisme libère même environ 1,4 fois plus d'énergie, donc la force n'explique rien. Les murs comptent beaucoup : une maçonnerie sans renfort est en général la construction la plus fragile. Mais en Nouvelle-Zélande, c'était un samedi vers 4 heures du matin, et la faille était plus loin de la ville. Et le bilan d'Haïti est discuté : une étude trouve moins de la moitié. L'idée tient, avec ses réserves.
:::

:::attention
Une bonne comparaison dit ce qui est pareil, et aussi ce qui ne l'est pas. Commence par chercher ce qui te dérange.
:::

:::point id=P1 type=nombre unite="maisons" reponse="200"
Une ville fictive a 4 000 maisons, dont 35 % sans renfort. Lors d'une secousse, une de celles-là sur 7 s'écroule. Combien de maisons tombent ?
:::

## Une histoire qui sauve {#S3}

:::definition id=def-recit titre="Un récit qui protège"
Une histoire **courte**, **répétée**, qui dit **quoi faire** et **quand**. À Simeulue, en Indonésie, elle tient dans un mot : **smong**. Si la terre tremble fort, on monte.
:::

:::exemple titre="Simeulue, 26 décembre 2004"
En 1907, un tsunami frappe l'île. Les habitants le racontent à leurs enfants pendant 97 ans. En 2004, le sol tremble, et tout le monde monte. Les vagues dépassent 10 mètres. Que montre le bilan ?

--- solution ---

Sept morts, sur environ 78 000 habitants : à peu près un sur 11 000. Au nord de l'île, la mer est arrivée en moins de dix minutes. Aucune alerte n'aurait eu le temps de passer par un bureau. Le récit avait déjà pris la décision. Ce n'est pas une preuve que tous les récits protègent. Celui-là disait une chose vraie, et une chose à faire.
:::

:::attention
Ce chapitre explique. Il ne remplace pas les consignes officielles. Si tu vas dans une région où la terre tremble, cherche la page de la protection civile du pays, et lis-la avant de partir.
:::

:::point id=P2 type=nombre unite="min" reponse="6"
Une vague fictive arrive 15 minutes après la secousse. La colline est à 540 m. Une famille fait 60 m par minute et part tout de suite. Combien de minutes d'avance a-t-elle en haut ?
:::

## Une chance, et pas une date {#S4}

:::definition id=def-prediction titre="Prédire, ou donner une chance"
Une **prédiction** donne une **date**, un **lieu** et une **force**. Personne n'a réussi à le faire pour un grand séisme. Une **probabilité** donne une chance sur un nombre d'**années**. Cela, on sait le calculer.
:::

:::propriete id=prop-au-moins titre="Au moins un, sur plusieurs périodes"
Si la chance d'un séisme est $p$ à chaque période, sans lien d'une période à l'autre, alors la chance d'en avoir au moins un en $n$ périodes est $1 - (1 - p)^n$.
:::

:::demonstration de=prop-au-moins
La chance qu'il ne se passe rien pendant une période est $1 - p$. Les périodes sont sans lien, donc on multiplie : pour $n$ périodes sans rien, $(1 - p)^n$. « Au moins un » est le contraire de « aucun ». Les deux chances font 1 ensemble, donc la réponse est $1 - (1 - p)^n$. Avec 2 % par an et 30 ans : $1 - 0{,}98^{30}$, environ 45 %. Une vraie faille a peut-être une mémoire, et ce modèle n'en a pas. C'est sa limite.
:::

:::python
```python
p = 0.02
for n in [1, 10, 30, 50]:
    aucun = (1 - p) ** n
    print(n, round(1 - aucun, 2))
```
```sortie
1 0.02
10 0.18
30 0.45
50 0.64
```
:::

:::exemple titre="Une nuit de janvier 1700"
Vers Vancouver et Seattle, aucun texte local ne donne la date du dernier très grand séisme. On la connaît pourtant : 26 janvier 1700. Comment ?

--- solution ---

Par des arbres morts, au bord de la mer, quand le sol s'est affaissé. Et par une vague arrivée au Japon, sans séisme ressenti là-bas, et notée par des gens soigneux. Deux témoins, de chaque côté d'un océan. Lire le passé ne donne pas la prochaine date. Cela dit que c'est déjà arrivé, et que cela arrivera encore.
:::

:::attention
« Les animaux préviennent » : aucun signe de ce genre n'est prouvé. Cela rassure. Cela ne protège pas.
:::

:::point id=P3 type=nombre unite="%" reponse="64"
Une région fictive a 40 % de chances d'avoir un grand séisme dans chaque période de dix ans. Quelle est la chance, en pour cent, d'en avoir au moins un en vingt ans ?
:::

## Qui paie les murs {#S5}

:::definition id=def-agir titre="Sur quoi peut-on agir ?"
Sur le danger, presque pas. Sur **ce qui est exposé**, en choisissant où l'on construit. Sur la **fragilité**, en renforçant les murs et en apprenant les gestes. Les deux derniers demandent du temps et de l'**argent**.
:::

:::exemple titre="La phrase « il suffit de »"
« Il suffit de bien construire. » La phrase est vraie pour les murs. Que lui manque-t-il ?

--- solution ---

Un payeur. Une école renforcée à 450 000 euros, utilisée trente ans par 300 enfants, revient à 50 euros par enfant et par an. Dans une ville riche, on signe. Dans une ville pauvre, cette somme est déjà prise par l'eau, les maîtres et les vaccins. Ce n'est pas un choix de mauvais maçons. Ceci est un raisonnement du cours, et non le résultat d'une étude.
:::

:::attention
Quand tu proposes une solution, ajoute une ligne : combien, et qui paie. Si tu ne sais pas, écris que tu ne sais pas.
:::

:::point id=P4 type=nombre unite="%" reponse="35"
Une ville fictive a 700 000 euros. Renforcer une maison coûte 25 000 euros. Il y a 80 maisons fragiles. Quelle part peut-elle renforcer, en pour cent ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Il avait tout vissé"
Après une petite secousse, quand j'avais six ans, mon père a fixé les meubles au mur. Tous. Les armoires, les étagères, le buffet de sa mère. Il a vissé le porte-manteau. Nos amis riaient. « Chez toi, même le chat est vissé. » La terre n'a plus jamais tremblé. À quoi cela a-t-il servi ?

--- solution ---

Il est mort l'an dernier, et il a fallu vider l'appartement. Nous avions prévu une matinée. Nous y avons passé deux jours, à genoux, avec des tournevis. Il y avait deux vis par meuble, bien droites. Ma sœur s'est occupée de son ancienne chambre. Au bout d'un moment, on ne l'a plus entendue. Elle était assise par terre, derrière sa petite bibliothèque. « Viens compter », a-t-elle dit. Il y en avait onze. Elle en a gardé une dans la poche de son manteau. Dimanche, j'étais chez elle. Son fils a six ans, et il lui tenait la boîte. « Maman, il y en a déjà quatre. Ça tient. » Elle a tendu la main. « Encore une. »
:::

## Récapitulatif {#S7}

:::resume
Le danger vient de la Terre ; le risque dépend aussi des gens exposés et des murs fragiles. Un récit court et répété peut sauver une île. Personne ne prédit un grand séisme, mais on sait donner une chance sur des années. Bien construire protège, et coûte : une solution complète dit qui paie.
:::

:::references
- [haiti-canterbury-2010] couvre : la comparaison des deux séismes de 2010.
- [haiti-bilan-2013] couvre : la discussion sur le bilan d'Haïti.
- [fema-maconnerie] couvre : la fragilité des murs sans renfort.
- [smong-simeulue] couvre : le récit de 1907 et le bilan de 2004.
- [usgs-prediction-seismes] couvre : ce que l'on ne sait pas prédire, et les animaux.
- [cascadie-usgs] couvre : le séisme de janvier 1700.
:::
