## Quatre mots de trop, peut-être {#S1}

:::presentation
Un énoncé de maths est une liste de conditions, puis une promesse. Pour comprendre une condition, on l'enlève. Ce chapitre démonte le théorème du point fixe mot par mot, apprend à chercher un contre-exemple, à repérer une hypothèse qui ne sert pas, et à pousser un énoncé contre son bord.
:::

:::objectifs
- Enlever une hypothèse et chercher un contre-exemple.
- Dire laquelle est vraiment utilisée.
- Distinguer une condition suffisante d'une condition nécessaire.
- Affaiblir une hypothèse sans perdre la conclusion.
:::

## Enlever un mot {#S2}

:::methode titre="Démonter un énoncé"
1. Écris les hypothèses, une par ligne.
2. Enlève-en **une seule**.
3. Cherche un cas qui respecte toutes les autres et rate la conclusion.
4. Si tu le trouves, l'hypothèse est utile. Sinon, essaie de refaire la preuve sans elle.
:::

:::propriete id=prop-trois titre="Le théorème du point fixe ne supporte aucune perte"
Dans le théorème du point fixe, aucune des conditions suivantes ne peut être supprimée : « complet », « dans lui-même », « avec un même $q < 1$ pour tous les points ».
:::

:::demonstration de=prop-trois
**Sans « complet ».** $E = {]0 ; 1]}$ et $f(x) = \frac{x}{2}$. Le facteur est $\frac{1}{2}$, et le seul candidat, 0, n'est pas dans $E$.

**Sans « dans lui-même ».** $E = [0 ; 1]$ et $f(x) = \frac{x}{2} + 3$. Le seul candidat est 6.

**Sans un même $q$.** $E = [1 ; +\infty[$ et $f(x) = x + \frac{1}{x}$. Pour $x \neq y$, $|f(x) - f(y)| = |x - y|\left(1 - \frac{1}{xy}\right) < |x - y|$. Mais $f(x) = x$ donnerait $\frac{1}{x} = 0$.
:::

:::attention
« Rapprocher les points » et « les rapprocher d'un facteur fixé » sont deux hypothèses différentes. La première laisse le marcheur ralentir sans jamais s'arrêter.
:::

:::point id=P1 type=nombre reponse="0"
$f(x) = \frac{x}{2}$ sur $]0 ; 1]$. Combien de points fixes ?
:::

## Un seul cas suffit {#S3}

:::definition id=def-contre titre="Contre-exemple"
Un **contre-exemple** à « si A, alors B » est un objet qui vérifie A et ne vérifie pas B. Il suffit d'un seul pour que l'énoncé soit faux.
:::

:::exemple titre="Une formule qui avait l'air sûre"
$n^2 + n + 41$ est premier pour $n = 0, 1, 2, \dots, 39$. L'est-il pour tout $n$ ?

--- solution ---

Non. Pour $n = 40$, $n^2 + n + 41 = 40 \times 41 + 41 = 41^2$. On pouvait le deviner sans calcul : dès que $n + 1$ est un multiple de 41, le nombre se divise par 41. Chercher une **raison** d'échouer va souvent plus vite que d'essayer les cas un par un.
:::

:::attention
Un objet qui ne vérifie pas A ne réfute rien. Et quand un contre-exemple tombe, cherche l'énoncé voisin. « Si $n^2$ est divisible par 4, alors $n$ est divisible par 4 » est faux, à cause de 2. Mais $n$ est pair, et cela est vrai.
:::

:::python
```python
def premier(v):
    d = 2
    while d * d <= v:
        if v % d == 0:
            return False
        d = d + 1
    return v > 1

for p in (2, 3, 5, 7, 11, 13):
    m = 2**p - 1
    print(p, m, premier(m))
```
```sortie
2 3 True
3 7 True
5 31 True
7 127 True
11 2047 False
13 8191 True
```
:::

:::point id=P2 type=nombre reponse="11"
Quel est le plus petit nombre premier $p$ pour lequel $2^p - 1$ n'est **pas** premier ?
:::

## Le mot qui ne sert pas {#S4}

:::definition id=def-usage titre="Hypothèse utilisée"
Une hypothèse est **utilisée** dans une preuve s'il y a une ligne qui ne tient plus sans elle. Une hypothèse peut aussi en contenir une autre : si $d(f(x), f(y)) \leq q\, d(x, y)$, alors $f$ est continue, sans qu'on ait à le dire.
:::

:::exemple titre="Un adjectif en trop"
« Si $f$ est continue et croissante de $[0 ; 1]$ dans $[0 ; 1]$, alors $f$ a un point fixe. » Relire la preuve, et simplifier l'énoncé.

