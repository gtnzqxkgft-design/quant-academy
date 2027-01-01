## Mille vélos et douze tiroirs {#S1}

:::presentation
Un catalogue peut compter mille versions fabriquées avec douze composants. Faut-il garder des produits finis, ou des pièces ? Ce chapitre compare les deux, montre l'intérêt de finir au dernier moment, cherche la pièce qui bloque un assemblage, et demande combien de versions garder. Les entreprises sont fictives, sauf quand une source est citée.
:::

:::objectifs
- Compter les versions et les composants.
- Comparer un stock de produits finis et un stock de composants communs.
- Repérer la pièce qui bloque tout.
- Chiffrer ce que rapporte une version.
:::

## Les versions se multiplient {#S2}

:::definition id=def-variete titre="Versions et composants"
Quand un produit se choisit parmi plusieurs options, le nombre de **versions** est le produit des nombres de choix. Le nombre de **composants** à garder est leur somme. Ajouter un choix ajoute un tiroir, et beaucoup de versions.
:::

:::exemple titre="Dix options à prendre ou à laisser"
Un vélo a un cadre, des roues, et dix options, chacune facultative. Combien de versions, et combien de composants ?

--- solution ---

Chaque option double le nombre de versions : $2^{10} = 1\,024$. Les composants sont $2 + 10 = 12$. Garder dix exemplaires de chaque version demanderait plus de dix mille vélos. Garder des composants demande douze tiroirs.
:::

:::attention
Prévoir le total ne suffit pas. Si une version se vend 8 fois par semaine avec un écart-type de 4, l'erreur habituelle vaut la moitié des ventes. Pour le total de 25 versions indépendantes, 200 ventes et un écart-type de 20, elle n'en vaut qu'un dixième.
:::

:::point id=P1 type=nombre unite="versions" reponse="60"
Un vélo se choisit parmi 4 cadres, 5 couleurs et 3 selles. Combien de versions existe-t-il ?
:::

## Attendre avant de choisir {#S3}

:::definition id=def-retarde titre="Différenciation retardée"
La **différenciation retardée** consiste à garder un produit commun à toutes les versions le plus longtemps possible, et à le personnaliser au dernier moment, une fois la demande connue. Le stock de sécurité porte sur le produit commun.
:::

:::propriete id=prop-commun titre="Le gain d'une pièce commune"
Si $n$ versions indépendantes ont le même écart-type $s$, le stock de sécurité passe de $n z s$, pour des produits finis, à $z \sqrt{n}\, s$, pour une pièce commune.
:::

:::demonstration de=prop-commun
Le besoin de la pièce commune est la somme des demandes des $n$ versions. Sa variance vaut $n s^2$, donc son écart-type $\sqrt{n}\, s$. On garde $z$ écarts-types. C'est le calcul de la mise en commun entre magasins, avec des versions à la place des lieux.
:::

:::exemple titre="Peindre d'avance, ou à la commande"
16 versions ont chacune un écart-type de 10 vélos par semaine. On garde 2 écarts-types. Que change le passage à des vélos non peints ?

--- solution ---

Vélos finis : $16 \times 2 \times 10 = 320$. Vélos non peints : $2 \times \sqrt{16} \times 10 = 80$. Il faut pouvoir peindre dans le délai que le client accepte. Sinon, le calcul est juste, et le client est parti.
:::

:::attention
Finir tard coûte souvent plus cher par pièce. Compare ce surcoût, multiplié par toutes les ventes, au stock évité. Hewlett-Packard a adapté ses imprimantes à chaque pays dans ses entrepôts, plutôt qu'à l'usine : un résumé de l'étude parle d'un gain d'environ 18 % sur le stock.
:::

:::point id=P2 type=nombre reponse="40"
Une pièce est commune à 16 versions indépendantes, d'écart-type 10 chacune. Quel est l'écart-type du besoin total de cette pièce ?
:::

## La pièce qui bloque tout {#S4}

:::definition id=def-blocage titre="Composant bloquant"
Le nombre de produits que l'on peut assembler est le plus petit des nombres permis par chaque composant : son stock, divisé par ce qu'il en faut pour un produit. Le composant qui donne ce minimum est le **composant bloquant**.
:::

:::python
```python
def faire(stock, kit):
    n = []
    for p in kit:
        k = stock[p] // kit[p]
        n.append(k)
    return min(n)

kit = {'cadre': 1, 'roue': 2}
print(faire({'cadre': 40, 'roue': 70}, kit))
print(faire({'cadre': 40, 'roue': 90}, kit))
```
```sortie
35
40
```
:::

