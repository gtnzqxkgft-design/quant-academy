## Trois alarmes, deux fils {#S1}

:::presentation
Un réseau a un nombre fixe de neurones, et souvent plus de choses à retenir que de places. Il peut les ranger en travers, et accepter quelques confusions. Tu calcules quand ce choix est bon, puis tu vois comment un outil essaie de retrouver les idées mélangées, et comment le contrôler.
:::

:::objectifs
- Ranger trois directions dans un plan et mesurer leurs interférences.
- Calculer quand il vaut mieux partager une place que sacrifier une idée.
- Dire ce qu'apporte un auto-encodeur parcimonieux, et ce qu'il déforme.
- Vérifier le nom donné à une case.
:::

## Ranger des directions {#S2}

L'**activation** d'une couche est la liste des nombres que sortent ses neurones pour un texte donné. Avec deux neurones, c'est un point dans un plan. On appelle **caractéristique**, ou ici simplement « idée », une chose que le réseau repère : un sujet, un ton, une langue.

:::definition id=def-interference titre="Direction, lecture, interférence"
Une idée $i$ est rangée le long d'une flèche $d_i$ de longueur 1. Si les idées ont les forces $f_j$, l'activation vaut $\sum_j f_j\,d_j$. On lit l'idée $i$ par le produit scalaire avec $d_i$ : on trouve $f_i + \sum_{j \neq i} f_j\,(d_i \cdot d_j)$. Le nombre $d_i \cdot d_j$ est l'**interférence** entre les deux idées. Il y a **superposition** quand une couche range plus d'idées qu'elle n'a de places.
:::

Dans tout le chapitre, le réseau remplace une lecture négative par 0. Avec trois flèches à 120°, les interférences valent $-0{,}5$. Une idée seule est donc lue sans erreur.

:::propriete id=prop-plancher titre="Le plancher des interférences"
Pour $n$ flèches de longueur 1 dans un plan, la somme des $(d_i \cdot d_j)^2$ sur tous les couples $(i, j)$, y compris $i = j$, vaut au moins $n^2/2$.
:::

:::demonstration de=prop-plancher
Soit $\theta_i$ l'angle de la flèche $i$. Alors $d_i \cdot d_j = \cos(\theta_i - \theta_j)$, et $\cos^2 u = \frac{1 + \cos 2u}{2}$. La somme vaut donc $\frac{n^2}{2} + \frac{1}{2} \sum_{i,j} \cos(2\theta_i - 2\theta_j)$. Or cette dernière somme est égale à $\left(\sum_i \cos 2\theta_i\right)^2 + \left(\sum_i \sin 2\theta_i\right)^2$, qui est positif ou nul. D'où le plancher.

Pour $n = 3$, il vaut $4{,}5$. On retire $3$ pour les flèches avec elles-mêmes : il reste $1{,}5$ pour six couples, soit $0{,}25$ en moyenne. Le triangle donne $(-0{,}5)^2 = 0{,}25$ : il atteint le plancher.
:::

:::attention
Le plancher compte les carrés, sans regarder le signe. Pour un réseau qui efface les négatifs, une interférence de $-0{,}5$ et une de $0{,}5$ n'ont pas le même effet.
:::

:::point id=P1 type=nombre reponse="2.5"
Dans le triangle, A est active avec une force de 1 et B avec une force de 3. C est éteinte. Que lit-on sur B ?
:::

## Ce que la rareté permet {#S3}

Le triangle lit mal dès que deux idées sont actives ensemble. Avec trois, il ne lit plus rien. Le bon choix dépend donc de la fréquence de ces rencontres.

:::propriete id=prop-bascule titre="Le triangle, ou le sacrifice d'une idée"
Trois idées valent 0 ou 1. Chacune est active avec une chance $p$, sans lien avec les autres. L'erreur moyenne du triangle vaut $1{,}5\,p^2(1 + p)$. Si l'on sacrifie une idée, l'erreur moyenne vaut $p$. Entre ces deux choix, le triangle est meilleur quand $p$ est plus petit qu'environ $0{,}457$.
:::

:::demonstration de=prop-bascule
Aucune idée active, ou une seule : erreur nulle. Deux actives : chacune est lue $0{,}5$, l'erreur vaut $0{,}5$, et ce cas a une chance de $3p^2(1-p)$. Trois actives : tout est lu $0$, l'erreur vaut $3$, avec une chance de $p^3$. La moyenne vaut $1{,}5\,p^2(1-p) + 3p^3 = 1{,}5\,p^2(1+p)$.

