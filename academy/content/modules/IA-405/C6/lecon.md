## Le robot et les miettes {#S1}

:::presentation
Un agent qui apprend par essais suit ses points, pas ton intention. Tu apprends à trouver comment il gagnerait sans faire le travail, puis à réécrire sa récompense. Tu apprends aussi à juger une règle avec des données déjà enregistrées, et à dire ce que ces données ne montrent pas.
:::

:::objectifs
- Trouver comment gagner des points sans faire le travail.
- Corriger une récompense, et vérifier par le calcul ce que la correction change.
- Estimer une nouvelle règle à partir d'un journal.
- Dire ce qu'on peut apprendre de données déjà enregistrées, et ce qui reste inconnu.
:::

Sauf mention d'une source, les exemples et leurs nombres sont inventés.

## Gagner sans travailler {#S2}

:::definition id=def-faille titre="Faille d'une récompense"
Une récompense a une faille quand une conduite rapporte plus de points que le travail voulu, sans mieux atteindre le vrai but. On la cherche à trois endroits : un geste payé à la place d'un résultat, une mesure que l'agent peut fausser, un morceau du but oublié.
:::

Le robot qui aspire trois miettes, vide son bac par terre et recommence gagne six points au lieu de trois. Le sol finit propre dans les deux cas : les trois points de plus ne paient aucun progrès.

:::propriete id=prop-boucle titre="Le prix d'une boucle"
Une boucle qui rapporte $a$ points à chaque pas, sans fin, vaut $S = \frac{a}{1 - \gamma}$, où $\gamma$ est le facteur d'actualisation, entre 0 et 1. Elle bat un gain unique et immédiat $F$, plus grand que $a$, dès que $\gamma > 1 - \frac{a}{F}$.
:::

:::demonstration de=prop-boucle
Après un pas, l'agent retrouve la même boucle, retardée d'un pas. Donc $S = a + \gamma S$, puis $S(1 - \gamma) = a$. La boucle gagne si $\frac{a}{1 - \gamma} > F$. Comme $1 - \gamma$ et $F$ sont positifs, cela revient à $a > F(1 - \gamma)$, donc à $\gamma > 1 - \frac{a}{F}$.
:::

Avec 2 points par pas et 50 points pour finir, la limite est 0,96. À 0,9, la boucle vaut 20 et l'agent finit. À 0,99, elle vaut 200 et il tourne. La récompense n'a pas changé : c'est l'horizon qui a révélé la faille.

:::point id=P1 type=nombre reponse="30"
Une boucle rapporte 3 points à chaque pas, sans fin, dès maintenant. Le facteur d'actualisation vaut 0,9. Que vaut-elle ?
:::

Un cas réel montre un objectif incomplet. Une marche de robot réglée pour la seule vitesse peut secouer la caméra. Une équipe a récompensé aussi la stabilité : 39 % de détections justes en plus, 54 % de fausses détections en moins [saggar-2007]. Ce robot ne trichait pas. Il lui manquait un morceau du but.

## Réécrire la récompense {#S3}

Jusqu'ici, un pas était une unité de temps. Pour une retenue, il faut choisir : fait-on payer les **déplacements**, ou le **temps** ? Prends une partie de 40 unités de temps. Livrer demande 8 déplacements et rapporte 10 points, puis la partie s'arrête. Tourner, c'est dix tours de 4 déplacements, à 6 points chacun.

**On paie les déplacements.** Livrer vaut $10 - 8p$, tourner vaut $60 - 40p$, rester à quai vaut 0. À $p = 1{,}25$, livrer ne vaut plus rien et tourner vaut encore 10. Aucune retenue positive ne fait gagner la livraison : il faut retirer les points du tour.

