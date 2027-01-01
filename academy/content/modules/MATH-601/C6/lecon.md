## Dans ta tête, tout est clair {#S1}

:::presentation
Un résultat démontré n'est pas encore un résultat partagé. Ce chapitre apprend à écrire un énoncé qui se comprend seul, à rédiger pour un lecteur qui ne peut pas te poser de question, à tenir dix minutes devant un tableau, et à recevoir une objection. C'est le dernier pas avant ton texte de quatre pages.
:::

:::objectifs
- Écrire un énoncé que l'on comprend seul.
- Rédiger un texte de maths qui respecte le temps de ses lecteurs.
- Choisir ce que l'on montre au tableau, et ce que l'on coupe.
- Répondre à une objection, qu'elle soit juste ou fausse.
:::

## Un énoncé que l'on comprend seul {#S2}

:::definition id=def-enonce titre="Énoncé autonome"
Un énoncé est **autonome** s'il présente toutes ses lettres, donne toutes ses conditions et dit ce qu'il promet. On doit pouvoir le lire sans la page d'avant.
:::

:::exemple titre="Trois phrases à réparer"
Rendre autonomes : (1) « $n^2 \geq 2n$ » ; (2) « la somme des nombres impairs vaut $n^2$ » ; (3) « pour $x$ assez grand, $x^2 > 10x$ ».

--- solution ---

(1) Pour tout entier $n \geq 2$, $n^2 \geq 2n$.

(2) Pour tout entier $n \geq 1$, la somme des $n$ premiers nombres impairs vaut $n^2$. Par exemple, $1 + 3 + 5 = 9 = 3^2$.

(3) Pour tout réel $x > 10$, $x^2 > 10x$. « Assez grand » est devenu un nombre.
:::

:::attention
« Pour tout $x$, il existe $y$ » permet à $y$ de changer avec $x$. « Il existe $y$ tel que, pour tout $x$ » demande un seul $y$ pour tous. Pour tout entier, il existe un entier plus grand : c'est vrai. Il existe un entier plus grand que tous les autres : c'est faux.
:::

:::point id=P1 type=nombre reponse="2"
« Pour tout entier $n \geq 1$, $a \leq \frac{b}{n}$. » Combien de lettres n'ont pas été présentées ?
:::

## Écrire pour être lu {#S3}

:::definition id=def-lisible titre="Texte lisible"
Un texte de maths est **lisible** si l'on peut le lire à voix haute. Chaque formule est tenue par des mots, chaque lettre est présentée avant de servir, et chaque « donc » a une raison que l'on peut retrouver.
:::

:::methode titre="Rédiger quatre pages"
1. Première page : la question, le résultat, un exemple.
2. Ensuite : les définitions, juste avant le moment où elles servent.
3. Puis : les lemmes, un par un, et la preuve qui les assemble.
4. À la fin : ce que l'on ne sait pas faire, et ce que l'on aimerait savoir.
5. Relire en cherchant les lettres que personne n'a présentées.
:::

:::exemple titre="La même preuve, habillée"
« $n = 2k$, $n^2 = 4k^2$, pair. » Récrire pour un lecteur.

--- solution ---

« Soit $n$ un entier pair. Il existe donc un entier $k$ tel que $n = 2k$. Alors $n^2 = 4k^2 = 2 \times (2k^2)$, et $2k^2$ est un entier. Le carré de $n$ est donc pair. » Le calcul n'a pas changé. Les mots disent d'où vient $k$, et pourquoi l'on peut conclure.
:::

:::attention
« Il est clair que », « on vérifie facilement que » : si c'est court, écris-le. Si c'est long, dis que c'est long, et donne l'idée. Knuth conseille aussi de séparer deux formules par des mots, et de ne pas commencer une phrase par un symbole.
:::

:::python
```python
def oublis(lettres, dites):
    c = 0
    for s in lettres:
        if s not in dites:
            c = c + 1
    return c

print(oublis(["n", "a", "b"], ["n"]))
print(oublis(["n", "k"], ["n", "k"]))
```
```sortie
2
0
```
:::

:::point id=P2 type=nombre unite="h" reponse="3"
Tu récris un passage. Cela fait gagner 15 minutes à chacun de tes 12 lecteurs (exemple fictif). Combien d'heures gagnées en tout ?
:::

## Dix minutes debout {#S4}

:::definition id=def-expose titre="Exposé"
Un **exposé** présente une idée, pas un texte. Ceux qui écoutent ne peuvent pas revenir en arrière. On y montre la question, un exemple, le cœur de la preuve et une conclusion. Les détails restent dans le texte.
:::

