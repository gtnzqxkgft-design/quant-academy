## Cinq nombres bien rangés {#S1}

:::presentation
Avant d'être démontré, un théorème a été deviné. Ce chapitre apprend à deviner proprement : calculer de petits cas, écrire une phrase précise, chercher sérieusement à la faire tomber, puis la réparer. On y croise un cercle trompeur, une lettre de 1752, et un énoncé qui a tenu neuf cents millions de fois.
:::

:::objectifs
- Tester un énoncé par le calcul.
- Écrire une conjecture qu'un calcul peut démentir.
- Estimer ce que valent de nombreux cas favorables.
- Reformuler un énoncé faux en énoncé juste.
:::

## Les petits cas d'abord {#S2}

:::definition id=def-petits titre="Explorer"
**Explorer**, c'est calculer les plus petits cas à la main, en commençant par zéro, puis les ranger dans un tableau : $n$ en haut, le résultat en bas, et les **écarts** entre voisins sur une troisième ligne. On recompte les cas qui surprennent, et aussi ceux qui font plaisir.
:::

:::exemple titre="Le cercle et ses cordes"
On pose $n$ points sur un cercle et l'on trace toutes les cordes, trois cordes ne passant jamais par un même point du disque. Combien de régions ?

--- solution ---

On compte : 1, 2, 4, 8, 16 pour $n$ de 1 à 5. On attend 32. Le dessin donne **31**, puis 57, puis 99. La suite ne double pas. Voici ce qui se passe vraiment : chaque corde ajoute une région, et chaque croisement en ajoute une aussi. Il y a $\frac{n(n-1)}{2}$ cordes. Chaque croisement vient de quatre points, donc il y en a $\frac{n(n-1)(n-2)(n-3)}{24}$. Le nombre de régions est 1, plus les cordes, plus les croisements.
:::

:::attention
Si les six points sont placés régulièrement, trois cordes passent par le centre, et l'on trouve 30. Un petit détail de l'énoncé change le résultat : note toujours **ce que tu as supposé** en dessinant.
:::

:::point id=P1 type=nombre reponse="31"
Six points sur un cercle, et toutes les cordes. Trois cordes ne passent jamais par un même point. Combien de régions ?
:::

## Une phrase qui peut être fausse {#S3}

:::definition id=def-conjecture titre="Conjecture"
Une **conjecture** est un énoncé précis que l'on croit vrai, et que l'on n'a pas démontré. Elle dit **pour quels objets** elle parle, et **ce qu'elle promet** exactement. Un calcul doit pouvoir la démentir.
:::

:::propriete id=prop-cubes titre="La somme des cubes"
Pour tout $n \geq 1$, $1^3 + 2^3 + \dots + n^3 = \left(\frac{n(n+1)}{2}\right)^2$.
:::

:::demonstration de=prop-cubes
Par récurrence. Pour $n = 1$, les deux côtés valent 1. Supposons l'égalité vraie pour $n - 1$. Le côté droit augmente de $\frac{n^2(n+1)^2}{4} - \frac{n^2(n-1)^2}{4} = \frac{n^2}{4} \times 4n = n^3$. C'est exactement le cube que l'on ajoute à gauche. La conjecture devient un théorème.
:::

:::attention
« Il y a un rapport entre les cubes et les carrés » n'est pas une conjecture : rien ne peut la contredire. Cherche les mots « pour tout », et une égalité, ou une inégalité.
:::

:::python
```python
def regions(n):
    c = n * (n - 1) // 2
    x = c * (n - 2) * (n - 3) // 12
    return 1 + c + x

for n in range(1, 9):
    print(n, regions(n), 2**(n - 1))
```
```sortie
1 1 1
2 2 2
3 4 4
4 8 8
5 16 16
6 31 32
7 57 64
8 99 128
```
:::

:::point id=P2 type=nombre reponse="100"
Combien vaut $1^3 + 2^3 + 3^3 + 4^3$ ?
:::

## Ce que valent mille oui {#S4}

:::definition id=def-indice titre="Un indice qui pèse"
Des cas favorables sont des **indices**. Ils pèsent davantage quand ils sont **variés**, quand ils ont été choisis pour **faire échouer** l'énoncé, et quand on a une **raison** d'y croire. Ils ne deviennent jamais une démonstration.
:::

