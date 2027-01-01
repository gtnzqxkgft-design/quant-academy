## Vendre avant de fabriquer {#S1}

:::presentation
Dans les années 1990, Dell vend ses ordinateurs sans magasin, et les monte après la commande. Toutes les écoles racontent cette histoire. Elles racontent moins souvent la suite : en 2007, l'entreprise entre dans les hypermarchés, puis elle ferme des usines. Ce chapitre cherche pourquoi le modèle gagnait, avec des nombres, et pourquoi il a gagné de moins en moins. Les faits sont datés et sourcés. Les coûts de canal sont des exemples fictifs.
:::

:::objectifs
- Montrer ce que l'on gagne à ne plus deviner.
- Chiffrer une pièce qui perd sa valeur.
- Trouver le prix où un canal devient moins cher que l'autre.
- Dire quelle condition portait un avantage, et si elle tient encore.
:::

## Ne plus deviner {#S2}

:::definition id=def-direct titre="Monter à la commande"
Garder des **pièces**, et fabriquer le produit seulement quand un client l'a choisi, souvent après qu'il a payé. On échange l'attente du client contre la disparition des produits finis en réserve.
:::

:::propriete id=prop-choix titre="Produit contre somme"
On combine une pièce parmi $a$ avec une pièce parmi $b$, où $a$ et $b$ sont des entiers au moins égaux à 2. Il y a $a \times b$ produits différents, et $a + b$ pièces différentes. On a toujours $a \times b \geq a + b$.
:::

:::demonstration de=prop-choix
Chacune des $a$ premières pièces va avec chacune des $b$ secondes : cela fait $a \times b$ produits. Comparons : $a \times b - a - b = (a - 1)(b - 1) - 1$. Comme $a - 1 \geq 1$ et $b - 1 \geq 1$, le produit $(a - 1)(b - 1)$ vaut au moins 1. La différence est donc positive ou nulle. Elle est nulle seulement pour $a = b = 2$, et elle grandit très vite ensuite.
:::

:::exemple titre="Un produit seulement"
Une marque ne vend qu'un seul modèle, avec trois pièces. A-t-elle intérêt à monter à la commande pour éviter de deviner ?

--- solution ---

Pas pour cette raison. Avec un seul modèle, il n'y a rien à deviner sur la variété : il reste seulement à deviner la quantité. Monter à la commande ferait attendre le client sans simplifier la réserve. L'avantage de Dell venait de deux choses à la fois : beaucoup de combinaisons, et des pièces qui se démodent vite. Retire l'une des deux, et le modèle perd une jambe.
:::

:::attention
Le stock de pièces ne disparaît pas. Une partie dort chez le fournisseur, tout près de l'usine. Demande qui le paie.
:::

:::point id=P1 type=nombre reponse="120"
Une marque propose 6 processeurs, 5 mémoires et 4 disques. Combien d'ordinateurs différents peut-elle vendre ?
:::

## La valeur qui fond {#S3}

:::definition id=def-fonte titre="La valeur qui fond"
La part de sa valeur qu'une pièce perd en attendant, parce qu'une meilleure arrive ou que son prix baisse. L'avantage d'un petit stock vaut environ : les **jours gagnés**, fois la **perte par jour**.
:::

:::exemple titre="Douze jours contre le reste du monde"
Un article de l'époque donne à Dell une douzaine de jours de stock, quand ses concurrents remplissaient aussi les étagères des magasins. Un autre dit que les composants perdaient entre un demi et un pour cent par semaine. Que peut-on en tirer ?

--- solution ---

Un ordre de grandeur. Si un concurrent attend six semaines de plus, il perd entre 3 et 6 % de la valeur de ses pièces. Dans un métier où l'on gagne quelques pour cent, c'est énorme. On ne peut pas aller plus loin sans connaître le stock exact de chacun, et la date. Écris « entre 3 et 6 % », et non « 4,7 % ».
:::

:::python
```python
def avantage(prix, perte, s1, s2):
    return prix * perte * (s1 - s2)

for perte in (0.01, 0.005, 0.0, -0.01):
    print(perte, avantage(900, perte, 8, 1))
```
```sortie
0.01 63.0
0.005 31.5
0.0 0.0
-0.01 -63.0
```
:::

:::attention
Si les prix montent, le signe change : le petit stock devient un désavantage. En 2026, la mémoire est devenue plus chère, et des entreprises connues pour leurs étagères vides les ont remplies.
:::

:::point id=P2 type=nombre unite="€" reponse="68"
Une pièce perd 2 € par jour. Elle attend 40 jours chez un concurrent, et 6 jours chez nous. Quel est notre avantage par pièce ?
:::

## Choisir par où l'on vend {#S4}

:::definition id=def-canal titre="Le canal"
Le chemin entre l'usine et le client : en direct, en magasin, par un revendeur. Chaque canal a son coût, et chaque canal a ses clients.
:::

