## Un grand, ou trois petits ? {#S1}

:::presentation
Un modèle peut répondre d'un coup, écrire ses étapes, essayer plusieurs fois, ou être entraîné à mieux chercher. Chaque façon coûte du calcul. Tu apprends à mesurer ce qu'elle rapporte, et à reconnaître les cas où elle fait pire.
:::

:::objectifs
- Calculer la fiabilité d'une chaîne d'étapes, avec ou sans relecture.
- Calculer le gain d'un vote entre plusieurs essais, et dire quand il devient une perte.
- Mesurer ce que vaut un vérificateur imparfait.
- Entraîner avec une récompense vérifiable, et nommer ce qu'elle ne voit pas.
:::

## Écrire les étapes {#S2}

:::definition id=def-chaine titre="Chaîne de raisonnement"
C'est la suite d'étapes que le modèle écrit avant sa réponse. Si chaque étape est juste avec la chance $p$, sans dépendre des autres, et si une erreur gâche la fin, les $n$ étapes sont toutes justes avec la chance $p^n$. Si une relecture répare une étape fausse avec la chance $c$, et si elle ne touche jamais une étape juste, une étape reste fausse avec la chance $e = (1-p)(1-c)$, et la chaîne finit juste avec la chance $(1-e)^n$.
:::

Ce calcul est un modèle simple. En vrai, les étapes n'ont pas toutes la même difficulté, et une erreur peut en entraîner une autre. Une relecture peut aussi abîmer une étape juste : si cela arrive avec la chance $d$, l'erreur devient $(1-p)(1-c) + p\,d$, et se relire peut nuire. Il donne pourtant le bon réflexe : une longue chaîne demande des étapes très fiables, ou une relecture.

:::methode titre="Estimer une longue chaîne de tête"
1. Prends la chance d'erreur d'une étape, par exemple $0{,}01$.
2. Multiplie-la par le nombre d'étapes : $100 \times 0{,}01 = 1$.
3. La chance de tout réussir est proche de $e^{-1} \approx 0{,}37$.

L'approximation est bonne quand la chance d'erreur d'une étape est petite.
:::

:::point id=P1 type=nombre reponse="0.49" forme=probabilite
Deux étapes indépendantes, chacune juste avec une chance de 0,7. Une erreur gâche tout. Quelle est la chance que tout soit juste ?
:::

## Voter entre plusieurs essais {#S3}

:::propriete id=prop-vote titre="Le gain d'un vote à trois"
Deux réponses possibles, trois essais indépendants, chacun juste avec la chance $p$. La majorité est juste avec la chance $V = 3p^2 - 2p^3$, et le gain sur un seul essai vaut $V - p = p(1-p)(2p-1)$.
:::

:::demonstration de=prop-vote
Exactement deux essais justes : l'essai faux a trois places possibles, donc $3p^2(1-p)$. Trois essais justes : $p^3$. La somme fait $3p^2 - 3p^3 + p^3 = 3p^2 - 2p^3$.

On retire $p$ et on le met en facteur : $V - p = p(3p - 2p^2 - 1)$. Or $(1-p)(2p-1) = 2p - 1 - 2p^2 + p = 3p - 2p^2 - 1$. Donc $V - p = p(1-p)(2p-1)$.

Quand $p$ est entre 0 et 1, les deux premiers facteurs sont positifs. Le signe du gain est celui de $2p - 1$ : positif au-dessus d'une chance sur deux, négatif au-dessous.
:::

Avec un nombre à trouver, les erreurs peuvent se disperser. La bonne réponse gagne alors si elle est la plus fréquente, même sans atteindre la moitié des voix.

:::attention
La formule suppose des essais indépendants. Or les essais d'un même modèle partagent ses défauts. Si une tournure les trompe tous sur 20 % des questions, le vote reste bloqué à 80 %, quel que soit le nombre d'essais.
:::

:::exemple titre="Lire un résultat publié"
Sur les problèmes de maths GSM8K, PaLM-540B passe de 56,5 % de bonnes réponses avec un raisonnement à 74,4 % avec un vote sur 40. Un collègue écrit : « Le vote améliore le score de 17,9 %. » Que corriges-tu ?

--- solution ---

Ce sont 17,9 **points**. Par rapport au score de départ, la hausse est de $17{,}9 / 56{,}5 \approx 32\,\%$. Les erreurs passent de 43,5 % à 25,6 %, soit environ 41 % de moins. Et le tout demande 40 raisonnements au lieu d'un.
:::

:::point id=P2 type=nombre reponse="0.104" forme=probabilite
Une question à deux réponses possibles. Trois essais indépendants, chacun juste avec une chance de 0,2. Quelle est la chance que la majorité soit juste ?
:::

## Trier avec un vérificateur {#S4}

Un vérificateur est un contrôle qui accepte ou refuse une réponse : un calcul, un test, parfois un autre modèle. S'il est exact, un seul essai juste suffit. Avec $n$ essais indépendants, on l'obtient avec la chance $1 - (1-p)^n$.

:::propriete id=prop-tri titre="Ce que vaut une réponse acceptée"
Le vérificateur accepte une réponse juste avec la chance $v$, une fausse avec la chance $f$. Parmi les réponses acceptées, la part de justes vaut $\frac{pv}{pv + (1-p)f}$.
:::