:::exemple titre="Trois énoncés qui avaient bonne mine"
Que sont-ils devenus ?

--- solution ---

**Goldbach, 1752.** Tout impair serait un nombre premier (ou 1) plus deux fois un carré. Vrai jusqu'à 5 775. Faux pour **5 777**, trouvé par Stern et ses élèves en 1856. On ne connaît qu'une autre exception, 5 993.

**Pólya, 1919.** Un énoncé sur le nombre de facteurs premiers. Réfuté en 1958, sans exemple explicite. Le plus petit contre-exemple, trouvé en 1980, est **906 150 257**.

**Collatz.** Vérifié jusqu'à $2^{71}$. Ni démontré, ni réfuté.
:::

:::attention
Un échec obtenu en essayant **tous** les cas possibles est une preuve. Pour 5 777, il n'y a que 53 carrés à essayer. Un succès sur beaucoup de cas n'en est pas une, parce qu'il en reste une infinité.
:::

:::point id=P3 type=nombre reponse="5"
Combien de premiers termes la suite 1, 2, 4, 8, 16, 31, 57… a-t-elle en commun, d'affilée, avec la suite des doubles 1, 2, 4, 8, 16, 32, 64… ?
:::

## Recoller un énoncé cassé {#S5}

:::definition id=def-reparer titre="Réparer un énoncé"
Un contre-exemple laisse deux façons de **réparer** : **ajouter une hypothèse** qui l'écarte pour une raison visible, ou **affaiblir la conclusion** jusqu'à ce qu'elle soit vraie pour lui aussi. On choisit celle qui garde le plus de cas et promet le plus.
:::

:::propriete id=prop-douze titre="Un énoncé réparé"
Si $n^2$ est divisible par 12, alors $n$ est divisible par 6.
:::

:::demonstration de=prop-douze
Si $n^2$ est divisible par 12, il est divisible par 2 et par 3. Comme 2 est premier et divise $n \times n$, il divise $n$. De même, 3 divise $n$. Donc 6 divise $n$. On ne peut pas promettre davantage : $6^2 = 36$ est divisible par 12.
:::

:::attention
« Vrai sauf quand c'est faux » n'est pas une réparation. La nouvelle condition doit pouvoir se vérifier **sans connaître déjà la réponse**.
:::

:::point id=P4 type=nombre reponse="4"
« Si $n^2$ est divisible par 8, alors $n$ est divisible par 8. » Quel est le plus petit $n \geq 1$ qui réfute cet énoncé ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La théorie des chaussettes"
Ma tante avait une théorie. « La machine à laver mange les chaussettes. » Elle y croyait depuis vingt ans. Un soir de pluie, mon petit cousin a proposé de compter. Nous avons mis vingt-deux chaussettes, une par une, à voix haute. Nous nous sommes assis devant le hublot. Que fallait-il attendre ?

--- solution ---

Vingt-deux, à l'arrivée. Ma tante a recompté, un peu vexée. « Cette fois, elle savait qu'on la regardait. » Mon cousin a noté : « Essai 1, rien. » Puis il a regardé derrière le panier, sous le lit, dans la manche d'un pull. Il en a trouvé neuf. La théorie a été réparée, au feutre, sur la porte du placard : « Nous perdons les chaussettes **avant** la machine. » Ma tante a signé. Elle a ajouté : « Sauf la verte. » On n'a jamais retrouvé la verte.
:::

## Récapitulatif {#S7}

:::resume
Calcule les petits cas, zéro compris. Range-les dans un tableau, avec les écarts. Écris une phrase précise, que l'on peut démentir. Attaque-la. Mille oui sont des indices, un seul non suffit. Quand l'énoncé casse, demande au contre-exemple ce qu'il a de spécial, puis répare.
:::

:::references
- [rodriguez-moser-2017] couvre : le cercle et ses cordes, 1, 2, 4, 8, 16, 31.
- [t5k-5777] couvre : la lettre de 1752, et 5 777.
- [oeis-a060003] couvre : les deux exceptions connues, 5 777 et 5 993.
- [mathworld-polya] couvre : l'énoncé de Pólya et son premier échec.
- [barina-collatz-2025] couvre : la vérification de Collatz jusqu'à $2^{71}$.
- [mit-18-821] couvre : un cours entier où l'on explore avant de démontrer.
:::