:::methode titre="Préparer dix minutes"
1. Écrire la phrase que chacun doit emporter. Elle sera le titre.
2. Choisir l'exemple le plus petit qui montre l'idée.
3. Compter les lignes possibles, avec la montre.
4. Décider à l'avance de ce que l'on coupera.
5. Répéter à voix haute, silences compris.
:::

:::exemple titre="Des titres qui disent quelque chose"
Dans un cours de sciences de la Terre, des titres courts ont été remplacés par des phrases complètes. Les bonnes réponses sont passées de 69 % à 79 %. Que peut-on en conclure ?

--- solution ---

Dans ce cours, les phrases ont aidé. C'est une seule étude, sur un seul cours : on ne peut pas promettre le même écart ailleurs. Mais l'essai ne coûte rien. « Une somme sans fin peut rester sous 2 » dit déjà le théorème. « Résultat » ne dit rien.
:::

:::attention
En retard, on ne parle pas plus vite. On saute une partie, et l'on garde la conclusion.
:::

:::point id=P3 type=nombre unite="min" reponse="6"
Dix minutes au tableau : 1 pour la question, 2 pour l'exemple, 1 pour la conclusion. Combien de minutes restent pour la preuve ?
:::

## Quelqu'un lève la main {#S5}

:::definition id=def-objection titre="Objection"
Une **objection** montre un endroit du texte où quelqu'un ne peut pas avancer. Elle peut être juste : on corrige l'énoncé. Elle peut être fausse : on montre pourquoi, et l'on ajoute souvent une remarque, car d'autres hésiteront au même endroit.
:::

:::methode titre="Répondre à une objection"
1. La redire avec ses propres mots, et demander si c'est bien cela.
2. L'essayer sur l'exemple de la personne.
3. Si elle est juste : remercier, et réparer l'énoncé.
4. Si elle est fausse : montrer le calcul, sans la presser.
5. Si l'on ne sait pas : le dire, chercher, puis répondre vraiment.
:::

:::exemple titre="Deux mains levées"
On a écrit : « pour tout réel $x$, $x^2 \geq x$ », puis : « un ensemble de $n$ éléments a $2^n$ parties ». Première main : « et $x = 0{,}5$ ? » Seconde main : « l'ensemble vide n'a aucune partie ». Que répondre ?

--- solution ---

La première a raison : $0{,}25 < 0{,}5$. On écrit : pour tout réel $x \geq 1$ ou $x \leq 0$.

La seconde se trompe : l'ensemble vide a une partie, lui-même, et $2^0 = 1$. On la remercie aussi, et l'on ajoute la remarque au texte.
:::

:::attention
Un contre-exemple suffit contre un « pour tout ». « C'est un cas particulier » n'est pas une réponse.
:::

:::point id=P4 type=nombre reponse="2"
On a écrit : « pour tout entier $n \geq 1$, $n^2 > n$ ». Quelqu'un objecte $n = 1$. À partir de quel entier l'énoncé est-il vrai ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le chemin de la boulangerie"
Un touriste arrête mon voisin Émile. « La boulangerie ? » Émile aime rendre service. « Vous prenez là où il y avait le cinéma, et après chez Martine, c'est à gauche. » Le touriste remercie, et ne bouge pas. Émile non plus. Que faire ?

--- solution ---

J'ai demandé au touriste ce qu'il voyait. « Une fontaine. » Alors Émile s'est gratté la tête. « À la fontaine, à gauche. Puis ça sent le pain. » L'homme est parti. Nous l'avons regardé tourner au bon endroit. Émile était songeur. « Il ne connaît pas Martine. » Non. « Ni le cinéma. » Il a fermé depuis trente ans. Émile a gardé les mains dans ses poches un moment. « C'était un beau cinéma. » Le touriste est repassé, avec une baguette. Il en a cassé un bout pour chacun, et Émile lui a raconté le cinéma.
:::

## Récapitulatif {#S7}

:::resume
Présente tes lettres, tes conditions, ta promesse. Mets le résultat au début, et des mots entre les formules. Au tableau : une idée, un exemple, une conclusion. Devant une objection, redis-la, essaie-la, puis corrige ou explique. Et si tu ne sais pas, dis-le.
:::

:::references
- [knuth-ecrire-maths-1989] couvre : les conseils d'écriture, des symboles aux phrases.
- [mit-18-821] couvre : écrire, présenter et réviser un travail de recherche à plusieurs.
- [alley-titres-phrases] couvre : l'essai sur les titres en phrases, 79 % contre 69 %.
:::
