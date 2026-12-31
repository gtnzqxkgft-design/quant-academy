## La belle carte {#S1}

:::presentation
Un modèle décide, et un outil dit pourquoi. Mais qui contrôle l'outil ? Tu apprends à calculer trois explications simples, à les mettre à l'épreuve, et à comprendre pourquoi elles se contredisent. Les petits réseaux de ce chapitre sont inventés.
:::

:::objectifs
- Calculer une carte de pentes et dire ce qu'elle rate.
- Vérifier qu'une explication change quand le modèle change.
- Ajuster une droite locale à deux entrées, et mesurer sa fidélité.
- Comparer deux explications d'un même cas en agissant sur le modèle.
:::

## Une carte de pentes {#S2}

:::definition id=def-saillance titre="Gradient et carte de saillance"
Le gradient par rapport à l'entrée est la liste des pentes du score, une par entrée. Dessinée sur l'image, un pixel par pente, cette liste est une carte de saillance. La part d'une entrée est ici sa pente multipliée par sa valeur.
:::

Dans un réseau à neurones allumés ou éteints, on additionne les chemins allumés, et l'on multiplie les poids le long de chaque chemin.

:::propriete id=prop-total titre="Le total des parts"
Soit un réseau dont chaque neurone fait une somme pondérée, sans constante, puis rend 0 si elle est négative. Là où la pente existe, la somme des parts est égale au score.
:::

:::demonstration de=prop-total
Multiplions toutes les entrées par un même nombre $t > 0$. Chaque somme pondérée est multipliée par $t$, et garde son signe : les mêmes neurones restent allumés. Donc $f(tx) = t\,f(x)$. Dérivons les deux côtés par rapport à $t$, puis prenons $t = 1$. À droite, on trouve $f(x)$. À gauche, on trouve $\sum_i x_i \frac{\partial f}{\partial x_i}(x)$, c'est-à-dire la somme des parts.
:::

:::attention
Avec une constante, l'égalité peut tomber. Le score $2 + 4x$, plafonné à 9, vaut 9 en $x = 3$. Sa pente y est nulle, donc la part de x vaut 0. Pourtant, remplacer x par 0 fait perdre 7 points.
:::

:::point id=P1 type=nombre reponse="8"
Un neurone allumé calcule $h = 2x - y$, et le score vaut $4h$. Quelle est la pente du score par rapport à x ?
:::

## Le test des poids au hasard {#S3}

:::methode titre="Tester une carte"
1. Fixe un seuil de ressemblance.
2. Calcule la carte du modèle intact.
3. Mets du hasard dans les poids, couche par couche, en partant de la sortie.
4. Vérifie que les réponses sont devenues mauvaises.
5. Recalcule la carte sur la même image, et compare au seuil et à une carte tirée au hasard.
6. Recommence avec plusieurs tirages, et compte à part les cartes vides.
:::

Sur un réseau d'images, une équipe a trouvé que la carte du gradient change. Celle de Guided Backprop, qui jette les signaux négatifs en redescendant, reste presque la même tant que les couches proches de l'image sont intactes. Les auteurs ont corrigé une première version, qui la disait totalement insensible : elle réagit quand on touche aux couches basses.

**Le test se critique aussi.** Un article de 2023 sur les détecteurs d'objets signale un test reformulé, plus attentif aux causes, que Guided Backprop réussit. Le même outil peut donc échouer à une version du test et en réussir une autre. Un échec peut venir de l'outil, ou de la façon de tester. On écrit alors ce que l'on a détruit, dans quel ordre, et comment on a mesuré la ressemblance.

:::propriete id=prop-signe titre="Un modèle et son contraire"
On suppose qu'au moins une pente n'est pas nulle. On dessine une carte en ôtant les signes des pentes, puis en divisant par leur total. Si l'on multiplie la sortie du modèle par un nombre $c$ non nul, cette carte ne change pas.
:::

:::demonstration de=prop-signe
Sans leurs signes, les pentes ont un total $S = \sum_i |g_i|$. Il est strictement positif, car au moins une pente n'est pas nulle : la division est permise. Chaque pente $g_i$ devient $c\,g_i$. Sans son signe, elle vaut $|c| \times |g_i|$. Le total devient $|c| \times S$, encore positif. Dans la division, $|c|$ se simplifie. Avec $c = -1$, le modèle dit le contraire, et la carte est la même : elle montre où, sans dire dans quel sens.
:::

