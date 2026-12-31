## Ce que lit un modèle {#S1}

:::presentation
Un modèle de langage apprend ce qu'on lui donne à lire. Avant cela, quelqu'un a trié le web. Ce chapitre montre comment compter ce que chaque filtre garde, comment voir qui il efface, comment trouver les copies, et comment savoir si l'examen se cachait dans les textes.
:::

:::objectifs
- Calculer ce qui reste après plusieurs filtres.
- Mesurer la part gardée groupe par groupe.
- Mesurer la ressemblance de deux pages, et dire pourquoi on n'en compare pas toutes les paires.
- Corriger une note quand une partie du test avait fui.
:::

## L'entonnoir {#S2}

:::definition id=def-entonnoir titre="Taux de rétention"
Le taux de rétention d'un filtre est la part des pages qu'il garde, parmi celles **qu'il reçoit**. Si des filtres se suivent, les taux se multiplient : $q = q_1 \times q_2 \times \dots \times q_n$.
:::

Un filtre de langue garde 20 % des pages, puis un filtre de qualité garde 90 % du reste. À la fin, il reste 18 % du départ. Le second filtre a jeté 2 % du départ, et non 10 %.

:::propriete id=prop-ordre titre="L'ordre change la facture, pas le résultat"
Deux filtres jugent chaque page sans tenir compte l'un de l'autre. Le corpus final est le même dans les deux ordres. Si leurs taux sont $q_1$ et $q_2$, leurs coûts par page $c_1$ et $c_2$, et s'ils n'ont aucun lien entre eux, il vaut mieux commencer par le filtre 1 quand $\frac{c_1}{1 - q_1} < \frac{c_2}{1 - q_2}$.
:::

:::demonstration de=prop-ordre
Une page reste si elle passe les deux filtres : l'ordre n'y change rien. Pour la facture, compte le prix moyen d'une page. Le filtre 1 en premier coûte $c_1 + q_1 c_2$, car le filtre 2 ne lit que la part $q_1$. Le filtre 2 en premier coûte $c_2 + q_2 c_1$. La première somme est plus petite quand $c_1(1 - q_2) < c_2(1 - q_1)$. On divise par $(1 - q_1)(1 - q_2)$, qui est positif.
:::

Le rapport $\frac{c}{1-q}$ est le prix payé par page jetée. On commence donc par le filtre qui jette au meilleur prix.

:::attention
Deux filtres jettent chacun 30 % du corpus. Ensemble, ils en jettent entre 30 % et 60 %. Le nombre exact dépend des pages visées par les deux : il se compte, il ne se devine pas.
:::

:::point id=P1 type=nombre reponse="20" unite="%"
Un filtre garde 50 % des pages. Un second garde 40 % du reste. Quelle part des pages de départ reste-t-il ?
:::

## Ce que la moyenne cache {#S3}

En 2021, une équipe ouvre C4, un corpus tiré du web, et regarde ce qu'une liste de mots interdits en a retiré. Les textes en anglais afro-américain et les textes qui parlent de personnes LGBTQ+ sont partis plus souvent que les autres. Les auteurs déconseillent ce type de filtre.

:::definition id=def-groupe titre="Rétention d'un groupe"
La rétention d'un groupe est le nombre de textes de ce groupe **après** le filtre, divisé par leur nombre **avant**. On la compare à celle des autres textes.
:::

:::propriete id=prop-moyenne titre="La moyenne penche vers les gros groupes"
Si un groupe représente la part $w$ du corpus, avec une rétention $g$, et si les autres textes ont une rétention $h$, alors la rétention totale est $w\,g + (1 - w)\,h$.
:::

:::demonstration de=prop-moyenne
Sur $N$ textes, le groupe en compte $wN$ et en garde $wN g$. Les autres en comptent $(1-w)N$ et en gardent $(1-w)N h$. On additionne, puis on divise par $N$.
:::

Avec $w = 0{,}05$, faire tomber $g$ de 0,9 à 0,6 ne change le total que de 1,5 point. Voilà pourquoi une moyenne ne suffit pas.

:::exemple titre="Un dialecte dans vingt mille textes"
Nombres inventés. 20 000 textes, dont 1 000 en dialecte. Le filtre jette 10 % du tout et 35 % des textes en dialecte. Combien de fois plus souvent jette-t-il un texte en dialecte ?

--- solution ---

Il jette 2 000 textes en tout, dont 350 en dialecte. Les autres perdent donc 1 650 textes sur 19 000, soit 8,7 %. Le rapport vaut $35 / 8{,}68 \approx 4$.

On compare au reste, pas à la moyenne de 10 % : cette moyenne contient déjà le dialecte.
:::

Pour isoler l'effet d'un seul filtre, il faut deux corpus pareils, sauf ce filtre. C4 est publié en plusieurs versions, dont une sans nettoyage et une sans la liste de mots.

:::point id=P2 type=nombre reponse="40"
Un filtre garde 90 % des textes en tout, mais 60 % d'un groupe de 100 textes. Combien de textes de ce groupe a-t-il jetés ?
:::

## Presque la même page {#S4}

Dans C4, une phrase de 61 mots revient plus de 60 000 fois. Selon l'étude de 2022 qui l'a trouvée, les modèles entraînés sans les copies récitent dix fois moins souvent un texte appris.

