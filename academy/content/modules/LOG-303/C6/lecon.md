## « Et en vrai, cela donne quoi ? » {#S1}

:::presentation
Les formules de ce module supposent des ventes en forme de cloche, des semaines indépendantes, et des délais réguliers. Ce chapitre apprend à rejouer deux ans de ventes sur un ordinateur, à mesurer l'incertitude de cette simulation, et à trouver les cas où la formule se trompe. Les nombres viennent de calculs exacts, ou de simulations faites pour ce cours. Le magasin est fictif.
:::

:::objectifs
- Simuler deux ans de ventes, et compter les semaines tenues.
- Estimer l'erreur d'une simulation.
- Dire où la formule se trompe, et dans quel sens.
- Décider quand les deux ne sont pas d'accord.
:::

## Rejouer deux ans {#S2}

:::definition id=def-simulation titre="Simulation de stock"
Une **simulation** tire au hasard des ventes qui ressemblent aux vraies, semaine après semaine, et applique la règle de stock que l'on veut essayer. On compte ensuite ce qui s'est passé : semaines tenues, articles manquants, suites de ruptures.
:::

:::exemple titre="Cinq semaines à la main"
Chaque lundi, le stock remonte à 150 gourdes. Les ventes valent 120, 160, 90, 150 et 195. Que compte-t-on ?

--- solution ---

Trois semaines sont tenues : 120, 90 et 150. Les deux autres manquent de 10 et de 45 gourdes, soit 55 en tout. La part des semaines tenues est de 60 %. Un ordinateur fait le même travail sur dix mille semaines.
:::

:::attention
Une simulation où l'on met la vente moyenne chaque semaine ne montre aucune rupture, et n'apprend rien. Retire aussi les premières semaines si le stock de départ est exceptionnel.
:::

:::point id=P1 type=nombre unite="%" reponse="87.5"
Une simulation rejoue 104 semaines. 91 d'entre elles sont tenues. Quel pourcentage cela fait-il ?
:::

## Une simulation tremble aussi {#S3}

:::propriete id=prop-erreur titre="Erreur habituelle d'une part mesurée"
Si l'on rejoue $n$ semaines indépendantes, et qu'une part $p$ est tenue, l'**erreur habituelle** de cette mesure est l'écart-type $\sqrt{\frac{p(1-p)}{n}}$. Pour la diviser par deux, il faut quatre fois plus de semaines.
:::

:::demonstration de=prop-erreur
Chaque semaine vaut 1 si elle est tenue, 0 sinon. Sa moyenne est $p$ et sa variance $p(1-p)$. La somme de $n$ semaines indépendantes a pour variance $n p(1-p)$. On divise la somme par $n$, donc la variance par $n^2$ : il reste $\frac{p(1-p)}{n}$. L'écart-type est sa racine.
:::

:::exemple titre="Vingt fois deux ans"
Un réglage tient 95 % des semaines. Nous l'avons simulé vingt fois, sur 104 semaines chacune. Qu'a-t-on mesuré ?

--- solution ---

De 90,4 % à 99,0 %, selon les ventes tirées. La formule annonçait une erreur habituelle de $\sqrt{0{,}95 \times 0{,}05 \div 104} \approx 2{,}1$ points. Deux ans de ventes, même réelles, ne suffisent donc pas à distinguer un réglage à 93 % d'un réglage à 96 %.
:::

:::attention
Pour comparer deux réglages, donne-leur exactement les mêmes ventes. Sinon, tu mesures aussi la chance de chacun.
:::

:::point id=P2 type=nombre unite="points" reponse="1"
Une part proche de 0,9 est mesurée sur 900 semaines. Quelle est l'erreur habituelle, en points de pourcentage ?
:::

## Où la formule se trompe {#S4}

:::propriete id=prop-delai titre="Quand le délai varie aussi"
Si les ventes ont une moyenne $d$ et un écart-type $s$ par jour, et si le délai a une moyenne $L$ et un écart-type $t$, indépendants, l'écart-type du besoin pendant le délai vaut $\sqrt{L s^2 + d^2 t^2}$.
:::

:::exemple titre="Un camion irrégulier"
On vend 40 gourdes par jour, avec un écart-type de 15. Le délai est de 4 jours, avec un écart-type de 1 jour. Quel est l'écart-type du besoin ?

--- solution ---

$\sqrt{4 \times 225 + 1\,600 \times 1} = \sqrt{2\,500} = 50$. Sans l'irrégularité du camion, on trouverait 30. Un coussin calculé avec 30 serait trop petit de 40 %.
:::