L'idée sacrifiée est perdue chaque fois qu'elle est active : erreur moyenne $p$. Le triangle gagne si $1{,}5\,p(1+p) < 1$, soit $p^2 + p - \frac{2}{3} < 0$. La racine positive est $\frac{-1 + \sqrt{11/3}}{2} \approx 0{,}457$.
:::

Cette propriété ne compare que deux choix. En voici un troisième : A et B **opposées** sur un axe, et C seule sur l'axe perpendiculaire. C est lue sans erreur. A et B ne sont perdues que si elles sont actives ensemble : l'erreur moyenne vaut $2p^2$.

- Ce rangement bat le triangle quand $2 < 1{,}5\,(1 + p)$, donc dès que $p$ dépasse $\frac{1}{3}$.
- Il bat le sacrifice quand $2p^2 < p$, donc tant que $p$ reste sous $0{,}5$.

À $p = 0{,}46$, les erreurs valent environ $0{,}423$ pour ce rangement, $0{,}460$ pour le sacrifice et $0{,}463$ pour le triangle. Le triangle a perdu, mais partager une place paie encore.

Ce programme refait le calcul du triangle sans la formule, en passant par les huit cas possibles.

```python
from itertools import product
import math

R = math.sqrt(3) / 2
D = [(1, 0), (-0.5, R), (-0.5, -R)]

def erreur(f):
    x = y = 0
    for k, (a, b) in zip(f, D):
        x += k * a
        y += k * b
    e = 0
    for k, (a, b) in zip(f, D):
        lu = max(0, x*a + y*b)
        e += (k - lu)**2
    return e

for p in (0.01, 0.1, 0.3, 0.5):
    m = 0
    for f in product((0, 1), repeat=3):
        n = sum(f)
        c = p**n * (1 - p)**(3 - n)
        m += c * erreur(f)
    print(p, f'{m:.4f}')
```

Il affiche 0.0002, 0.0165, 0.1755, puis 0.5625. Compare chaque nombre à $p$, l'erreur du sacrifice : le triangle fait mieux que lui les trois premières fois, et moins bien la dernière.

En 2022, une équipe a observé ce genre de rangement dans de petits réseaux entraînés. Avec cinq idées assez rares et deux places, les flèches forment un pentagone régulier. Si l'une devient bien plus rare, la figure change d'un coup : deux paires opposées, et la cinquième idée à zéro.

:::attention
Ces calculs supposent des idées sans lien entre elles. Deux idées rares qui arrivent toujours ensemble se gênent chaque fois qu'elles sont là.
:::

:::point id=P2 type=nombre reponse="0.36" forme=probabilite
Une idée partage sa place avec deux autres. Chacune est active avec une chance de 0,4, sans lien. Quelle est la chance que personne ne la gêne ?
:::

## Démêler avec un auto-encodeur {#S4}

On observe des activations, pas des idées. Une même activation peut venir de plusieurs mélanges. Pour choisir, on suppose que peu d'idées sont actives à la fois : c'est la **parcimonie**.

:::definition id=def-auto titre="Auto-encodeur parcimonieux"
C'est un petit réseau entraîné à côté du modèle étudié. Il décrit une activation $x$ par les forces $c_1, c_2, \dots$ des cases d'un **dictionnaire**, positives ou nulles. Chaque case a une flèche $d_i$, **de longueur 1**, et la copie est $\hat{x} = \sum_i c_i\,d_i$. Le dictionnaire a d'habitude plus de cases que la couche n'a de places. Son coût est $\lVert x - \hat{x} \rVert^2 + k \sum_i c_i$ : l'erreur de copie, plus une pénalité. En anglais : *sparse autoencoder*, abrégé SAE.
:::

:::attention
La longueur des flèches doit être fixée, ou au moins limitée. Sinon, le réseau contourne la pénalité : une flèche dix fois plus longue, une force dix fois plus petite, et la même copie coûte dix fois moins en pénalité. Aucune case ne s'est pourtant éteinte.
:::

Il apporte des directions candidates, souvent plus faciles à étudier que les neurones un par un. Mais la pénalité laisse des traces.

:::propriete id=prop-retrait titre="La pénalité affaiblit les forces"
Pour une case seule, dont la flèche a une longueur fixée à 1, et de vraie force $x > 0$, la valeur $c \geq 0$ qui rend $(x - c)^2 + k\,c$ minimal est $x - \frac{k}{2}$, ou $0$ si ce nombre est négatif.
:::

