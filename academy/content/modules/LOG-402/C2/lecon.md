## La tonne la moins chère {#S1}

:::presentation
Tout le monde veut réduire. Peu de gens savent par où commencer. Ce chapitre donne un prix à chaque tonne évitée, classe les actions, montre pourquoi deux baisses ne s'additionnent pas, et finit par la réduction que l'on oublie : réparer. Les entreprises et les prix sont fictifs, sauf ceux qui portent une source.
:::

:::objectifs
- Calculer le prix d'une tonne évitée, économies comprises.
- Classer des actions sous un budget ou un objectif.
- Combiner des baisses, et refuser un double compte.
- Chiffrer ce qu'évite une pièce refaite.
:::

## Le prix d'une tonne évitée {#S2}

:::definition id=def-tonne titre="Le prix d'une tonne évitée"
Ce que l'action coûte par an, moins ce qu'elle fait économiser, divisé par les tonnes qu'elle évite. Il est **négatif** quand l'action rapporte plus qu'elle ne coûte.
:::

:::exemple titre="Ralentir un navire"
Un navire qui va 10 % moins vite demande environ 27 % de puissance en moins, si la puissance suit le cube de la vitesse. Mais le voyage dure plus longtemps. Combien de carburant gagne-t-on pour le même trajet ?

--- solution ---

La puissance tombe à $0{,}9^3 \approx 0{,}73$. Le trajet dure $1 \div 0{,}9 \approx 1{,}11$ fois plus longtemps. Le carburant est le produit : $0{,}73 \times 1{,}11 \approx 0{,}81$. On gagne donc 19 %, et non 27. Des chercheurs trouvent même un peu moins en mer. Et il faut parfois un navire de plus pour garder un départ par semaine. Le prix de la tonne évitée doit compter tout cela.
:::

:::attention
Une action qui coûte une fois et dure vingt ans se compare par année, ou sur toute sa vie. Jamais « 50 000 contre 4 000 ».
:::

:::point id=P1 type=nombre unite="€" reponse="200"
Une action coûte 12 000 € par an, économise 4 000 € de carburant et évite 40 tonnes. Combien coûte une tonne évitée ?
:::

## Classer les actions {#S3}

:::definition id=def-classer titre="Le classement par tonne"
On range les actions de la tonne la moins chère à la plus chère, et l'on avance jusqu'à l'objectif, ou jusqu'à la fin du budget. Le dessin qui en sort s'appelle une courbe de coût de la tonne évitée.
:::

:::exemple titre="Ce que la courbe oublie"
En 2012, Fabian Kesicki et Paul Ekins appellent à la prudence devant ces courbes. Que peut-il y manquer ?

--- solution ---

Les coûts cachés, comme le temps d'une équipe. Les actions qui se gênent, et que l'on compte deux fois. Le fait qu'une action prenne des années, et en bloque une autre. Et l'incertitude : un prix tracé au trait noir a l'air plus sûr qu'il ne l'est. La courbe sert à ouvrir la discussion, et non à la fermer.
:::

:::attention
Entre deux actions négatives, le classement par tonne trompe. Moins 300 € pour une tonne passe devant moins 80 € pour mille tonnes. Fais simplement les deux.
:::

:::point id=P2 type=nombre unite="€" reponse="2400"
Il faut éviter 50 tonnes. L'action A en évite 30, à 20 € la tonne. L'action B en évite jusqu'à 40, à 90 €. Combien cela coûte-t-il au minimum ?
:::

## Des actions qui se mêlent {#S4}

:::propriete id=prop-combiner titre="Combiner deux baisses"
Une baisse de $a$, puis une baisse de $b$ sur ce qui reste, laissent une part $(1 - a)(1 - b)$. La baisse totale vaut $a + b - a \times b$. Elle est plus petite que $a + b$, et ne dépend pas de l'ordre.
:::

:::demonstration de=prop-combiner
Après la première, il reste $1 - a$. La seconde en retire la part $b$ : il reste $(1 - a) - b \times (1 - a) = (1 - a)(1 - b)$. En développant, $1 - a - b + a \times b$. La baisse est donc $a + b - a \times b$. Comme $a \times b$ est positif, elle est plus petite que $a + b$. Et $(1 - a)(1 - b) = (1 - b)(1 - a)$ : l'ordre ne change rien.
:::

:::python
```python
x = 100.0
for n in range(1, 7):
    x = x * 0.8
    print(n, round(100 - x), n * 20)
```
```sortie
1 20 20
2 36 40
3 49 60
4 59 80
5 67 100
6 74 120
```
:::