:::attention
Au plafond, toutes les pentes peuvent être nulles. Le total vaut 0, et la carte ramenée à un total de 1 n'existe pas. On dit « carte vide », et l'on ne calcule pas de ressemblance.
:::

Voici le test complet, sur deux pixels et deux couches. Les poids sont tirés 1 000 fois. Le seuil, 0,8, est fixé d'avance. Le témoin est une carte tirée au hasard.

:::python
```python
import random

rng = random.Random(0)
cas = [(1, 1), (1, 4), (2, 1), (1, 3), (3, 2), (2, 7)]
intact = [[(5, 1), (5, 0)], [2, -3]]        # couche basse, couche haute
seuil = 0.8

def pentes(m, guide):
    bas, haut = m                           # entrées et poids du bas positifs :
    if guide:                               # les deux neurones sont allumés
        haut = [max(c, 0) for c in haut]    # on jette les signaux négatifs
    return [sum(c * n[i] for n, c in zip(bas, haut)) for i in range(2)]

def parts(g):
    s = sum(abs(t) for t in g)
    if s == 0:
        return None                         # carte vide
    return [abs(t) / s for t in g]

def commun(u, v):
    return sum(map(min, u, v))

def reponses(m):
    p, q = pentes(m, False)
    return [p * x + q * y > 0 for x, y in cas]

def moyenne(t):
    return sum(t) / len(t)

vrai = reponses(intact)
for guide in (False, True):
    print('carte guidée' if guide else 'carte du gradient')
    depart = parts(pentes(intact, guide))
    for k in (0, 1, 2):                     # couches détruites depuis la sortie
        juste, rec, temoin, vides = [], [], [], 0
        for tirage in range(1000):
            neuf = [[(rng.random(), rng.random()) for _ in range(2)],
                    [rng.gauss(0, 1) for _ in range(2)]]
            m = intact[:2 - k] + neuf[2 - k:]
            juste += [a == b for a, b in zip(reponses(m), vrai)]
            u = rng.random()
            temoin.append(commun(depart, [u, 1 - u]))
            carte = parts(pentes(m, guide))
            if carte is None:
                vides += 1
            else:
                rec.append(commun(depart, carte))
        sous = moyenne([t < seuil for t in rec])
        print(f'  {k} couche(s) : justes {moyenne(juste):.2f}, '
              f'recouvrement {moyenne(rec):.2f}, témoin {moyenne(temoin):.2f}, '
              f'sous le seuil {sous:.2f}, vides {vides}')
```
:::

Quatre choses se prévoient sans lancer le programme.

- **Les réponses.** Une couche haute tirée au hasard et son contraire ont la même chance de sortir, et répondent à l'opposé. Dès qu'elle est détruite, on attend donc une moitié de réponses justes : le modèle est bien cassé.
- **La carte guidée, couche haute détruite.** La part du premier pixel vaut $5/6$ au départ. Avec cette couche basse, elle reste entre $5/6$ et 1 quels que soient les poids du haut. Le recouvrement ne descend donc pas sous 0,83, et aucun tirage ne passe sous le seuil.
- **La carte guidée, deux couches détruites.** Les deux pixels jouent alors le même rôle : la part moyenne du premier est de 0,5. Le recouvrement moyen attendu ne dépasse pas 0,67, et plus de la moitié des tirages passent sous le seuil.
- **Le témoin de la carte guidée.** On attend environ 0,64. Avec deux pixels seulement, le hasard ressemble déjà beaucoup : sans témoin, on lirait mal ces nombres.

La carte du gradient, elle, peut tomber à un recouvrement de 0,29 dès la première couche, quand les deux signaux se compensent. La carte guidée jette les signaux négatifs : cette compensation disparaît.

:::attention
Passer ce test ne suffit pas. Une carte tirée au hasard change elle aussi quand on détruit le modèle.
:::

:::point id=P2 type=nombre reponse="0.4"
Trois pentes : 5, −4 et 1. On ôte les signes, puis on divise par le total. Quelle est la part de la deuxième ?
:::

## Une droite autour d'un cas {#S4}

