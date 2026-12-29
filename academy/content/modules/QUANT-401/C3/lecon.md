## Classer pour comparer {#S1}

:::presentation
Pour vérifier qu'une caractéristique compte, on classe toutes les actions, on achète un bout du classement et on vend l'autre. Le reste du chapitre sert à ne pas se tromper soi-même.
:::

:::objectifs
- Construire un facteur par un tri.
- Mesurer sa prime et sa précision.
- N'utiliser que des données déjà publiées.
- Vérifier que la prime résiste aux frais et au hasard.
:::

## Former les deux groupes {#S2}

:::definition id=def-facteur titre="Facteur par tri"
À chaque date de tri :

1. on classe les titres selon une caractéristique connue ce jour-là ;
2. on forme des groupes, souvent des tiers, des cinquièmes ou des dixièmes ;
3. le facteur est le rendement du groupe d'un bout, moins celui de l'autre bout, **jusqu'au tri suivant**.
:::

:::propriete id=prop-marche titre="Ce qui reste du marché"
Si le groupe acheté a un bêta $\beta_h$ et le groupe vendu un bêta $\beta_b$, le facteur a un bêta $\beta_h - \beta_b$.
:::

:::demonstration de=prop-marche
$R_h = \alpha_h + \beta_h M + \varepsilon_h$ et $R_b = \alpha_b + \beta_b M + \varepsilon_b$. La différence vaut $(\alpha_h - \alpha_b) + (\beta_h - \beta_b) M + (\varepsilon_h - \varepsilon_b)$.
:::

:::point id=P1 type=nombre reponse="7" unite=%
Groupe acheté : 11 %. Groupe vendu : 4 %. Rendement du facteur, en % ?
:::

## La prime {#S3}

:::definition id=def-prime titre="Prime d'un facteur"
C'est son rendement moyen. Avec $n$ mois et une volatilité mensuelle $\sigma$, son erreur type vaut $\sigma / \sqrt{n}$.
:::

:::point id=P2 type=nombre reponse="1"
Prime : 0,3 % par mois. Volatilité : 3 % par mois. 100 mois. Statistique t ?
:::

## Ne pas lire l'avenir {#S4}

:::methode titre="Des données telles qu'on les connaissait"
1. Dater chaque chiffre par sa **publication**, pas par sa clôture.
2. Garder la première version publiée, pas la version corrigée.
3. Garder les sociétés disparues, jusqu'à leur dernier rendement.
4. En cas de doute sur une date, attendre plus longtemps.
:::

:::point id=P3 type=nombre reponse="15"
Des comptes sont clos au mois 12 et publiés 3 mois plus tard. À partir de quel mois peut-on trier avec ?
:::

## Une prime qui résiste {#S5}

:::definition id=def-double titre="Tri double"
On classe d'abord selon une caractéristique, puis selon une autre à l'intérieur de chaque groupe. On compare ainsi des titres semblables sur la première.
:::

:::attention
Une prime se touche après les frais, avec des titres que l'on peut acheter, vendre et emprunter. Sur le papier, tout est gratuit.
:::

:::point id=P4 type=nombre reponse="3" unite=%
Prime avant frais : 5 %. Quatre tours par an, à 0,5 % chacun. Prime après frais, en % ?
:::

## Comme en entretien {#S6}

Deux cents caractéristiques tirées au hasard, sur des actions sans aucune prime :

```python
import numpy as np
g = np.random.default_rng(4)
r = g.normal(0, 8, (120, 300))
n = 0
for k in range(200):
    c = g.normal(0, 1, 300)
    o = np.argsort(c)
    b = r[:, o[:60]].mean(1)
    h = r[:, o[-60:]].mean(1)
    f = h - b
    s = f.std() / 120 ** 0.5
    if abs(f.mean() / s) > 2:
        n += 1
print(n, 'facteurs sur 200')
```

Tous ces « facteurs » sont faux, et pourtant plusieurs passent le seuil. Quand beaucoup de gens cherchent, un $t$ de 2 ne suffit plus : certains chercheurs demandent 3.

:::exemple titre="Défendre un facteur"
« J'ai trouvé une prime de 7 % par an, $t = 2{,}8$. » Quatre questions à poser, dans l'ordre.

--- solution ---

1. Combien d'autres idées as-tu essayées avant celle-ci ?
2. Tes données étaient-elles publiques le jour du tri ? Et les sociétés disparues ?
3. Que reste-t-il après les frais, avec des poids selon la taille ?
4. Que devient la prime quand on ajoute marché, taille, valeur et tendance dans une régression ?
:::

## Récapitulatif {#S7}

:::resume
- Un facteur : un bout du classement, moins l'autre.
- On trie sur le passé publié, on mesure la suite.
- La prime se juge avec son erreur type.
- Tri double : séparer deux effets.
- Frais, prêt de titres, nombre d'essais : tout compte.
:::

:::references
- [bkm-investments] couvre : les facteurs taille et valeur, et les tests empiriques ; en anglais, ouvrage non ouvert.
- [mit-18-s096] couvre : les modèles de facteurs ; en anglais, cours avancé.
- [numpy-debutants] couvre : les tableaux et les tris du programme ; en anglais.
:::
