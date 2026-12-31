## Un contrat relu cinq cents fois {#S1}

:::presentation
Un modèle de langage écrit un jeton à la fois, un jeton étant un morceau de mot. Pour choisir le suivant, il regarde tout ce qui précède. Refaire ces calculs à chaque fois coûte très cher. On les garde donc en mémoire, et c'est alors la mémoire qui devient le problème. Les modèles et les machines de ce chapitre sont inventés.
:::

:::objectifs
- Montrer ce que le cache évite de recalculer, et ce qu'il n'évite pas.
- Calculer sa taille pour une longueur donnée.
- Estimer le temps de lecture, puis le temps d'écriture.
- Dire ce que deux conversations peuvent partager.
:::

## Ne plus relire le passé {#S2}

:::definition id=def-cache titre="Requête, clé, valeur, cache"
À chaque couche, un jeton produit trois listes de nombres. Sa requête sert à chercher ce qu'il doit regarder. Sa clé permet aux autres de le trouver. Sa valeur est ce qu'il leur apporte. Le cache garde les clés et les valeurs des jetons déjà traités, à chaque couche.
:::

:::propriete id=prop-passe titre="Le passé ne change pas"
Si chaque jeton ne regarde que lui-même et ceux d'avant, ajouter un jeton à la fin ne change aucune clé ni aucune valeur déjà calculée.
:::