**On paie le temps.** Rester à quai coûte maintenant aussi : son bilan est $-40p$. Livrer bat tourner dès que $10 - 8p > 60 - 40p$, donc dès que $p > 1{,}5625$. Avec $p = 2$, livrer vaut $-6$, tourner $-20$, rester $-80$. Cette fois, une forte retenue pousse à finir vite. Elle peut aussi pousser à bâcler, si une fin ratée arrête la partie plus tôt.

:::propriete id=prop-potentiel titre="Un bonus qui ne paie pas les détours"
Donne à chaque lieu $s$ une valeur $\Phi(s)$. Le bonus d'un pas de $s$ vers $s'$ est $\gamma\,\Phi(s') - \Phi(s)$. On suppose l'un des deux cas :

- la partie finit après un nombre fini de pas, dans un lieu où $\Phi$ vaut 0 ;
- ou bien elle peut durer sans fin, avec $0 \le \gamma < 1$ et $\Phi$ bornée. Si elle s'arrête, c'est dans un lieu où $\Phi$ vaut 0.

Alors le total actualisé des bonus vaut $-\Phi(s_0)$, où $s_0$ est le départ, quelle que soit la conduite.
:::

:::demonstration de=prop-potentiel
Regardons les $n$ premiers pas. Au pas $t$, le bonus actualisé est $\gamma^{t+1}\Phi(s_{t+1}) - \gamma^t \Phi(s_t)$. Dans la somme, chaque terme du milieu apparaît une fois avec un plus, une fois avec un moins. Il reste $\gamma^n \Phi(s_n) - \Phi(s_0)$.

**La partie finit au pas $n$.** Alors $\Phi(s_n) = 0$, et le total vaut $-\Phi(s_0)$.

**La partie dure sans fin.** Bornée veut dire qu'un nombre $M$ vérifie $|\Phi(s)| \le M$ pour tout lieu. Donc $|\gamma^n \Phi(s_n)| \le \gamma^n M$, qui tend vers 0 car $\gamma < 1$. Le total tend vers $-\Phi(s_0)$.

Dans les deux cas, toutes les conduites qui partent de $s_0$ reçoivent le même total. Leur classement ne change pas, même si l'une d'elles est une boucle sans fin.
:::

Prenons $\Phi$ égal à moins la distance au but. Sans actualisation, on retrouve le bonus « distance avant, moins distance après ». L'hypothèse compte alors : si $\gamma = 1$ et que l'agent tourne sans fin, le total monte et descend sans se fixer, et la propriété ne dit plus rien.

Ce bonus guide l'agent. Il ne répare pas une récompense de départ qui a déjà une faille, puisqu'il laisse le classement tel quel.

:::point id=P2 type=nombre reponse="7"
Le bonus d'un pas est la distance avant, moins la distance après. Les distances successives sont 10, 6, 8 et 3. Quel est le total des bonus ?
:::

:::attention
Si attendre ne coûte rien, une retenue trop forte arrête l'agent. Avant de la régler, écris ce que vaut l'immobilité.
:::

## Apprendre d'un journal {#S4}

Apprendre **hors ligne**, c'est apprendre sur un journal déjà rempli, sans rien essayer de nouveau. Commençons par une décision isolée.

:::definition id=def-poids titre="Poids d'une ligne"
L'ancienne règle choisissait le geste $a$ avec une chance $q(a)$. La nouvelle le choisit avec une chance $\pi(a)$. Le poids d'une ligne où l'on a fait $a$ est $\frac{\pi(a)}{q(a)}$. La moyenne des gains multipliés par leur poids estime le gain de la nouvelle règle.
:::

:::propriete id=prop-poids titre="Pourquoi les poids sont justes"
Si $q(a) > 0$ pour chaque geste que la nouvelle règle peut choisir, le gain pondéré a pour moyenne le gain moyen de la nouvelle règle.
:::

:::demonstration de=prop-poids
Notons $m(a)$ le gain moyen du geste $a$. Une ligne contient $a$ avec la chance $q(a)$. La moyenne du gain pondéré vaut donc $\sum_a q(a)\,\frac{\pi(a)}{q(a)}\,m(a)$. Les $q(a)$ se simplifient : il reste $\sum_a \pi(a)\,m(a)$, le gain moyen de la nouvelle règle. Si $q(a) = 0$, aucune ligne ne contient $a$ : son terme manque dans la somme, comme si son gain était nul.
:::

Quand les anciennes chances dépendent du client, on utilise celles qui valaient pour ce client-là.

:::point id=P3 type=nombre reponse="9" unite="€"
Un geste avait une chance de 0,2 dans l'ancienne règle. Il en a 0,6 dans la nouvelle. Il a rapporté 3 €. Combien compte cette ligne, avec son poids ?
:::

:::attention
Un journal de 2 000 lignes où le geste apparaît 1 fois sur 100 donne environ 20 lignes utiles. Compte celles-là, pas les autres.
:::

**Quand un geste change la suite.** Une ligne du journal devient une trajectoire : une suite d'états et de gestes, avec son gain total.

:::definition id=def-trajectoire titre="Poids d'une trajectoire"
Une trajectoire passe par les états $s_0, s_1, \dots$ et les gestes $a_0, a_1, \dots, a_{T-1}$. Son poids est le produit $W = \prod_{t=0}^{T-1} \frac{\pi(a_t \mid s_t)}{q(a_t \mid s_t)}$, où $\pi(a \mid s)$ est la chance de choisir $a$ dans l'état $s$. On multiplie le gain total de la trajectoire par $W$, puis on fait la moyenne.
:::

La chance d'une trajectoire contient aussi les passages d'un état au suivant. Ils dépendent du monde, pas de la règle : ils sont les mêmes en haut et en bas du rapport, et se simplifient. On peut donc calculer $W$ sans connaître les règles du monde.

:::exemple titre="Trois pas, et des poids très inégaux"
À chaque pas, l'ancienne règle choisit A ou B avec une chance de 0,5. La nouvelle choisit A avec 0,9 et B avec 0,1. Quels poids pour trois pas ?

--- solution ---

Un geste A multiplie le poids par $0{,}9 / 0{,}5 = 1{,}8$. Un geste B le multiplie par $0{,}1 / 0{,}5 = 0{,}2$.

- Trois A : $1{,}8^3 = 5{,}832$.
- Deux A et un B : $1{,}8^2 \times 0{,}2 = 0{,}648$.
- Un A et deux B : $1{,}8 \times 0{,}2^2 = 0{,}072$.
- Trois B : $0{,}2^3 = 0{,}008$.

Les huit trajectoires ont la même chance dans le journal. La moyenne des poids vaut $(5{,}832 + 3 \times 0{,}648 + 3 \times 0{,}072 + 0{,}008) / 8 = 1$ : le calcul reste juste en moyenne. Mais la première pèse 729 fois plus que la dernière.

Avec dix pas, dix A de suite pèsent $1{,}8^{10} \approx 357$, et cela arrive une fois sur 1 024. Selon que le journal contient ou non cette trajectoire, l'estimation change beaucoup.
:::

**Quand on apprend une table de valeurs sur le journal.** Une autre voie évite ces produits : l'apprentissage Q, appliqué aux lignes enregistrées. La cible d'une mise à jour est $g + \gamma \max_{a'} Q(s', a')$, où $g$ est le gain reçu. Le danger est dans le maximum.

- **Le maximum préfère les erreurs vers le haut.** Deux gestes valent vraiment 10. Chaque estimation se trompe de $+4$ ou de $-4$, à pile ou face, sans lien entre elles. Le maximum vaut 14 trois fois sur quatre et 6 une fois sur quatre : 12 en moyenne, au lieu de 10.
- **Un geste absent garde son erreur.** Un réseau donne une valeur même à un geste que personne n'a fait. Supposons qu'il affiche 50 pour ce geste, et que tous les gestes valent 10. Avec $g = 1$ et $\gamma = 0{,}9$, la cible vaut $1 + 0{,}9 \times 50 = 46$, au lieu de $1 + 0{,}9 \times 10 = 10$.
- **L'erreur remonte.** Un pas plus tôt, la cible devient $1 + 0{,}9 \times 46 = 42{,}4$, encore au lieu de 10.

Un agent qui essaie choisirait ce geste, recevrait un gain décevant, et baisserait sa valeur. Un journal ne contient aucune ligne pour le faire. Un remède est de prendre le maximum seulement sur les gestes assez présents dans le journal pour cet état. On renonce alors à découvrir un geste meilleur que personne n'a essayé.

## Qui a été choisi ? {#S5}

:::definition id=def-selection titre="Biais de sélection"
Il y a biais de sélection quand les cas qui reçoivent un geste diffèrent des autres d'une façon qui change aussi le résultat. L'écart observé mélange alors l'effet du geste et le choix des cas. Pour les séparer, on compare des cas qui se ressemblent, groupe par groupe.
:::

Avant un essai de 1985 sur des nouveau-nés, une équipe disposait déjà de données sur l'ECMO, une technique qui oxygène le sang hors du corps : environ 80 % de survie. L'objection était que les bébés traités étaient peut-être mieux choisis [worrall-2006]. Cet exemple éclaire le biais de sélection. Il ne relève pas de l'apprentissage par renforcement, et l'objection ne prouve pas que le soin est mauvais.

:::methode titre="Comparer à groupe égal"
1. Forme des groupes de cas qui se ressemblent avant le geste.
2. Dans chaque groupe, calcule l'écart entre les cas avec et sans le geste.
3. Fais la moyenne de ces écarts, selon la part de chaque groupe.
4. Demande si une raison de choisir manque dans le journal. Si oui, tire le geste au hasard sur une petite part des cas.
:::

:::point id=P4 type=nombre reponse="76" unite="%"
Un appel n'a aucun effet. Les clients faciles paient à 80 %, les difficiles à 40 %. On appelle 9 faciles sur 10. Quel taux de paiement affichent les clients appelés, en % ?
:::

Une autre sélection se cache dans le classement des règles. Si tu gardes la meilleure de vingt règles sur un seul journal, tu gardes aussi celle que le hasard a le plus aidée. Son gain annoncé est donc trop beau, en moyenne. Des données neuves le corrigent.

## Comme en entretien {#S6}

:::exemple titre="« Notre agent de relance bat les conseillers »"
Une entreprise paie son agent 1 point par promesse de paiement. Sur le journal, il dépasse les conseillers de 15 %. Faut-il le mettre en service ?

--- solution ---

**Raisonner.** Il y a deux questions séparées. La récompense d'abord : une promesse n'est pas un paiement, et l'agent peut apprendre à arracher des promesses vides. Je regarde l'argent reçu. Le journal ensuite : les gestes de l'agent y figurent-ils, avec quelle chance, et qui choisissait les clients ?

**Le dire.** « Je paierais l'argent reçu, pas la promesse, et je suivrais les plaintes à part. Puis je tirerais au hasard une petite part des dossiers entre l'agent et les conseillers, avant toute mise en service générale. »
:::

## Récapitulatif {#S7}

:::resume
- Un agent apprend ce que l'on paie, pas ce que l'on voulait.
- Une boucle vaut $a / (1 - \gamma)$.
- Une retenue touche aussi le bon travail.
- Un bonus « avant moins après » ne paie pas les allers-retours.
- Sur une suite de gestes, les poids deviennent très inégaux.
- Un geste absent du journal reste inconnu.
- Demande toujours comment les cas ont été choisis.
:::

:::references
- [saggar-2007] couvre : l'ajout de la stabilité à la vitesse dans la récompense d'un robot marcheur. En anglais.
- [worrall-2006] couvre : les données disponibles avant l'essai ECMO, et l'objection du biais de sélection. En anglais.
:::