Cette part dépend de $p$. Le même vérificateur est utile quand le modèle réussit souvent, et décevant quand il réussit rarement.

Il y a pire. Supposons que le contrôle donne une note, et que l'on garde la meilleure. Un essai inventé est juste avec une chance de 0,5, faux et trompeur avec une chance de 0,1 : il obtient alors la meilleure note de toutes. Les autres sont faux et mal notés. On garde une réponse juste s'il n'y a aucun trompeur, et si les essais ne sont pas tous mal notés.

:::python
```python
for n in [1, 2, 3, 5, 10]:
    s = 0.9**n - 0.4**n
    print(n, f'{s:.3f}')
```
:::

La chance monte de 0,500 à 0,665 pour trois essais, puis redescend : 0,580 pour cinq, 0,349 pour dix. Plus on cherche, plus on finit par trouver ce qui trompe le contrôle.

:::point id=P3 type=nombre reponse="0.19" forme=probabilite
Un vérificateur sans erreur, et deux essais indépendants, chacun juste avec une chance de 0,1. Quelle est la chance d'avoir au moins une réponse juste ?
:::

## Apprendre d'un groupe d'essais {#S5}

Voter ou trier ne change pas le modèle. Le renforcement, lui, modifie ses poids : il rend plus probables les essais récompensés.

:::definition id=def-avantage titre="Avantage dans un groupe"
On tire plusieurs essais de la même question. L'avantage d'un essai est sa récompense moins la moyenne $m$ du groupe. On le divise souvent par l'écart-type du groupe. Un avantage positif rend l'essai plus probable, un avantage négatif le rend moins probable.
:::

:::propriete id=prop-pas titre="Le groupe partagé apprend le plus"
Un score règle la chance $p$ de réussir, par une courbe en S. La récompense $x$ vaut 1 ou 0. La moyenne de $(x - m)(x - p)$ sur le groupe, qui donne la taille du pas, vaut $m(1-m)$.
:::

:::demonstration de=prop-pas
On écrit $x - p = (x - m) + (m - p)$. La moyenne de $(x-m)(x-p)$ se coupe en deux : la moyenne de $(x-m)^2$, plus $(m-p)$ fois la moyenne de $x - m$.

La seconde partie est nulle, car les écarts à la moyenne se compensent. La première est la variance du groupe. Comme $x$ vaut 0 ou 1, on a $x^2 = x$, et cette variance vaut $m - m^2 = m(1-m)$.

Elle est la plus grande pour $m = 1/2$, et nulle si tous les essais ont le même résultat. Un groupe unanime n'apprend donc rien. Une question très facile ou très dure donne souvent un tel groupe : elle apprend peu, en moyenne. Ce calcul porte sur l'avantage simple, sans la division par l'écart-type.
:::

:::methode titre="Choisir une récompense vérifiable"
1. Cherche un contrôle qu'un programme peut faire : une valeur, un test.
2. Fixe la place de la réponse finale, et n'en accepte qu'une.
3. Demande-toi comment obtenir la récompense sans résoudre la question.
4. Garde à part des questions et des contrôles que l'entraînement ne voit pas.
5. Fais relire des raisonnements récompensés, étape par étape.
:::

DeepSeek-R1-Zero a été entraîné par renforcement, avec des groupes d'essais et une récompense qui vérifie seulement la réponse finale. Pendant cet entraînement, il est passé de 15,6 % à 77,9 % au concours de mathématiques AIME 2024. Ce score dit que ses réponses sont bien plus souvent justes. Il ne dit pas si chaque étape l'est.

:::point id=P4 type=nombre reponse="-0.75"
Un groupe de quatre essais a pour récompenses 1, 1, 1 et 0. Quel est l'avantage de l'essai faux, sans diviser par l'écart-type ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Notre assistant se trompe une fois sur trois. Que proposez-vous ? »"
Il répond à des questions de calcul, en un seul essai. Le budget peut être multiplié par cinq.

--- solution ---

Raisonne dans l'ordre du moins cher au plus cher. D'abord, lire des erreurs : sont-elles dispersées, ou est-ce la même qui revient ? Ensuite, chercher un contrôle automatique, car un calcul se vérifie souvent. Le vote vient après, et l'entraînement en dernier.

En deux phrases : « Je tire cinq essais, je rejette ceux qui ratent un contrôle de calcul, et je vote entre les autres. Je compare le score et le coût à ceux d'un seul essai, sur des questions corrigées que personne n'a utilisées pour régler le système. »
:::

## Récapitulatif {#S7}

:::resume
- Une chaîne de $n$ étapes est juste avec la chance $p^n$.
- Entre deux réponses, le vote nuit sous une chance sur deux.
- Les erreurs communes fixent un plafond.
- Un vérificateur trompable peut faire pire avec plus d'essais.
- Un groupe unanime n'apprend rien.
- Vérifier la fin ne dit rien des étapes.
:::

:::references
- [wang-2023] couvre : le vote entre plusieurs raisonnements, et les 17,9 points gagnés sur GSM8K. En anglais.
- [coherence-fidelite-2026] couvre : le passage de 56,5 % à 74,4 % avec 40 essais. En anglais.
- [deepseek-2025] couvre : le renforcement par groupe, et la hausse de 15,6 % à 77,9 % sur AIME 2024. En anglais.
:::