:::exemple titre="Le verrou suivant"
Un atelier a 40 cadres, 70 roues et 36 selles. Il faut deux roues par vélo. Combien de vélos peut-il assembler ? Et s'il reçoit 20 roues ?

--- solution ---

Les roues permettent 35 vélos, les selles 36, les cadres 40 : on en assemble 35. Avec 90 roues, elles en permettent 45. Ce sont alors les selles qui bloquent, à 36. Débloquer une pièce découvre la suivante.
:::

:::attention
Commencer un produit auquel il manque une pièce ne fait pas avancer l'atelier. Il occupe de la place et de l'argent, et il ne se vend pas. Prépare le lot complet avant le premier geste.
:::

:::point id=P3 type=nombre unite="vélos" reponse="25"
Un atelier a 30 cadres et 50 roues. Il faut un cadre et deux roues par vélo. Combien de vélos peut-il assembler ?
:::

## Combien de versions garder {#S5}

:::definition id=def-gamme titre="Versions rapides, versions rares"
Dans beaucoup de catalogues, une petite part des versions fait une grande part des ventes. On garde en stock les versions **rapides**, et l'on fabrique les **rares** à la commande, avec des composants communs. La proportion varie d'une entreprise à l'autre : elle se mesure.
:::

:::methode titre="Ce que rapporte une version"
1. Multiplier ses ventes annuelles par sa marge.
2. Retirer ce qu'elle coûte chaque année : réglages, place, photos, temps.
3. Estimer la part de ses clients qui prendraient une autre version.
4. Comparer ce que l'on gagne avec elle, et sans elle.
5. Essayer le retrait dans un seul magasin, et compter.
:::

:::exemple titre="La garder, ou la retirer ?"
Une version se vend 200 fois par an, avec 30 € de marge, et coûte 5 000 € par an à garder. Sans elle, 60 % des clients prendraient une autre version, avec la même marge. Que faire ?

--- solution ---

Avec elle : $200 \times 30 - 5\,000 = 1\,000$ € par an. Sans elle : $0{,}6 \times 200 \times 30 = 3\,600$ €. On la retire, à condition que les 60 % soient vrais. S'ils n'étaient que 15 %, il resterait 900 € : il faudrait la garder.
:::

:::attention
Une version rare peut être indispensable à quelqu'un : une très petite taille, une pièce de rechange. Et un client qui achète cent produits courants part parfois avec sa commande entière quand on retire le seul produit rare qu'il voulait.
:::

:::point id=P4 type=nombre unite="ventes" reponse="12.5"
Un catalogue a 100 versions. Vingt d'entre elles font l'essentiel des ventes. Les 80 autres se partagent 1 000 ventes par an. Combien de ventes par version rare, en moyenne ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le tiroir à câbles de Papa"
Mon père garde tous les câbles. Un tiroir, puis deux, puis une commode. Il dit : « On ne sait jamais. » Dimanche, il cherchait de quoi recharger le téléphone de ma mère. Que fait-on ?

--- solution ---

On a tout vidé sur le tapis. Cent douze câbles. Nous les avons triés par prise, à genoux, pendant que la pluie tombait. Quatre prises différentes couvraient presque toute la maison. On en a gardé deux de chaque, et une petite boîte pour les curieux. Au fond du dernier tiroir, il y avait le chargeur d'un appareil photo. L'appareil, lui, est perdu depuis longtemps. Mon père a tenu le chargeur un moment. « C'est celui de votre naissance. » On l'a remis dans le tiroir, tout seul, à plat. Ce n'était plus un câble.
:::

## Récapitulatif {#S7}

:::resume
Les versions se multiplient, les composants s'additionnent. Garde ce qui est commun, et finis au dernier moment, si le client peut attendre cette dernière étape. Un assemblage s'arrête au composant le plus rare. Mesure ce que chaque version rapporte après ses frais, et ce que feraient ses clients sans elle.
:::

:::references
- [lee-billington-carter-1993] couvre : des imprimantes adaptées à chaque pays dans l'entrepôt.
- [eppen-1979] couvre : la mise en commun de demandes qui varient chacune de leur côté.
- [mit-esd-273j] couvre : la planification et les stocks dans les chaînes logistiques.
:::