:::exemple titre="Cinq fois vingt pour cent"
Le tableau montre la vraie baisse, puis ce que dirait l'addition. Que se passe-t-il à la cinquième action ?

--- solution ---

L'addition annonce 100 % : plus rien. La vraie baisse est de 67 %. À la sixième, l'addition annonce 120 %, et l'entreprise aspirerait de l'air sale. Quand une somme de baisses dépasse 100, on a la preuve que l'on comptait mal. En dessous, on se trompait déjà, sans s'en apercevoir.
:::

:::attention
Le même camion peut apparaître dans le rapport du transporteur, du vendeur et du client. Chacun peut agir dessus. Une seule tonne a disparu. Et celui qui **vend** sa réduction ne peut plus la compter.
:::

:::point id=P3 type=nombre unite="t" reponse="56"
On émet 100 tonnes. Une action enlève 20 %, puis une autre enlève 30 % de ce qui reste. Combien de tonnes reste-t-il ?
:::

## Réparer plutôt que refaire {#S5}

:::definition id=def-refaire titre="Refaire à neuf"
Reprendre une pièce usée, la démonter, changer ce qui est abîmé, la contrôler, et la revendre comme neuve. La **consigne** est une somme rendue à celui qui rapporte l'ancienne pièce : sans elle, l'atelier n'a rien à refaire.
:::

:::methode titre="Chiffrer une boucle"
1. Ce qu'émet la pièce neuve.
2. Ce qu'émet la pièce refaite, et le voyage de retour de l'ancienne.
3. La différence, pour une pièce.
4. Combien de pièces reviennent, et combien sont réparables.
5. Combien remplacent **vraiment** une pièce neuve.
:::

:::exemple titre="Un objet de plus, ou un objet à la place ?"
Une boutique vend 300 vélos remis en état. Chacun évite 90 kg s'il remplace un vélo neuf. Une enquête dit que 60 % des acheteurs auraient acheté un neuf. Combien évite-t-on ?

--- solution ---

$300 \times 0{,}60 = 180$ vélos remplacent un neuf. $180 \times 90 = 16\,200$ kg, soit 16,2 tonnes. Les 120 autres sont des vélos en plus. Ce n'est pas un mal, si leurs propriétaires laissent leur voiture au garage. Mais c'est une autre tonne, et il faut la mesurer autrement.
:::

:::attention
Le retour peut manger le gain. Une pièce de deux kilos que l'on rapporte seul, en voiture, émet parfois plus que la pièce neuve.
:::

:::point id=P4 type=nombre unite="t" reponse="7"
Une pièce neuve émet 50 kg. Une pièce refaite en émet 12, plus 3 pour le retour de l'ancienne. On en refait 200. Combien de tonnes évite-t-on ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le pull aux onze couleurs"
Mon grand-père avait un pull bleu. Ma grand-mère le reprisait. Un trou, un peu de laine. Quand elle n'avait plus de bleu, elle mettait du vert. Puis du rouge. À la fin, il y avait onze couleurs, et presque plus de bleu. On se moquait. On lui en a offert un neuf. Il l'a rangé, avec l'étiquette. Pourquoi ?

--- solution ---

Il me l'a expliqué un soir, en me montrant les coudes. « Le vert, c'est l'hiver où ton père a été malade. Le rouge, c'est quand on a perdu la maison. Le jaune, là, c'est toi, tu venais de naître, elle n'avait que la laine de ta layette. » Il a passé le doigt sur chaque reprise. « Tu vois, chaque fois qu'il y a eu un trou, elle était là le soir même. » C'est moi qui ai le pull. Il m'en manque une. J'ai acheté une aiguille.
:::

## Récapitulatif {#S7}

:::resume
Le prix d'une tonne évitée est le coût moins les économies, divisé par les tonnes. Classe les actions par ce prix, cherche les coûts cachés des actions gratuites, et méfie-toi de celles qui engagent longtemps. Deux baisses se multiplient. Une tonne n'a qu'un propriétaire. Et garder, réparer ou refaire évite souvent plus que remplacer.
:::

:::references
- [kesicki-ekins-2012] couvre : ce que les courbes de coût oublient.
- [imo-vitesse] couvre : la puissance gagnée par un navire plus lent.
- [renault-pieces-refaites] couvre : l'énergie et le prix des pièces refaites.
- [ghg-perimetres] couvre : qui compte quoi, et pourquoi l'on n'additionne pas deux rapports.
:::
