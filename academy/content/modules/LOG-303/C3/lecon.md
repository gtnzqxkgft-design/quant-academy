## Trois chefs, trois coussins {#S1}

:::presentation
Une chaîne a plusieurs étages, et chacun voudrait son stock de sécurité. Ce chapitre apprend à compter les jours que personne ne couvre, à en déduire la taille d'un coussin, et à comparer les endroits où le poser. Le fabricant de vélos de ce chapitre est un exemple fictif.
:::

:::objectifs
- Calculer le délai net d'un étage.
- Relier le délai promis au stock de sécurité.
- Dire ce que vaut la patience d'un client.
- Comparer quatre placements sur une même chaîne.
:::

## Le délai que personne ne couvre {#S2}

:::definition id=def-net titre="Délai net"
Un étage attend ses pièces $e$ jours, travaille $t$ jours, et promet de livrer en $p$ jours. Son **délai net** vaut $e + t - p$. C'est le nombre de jours qu'il doit couvrir avec un stock de sécurité. S'il vaut zéro, aucun stock n'est nécessaire.
:::

:::exemple titre="L'atelier des cadres"
L'atelier attend ses tubes 9 jours, puis soude et peint pendant 16 jours. Le magasin veut un cadre tout de suite. Combien de jours faut-il couvrir ?

--- solution ---

$9 + 16 - 0 = 25$ jours. Si le fournisseur de tubes gardait un stock et livrait aussitôt, il en resterait 16. Les neuf jours n'auraient pas disparu : c'est lui qui les couvrirait.
:::

:::attention
Le délai d'un étage ne commence pas à sa porte. Quand il manque de pièces, il subit aussi le délai de celui qui le précède.
:::

:::point id=P1 type=nombre unite="jours" reponse="16"
Un étage attend ses pièces 10 jours, travaille 6 jours, et promet une livraison immédiate. Quel est son délai net ?
:::

## Quatre fois plus long, deux fois plus gros {#S3}

:::propriete id=prop-racine titre="Un coussin en racine du délai"
Si les ventes des différents jours sont indépendantes et de même écart-type, le stock de sécurité est proportionnel à la racine du délai net : $k \sqrt{e + t - p}$, où $k$ est le stock de sécurité d'un seul jour.
:::

:::demonstration de=prop-racine
Sur $n$ jours indépendants d'écart-type $s$, la variance des ventes totales vaut $n s^2$, donc leur écart-type vaut $s \sqrt{n}$. Le stock de sécurité garde $z$ écarts-types : $z s \sqrt{n}$. Avec $k = z s$, on obtient $k \sqrt{n}$.
:::

:::python
```python
def coussin(k, e, t, p):
    net = e + t - p
    if net < 0:
        net = 0
    return k * net ** 0.5

for p in (0, 9, 16, 25):
    print(p, coussin(10, 9, 16, p))
```
```sortie
0 50.0
9 40.0
16 30.0
25 0.0
```
:::

:::attention
De 25 à 16 jours, neuf jours font gagner 10 pièces. De 9 à 0 jour, neuf jours en font gagner 30. Les derniers jours sont les plus précieux.
:::

:::point id=P2 type=nombre unite="pièces" reponse="30"
Le stock de sécurité d'un jour vaut 10 pièces. Combien en faut-il pour un délai net de 9 jours ?
:::

## Ce que l'on promet au client {#S4}

:::definition id=def-garanti titre="Délai garanti"
Un délai est **garanti** quand l'étage suivant peut compter dessus à chaque commande. Ce n'est pas un délai moyen. Le modèle de Graves et Willems, publié en 2000, cherche où placer les stocks de sécurité quand tous les étages se font des promesses de ce genre.
:::

:::exemple titre="Cinq jours de patience"
Le montage dure 9 jours, les cadres sont disponibles aussitôt, et un jour demande 10 vélos de sécurité. Que change une promesse de 5 jours ?

--- solution ---

Sans promesse : $10 \times \sqrt{9} = 30$ vélos. Avec elle : $10 \times \sqrt{4} = 20$ vélos. À 60 € par vélo et par an, on économise 600 €. Il reste à savoir combien de clients refuseraient d'attendre, et ce qu'ils rapportaient.
:::

:::attention
Promettre un délai court sans stock pour le tenir ne supprime pas les jours. Ils retombent sur l'atelier, ou sur le client. Le modèle suppose aussi que la demande reste sous une limite convenue d'avance ; au-delà, il faut des moyens exceptionnels.
:::

