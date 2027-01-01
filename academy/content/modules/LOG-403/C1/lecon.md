## Ventes veut tout, finance veut rien {#S1}

:::presentation
Dans une entreprise, presque tout le monde travaille bien, et le résultat peut quand même être mauvais. Chaque service est jugé sur un nombre, et ces nombres tirent dans des directions opposées. Ce chapitre apprend à voir ces nombres, à mesurer ce que l'ensemble y perd, à se méfier des primes, et à chercher un accord qui tienne plus d'une semaine. Les entreprises sont fictives. Les faits réels portent leur source.
:::

:::objectifs
- Dire quel nombre juge chaque service, et ce qu'il pousse à faire.
- Mesurer un plan pour toute l'entreprise.
- Chiffrer ce que coûte une prime mal placée.
- Chercher le besoin derrière la demande.
:::

## Trois métiers, trois nombres {#S2}

:::definition id=def-nombre titre="Le nombre qui juge"
La mesure sur laquelle un service est noté. Les **ventes** : les clients servis. L'**usine** : le coût par pièce. La **finance** : l'argent immobilisé. Chacun améliore son nombre, et c'est ce qu'on lui a demandé.
:::

:::exemple titre="Plus de métier, moins d'accord"
En 1967, Paul Lawrence et Jay Lorsch comparent six organisations. Ils regardent les ventes, la recherche et la production de chacune. Que trouvent-ils ?

--- solution ---

Plus les services deviennent différents, chacun expert de son métier, plus il est difficile de les faire travailler ensemble. Les deux sont utiles : il faut des spécialistes, et il faut qu'ils se parlent. Les organisations qui s'en sortaient le mieux étaient celles où ces deux besoins allaient avec leur environnement. L'accord n'arrive donc pas tout seul. C'est un travail, et quelqu'un doit en être chargé.
:::

:::attention
Le coût par pièce baisse quand on fabrique plus. Il ne dit pas si quelqu'un achètera les pièces.
:::

:::point id=P1 type=nombre unite="€" reponse="15"
Régler la machine coûte 1 200 €. Chaque pièce coûte 12 € de plus. On en fabrique 400. Combien coûte une pièce en tout ?
:::

## Ce que perd l'ensemble {#S3}

:::definition id=def-local titre="Bon ici, mauvais partout"
Un choix **local** améliore le nombre d'un service. Il est bon pour l'entreprise seulement si la somme de ses effets, chez tous les autres et chez le client, reste positive.
:::

:::propriete id=prop-meme titre="Un objectif commun"
On peut vendre $d$ pièces. Chaque vente rapporte $m$, chaque invendue coûte $c$, avec $m$ et $c$ positifs. Le résultat de l'entreprise est le plus grand quand on fabrique exactement $d$ pièces.
:::

:::demonstration de=prop-meme
Si l'on fabrique $n \leq d$ pièces, on les vend toutes, et le résultat vaut $m \times n$ : il monte avec $n$, donc il est le plus grand en $n = d$. Si $n \geq d$, le résultat vaut $m \times d - c \times (n - d)$ : il descend quand $n$ monte, donc il est encore le plus grand en $n = d$. Des deux côtés, on arrive au même point. Dans la vraie vie, $d$ n'est pas connu d'avance. C'est le sujet du chapitre suivant.
:::

:::python
```python
def plan(n, d=800, m=12, c=5):
    v = min(n, d)
    return m * v - c * (n - v)

for n in (500, 650, 800, 950, 1100):
    print(n, plan(n))
```
```sortie
500 6000
650 7800
800 9600
950 8850
1100 8100
```
:::

:::exemple titre="Deux pentes"
Dans ce tableau, le résultat monte puis descend. La montée et la descente ont-elles la même pente ?

--- solution ---

Non. Avant 800, chaque lampe de plus rapporte 12 €. Après, chaque lampe de trop coûte 5 €. Manquer une vente fait donc plus mal qu'avoir un invendu. Si l'on n'est pas sûr du nombre de clients, mieux vaut se tromper un peu vers le haut. Avec un produit qui périme, les deux pentes s'inversent, et le conseil aussi.
:::

:::attention
Les invendus ont une ligne dans les comptes. Les ventes manquées n'en ont pas. Sans relevé, on croira toujours que l'on a trop de stock.
:::

:::point id=P2 type=nombre unite="€" reponse="2200"
On fabrique 500 pièces et l'on en vend 300. Une vente rapporte 10 €, une invendue coûte 4 €. Quel est le résultat ?
:::

## La prime qui déforme {#S4}