:::demonstration de=prop-retrait
La dérivée par rapport à $c$ vaut $-2(x - c) + k$. Elle s'annule pour $c = x - \frac{k}{2}$. Avant ce point le coût descend, après il monte. Si $x < \frac{k}{2}$, le coût monte dès $c = 0$ : la case reste éteinte. Avec $x = 1$ et $k = 0{,}4$, on trouve $0{,}8$.
:::

:::exemple titre="Deux idées dans une seule case"
Dans le triangle, A et B sont souvent actives ensemble, avec une force de 1. Le dictionnaire peut utiliser les cases A et B, ou une case AB qui pointe entre les deux. Toutes ces flèches ont une longueur de 1. Laquelle de ces descriptions l'entraînement préfère-t-il, avec $k = 0{,}5$ ?

--- solution ---

La somme de A et de B est une flèche de longueur 1. Les deux descriptions la refont sans erreur. Avec A et B, la pénalité vaut $0{,}5 \times 2 = 1$. Avec AB, elle vaut $0{,}5 \times 1 = 0{,}5$. La case AB est moins chère. On lira une idée, là où le réseau en range deux.
:::

:::point id=P3 type=nombre reponse="0.5"
L'erreur de copie vaut 0,2, la pénalité k vaut 0,1, et la somme des forces vaut 3. Quel est le coût ?
:::

## Contrôler l'outil {#S5}

:::methode titre="Trois contrôles"
1. **La copie.** Remplace la couche par sa copie. Quelle part de l'écart entre couche éteinte et couche normale est regagnée ?
2. **Le nom.** Teste-le sur des textes neufs, avec des allumages forts et faibles.
3. **La stabilité.** Recommence avec un autre tirage de départ et une autre taille de dictionnaire. Quelles cases reviennent ?
:::

:::definition id=def-nom titre="Les deux erreurs d'un nom"
Une case porte le nom d'un sujet. La **précision** est la part de ses allumages qui concernent bien le sujet. Le **rappel** est la part des textes du sujet qui l'allument. Regarder seulement les plus forts allumages ne donne ni l'une ni l'autre.
:::

Une étude de 2025 a testé une mesure de la superposition fondée sur ces auto-encodeurs. Elle a pris 100 petits réseaux où la valeur de référence est connue, et annonce une corrélation de 0,99. L'accord baisse quand la pénalité est extrême ou quand le dictionnaire est trop petit.

Deux précautions pour lire ce chiffre. Une corrélation dit que deux nombres varient ensemble : un outil qui annoncerait le double de la vérité aurait une corrélation de 1. Et sur un grand modèle, on n'a pas la valeur de référence pour refaire le test.

:::attention
Le nombre de cases est un réglage. Il ne compte pas les idées du modèle.
:::

:::point id=P4 type=nombre reponse="75" unite="%"
L'erreur du modèle vaut 1 normalement, 5 avec la couche éteinte, 2 avec la couche refaite. Quelle part de l'écart est regagnée, en % ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Cette case détecte la fraude. On la met en service ? »"
Exemple inventé. La case s'allume sur 50 dossiers, dont 45 fraudes. Le fichier contient 300 fraudes.

--- solution ---

**Raisonner.** Précision : $45 / 50 = 90\,\%$. Rappel : $45 / 300 = 15\,\%$. Quand elle s'allume, on peut souvent la croire. Mais elle laisse passer 255 fraudes. Son vrai sujet est peut-être plus étroit : un type de fraude, ou un mot fréquent dans ces dossiers.

**Le dire.** « Ses alertes sont justes neuf fois sur dix, mais elle manque 85 % des fraudes : je ne la mets pas seule en service. Je regarde d'abord ce que les 45 dossiers ont en commun, puis je la teste sur des dossiers neufs. »
:::

## Récapitulatif {#S7}

:::resume
- Une idée peut être une direction, étalée sur plusieurs neurones.
- L'interférence est le produit scalaire de deux directions.
- Partager une place paie quand les idées sont rarement actives ensemble.
- Un auto-encodeur parcimonieux propose des directions candidates.
- Sa pénalité affaiblit les forces et peut réunir deux idées.
- Un nom de case se teste : précision et rappel.
:::

:::references
- [elhage-2022] couvre : comment de petits réseaux rangent plus d'idées que de places, en figures géométriques. En anglais.
- [superposition-compression-2025] couvre : une mesure de la superposition testée sur 100 petits réseaux, et ses cas d'échec. En anglais.
:::