:::point id=P3 type=nombre unite="jours" reponse="16"
Le délai total d'une chaîne est de 25 jours. On promet au client une livraison en 9 jours. Combien de jours reste-t-il à couvrir ?
:::

## Quatre façons de poser un coussin {#S5}

:::methode titre="Comparer des placements"
1. Noter le délai de travail de chaque étage, et le coût annuel d'une pièce gardée.
2. Fixer le délai promis au client.
3. Pour chaque étage, choisir : livrer aussitôt, ou transmettre tout son délai.
4. Calculer les délais nets, les coussins, puis le coût total.
5. Garder le placement le moins cher, et le plus simple en cas d'égalité.
:::

:::exemple titre="Tubes, cadres, vélos"
Les tubes prennent 9 jours, les cadres 16, le montage 9. Garder une pièce un an coûte 8 €, 20 € et 60 €. Un jour à couvrir demande 10 pièces. Où poser les coussins, si l'on promet une livraison immédiate ?

--- solution ---

- Vélos seuls : 34 jours, $10 \times \sqrt{34} \approx 58{,}3$ vélos, soit environ 3 500 €.
- Tubes et vélos : 30 tubes et 50 vélos, soit $240 + 3\,000 = 3\,240$ €.
- Trois coussins : 30 tubes, 40 cadres, 30 vélos, soit $240 + 800 + 1\,800 = 2\,840$ €.
- Cadres et vélos : 50 cadres et 30 vélos, soit $1\,000 + 1\,800 = 2\,800$ €.

Le dernier est le moins cher, de peu. Il évite surtout de gérer un troisième stock.
:::

:::propriete id=prop-bornes titre="Tout, ou rien"
Dans une chaîne en ligne, quand les coussins suivent une racine, il existe un meilleur placement où chaque étage promet soit une livraison immédiate, soit tout son délai.
:::

:::demonstration de=prop-bornes
Fixons les autres promesses, et faisons varier $p$ entre 0 et le délai complet $d$ de l'étage. Le coût des deux étages concernés vaut $a \sqrt{d - p} + b \sqrt{p + c}$. Chaque racine est une fonction concave de $p$ : la somme aussi. Une fonction concave sur un intervalle atteint son minimum à une extrémité, donc en $p = 0$ ou en $p = d$.
:::

:::attention
Ce résultat vaut pour une chaîne en ligne, avec des promesses tenues et une racine. Dans un réseau ramifié, il faut un calcul plus complet. Chez Kodak, un projet mené avec ces méthodes a rapporté de fortes baisses de stock sur plusieurs flux ; ce sont les chiffres de ceux qui ont mené le projet.
:::

:::point id=P4 type=nombre unite="€" reponse="800"
Un placement garde 20 cadres à 15 € par an et 10 vélos à 50 € par an. Quel est son coût annuel ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le manteau de Lison"
Lison a neuf ans, et l'école commence à huit heures trente. Chaque matin, on crie « on part dans cinq minutes ! » Chaque matin, on part en retard. Mettre ses chaussures lui prend cinq minutes. Que se passe-t-il ?

--- solution ---

On a compté, un lundi, avec elle. Les chaussures, cinq minutes. Mais avant, il y a le manteau. Avant le manteau, le doudou à cacher sous l'oreiller, et il ne faut pas que quelqu'un regarde. Avant le doudou, dire au revoir au poisson. Dix-neuf minutes. Nous n'avons rien supprimé. On a posé les chaussures et le manteau près de la porte, la veille, et l'on a crié dix minutes plus tôt. Mardi, elle était prête la première. Elle attendait sur la marche, très droite. Elle a dit : « Vous n'avez pas dit au revoir au poisson. »
:::

## Récapitulatif {#S7}

:::resume
Un étage doit couvrir l'attente, plus son travail, moins sa promesse. Son stock de sécurité suit la racine de ce délai net. Une promesse plus longue au client réduit le stock. Pour placer les coussins, compare les coûts annuels : une pièce du début de chaîne dort moins cher qu'un produit fini.
:::

:::references
- [graves-willems-2000] couvre : le placement des stocks de sécurité avec des délais garantis.
- [willems-kodak-1996] couvre : une application de ces méthodes dans une grande entreprise.
- [mit-15-762j] couvre : la planification de chaînes à plusieurs étages.
:::