:::exemple titre="Le conseil d'un professeur"
En 2006, Sunil Chopra, professeur de logistique, demande si le modèle direct décline. Sa réponse est « oui et non ». Que propose-t-il ?

--- solution ---

Un mélange. La vente directe garde son intérêt pour les modèles variés, que l'on personnalise. Les magasins conviennent mieux aux modèles courants, qui se vendent vite. Selon lui, le bon canal dépend du produit et de la maturité du marché. C'est un avis argumenté, et non une loi. L'année suivante, Dell a commencé à vendre quelques modèles dans une chaîne d'hypermarchés.
:::

:::attention
Le calcul du coût suppose que le même client achètera par les deux chemins. Or certains n'achètent que s'ils peuvent toucher.
:::

:::point id=P3 type=nombre unite="€" reponse="400"
Livrer chez le client coûte 20 € de plus. Le magasin prend 5 % du prix. Pour quel prix les deux canaux coûtent-ils pareil ?
:::

## Un avantage qui s'use {#S5}

:::definition id=def-usure titre="L'usure d'un avantage"
Un avantage tient à des **conditions**. Quand l'une d'elles change, ou quand les concurrents ont appris, il diminue, même si l'entreprise travaille aussi bien qu'avant.
:::

:::methode titre="Réviser un modèle"
1. Écrire pourquoi il gagnait.
2. Lister ses conditions.
3. Mesurer chacune aujourd'hui.
4. Essayer autre chose en petit.
5. Garder ce qui sert encore quelqu'un.
:::

:::exemple titre="Ce qui a suivi"
Après 2007, Dell ferme une usine à Austin, annonce la fin de celle de Limerick, puis, en octobre 2009, celle de Winston-Salem, avec 905 emplois. Une partie du montage passe à des sous-traitants. Le modèle direct a-t-il échoué ?

--- solution ---

Il a très bien marché, puis les conditions ont changé. Les prix avaient baissé, les portables se montaient en grandes séries loin des clients, et les concurrents géraient mieux leur stock. Dell écrivait encore, dans son rapport de 2007, que la vente directe restait au centre de sa stratégie. Un modèle ne meurt pas d'un coup. Il rétrécit. Et derrière le mot « fermeture », il y a 905 personnes qui ont vidé un casier.
:::

:::attention
« Ils ont perdu leur avantage » ne veut pas dire « ils ont mal travaillé ». Cherche la condition avant de chercher le coupable.
:::

:::point id=P4 type=nombre unite="%" reponse="2.5"
Un modèle fait gagner 18 € sur un produit vendu 720 €. Que représente cet avantage, en pourcentage du prix ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La cassette"
Mon grand-père enregistrait les histoires du soir sur des cassettes. Il me les envoyait par la poste, avec un ruban. J'ai grandi. Les cassettes ont continué d'arriver. Je n'avais plus d'appareil pour les écouter. Qu'ai-je fait ?

--- solution ---

J'ai failli ne rien dire. Puis je l'ai appelé. « Papi, je n'ai plus de quoi les lire. » Il y a eu un grand silence, et j'ai eu honte. Puis il a dit : « Alors je te la raconte maintenant ? » Il était vingt-deux heures. J'avais un examen le lendemain. Je me suis couché, le téléphone sur l'oreiller. Le canal avait changé. L'histoire, non. C'était celle du renard, et il a fait toutes les voix.
:::

## Récapitulatif {#S7}

:::resume
Monter après la commande évite de deviner : on garde des pièces, et non des modèles. L'avantage d'un petit stock dépend de la vitesse à laquelle la valeur fond. Un coût fixe de livraison pèse plus quand les prix baissent. Un modèle gagne grâce à des conditions. Liste-les, et vérifie-les souvent.
:::

:::references
- [kraemer-dell] couvre : la vente directe et le stock qui perd sa valeur.
- [dell-time] couvre : la perte par semaine, et la comparaison avec le poisson.
- [cfo-dell-1998] couvre : l'argent du client qui arrive en premier.
- [dell-10k-2000] couvre : le cycle de trésorerie de 1999 et 2000.
- [dell-douze-jours] couvre : la douzaine de jours de stock.
- [dell-direct-stanford] couvre : les magasins, de 1991 à 1994.
- [dell-canal-kellogg] couvre : le modèle mixte proposé en 2006.
- [dell-hypermarche-2007] couvre : l'annonce de mai 2007.
- [dell-10k-2007] couvre : la vente directe au centre de la stratégie.
- [portables-magasins-2007] couvre : les ordinateurs portables livrés fin 2007.
- [dell-usines-2009] couvre : Austin et Limerick.
- [dell-caroline-2009] couvre : les 905 emplois.
- [dell-pieces-2026] couvre : le stock de pièces en 2026.
:::
