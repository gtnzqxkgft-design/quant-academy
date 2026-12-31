## Un seul entraînement {#S1}

:::presentation
On peut apprendre une note, puis améliorer un modèle avec elle. On peut aussi sauter la note, et ajuster le modèle directement sur les comparaisons. Tu retrouves la formule qui le permet, en trois étapes. Puis tu regardes ce qu'elle ne voit pas.
:::

:::objectifs
- Calculer le modèle idéal quand s'éloigner a un prix.
- Retrouver la perte directe en trois étapes.
- Expliquer pourquoi la réponse préférée peut devenir plus rare.
- Comparer deux méthodes à partir de leurs duels, sans leur faire trop dire.
:::

## La cible sous pénalité {#S2}

Une question est fixée. Le modèle de départ donne à chaque réponse $y$ une chance $q_0(y)$, toujours positive. Chaque réponse a une note $n(y)$. On cherche un nouveau modèle $q$, bien noté, mais pas trop loin du départ.

L'éloignement est la divergence de Kullback-Leibler : la moyenne, sous $q$, de $\ln\frac{q(y)}{q_0(y)}$. Elle vaut zéro si rien n'a bougé. Le prix d'une unité d'éloignement est $\beta$, un nombre positif.

:::definition id=def-cible titre="Score net et cible"
Le score net de $q$ est sa note moyenne, moins $\beta$ fois son éloignement. La cible est le modèle $q^*(y) = \frac{q_0(y)\,e^{n(y)/\beta}}{Z}$, où $Z$ est la somme des poids $q_0(y)\,e^{n(y)/\beta}$ sur toutes les réponses.
:::

:::propriete id=prop-cible titre="La cible a le meilleur score net"
Aucun modèle $q$ n'a un score net plus grand que celui de $q^*$, qui vaut $\beta \ln Z$.
:::

:::demonstration de=prop-cible
On isole la note dans la définition de la cible : $n(y) = \beta \ln\frac{q^*(y)}{q_0(y)} + \beta \ln Z$.

On remplace dans le score net de $q$. Les $\ln q_0$ se simplifient. Il reste $\beta \ln Z$, moins $\beta$ fois la moyenne, sous $q$, de $\ln\frac{q(y)}{q^*(y)}$.

Cette moyenne est un éloignement, et elle n'est pas négative. En effet $\ln x \leq x - 1$, donc la moyenne de $\ln\frac{q^*}{q}$ est au plus la moyenne de $\frac{q^*}{q} - 1$, qui est au plus $1 - 1 = 0$. Elle est nulle quand $q = q^*$. Le score net est donc au plus $\beta \ln Z$, et la cible l'atteint.
:::

:::attention
La cible multiplie des chances de départ. Une réponse que le modèle de départ n'écrit presque pas reste presque absente. Une chance de $10^{-12}$, multipliée par 20 000, donne $2 \times 10^{-8}$. Les préférences trient ce que le modèle sait déjà écrire.
:::

:::point id=P1 type=nombre reponse="0.75" forme=probabilite
Deux réponses possibles. A part de 0,3 et B de 0,7. La note multiplie A par 7 et B par 1. Quelle est la chance idéale de A ?
:::

## La formule en trois étapes {#S3}

La somme $Z$ porte sur toutes les réponses possibles. Avec 20 places et 10 000 mots, il y en a $10^{80}$. On ne la calcule pas : on la fait disparaître.

:::definition id=def-marge titre="Marge"
La marge de A sur B est $M = \frac{q(A) / q_0(A)}{q(B) / q_0(B)}$ : combien de fois A a été multipliée, divisé par combien de fois B l'a été. Toutes ces chances sont positives.
:::

:::propriete id=prop-marge titre="La perte directe"
Pour le modèle idéal, l'écart de note entre deux réponses à une même question vaut $\beta \ln M$. Si A est préférée à B, la perte de la paire est $\ln(1 + M^{-\beta})$.
:::

:::demonstration de=prop-marge
**Étape 1, isoler.** De la cible, on tire $n(y) = \beta \ln\frac{q^*(y)}{q_0(y)} + \beta \ln Z$.