:::definition id=def-locale titre="Approximation locale"
On interroge le modèle sur des voisins du cas à expliquer. Chaque voisin reçoit un poids, plus grand s'il est proche : par exemple $e^{-d^2/h^2}$, où $d$ est sa distance au cas et $h$ la largeur. On ajuste une droite (un plan, s'il y a deux entrées) qui rend minimale la somme des poids × erreur². Ses pentes servent d'explication.
:::

Le cas le plus simple a une entrée et deux voisins, à $x - h$ et $x + h$. Il montre déjà le rôle de la largeur.

:::propriete id=prop-largeur titre="La largeur entre dans la réponse"
Pour $f(x) = x^3 + cx$, la pente de la droite tirée entre $x - h$ et $x + h$ vaut $3x^2 + c + h^2$. Elle dépasse la vraie pente de $h^2$.
:::

:::demonstration de=prop-largeur
On développe : $(x + h)^3 - (x - h)^3 = 6x^2h + 2h^3$. Le terme $cx$ ajoute $2ch$. On divise par $2h$ : il reste $3x^2 + h^2 + c$. La vraie pente est $3x^2 + c$. Avec $c = -5$ et $x = 0$, la mesure vaut $h^2 - 5$ : elle est négative pour $h = 2$, et positive pour $h = 3$.
:::

:::propriete id=prop-ajuste titre="Deux entrées, deux équations"
On note x et y les écarts au cas, z la hausse du score et w le poids. La droite passe par le cas : elle annonce $ax + by$. Les meilleures pentes vérifient $Aa + Bb = D$ et $Ba + Cb = E$, avec $A = \sum wx^2$, $B = \sum wxy$, $C = \sum wy^2$, $D = \sum wxz$ et $E = \sum wyz$. Si $AC - B^2 \neq 0$, alors $a = \frac{DC - EB}{AC - B^2}$ et $b = \frac{EA - DB}{AC - B^2}$.
:::

:::demonstration de=prop-ajuste
On rend minimale $\sum w(ax + by - z)^2$. Sa dérivée par rapport à $a$ vaut $2\sum wx(ax + by - z)$. Elle est nulle quand $Aa + Bb = D$. De même pour $b$ : $Ba + Cb = E$. La somme est une fonction convexe de $a$ et $b$, donc ce point est bien un minimum. On multiplie la première équation par $C$, la seconde par $B$, et l'on retranche : $(AC - B^2)a = DC - EB$. Si tous les voisins sont alignés avec le cas, $AC - B^2 = 0$ : on ne peut pas séparer les deux entrées.
:::

:::exemple titre="Ajuster, puis mesurer la fidélité"
Un modèle inventé fait monter le score de $4x + y + 4xy$. Voisins : $(1 ; 0)$ et $(0 ; 1)$, de poids 2, puis $(1 ; 1)$, de poids 1. Quelle droite trouve-t-on, et que vaut-elle sur les voisins neufs $(1 ; -1)$ et $(-1 ; 1)$ ?

--- solution ---

Les hausses valent 4, 1 et 9. Les équations sont $3a + b = 2 \times 4 + 9 = 17$ et $a + 3b = 2 \times 1 + 9 = 11$. On trouve $a = 5$ et $b = 2$.

En $(1 ; -1)$, le modèle donne $4 - 1 - 4 = -1$, la droite 3. En $(-1 ; 1)$, il donne $-4 + 1 - 4 = -7$, la droite $-3$. Chaque erreur vaut 4 en taille : la moyenne des carrés est 16.

Est-ce beaucoup ? Une droite plate, qui annonce « rien ne change », a pour erreur $(1 + 49)/2 = 25$. La fidélité, $1 - 16/25$, vaut 0,36. Elle vaudrait 1 pour une droite sans erreur, et 0 pour une droite qui ne fait pas mieux que la plate. Ici, la droite rate l'effet commun $4xy$ : on ne présente pas 5 et 2 comme « les raisons » du modèle.
:::

:::methode titre="Une explication locale honnête"
1. Essaie plusieurs largeurs, et plusieurs tirages de voisins.
2. Donne plus de poids aux voisins proches, et écris la règle choisie.
3. Mesure l'erreur sur des voisins neufs, et compare-la à celle d'une droite plate.
4. Évite les voisins impossibles, quand deux entrées sont liées.
5. N'annonce que ce qui résiste, avec la largeur et la fidélité.
:::

