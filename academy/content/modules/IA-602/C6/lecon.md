## Le silence après la question {#S1}

:::presentation
Un jury ne note pas seulement ce que tu as trouvé. Il cherche où ton résultat s'arrête, et si tu le sais. Tu apprends à tenir en dix minutes, à répondre à une objection par une pièce, et à parler avec justesse de ce que tu n'as pas mesuré.
:::

:::objectifs
- Présenter un travail en dix minutes, avec une marge calculée.
- Répondre à une objection par une pièce et par un nombre.
- Répondre à une question dont on ne connaît pas la réponse.
- Choisir l'essai qui départage deux explications.
:::

## Tenir en dix minutes {#S2}

:::methode titre="Construire l'exposé"
1. Écris la phrase que le jury doit emporter : un domaine, un nombre, une marge, une limite.
2. Garde la question, l'expérience avec son seuil, le résultat, la limite.
3. Compte le temps : la marge d'abord, puis l'ouverture et la conclusion, puis les images.
4. Place le reste dans une réserve d'images, pour les questions.
:::

:::propriete id=prop-racine titre="Des écarts sans lien"
Un exposé a $n$ parties. Chacune s'écarte de sa durée prévue de $s$ en général, sans lien avec les autres, et de $0$ en moyenne. L'écart typique du total vaut $\sqrt{n} \times s$.
:::

:::demonstration de=prop-racine
Soit $T$ l'écart total des premières parties, et $e$ celui de la suivante. On a $(T + e)^2 = T^2 + 2Te + e^2$. Comme $T$ et $e$ sont sans lien et de moyenne nulle, $2Te$ vaut $0$ en moyenne. La moyenne des carrés augmente donc de $s^2$ à chaque partie. Après $n$ parties, elle vaut $n s^2$, et sa racine vaut $\sqrt{n} \times s$.
:::

:::attention
La règle échoue quand une même cause touche toutes les parties. Si le trac ajoute 0,4 min à chacune des 9 parties, le retard vaut 3,6 min, et non 1,2 min.
:::

Ce programme passe en revue tous les cas possibles, avec un écart de 0,4 min par partie.

:::python
```python
from itertools import product

s = 0.4
e = (-s, s)
for n in (1, 4, 9):
    c = product(e, repeat=n)
    t = [sum(x)**2 for x in c]
    v = sum(t) / len(t)
    a = round(v**0.5, 2)
    print(n, a, round(n*s, 2))
```
:::

La deuxième colonne donne l'écart sans lien : 0,4, puis 0,8, puis 1,2. La troisième donne le retard quand tout ralentit ensemble : 0,4, puis 1,6, puis 3,6.

:::point id=P1 type=nombre reponse="0.9"
Un exposé a 9 parties. Chacune varie de 0,3 min, sans lien avec les autres. Quel est l'écart typique du total, en minutes ?
:::

## L'objection et sa pièce {#S3}

:::definition id=def-piece titre="Une pièce"
Une pièce est un document que le jury peut vérifier sans te croire sur parole : une règle de tri datée, le tableau de tous les essais, une feuille de calcul, le compte des réglages essayés.
:::

Le 6 novembre 1919, à Londres, l'équipe de l'éclipse a présenté ses mesures devant deux sociétés savantes. Une objection a duré : Eddington, favorable à Einstein, aurait écarté un instrument gênant, qui donnait 0,93 seconde d'arc. Un historique récent répond avec les feuilles de calcul de l'équipe de Dyson, qui ne partageait pas ce penchant : l'accord avec Newton supposait un instrument déréglé. Une nouvelle mesure des plaques, en 1979, a donné 1,87, à 0,13 près.

:::propriete id=prop-caches titre="Combien d'essais cachés"
Tes $n$ essais ont un gain moyen $a$. Le seuil utile est $s$, avec $0 < s < a$. Il faut $k = \frac{n(a - s)}{s}$ essais cachés de gain nul pour ramener la moyenne au seuil. Si chaque essai caché perd $c$ points, il en faut $k = \frac{n(a - s)}{s + c}$. Si $k$ n'est pas entier, on arrondit à l'entier supérieur, et la moyenne passe alors sous le seuil.
:::

:::demonstration de=prop-caches
Avec $k$ essais cachés qui perdent $c$ points chacun, la somme des gains vaut $na - kc$, pour $n + k$ essais. On veut $na - kc = s(n + k)$, donc $n(a - s) = k(s + c)$. On divise par $s + c$. Le cas des essais nuls correspond à $c = 0$.
:::

Avec 4 essais à 6 points et un seuil de 2,5, la formule donne $14 / 2{,}5 = 5{,}6$. Il faut donc 6 essais nuls, et la moyenne tombe à $24 / 10 = 2{,}4$.

:::attention
Ce nombre répond à un seul soupçon, celui des essais cachés. Il ne dit rien d'un mauvais choix des données ni d'un réglage inégal.
:::

:::point id=P2 type=nombre reponse="12"
Tes 8 essais gagnent 5 points en moyenne. Combien d'essais nuls cachés feraient tomber la moyenne à 2 points ?
:::

## Répondre sans savoir {#S4}

:::methode titre="La réponse en trois temps"
1. Ce que je sais : une mesure, avec son domaine.
2. Ce que je ne sais pas, et pourquoi.
3. L'essai qui trancherait, avec un ordre de grandeur de son coût.
:::

