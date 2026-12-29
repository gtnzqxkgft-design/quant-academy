## Les clés dans le saladier {#S1}

:::presentation
Compter semble facile, jusqu'au moment où l'on compte deux fois la même chose. Ce chapitre va plus loin que les combinaisons : lettres répétées, puissances d'une somme, objets identiques, groupes qui se croisent. Et une idée toute simple qui prouve des choses étonnantes.
:::

:::objectifs
- Compter avec permutations et combinaisons, même quand des objets se ressemblent.
- Développer une puissance avec la formule du binôme.
- Appliquer l'inclusion-exclusion.
- Prouver une existence avec le principe des tiroirs.
:::

## Que compte-t-on ? {#S2}

:::methode titre="Trois questions avant de compter"
1. L'ordre change-t-il le résultat ?
2. Peut-on prendre deux fois la même chose ?
3. Ai-je compté plusieurs fois la même situation ? Si oui, combien ?
:::

:::point id=P1 type=nombre reponse="10"
Cinq amis se serrent tous la main, une seule fois. Combien de poignées de main ?
:::

## Des lettres qui se ressemblent {#S3}

:::propriete id=prop-repetition titre="Mots à lettres répétées"
Avec $n$ lettres dont $n_1$ d'une sorte, $n_2$ d'une autre, et ainsi de suite, il y a $\frac{n!}{n_1! \times n_2! \times \cdots}$ mots différents.
:::

:::demonstration de=prop-repetition
Rends toutes les lettres différentes, avec des couleurs : il y a $n!$ mots. Efface les couleurs. Chaque mot apparaît $n_1!$ fois à cause de la première sorte, $n_2!$ fois à cause de la deuxième, et ces choix se combinent. On divise donc par le produit.
:::

:::point id=P2 type=nombre reponse="6"
Combien de mots différents avec les quatre lettres de OTTO ?
:::

## La puissance d'une somme {#S4}

:::propriete id=prop-binome titre="Formule du binôme de Newton"
$(a + b)^n = \binom{n}{0}a^n + \binom{n}{1}a^{n-1}b + \cdots + \binom{n}{k}a^{n-k}b^k + \cdots + \binom{n}{n}b^n$.
:::

:::demonstration de=prop-binome
Par récurrence. Pour $n = 1$, on lit $a + b$. Supposons la formule vraie pour $n$, et multiplions par $a + b$. Le terme $a^{n+1-k}b^k$ vient de deux endroits : $a^{n-k}b^k$ multiplié par $a$, et $a^{n-k+1}b^{k-1}$ multiplié par $b$. Son coefficient est $\binom{n}{k} + \binom{n}{k-1}$, c'est-à-dire $\binom{n+1}{k}$ d'après la formule de Pascal. Les termes des deux bouts gardent le coefficient $1$. La formule est donc vraie pour $n + 1$.
:::

:::point id=P3 type=nombre reponse="4"
On développe $(1 + x)^4$. Quel nombre se trouve devant $x$ ?
:::

## Des pièces toutes pareilles {#S5}

:::propriete id=prop-barres titre="Étoiles et barres"
Il y a $\binom{n + k - 1}{k - 1}$ façons de partager $n$ objets identiques entre $k$ personnes, si certaines peuvent ne rien recevoir. Si chacune doit recevoir au moins un objet, il y en a $\binom{n - 1}{k - 1}$.
:::

:::demonstration de=prop-barres
On aligne $n$ étoiles et $k - 1$ barres : les étoiles avant la première barre vont à la première personne, et ainsi de suite. Chaque dessin donne un partage, et un seul. On choisit donc $k - 1$ places parmi $n + k - 1$. Si chacun doit recevoir un objet, on en donne un à tout le monde, puis on partage les $n - k$ restants : $\binom{n - k + k - 1}{k - 1} = \binom{n - 1}{k - 1}$.
:::

:::point id=P4 type=nombre reponse="4"
On partage $3$ bonbons identiques entre $2$ enfants. L'un des deux peut ne rien recevoir. Combien de partages ?
:::

## Ajouter, retirer, rajouter {#S6}

:::propriete id=prop-union titre="Inclusion-exclusion"
Pour deux ensembles : on ajoute les tailles, puis on retire l'intersection. Pour trois : on ajoute les trois tailles, on retire les trois intersections deux à deux, on rajoute l'intersection des trois. Et ainsi de suite, en alternant les signes.
:::

:::demonstration de=prop-union
Prenons un élément qui se trouve dans exactement $m$ ensembles, avec $m \geq 1$. Il est compté $\binom{m}{1} - \binom{m}{2} + \binom{m}{3} - \cdots$ fois. Or $(1 - 1)^m = 0$ donne $1 - \binom{m}{1} + \binom{m}{2} - \cdots = 0$. Il est donc compté exactement une fois.
:::

:::point id=P5 type=nombre reponse="25"
$18$ élèves font du judo, $12$ de la natation, et $5$ font les deux. Combien font au moins un sport ?
:::

## Plus de pigeons que de nids {#S7}

:::propriete id=prop-tiroirs titre="Principe des tiroirs"
Si l'on range $n$ objets dans $k$ tiroirs, avec $n > k$, un tiroir au moins contient deux objets. Plus précisément, un tiroir contient au moins $\frac{n}{k}$ objets, arrondi à l'entier supérieur.
:::

:::demonstration de=prop-tiroirs
Par l'absurde. Si chaque tiroir contenait moins de $\frac{n}{k}$ objets, le total serait plus petit que $k \times \frac{n}{k} = n$. Or il vaut $n$. Un tiroir en contient donc au moins $\frac{n}{k}$, et comme c'est un entier, on arrondit au-dessus.
:::

:::point id=P6 type=nombre reponse="4"
Un tiroir contient des chaussettes noires, blanches et grises. Combien en sortir, dans le noir, pour être sûr d'avoir une paire de la même couleur ?
:::

## Comme en examen {#S8}

:::exemple titre="Les clés de quatre amis"
Quatre amis reprennent un trousseau au hasard. Quelle est la probabilité que personne n'ait le sien ?

--- solution ---

1. Il y a $4! = 24$ façons de reprendre les clés.
2. On compte les cas où au moins un ami a les siennes. Un ami fixé : $3! = 6$ cas, et il y a $4$ amis : $24$.
3. Deux amis fixés : $2! = 2$ cas, et $\binom{4}{2} = 6$ paires : $12$.
4. Trois amis fixés : $1$ cas, et $4$ trios : $4$. Quatre amis fixés : $1$ cas.
5. Inclusion-exclusion : $24 - 12 + 4 - 1 = 15$.
6. Il reste $24 - 15 = 9$ cas. La probabilité est $\frac{9}{24} = 0{,}375$.
:::

**Ton tour.** Fais le même calcul pour cinq amis, puis compare avec $\frac{1}{e} \approx 0{,}368$. Ensuite, essaie de vrais trousseaux avec des amis, vingt fois de suite, et note tes résultats.

## Récapitulatif {#S9}

:::resume
- Ordre ? Répétition ? Double compte ?
- Lettres répétées : on divise.
- Binôme : on choisit des parenthèses.
- Objets identiques : étoiles et barres.
- Groupes qui se croisent : ajouter, retirer, rajouter.
- Plus d'objets que de tiroirs : un double, à coup sûr.
:::

:::references
- [mit-6-042j] couvre : compter, inclusion-exclusion et principe des tiroirs ; en anglais.
- [lehman-mcs] couvre : le chapitre sur le dénombrement, avec des exercices ; en anglais.
:::