:::point id=P3 type=nombre reponse="5"
À $x - 2$, le modèle répond 7. À $x + 2$, il répond 27. Quelle est la pente de la droite locale ?
:::

## Deux explications, un seul cas {#S5}

:::definition id=def-effacer titre="Effacer une entrée"
Effacer une entrée, c'est la remplacer par une valeur de référence, puis mesurer la baisse du score. La référence est un choix : zéro, la moyenne, un pixel gris. Dans les calculs de ce chapitre, c'est zéro, sauf si l'énoncé en donne une autre.
:::

:::attention
La baisse dépend de la référence. Le score $2 + 4x$, plafonné à 9, vaut 9 en $x = 3$. Si l'on remplace x par 0, il tombe à 2 : 7 points perdus. Si l'on remplace x par 2, il vaut $10$, ramené à 9 : rien n'est perdu. On annonce donc la référence, comme on annonce la largeur d'un voisinage.
:::

La pente demande : « et si cette entrée bougeait à peine ? » L'effacement demande : « et si elle prenait la valeur de référence ? » Deux réponses différentes peuvent donc être justes toutes les deux. La baisse par effacement n'est pas la vérité qui juge la pente : c'est la réponse à une autre question.

:::methode titre="Comparer deux explications"
1. Écris la question à laquelle chacune répond.
2. Pour une pente, change un peu l'entrée, et vérifie la hausse annoncée.
3. Pour un effacement, annonce la référence, essaies-en une autre, et compare à un témoin : autant d'entrées effacées au hasard.
4. Efface aussi des groupes : deux causes en double se cachent.
5. Prends pour arbitre commun un cas fabriqué, dont tu connais la cause.
6. Garde l'explication qui répond à la question posée par le client.
:::

:::exemple titre="Deux causes en double"
Un score vaut $1 + 4x + 4y$, plafonné à 9, avec $x = 3$ et $y = 3$. La référence est 0. Que disent la pente et l'effacement ?

--- solution ---

Le score vaut 9. Les deux pentes sont nulles. Effacer x seul laisse 13, ramené à 9 : aucune baisse. Même chose pour y. Chaque réponse est juste pour sa question, et pourtant les deux méthodes ratent ce qui tient le score. On le sait ici parce que le cas est fabriqué : la formule est sous nos yeux. Effacer x et y ensemble fait tomber le score à 1.
:::

:::attention
Effacer fabrique aussi un cas étrange, que le modèle n'a pas appris. Sans témoin, on ne sait pas si le score baisse à cause de l'information perdue ou de l'étrangeté.
:::

:::point id=P4 type=nombre reponse="7"
Un score vaut $6x + y$, plafonné à 10, avec $x = 2$ et $y = 3$. On efface x, avec 0 pour référence. De combien le score baisse-t-il ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Notre outil montre que le modèle regarde le bon endroit »"
Une équipe présente dix cartes, toutes convaincantes. Faut-il mettre le modèle en service ?

--- solution ---

« Pas sur cette preuve. Je détruis d'abord les poids, couche par couche : si les cartes tiennent, c'est un signal d'alarme, et je regarde quelles couches sont en cause. Si elles changent, je vérifie ce qu'elles annoncent. Pour des cartes de pentes, je modifie un peu les zones désignées. Pour savoir si le modèle a besoin de ces zones, je les cache, avec deux références, et je cache autant de zones prises au hasard. Je demande enfin comment les dix images ont été choisies, et j'en tire d'autres au hasard. »

En deux phrases : « Une carte convaincante n'est pas une carte vérifiée. Je veux voir l'effet d'une action sur le modèle, avec un témoin. »
:::

## Récapitulatif {#S7}

:::resume
- Une pente parle d'un petit changement. Elle rate les causes saturées.
- Échouer au test des poids au hasard alerte. Le réussir ne suffit pas.
- Une droite locale se donne avec sa largeur et son erreur.
- Un effacement se donne avec sa valeur de référence.
- La pente et l'effacement posent deux questions : chacune a son essai.
:::

:::references
- [adebayo-2018] couvre : le test des poids au hasard sur des cartes de saillance. En anglais.
- [adebayo-code] couvre : le code du test, et la correction sur Guided Backprop. En anglais.
- [detecteurs-2023] couvre : les mêmes tests sur des détecteurs d'objets, et un test reformulé que Guided Backprop réussit. En anglais.
:::