:::definition id=def-promesses titre="Deux promesses différentes"
Le **taux de semaines tenues** compte les semaines sans rupture. Le **taux d'articles servis** compte les articles livrés aussitôt, sur tous ceux qui ont été demandés. Le même stock peut donner 75 % pour l'un et 93 % pour l'autre.
:::

:::python
```python
import random
def tenu(ventes, niveau):
    n = 0
    for v in ventes:
        if v <= niveau:
            n = n + 1
    return 100 * n / len(ventes)

random.seed(4)
calme = []
club = []
for i in range(10000):
    calme.append(
        random.gauss(100, 30))
    if random.random() < 0.1:
        club.append(280)
    else:
        club.append(80)
print(tenu(calme, 149.5))
print(tenu(club, 199))
```
```sortie
95.27
90.42
```
:::

:::attention
Trois cas où la formule donne un coussin trop petit : des grosses semaines qui se suivent, un délai irrégulier oublié, et des commandes énormes et rares. Dans un cas simulé où chaque semaine ressemble à 60 % à la précédente, l'écart-type sur quatre semaines valait 31, au lieu de 20.
:::

:::point id=P3 type=nombre unite="pièces" reponse="20"
On vend 16 pièces par jour, avec un écart-type de 6. Le délai est de 4 jours, avec un écart-type de 1 jour. Quel est l'écart-type du besoin pendant le délai ?
:::

## Qui croire ? {#S5}

:::methode titre="Mettre d'accord la formule et la simulation"
1. Calculer un premier niveau avec la formule.
2. Écrire une simulation courte, que l'on comprend en entier.
3. La vérifier sur un cas où la formule est exacte.
4. La lancer avec des ventes qui ressemblent aux vraies.
5. Mesurer l'écart en erreurs habituelles : au-delà de deux ou trois, chercher une cause.
6. Ajuster le niveau, et écrire pourquoi.
:::

:::exemple titre="Un désaccord de cinq points"
La formule promet 95 %. Une simulation de 3 600 semaines mesure 90 %. Est-ce le hasard ?

--- solution ---

L'erreur habituelle vaut $\sqrt{0{,}09 \div 3\,600} = 0{,}005$, soit un demi-point. L'écart de 5 points fait dix fois cette erreur : ce n'est pas le hasard. On vérifie d'abord le programme sur un cas connu. S'il est juste, une hypothèse de la formule est fausse, et l'on cherche laquelle.
:::

:::attention
Une simulation ne montre que ce que l'on y a mis. Une grève, une panne ou un concurrent absents du programme n'arriveront jamais à l'écran.
:::

:::point id=P4 type=nombre unite="%" reponse="20"
Pour tenir la même promesse, la formule demande 240 pièces, et la simulation 288. De combien de pour cent faut-il augmenter le niveau de la formule ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La valise de maternité"
Ma sœur devait accoucher en mai. Son mari avait tout calculé : la clinique est à vingt-deux minutes, le sac est prêt, l'appel prend une minute. « Vingt-trois minutes », disait-il. Elle a demandé que l'on répète. Que se passe-t-il ?

--- solution ---

Un dimanche d'avril, à trois heures du matin, elle a crié : « Maintenant ! » Il a mis son pantalon à l'envers. Il a cherché les clés huit minutes. Il est parti avec le sac. Il était au feu rouge quand il a vu que le siège à côté de lui était vide. Il est revenu. Elle était sur le perron, en robe de chambre, et elle riait tellement qu'elle se tenait à la rampe. Quarante et une minutes. Ils ont mis les clés sur un clou. En mai, pour de vrai, il a fait vingt-six minutes. Il a attaché sa ceinture à elle avant la sienne.
:::

## Récapitulatif {#S7}

:::resume
Une simulation rejoue des ventes au hasard et compte les semaines tenues. Son résultat tremble : quatre fois plus de semaines divisent l'erreur par deux. La formule se trompe quand les semaines se ressemblent, quand le délai varie, ou quand des commandes énormes arrivent. Vérifie ton programme sur un cas connu, puis cherche la cause du désaccord.
:::

:::references
- [clark-scarf-1960] couvre : le raisonnement par étages, point de départ des formules de ce module.
- [bimpikis-markakis-2016] couvre : des demandes à valeurs extrêmes, où les règles habituelles surestiment les gains.
- [mit-15-762j] couvre : la planification de chaînes à plusieurs étages.
:::