:::definition id=def-prime titre="Une mesure devenue un but"
Quand une récompense dépend d'une mesure, les gens soignent la mesure. Elle dit alors de moins en moins ce qu'elle disait avant. On appelle cette idée la loi de Goodhart.
:::

:::exemple titre="Récompenser l'un, espérer l'autre"
En 1975, Steven Kerr publie un article au titre célèbre : on récompense une chose, en espérant une autre. Cherche un exemple autour de toi, avant de lire la réponse.

--- solution ---

On espère des élèves curieux, et l'on note la mémoire. On espère un bon conseil, et l'on paie le nombre de ventes. On espère un client bien servi, et l'on compte la durée de l'appel. En 2016, une banque américaine a été condamnée parce que des employés ouvraient des comptes sans l'accord des clients, pour atteindre leurs objectifs. Ce n'est pas une raison pour ne rien mesurer. C'est une raison pour mesurer deux choses qui se surveillent l'une l'autre.
:::

:::attention
Une date fixe, un seuil, un prix : la prime crée un trait. Juste avant le trait, tout le monde court. Regarde ce qui se passe de l'autre côté.
:::

:::point id=P3 type=nombre unite="€" reponse="800"
Pour toucher une prime de 300 €, une équipe avance 100 ventes à 50 €, avec 10 % de remise. Combien cela coûte-t-il en tout ?
:::

## Ce que chacun veut vraiment {#S5}

:::definition id=def-position titre="Position et intérêt"
La **position** est ce que l'on demande : « 500 pièces ». L'**intérêt** est ce dont on a besoin : « ne plus faire attendre ce client ». Une position se discute par oui ou par non. Un intérêt a souvent plusieurs solutions.
:::

:::methode titre="Un accord qui dure"
1. Mettre tout le monde d'accord sur les nombres.
2. Demander à chacun ce qu'il craint.
3. Chercher trois solutions, avant d'en juger une.
4. Chiffrer chacune pour toute l'entreprise, et dire qui y perd.
5. Corriger l'objectif de celui qui y perd.
6. Écrire qui fait quoi, et pour quand.
:::

:::exemple titre="Le transporteur et le lundi"
L'entrepôt refuse de charger le lundi. Le transporteur n'a de camion que le lundi. Trois mois de disputes. Que demande-t-on ?

--- solution ---

« Pourquoi pas le lundi ? » Parce que les retours du week-end bloquent le quai jusqu'à onze heures. « À quelle heure part le camion ? » À quatorze heures. Il y avait trois heures libres, tous les lundis, depuis trois mois. Le mot « lundi » était une position, des deux côtés. Le quai, à midi, était vide.
:::

:::attention
Couper en deux récompense celui qui exagère. Au mois suivant, chacun arrivera avec un nombre plus grand.
:::

:::point id=P4 type=nombre unite="€" reponse="300"
Une série de plus coûte 700 € par mois. Elle évite 250 pièces en stock, à 4 € chacune. Combien gagne l'entreprise par mois ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le volume de la télévision"
Chez mes grands-parents, il y avait une guerre. Lui montait le son de la télévision. Elle le baissait. Cela durait depuis onze ans, tous les soirs, sans un mot. Un jour, ma cousine a demandé à chacun : « Pourquoi ? » Qu'ont-ils répondu ?

--- solution ---

Lui a mis longtemps. « Je n'entends plus bien. Je ne voulais pas qu'elle le sache. » Elle a mis plus longtemps encore. « Quand c'est trop fort, je n'entends plus s'il respire, la nuit. Alors je m'habitue au silence. » Ma cousine a acheté un casque. Il le met le soir, d'un seul côté. L'autre oreille est pour elle. Ils s'assoient plus près qu'avant.
:::

## Récapitulatif {#S7}

:::resume
Chaque service améliore le nombre qui le juge. Additionne les effets partout avant d'applaudir une économie, et compte les ventes manquées. Une récompense déforme la mesure sur laquelle elle repose. Derrière une demande, cherche un besoin. Et si un service doit perdre pour que l'ensemble gagne, change sa note, par écrit.
:::

:::references
- [lawrence-lorsch-1967] couvre : des services différents, plus difficiles à accorder.
- [oyer-1998] couvre : les ventes qui montent en fin d'exercice.
- [kerr-1975] couvre : récompenser une chose en espérant une autre.
- [cfpb-wells-2016] couvre : les comptes ouverts sans accord, en 2016.
- [wiki-goodhart] couvre : l'origine de la loi qui porte ce nom.
- [negocier-interets] couvre : positions et intérêts.
:::