:::demonstration de=prop-passe
On avance couche par couche. À l'entrée de la première, un jeton ne dépend que de lui-même et de sa place : le nouveau venu n'y change rien. Supposons que les jetons passés entrent inchangés dans une couche. Leurs requêtes, leurs clés et leurs valeurs sont alors inchangées. Chacun fait la moyenne des valeurs de jetons situés avant lui, ou de la sienne : le résultat est inchangé aussi. Le reste de la couche (ajout de l'entrée, normalisation, petit réseau) s'applique à chaque jeton séparément : une entrée inchangée donne donc une sortie inchangée. Ils entrent donc inchangés dans la couche suivante, et ainsi de suite jusqu'à la dernière.
:::

:::propriete id=prop-total titre="Le travail évité"
Pour une question de $n$ jetons et une réponse de $m$ jetons, on traite $mn + \frac{m(m-1)}{2}$ jetons sans cache, et $n + m - 1$ avec.
:::

:::demonstration de=prop-total
Sans cache, le premier passage traite $n$ jetons, le deuxième $n + 1$, et le dernier $n + m - 1$. La question revient $m$ fois, ce qui donne $mn$. Le reste vaut $0 + 1 + \dots + (m - 1) = \frac{m(m-1)}{2}$. Avec le cache, la lecture traite $n$ jetons et donne le premier jeton écrit. Chacun des $m - 1$ passages suivants en traite un seul.
:::

Ce petit programme écrit trois nombres à la suite de quatre autres, avec une seule couche. Il compte les clés calculées, sans cache puis avec.

:::python
```python
import math

compte = 0

def cle_valeur(x):
    global compte
    compte += 1
    return math.sin(x), math.cos(x)

def lire(q, paires):
    f = [math.exp(q * c) for c, v in paires]
    total = sum(a * v for a, (c, v) in zip(f, paires))
    return total / sum(f)

def ecrire(debut, m, garder):
    texte, cache = list(debut), []
    for _ in range(m):
        if not garder:
            cache = []                       # on oublie tout
        for x in texte[len(cache):]:         # ce qui manque au cache
            cache.append(cle_valeur(x))
        texte.append(lire(texte[-1], cache))
    return texte

for garder in (False, True):
    compte = 0
    texte = ecrire([1.0, 2.0, 3.0, 4.0], 3, garder)
    print(garder, compte, [round(x, 3) for x in texte[-3:]])
```
:::

Sans cache, 15 calculs de clé et de valeur : 4, puis 5, puis 6. Avec, 6 calculs : 4, puis 1, puis 1. Les trois nombres écrits sont les mêmes. Le cache change le travail, pas la réponse.

:::attention
Le cache n'enlève pas tout. La fonction `lire` parcourt encore toutes les clés gardées. Avec 10 000 clés, un nouveau jeton demande cent fois plus de comparaisons qu'avec 100.
:::

:::point id=P1 type=nombre reponse="7"
Une question de 5 jetons, une réponse de 3 jetons, avec un cache. Combien de jetons le modèle traite-t-il en tout ?
:::

## La taille du cache {#S3}

:::propriete id=prop-taille titre="Une multiplication"
Avec $c$ couches, $d$ nombres dans une clé, autant dans une valeur, et $o$ octets par nombre, un texte de $n$ jetons prend $2 \times c \times d \times o \times n$ octets. La taille est proportionnelle à la longueur.
:::

Si une couche a plusieurs têtes d'attention, $d$ compte les nombres de toutes ses clés réunies. Quand des têtes partagent la même clé et la même valeur, on ne les compte qu'une fois : $d$ diminue, et le cache aussi.

:::methode titre="Combien de conversations dans une machine ?"
1. Calcule la place d'un jeton, en octets.
2. Multiplie par la longueur d'une conversation.
3. Retire les poids de la mémoire de la machine.
4. Divise la place libre par la place d'une conversation, et arrondis en dessous.
:::

:::exemple titre="Six conversations, pas quinze"
Un modèle de 40 couches, avec 1 000 nombres par clé et par valeur, sur 2 octets. Ses poids font 14 Go, la machine 24 Go. Combien de conversations de 10 000 jetons ?

--- solution ---

Un jeton prend $2 \times 40 \times 1\,000 \times 2 = 160\,000$ octets. Une conversation prend 1,6 Go. Il reste $24 - 14 = 10$ Go. Comme $10 / 1{,}6 = 6{,}25$, on en loge 6. En oubliant les poids, on en aurait promis 15.
:::

:::point id=P2 type=nombre reponse="3.2" unite="Go"
Un jeton prend 160 ko de cache. Combien de Go pour un texte de 20 000 jetons ?
:::

## Lire, puis écrire {#S4}

La **lecture** traite tous les jetons de la question ensemble. Les poids sont chargés une fois et servent à des milliers de jetons : pour une longue question, ce sont surtout les opérations qui limitent. L'**écriture** traite un jeton par passage. Il faut relire tous les poids et tout le cache pour ce seul jeton : c'est surtout la mémoire qui limite.

:::propriete id=prop-temps titre="Le temps d'un jeton écrit"
Pour une seule conversation limitée par la mémoire, un jeton demande environ $\frac{\text{poids} + \text{cache}}{\text{débit}}$.
:::

Avec 14 Go de poids et 1 000 Go par seconde, un cache vide donne 14 ms par jeton. Avec 100 000 jetons gardés à 0,16 Mo chacun, le cache fait 16 Go, et un jeton prend 30 ms. Le modèle n'a pas changé, mais il écrit deux fois moins vite.

:::attention
Cette règle néglige les opérations. Elle ne vaut donc pas pour la lecture d'une longue question. Elle change aussi quand plusieurs conversations avancent ensemble : les poids sont lus une fois pour toutes, mais chaque cache est lu à part.
:::

:::point id=P3 type=nombre reponse="30" unite="ms"
Des poids de 10 Go, un cache de 5 Go, un débit de 500 Go par seconde. Combien de millisecondes par jeton écrit ?
:::

## Partager et réduire {#S5}

:::propriete id=prop-debut titre="Seul un début commun se partage"
Deux textes peuvent partager les clés et les valeurs de leurs premiers jetons, jusqu'à la première différence. Au-delà, les mêmes jetons n'ont en général plus les mêmes clés, car ils ont regardé un passé différent.
:::

La règle a une conséquence pratique. Une consigne de 3 000 jetons, commune à tous, se partage en entier. Mets l'heure exacte devant elle : plus rien ne se partage. Mets la même heure derrière : les 3 000 jetons se partagent à nouveau.

:::methode titre="Écrire une demande qui se partage"
1. D'abord ce qui est commun à tous.
2. Ensuite ce qui est propre à un client, et qui revient à chaque question.
3. En dernier ce qui change à chaque fois.
:::

On peut aussi réduire ce que l'on garde. Trois pistes, avec chacune son prix :

- Des têtes qui partagent leurs clés : le modèle doit être construit ou réentraîné pour cela.
- Des nombres plus courts, sur 8 bits au lieu de 16 : le cache est divisé par deux, mais la qualité est à mesurer.
- Une fenêtre qui ne garde que les derniers jetons : la taille est bornée, mais le début est oublié.

:::attention
Un résultat d'article vaut pour ce qui a été mesuré. L'article sur les 8 bits porte sur des multiplications de matrices, et garde à 16 bits les dimensions aux valeurs géantes. Il ne dit pas qu'un cache entier peut passer à 8 bits sans perte.
:::

:::point id=P4 type=nombre reponse="7000"
30 conversations partagent un début de 1 000 jetons. Chacune ajoute 200 jetons. Combien de jetons le cache garde-t-il en tout ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Nos clients veulent coller des rapports entiers »"
Aujourd'hui, les conversations font 2 000 jetons. Demain, 40 000. La machine a 48 Go, les poids en prennent 28, un jeton prend 0,2 Mo. Que réponds-tu ?

--- solution ---

On raisonne sur la place libre. Aujourd'hui, une conversation prend 0,4 Go : dans 20 Go libres, on en loge 50. Demain, elle prend 8 Go : on en loge 2. Voilà ce qui casse en premier.

Comment le dire : « La machine passe de cinquante conversations à deux, car le cache est proportionnel à la longueur. Avant d'acheter, je regarde si les clients collent les mêmes rapports, car un début commun ne se garde qu'une fois, puis je teste un cache plus court en mesurant la qualité. »
:::

## Récapitulatif {#S7}

:::resume
- Un jeton ne regarde que le passé : ses clés et ses valeurs peuvent être gardées.
- Le cache évite de recalculer, pas de relire.
- Sa taille : 2 × couches × nombres × octets × jetons.
- La lecture attend surtout les opérations, l'écriture surtout la mémoire.
- On partage un début commun, jusqu'à la première différence.
:::

:::references
- [arxiv-attention] couvre : l'attention, avec ses requêtes, ses clés et ses valeurs. En anglais.
- [arxiv-int8] couvre : le passage à 8 bits de 99,9 % des dimensions, les autres restant à 16 bits. En anglais.
:::