Kaplan et Irvin ont comparé 55 grands essais cardiovasculaires. Avant 2000, 17 sur 30 montraient un bénéfice. Ensuite, 2 sur 25. L'annonce du critère avant l'essai a-t-elle causé cette baisse ? Ils répondent qu'ils ne peuvent pas l'affirmer, et que le lien mérite d'être étudié.

:::propriete id=prop-confiance titre="Annoncer sa vraie confiance"
Tu annonces une confiance $q$. Tu paies $(1-q)^2$ si tu as raison, $q^2$ si tu as tort. Si tu as raison avec une chance $p$, l'amende moyenne vaut $(q - p)^2 + p(1 - p)$. Elle est la plus basse quand $q = p$.
:::

:::demonstration de=prop-confiance
L'amende moyenne vaut $p(1-q)^2 + (1-p)q^2$. On développe : $p - 2pq + pq^2 + q^2 - pq^2 = q^2 - 2pq + p$. Or $(q - p)^2 = q^2 - 2pq + p^2$. Il reste donc $(q - p)^2 + p - p^2$, c'est-à-dire $(q - p)^2 + p(1 - p)$. Le second terme ne dépend pas de ton annonce, et le carré s'annule en $q = p$.
:::

:::attention
Ce résultat vaut si quelqu'un vérifie et applique l'amende au carré de ce chapitre. Sans vérification, si la note est l'assurance annoncée, se dire certain rapporte 1, et un doute honnête à 60 % rapporte 0,6.

D'autres amendes, même vérifiées, poussent à exagérer. Prends une amende simple : $1 - q$ si tu as raison, $q$ si tu as tort. Avec $p = 0{,}6$, annoncer 0,6 coûte en moyenne $0{,}6 \times 0{,}4 + 0{,}4 \times 0{,}6 = 0{,}48$. Annoncer 1 coûte $0{,}4 \times 1 = 0{,}40$, donc moins.
:::

:::point id=P3 type=nombre reponse="0.2"
Tu as raison 8 fois sur 10, et tu te dis certain à chaque fois : tu annonces 1. Avec l'amende au carré, combien paies-tu en moyenne ?
:::

## L'essai qui trancherait {#S5}

:::propriete id=prop-poids titre="Peser deux explications"
A a une chance $p$ avant l'essai, et B a le reste. Le résultat observé avait une chance $a$ si A est vraie, $b$ si B est vraie. Après l'essai, la chance de A vaut $\frac{pa}{pa + (1-p)b}$.
:::

:::demonstration de=prop-poids
La chance que A soit vraie et que le résultat apparaisse vaut $pa$. Pour B, elle vaut $(1-p)b$. Le résultat apparaît donc avec une chance $pa + (1-p)b$. On l'a observé : la chance de A est sa part dans ce total. Si $a = b$, cette part vaut $p$, et l'essai n'a rien appris sur A et B.
:::

:::exemple titre="Un succès qui n'apprend presque rien"
Tu hésites à 50-50. Ta théorie prévoyait le résultat à 95 %, sa rivale à 90 %. Que vaut ta théorie après le succès ?

--- solution ---

$0{,}95 / (0{,}95 + 0{,}90) \approx 0{,}51$. Le succès était presque aussi probable avec la rivale. Si elle ne l'avait prévu qu'à 5 %, tu serais à $0{,}95 / 1 = 0{,}95$.
:::

En 1919, les deux prédictions étaient 0,87 et 1,75 seconde d'arc. Avec une marge de 0,16, l'écart entre elles contient 5,5 marges : la mesure pouvait départager les deux. Avec une marge d'une seconde, elle ne l'aurait pas pu.

:::point id=P4 type=nombre reponse="0.875" forme=probabilite
Deux explications partent à 50-50. Le résultat observé avait une chance 0,7 si A est vraie, 0,1 si B est vraie. Quelle chance donnes-tu à A après l'essai ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre méthode marchera-t-elle en français ? »"
Tu as testé trois tâches en anglais, dans un travail inventé. Le gain est de 2 points, à 0,8 près. Que réponds-tu ?

--- solution ---

Le raisonnement : le français est hors du domaine mesuré, donc ni oui ni non. Je cherche ce que chaque explication prévoit. Si le gain vient de la méthode, il devrait rester en français. S'il vient d'un détail des données anglaises, il devrait disparaître. Puis j'estime le coût : 2 méthodes, 10 graines, 30 minutes par lancement, soit 10 heures.

En deux phrases : « Je l'ai mesuré en anglais seulement, et je ne sais pas si le gain tient en français. Dix graines par méthode sur une tâche française, soit environ dix heures de calcul, donneraient une première réponse. »
:::

## Récapitulatif {#S7}

:::resume
- Dix minutes défendent une idée. Le reste attend les questions.
- Des écarts sans lien suivent la racine du nombre de parties.
- À une objection, on répond par une pièce.
- Dire ce que je sais, et ce que je ne sais pas.
- Annoncer sa vraie confiance coûte le moins.
- Un essai tranche quand les deux explications prévoient autre chose.
:::

:::references
- [naked-scientists-eclipse] couvre : les deux prédictions, les mesures de 1919 et la séance du 6 novembre. En anglais.
- [arxiv-1912-07674] couvre : les marges d'erreur, le résultat écarté et la nouvelle mesure de 1979. En anglais.
- [arxiv-1907-10687] couvre : la réponse à l'accusation de parti pris, à partir des feuilles de calcul. En anglais.
- [kaplan-2015] couvre : la part d'essais positifs avant et après 2000. En anglais.
- [equator-2015] couvre : la réserve des auteurs sur le lien de cause à effet. En anglais.
:::