:::definition id=def-ressemblance titre="Ressemblance de deux pages"
On coupe chaque page en morceaux de quelques mots. La ressemblance est le nombre de morceaux communs, divisé par le nombre de morceaux différents dans l'une ou l'autre : $J = \frac{c}{a + b - c}$. On l'appelle aussi **indice de Jaccard**.
:::

:::methode titre="Comparer deux pages"
1. Coupe chaque page en morceaux de $k$ mots, qui se chevauchent.
2. Enlève les répétitions à l'intérieur de chaque page.
3. Compte les morceaux communs, $c$.
4. Divise par $a + b - c$.
5. Compare à un seuil, choisi en lisant des paires réelles.
:::

Un million de pages forme environ 500 milliards de paires. On remplace alors chaque page par une petite signature.

:::propriete id=prop-signature titre="Une signature qui se souvient de la ressemblance"
On mélange au hasard la liste de tous les morceaux. Chaque page garde le premier de ses morceaux dans cette liste. La probabilité que deux pages gardent le même est égale à leur ressemblance $J$.
:::

:::demonstration de=prop-signature
Regarde les $a + b - c$ morceaux qui sont dans l'une ou l'autre page. Un seul d'entre eux arrive en tête de liste. S'il est commun, les deux pages le gardent. Sinon, une seule page le possède, et l'autre garde un autre morceau. Le mélange est au hasard : chacun a la même chance d'être en tête. La probabilité est donc $\frac{c}{a+b-c}$.
:::

Avec cent mélanges, la part de signatures égales donne une estimation de $J$, à quelques centièmes près. On ne compare ensuite que les pages dont les signatures se ressemblent.

:::python
```python
import random

random.seed(1)
A = set(range(0, 80))
B = set(range(20, 100))
J = len(A & B) / len(A | B)

m, egaux = 400, 0
for k in range(m):
    rang = list(range(100))
    random.shuffle(rang)
    a = min(rang[x] for x in A)
    b = min(rang[x] for x in B)
    egaux += (a == b)
print("vraie :", J)
print("estimée :", round(egaux/m, 2))
```
:::

Les deux nombres sont proches de 0,6. Le programme n'a comparé que les signatures.

:::point id=P3 type=nombre reponse="0.6"
Deux pages ont 6 morceaux en commun. Chacune en a aussi 2 que l'autre n'a pas. Quelle est leur ressemblance ?
:::

## L'examen dans le livre {#S5}

:::definition id=def-fuite titre="Fuite du test"
Il y a fuite quand des questions du test, avec leurs réponses, figurent dans les textes d'entraînement. La note mesure alors en partie la mémoire.
:::

L'équipe qui a ouvert C4 y a trouvé des exemples venus de tests publics. L'étude sur les copies a trouvé des textes d'entraînement dans plus de 4 % de certains jeux de validation courants.

:::propriete id=prop-note titre="Ce que la fuite ajoute"
Si une part $f$ des questions a été lue, si le modèle les réussit toutes, et s'il réussit une part $s$ des autres, la note affichée est $s + f(1 - s)$. La note propre se retrouve par $s = \frac{A - f}{1 - f}$, où $A$ est la note affichée.
:::

:::demonstration de=prop-note
Sur 1 question en moyenne, la part $f$ rapporte $f$, et la part $1 - f$ rapporte $(1-f)s$. La somme vaut $s + f - fs = s + f(1 - s)$. On isole $s$ dans $A = f + (1 - f)s$.
:::

Plus le modèle est faible, plus la fuite le flatte : le facteur $1 - s$ est grand quand $s$ est petit.

:::attention
Ne pas trouver une question mot pour mot ne prouve pas son absence. Elle peut être reformulée ou traduite. On cherche des morceaux communs, on relit les cas douteux, et on ajoute un test écrit après la collecte.
:::

:::point id=P4 type=nombre reponse="65" unite="%"
Un test de 100 questions. Le modèle en a lu 30, toutes réussies. Il réussit 50 % des autres. Quelle note affiche-t-il ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre modèle a 88 %. Pourquoi devrais-je vous croire ? »"
Exemple inventé. Le modèle obtient 88 % sur un vieux test public. Que réponds-tu ?

--- solution ---

**Le raisonnement.** Un vieux test public a eu le temps d'être copié. On cherche ses questions dans le corpus, par morceaux et non mot pour mot. On calcule la note sans les questions trouvées. On ajoute enfin un test écrit après la collecte des textes.

**En deux phrases.** « Sur des questions écrites après la collecte, il obtient 71 %, et c'est ce nombre que je retiens. L'écart avec 88 % vient sans doute en partie de questions déjà lues : voici celles que nous avons retrouvées. »
:::

## Récapitulatif {#S7}

:::resume
- Les parts gardées par des filtres se multiplient.
- On commence par le filtre qui jette au meilleur prix.
- Une moyenne haute peut cacher un groupe effacé.
- Ressemblance : le commun, sur tout ce qui est différent.
- Une signature au hasard remplace la page entière.
- Une question déjà lue mesure la mémoire.
:::

:::references
- [dodge-2021] couvre : ce que la liste de mots a retiré de C4, les textes de machines et les exemples de tests qui y restent. En anglais.
- [lee-doublons-2022] couvre : la phrase répétée 60 000 fois, l'effet du retrait des copies et le recouvrement avec les jeux de validation. En anglais.
:::
