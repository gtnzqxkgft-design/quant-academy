## Une seule remarque {#S1}

:::presentation
Relire un article, c'est aider à savoir s'il dit vrai. Tu apprends à écrire une critique que l'auteur peut vérifier, à mettre la plus importante en premier, à lire le désaccord entre deux relecteurs, et à répondre quand la critique te vise. Les exemples sont inventés, sauf l'échange de 2016 sur la psychologie.
:::

:::objectifs
- Écrire une remarque qui dit où, combien, et ce qui la lèverait.
- Distinguer un point majeur d'un point mineur par un calcul.
- Corriger un taux d'accord de la part du hasard.
- Répondre à une critique sans la contourner.
:::

## Une critique que l'on peut vérifier {#S2}

:::definition id=def-critique titre="Critique vérifiable"
Une critique est vérifiable quand l'auteur peut la contrôler sans te demander ce que tu voulais dire. Elle donne un endroit, un fait ou un calcul, et le résultat qui la lèverait.
:::

:::propriete id=prop-pas titre="Le compte entier"
Sur $N$ réponses justes ou fausses en tout, un taux de réussite est un multiple de $100/N$ points. Si les taux sont écrits avec une décimale, ce contrôle ne détecte plus rien dès que $N$ atteint $1\,000$.
:::

:::demonstration de=prop-pas
Avec $k$ bonnes réponses, le taux vaut $100k/N$, et $k$ est entier : deux taux voisins sont séparés de $100/N$. Un taux écrit avec une décimale représente toutes les valeurs situées à $0{,}05$ au plus de lui, soit une bande large de $0{,}1$. Si $100/N \leq 0{,}1$, donc si $N \geq 1\,000$, chaque bande contient au moins un taux possible. Aucun nombre annoncé entre 0 et 100 ne peut alors être déclaré impossible.
:::

Attention à $N$ : pour une moyenne de cinq essais sur 40 questions, il vaut 200, pas 40. Un taux de 86,5 % est impossible sur un essai, et possible sur cinq.

:::point id=P1 type=nombre reponse="5"
Un modèle passe une seule fois un test de 20 questions. De combien de points de % une bonne réponse de plus fait-elle monter son taux ?
:::

## Majeur ou mineur {#S3}

:::definition id=def-majeur titre="Point majeur, point mineur"
Un point est majeur si, une fois admis, il peut changer la conclusion de l'article. Sinon, il est mineur. La taille de la faute et le travail demandé n'entrent pas dans ce choix.
:::

:::propriete id=prop-pire titre="L'avance au pire"
A réussit $a$ questions sur $n$, et B en réussit $b$. Parmi ces questions, $f$ ont fuité vers A. Sur les questions restantes, l'avance de A vaut au moins $\frac{a - b - f}{n - f}$. Au pire, elle s'annule donc quand $f = a - b$.
:::

:::demonstration de=prop-pire
Soit $u$ le nombre de fuites réussies par A, et $v$ le nombre de fuites réussies par B. Sur le reste, A a $a - u$ réussites et B en a $b - v$. L'avance en réussites vaut $(a - b) - (u - v)$. Or $u$ vaut au plus $f$, et $v$ au moins $0$ : on retire donc au plus $f$. On divise par les $n - f$ questions restantes. Cette borne est atteinte quand A a réussi toutes les fuites et que B les a toutes ratées.
:::

Cette borne ne parle que de la fuite. L'avance qui reste peut encore disparaître dans la variation d'un essai à l'autre.

:::methode titre="Classer ses remarques"
1. Suppose la remarque juste.
2. Pousse son effet au maximum, avec un calcul si possible.
3. Relis la conclusion de l'article.
4. Si elle peut tomber, le point est majeur et passe en tête.
5. Demande le plus petit essai qui trancherait.
:::

S. Keshav prévient les auteurs que la plupart des relecteurs ne feront qu'une passe, alors qu'une vraie relecture en demande trois. C'est un avis d'expérience, pas une mesure. Il donne une bonne question à te poser : quelle remarque de ton avis n'aurais-tu pas pu écrire après un simple survol ?

:::point id=P2 type=nombre reponse="6"
Sur 100 questions, A en réussit 80 et B en réussit 74. Au pire, combien de questions fuitées vers A suffisent à annuler son avance ?
:::

## Quand deux relecteurs diffèrent {#S4}