**Étape 2, soustraire.** Dans $n(A) - n(B)$, le terme $\beta \ln Z$ apparaît deux fois, avec des signes contraires. Il reste $\beta \ln M$.

**Étape 3, remplacer.** Le modèle de Bradley-Terry donne à A une chance de gagner $\frac{1}{1 + e^{-(n(A) - n(B))}}$. Or $e^{-\beta \ln M} = M^{-\beta}$. La chance vaut donc $\frac{1}{1 + M^{-\beta}}$, et moins son logarithme donne la perte.
:::

Il n'y a plus de note dans la formule. Reste un pas : elle vaut pour le modèle idéal, et l'on va changer un modèle $q$ quelconque. Or tout modèle $q$ est l'idéal d'une certaine note, $\beta \ln\frac{q(y)}{q_0(y)}$, à une constante près. Changer $q$ revient donc à ajuster cette note cachée sur les comparaisons. La copie $q_0$ reste gelée. Cette méthode s'appelle DPO, pour *Direct Preference Optimization* : optimisation directe des préférences.

:::methode titre="Calculer la perte d'une paire"
1. Relève le logarithme de la chance de A, avant et après. Fais de même pour B.
2. Calcule la variation de A, moins la variation de B : c'est $\ln M$.
3. Multiplie par $\beta$ : c'est l'écart de note caché.
4. Calcule la chance que A gagne, puis moins son logarithme.
:::

:::attention
Deux questions différentes ont deux sommes $Z$ différentes. L'écart de note caché ne se lit qu'entre des réponses à la même question.
:::

:::point id=P2 type=nombre reponse="0.8" forme=probabilite
$\beta = 0{,}5$, et la marge de A sur B vaut 16. Quelle chance le modèle donne-t-il à A de gagner ?
:::

## Ce que la perte ne voit pas {#S4}

La marge est un rapport. Si A est divisée par 2 et B par 10, la marge vaut 5 : la perte est satisfaite, et A sort deux fois moins souvent.

:::propriete id=prop-pentes titre="La plus rare a la plus forte pente"
Notons $a = q(A)$ et $b = q(B)$, avec A préférée, et $p$ la chance de gagner que le modèle donne à A. La pente de la perte vaut $-\frac{\beta(1 - p)}{a}$ par rapport à $a$, et $\frac{\beta(1 - p)}{b}$ par rapport à $b$. Le rapport de leurs tailles, B sur A, est $\frac{a}{b}$.
:::

:::demonstration de=prop-pentes
La perte est $\ln(1 + e^{-x})$, avec $x = \beta \ln M$. Sa dérivée par rapport à $x$ vaut $-(1 - p)$. Or $x = \beta(\ln a - \ln b)$, plus une constante qui vient du départ. Sa dérivée vaut $\frac{\beta}{a}$ par rapport à $a$, et $-\frac{\beta}{b}$ par rapport à $b$. On multiplie. Quand B devient plus rare que A, $b < a$, et la pente de son côté est la plus forte.

Ces pentes sont prises par rapport aux chances. Un modèle, lui, partage ses réglages entre toutes les réponses : elles ne suffisent pas à prévoir son mouvement.
:::

Où part la chance perdue ? Voici le plus petit cas. Un seul réglage $w$, le goût pour la longueur, sert à trois réponses. Les juges ont préféré A à B. Personne n'a comparé C.

:::python
```python
import math

noms = ['A', 'B', 'C']
long = [1, 0, 2]
for w in [0, 1, 2]:
    e = [math.exp(w * x) for x in long]
    z = sum(e)
    perte = math.log(1 + e[1] / e[0])
    print('w =', w, ' perte', round(perte, 3))
    for nom, x in zip(noms, e):
        print('  ', nom, round(x / z, 3))
```
:::

Les trois réponses partent à égalité, et $\beta = 1$. La perte descend : 0,693, puis 0,313, puis 0,127. La chance de A descend aussi : 0,333, puis 0,245, puis 0,117. C, deux fois plus longue que A, monte à 0,867. Rien dans la perte ne le signale.