--- solution ---

Soit $g(x) = f(x) - x$. Alors $g(0) = f(0) \geq 0$ et $g(1) = f(1) - 1 \leq 0$, parce que $f$ reste dans $[0 ; 1]$. Comme $g$ est continue, elle s'annule : il y a un point fixe. « Continue » et « dans $[0 ; 1]$ » ont servi. « Croissante », jamais. On l'enlève, et le théorème parle de plus de fonctions.
:::

:::attention
Avant d'effacer une hypothèse, réécris la preuve sans elle. Elle servait peut-être sous un « clairement ». Et avant d'appliquer un théorème, vérifie ses hypothèses : une formule répond même quand elle n'en a pas le droit.
:::

:::point id=P3 type=nombre reponse="2"
Un théorème a quatre hypothèses. Sa preuve cite la première à la ligne 2, puis la troisième aux lignes 5 et 9. Combien d'hypothèses n'ont pas servi ?
:::

## Au bord de l'énoncé {#S5}

:::definition id=def-suffit titre="Suffisant, nécessaire"
Dans « si A, alors B », la condition A est **suffisante** pour B, et B est **nécessaire** pour A. La phrase « si B, alors A » est la **réciproque**. C'est un autre énoncé, qui demande sa propre preuve.
:::

:::propriete id=prop-deux titre="Une hypothèse plus faible"
Soit $E$ complet et non vide, et $f : E \to E$. Si, pour un certain $k$, la fonction $f$ appliquée $k$ fois vérifie l'hypothèse du théorème du point fixe, alors $f$ a un point fixe, et un seul.
:::

:::demonstration de=prop-deux
Notons $F$ la fonction $f$ appliquée $k$ fois. Le théorème donne un seul $p$ tel que $F(p) = p$. Alors $F(f(p)) = f(F(p)) = f(p)$ : le point $f(p)$ est fixe pour $F$ aussi. Il n'y en a qu'un, donc $f(p) = p$. De plus, un point fixe de $f$ est fixe pour $F$ : il n'y en a pas d'autre.
:::

:::exemple titre="Deux tours valent mieux qu'un"
$f(x) = \frac{1}{1 + x}$ sur $[0 ; +\infty[$.

--- solution ---

$|f'(x)| = \frac{1}{(1 + x)^2}$ atteint 1 en zéro : aucun $q < 1$ ne convient. Mais $f(f(x)) = \frac{1 + x}{2 + x}$ a pour dérivée $\frac{1}{(2 + x)^2} \leq \frac{1}{4}$. Deux tours rapprochent les points d'un facteur $\frac{1}{4}$. Donc $f$ a un seul point fixe, $\frac{\sqrt{5} - 1}{2}$, environ 0,618.
:::

:::attention
Un énoncé qui demande moins et donne autant est **plus fort**. Quand une hypothèse est presque perdue, regarde les constantes : ici, $\frac{1}{1 - q}$ grandit sans fin quand $q$ s'approche de 1.
:::

:::point id=P4 type=nombre reponse="0.5"
$f(x) = x^2$ sur $[0 ; c]$. Jusqu'à quel $c$, non compris, la pente reste-t-elle plus petite que 1 ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La clé du cabanon"
Mon père fermait le cabanon à double tour, tous les soirs, avec une clé grande comme la main. À l'intérieur : deux râteaux, une brouette sans roue. Un été, j'ai perdu la clé. J'ai passé la nuit les yeux ouverts. Le matin, je le lui ai dit. Il a posé son bol. À quoi servait la clé ?

--- solution ---

« À rien. Il y avait un âne, avant. » L'âne savait ouvrir les portes, il mangeait les oignons du voisin. L'âne est mort l'année de ma naissance. Mon père a tourné la clé dix-sept ans de plus, pour un âne. Il a ri, puis il est allé voir le cabanon ouvert, tout seul, un petit moment. Je crois qu'il l'aimait bien. Certaines hypothèses ne servent plus à la preuve. On peut avoir envie de savoir pourquoi elles étaient là.
:::

## Récapitulatif {#S7}

:::resume
Enlève une hypothèse à la fois. Un contre-exemple respecte tout le reste et rate la conclusion. Coche chaque hypothèse quand elle sert. Une case vide annonce un trou, ou un théorème plus fort. « Si A, alors B » ne dit rien de « si B, alors A ». Pousse l'énoncé jusqu'à son bord.
:::

:::references
- [mit-18-100a] couvre : continuité, suites, et le soin des hypothèses en analyse.
- [mit-18-102] couvre : espaces complets et analyse fonctionnelle.
- [keshav-2016] couvre : juger les hypothèses d'un article dès le premier tour.
:::