:::definition id=def-accord titre="Accord corrigé du hasard"
Soit $p_o$ la part d'avis identiques observée, et $p_h$ celle que donneraient deux relecteurs qui tirent au sort en gardant leurs taux d'acceptation $a$ et $b$ : $p_h = ab + (1-a)(1-b)$. L'accord corrigé, appelé kappa, vaut $\frac{p_o - p_h}{1 - p_h}$. Il vaut $0$ au niveau du hasard et $1$ si tous les avis sont identiques.
:::

:::exemple titre="Quand le nombre devient aveugle"
Sur 100 articles : 90 fois deux oui, 10 désaccords partagés à égalité, aucun double refus. Que vaut le kappa ?

--- solution ---

Chacun accepte 95 % des articles. Le hasard donne $0{,}95^2 + 0{,}05^2 = 0{,}905$. L'accord observé vaut $0{,}90$. Le kappa vaut $-0{,}005 / 0{,}095$, soit environ $-0{,}05$. Les relecteurs sont pourtant d'accord neuf fois sur dix. Il ne restait que $0{,}095$ à gagner : quelques articles de plus ou de moins feraient beaucoup bouger ce nombre.
:::

:::attention
Un accord élevé dit que deux personnes jugent de façon semblable. Il ne dit pas qu'elles ont raison : elles peuvent avoir oublié de regarder la même chose.
:::

:::point id=P3 type=nombre reponse="0.82" forme=probabilite
Deux relecteurs acceptent chacun 90 % des articles, au hasard et séparément. Quelle est la chance qu'ils donnent le même avis ?
:::

## Répondre sans contourner {#S5}

En 2016, Gilbert et ses collègues critiquent un bilan de 100 études de psychologie refaites. Pour eux, des copies étaient peu fidèles. Leur chiffre : 59,7 % de réussites quand l'auteur d'origine avait approuvé le protocole, avec un intervalle à 95 % de 47,5 à 70,9.

La réponse des auteurs du bilan fait deux gestes différents. Elle admet que les différences entre laboratoires font baisser un des indicateurs. Elle objecte que la comparaison utilisée porte sur des effets plus grands. Pour elle, ni l'optimisme ni le pessimisme ne sont encore justifiés. Le débat n'est pas clos : les deux camps lisent les mêmes données autrement.

:::methode titre="Répondre à une remarque"
1. Recopie la remarque, sans la raccourcir.
2. Écris d'abord : accepté, accepté en partie, ou contesté.
3. Donne la preuve : un calcul, un essai, une source.
4. Indique l'endroit du texte qui a changé.
5. Relis la remarque : peut-on encore la poser ? Si oui, recommence.
:::

:::attention
Un groupe peut réussir plus souvent qu'un autre seulement parce qu'il contient plus de cas faciles. Avant d'expliquer un écart, compare des cas semblables.
:::

:::point id=P4 type=nombre reponse="54" unite="%"
Cas inventé. Un gros effet se retrouve 70 % du temps, un petit effet 30 %. Un groupe contient 12 gros effets et 8 petits. Quel taux de réussite attends-tu, en % ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Relisez cet article en cinq minutes »"
L'article, inventé, annonce : « A réussit 83 % des questions, B 80 %, sur 200 questions. » Une note de bas de page signale que 8 questions du test figuraient dans les données d'entraînement de A. Que dis-tu ?

--- solution ---

Le raisonnement : 3 points sur 200 questions font 6 réussites d'avance. Il y a 8 fuites. Au pire, A perd 8 réussites et B n'en perd aucune : A passerait derrière. Le point est donc majeur. Il ne prouve pas que B gagne, car A aurait peut-être réussi ces questions sans les connaître.

À dire en deux phrases : « L'avance vaut 6 questions, et 8 ont fuité : la conclusion peut tomber. Je demande les deux scores sur les 192 autres questions, ce qui ne coûte aucun nouvel entraînement. »
:::

## Récapitulatif {#S7}

:::resume
- Une critique utile dit où, combien, et ce qui la lèverait.
- Un point est majeur s'il peut changer la conclusion.
- Le pire cas donne une taille à une remarque.
- Un taux d'accord se compare à celui du hasard.
- Des relecteurs qui ont le même angle mort ratent les mêmes erreurs.
- On répond par : accepté ou contesté, la preuve, l'endroit.
:::

:::references
- [keshav-2016] couvre : la lecture en trois passes, et ce qu'une relecture demande. En anglais.
- [compendium-2018] couvre : la remarque de Keshav sur les relecteurs qui ne font qu'une passe. En anglais.
- [gilbert-2016-annexe] couvre : la critique de 2016, son taux de 59,7 % et son intervalle. En anglais.
- [osc-reponse-2016] couvre : la réponse à cette critique, ce qu'elle accepte et ce qu'elle conteste. En anglais.
:::