:::attention
Se passer du modèle de note ne supprime pas la suroptimisation, c'est-à-dire le fait de trop pousser une note imparfaite. Une qualité qui monte puis redescend a aussi été observée avec l'optimisation directe. On surveille donc la chance de la réponse préférée, et on fait juger des réponses neuves.
:::

:::point id=P3 type=nombre reponse="0.35" forme=probabilite
A passe de 0,6 à 0,5, et B de 0,3 à 0,05. Combien de chance les autres réponses ont-elles gagné, ensemble ?
:::

## Comparer les méthodes {#S5}

L'article de 2023 qui présente l'optimisation directe la compare à l'optimisation de politique proximale, en abrégé PPO, qui utilise un modèle de note. La tâche est de résumer des textes. Chaque méthode affronte des résumés de référence, et le juge est un modèle de langage, GPT-4.

- Chacune à sa meilleure température : environ 61 % de duels gagnés pour DPO, 57 % pour PPO.
- Sur un autre type de textes, à température 0 : 36 % pour DPO, 26 % pour PPO.

La température est la dose de hasard dans l'écriture. À zéro, le modèle prend à chaque pas le mot le plus probable.

:::methode titre="Lire un taux de victoire"
1. Contre qui ? Une référence n'est pas l'autre méthode.
2. Jugé par qui ? Un juge automatique se vérifie sur des avis humains.
3. Dans quelles conditions ? Si deux choses changent entre deux tests, on ne sait pas laquelle explique l'écart.
4. Passe à la force : duels gagnés, divisés par duels perdus. La référence a une force de 1.
:::

Avec 61 %, la force vaut $61 / 39 \approx 1{,}56$, soit un écart de score de $\ln(1{,}56) \approx 0{,}45$. Avec 57 %, elle vaut environ 1,33. Un duel entre les deux méthodes donnerait donc, d'après ce calcul, $1{,}56 / 2{,}89 \approx 54\,\%$ à la première. C'est une prédiction : elle suppose qu'une seule force résume chaque méthode.

Le choix dépend du besoin. La méthode directe évite un entraînement et garde moins de modèles en mémoire. Un modèle de note, lui, peut noter des réponses nouvelles, que personne n'a comparées. Dans les deux cas, les défauts des paires passent dans le modèle.

:::point id=P4 type=nombre reponse="0.55" forme=probabilite
Contre la même référence, M1 a une force de 2,2 et M2 une force de 1,8. Quelle chance que M1 batte M2 ?
:::

## Comme en entretien {#S6}

:::exemple titre="« La perte est très basse, on met en service ? »"
Exemple inventé. Une équipe a ajusté un assistant directement sur 5 000 paires. La perte d'entraînement est passée de 0,69 à 0,05. Que réponds-tu ?

--- solution ---

**Comment raisonner.** Une perte de 0,05 dit que, sur ces paires, la préférée a pris beaucoup d'avance sur l'autre. Elle ne dit pas si la préférée sort plus souvent. Elle ne dit rien des réponses absentes des paires. Je demande donc trois mesures : la chance de la réponse préférée, avant et après ; la perte sur des paires gardées de côté ; la qualité de réponses neuves, jugées par des personnes, version par version.

**Comment le dire.** « Une perte basse montre un écart entre deux réponses, pas la qualité de ce que le modèle écrit. Je garde la version la mieux jugée sur des réponses neuves, qui n'est pas forcément la dernière. »
:::

## Récapitulatif {#S7}

:::resume
- La cible multiplie chaque chance de départ par $e^{n/\beta}$.
- Isoler, soustraire, remplacer : $Z$ disparaît.
- L'écart de note caché vaut $\beta \ln M$.
- La perte baisse parfois quand la préférée devient plus rare.
- Les défauts des paires restent.
- Un duel se lit avec son juge.
:::

:::references
- [arxiv-dpo] couvre : apprendre des préférences sans modèle de récompense séparé. En anglais.
- [rafailov-2023] couvre : la comparaison des deux méthodes en résumé de textes, y compris sur un autre type de textes, avec GPT-4 comme juge. En anglais.
- [lois-echelle-2026] couvre : la courbe qui monte puis redescend, signalée aussi pour l'optimisation directe. En anglais.
:::
