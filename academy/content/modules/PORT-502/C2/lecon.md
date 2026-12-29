## Deux experts, une même histoire {#S1}

:::presentation
Pour répartir un capital, il faut un rendement attendu par classe d'actifs. Personne ne le connaît. On l'estime par plusieurs chemins, on mesure le doute, puis on mélange les réponses.
:::

:::objectifs
- Passer du rendement promis d'une obligation à son rendement attendu.
- Estimer le rendement d'une action par le dividende et la croissance.
- Calculer l'erreur type d'une moyenne passée.
- Mélanger deux estimations selon leur précision.
:::

:::definition id=def-attendu titre="Rendement attendu"
La moyenne des rendements possibles, pondérée par leurs probabilités. Ce n'est ni une promesse, ni une prévision de l'année prochaine.
:::

:::attention
Tous les nombres de ce chapitre sont fictifs.
:::

## Ce que promet une obligation {#S2}

Le **rendement à l'échéance** suppose que tous les paiements arrivent à l'heure. Si une part $q$ des emprunteurs fait défaut chaque année, avec une perte $\ell$ sur la mise, alors, à peu près :

$$\text{rendement attendu} \approx y - q\,\ell$$

Le calcul exact retire aussi le coupon non versé. L'écart est faible quand les défauts sont rares. Pour un État très sûr, $q$ est proche de zéro et le rendement à l'échéance suffit, si l'on garde le titre jusqu'au bout.

:::point id=P1 type=nombre reponse="3.8" unite=%
Rendement promis : 5 %. Défauts : 2 sur 100 par an. Perte en cas de défaut : 60 %. Rendement attendu, en % ?
:::

## Ce que rapporte une action {#S3}

:::propriete id=prop-gordon titre="Dividende plus croissance"
Si le prochain dividende vaut $D$, s'il grandit au taux constant $g$ et si le prix suit la même croissance, le rendement attendu d'une action achetée au prix $P$ vaut $\dfrac{D}{P} + g$.
:::

:::demonstration de=prop-gordon
Au bout d'un an, on a reçu $D$ et l'action vaut $P(1 + g)$. Le gain est donc $D + P(1 + g) - P = D + P g$. Divisé par la mise $P$, il donne $\dfrac{D}{P} + g$.
:::

La croissance retenue pour toujours doit rester proche de celle de l'économie. Et si le prix monte plus vite que les bénéfices, cette part de la hausse ne se répète pas sans fin.

:::point id=P2 type=nombre reponse="7.5" unite=%
Rendement du dividende : 3 %. Croissance : 4,5 % par an. Rendement attendu, en % ?
:::

## Ce que dit le passé {#S4}

:::propriete id=prop-erreur titre="Erreur type d'une moyenne"
Pour $T$ rendements annuels indépendants d'écart type $s$, la moyenne a pour erreur type $\dfrac{s}{\sqrt{T}}$.
:::

:::demonstration de=prop-erreur
La somme de $T$ années indépendantes a pour variance $T s^2$. La moyenne est cette somme divisée par $T$ : sa variance vaut $\dfrac{T s^2}{T^2} = \dfrac{s^2}{T}$. L'écart type est la racine, $\dfrac{s}{\sqrt{T}}$.
:::

:::exemple titre="Vingt-cinq années d'actions"
Moyenne 6 %, écart type 16 %, 25 années.

--- solution ---

Erreur type : $16 \div 5 = 3{,}2$ %. Fourchette à deux erreurs types : de $6 - 6{,}4 = -0{,}4$ % à $6 + 6{,}4 = 12{,}4$ %. Le doute est aussi grand que ce que l'on cherche à mesurer.
:::

Découper les années en jours n'aide pas à connaître la moyenne : seule la durée totale compte. En revanche, la volatilité s'estime bien mieux avec des données quotidiennes.

:::point id=P3 type=nombre reponse="3" unite=%
Écart type annuel : 18 %. Données : 36 années. Erreur type de la moyenne, en % ?
:::

## Mélanger les réponses {#S5}

:::methode titre="Mélanger deux estimations"
1. Écrire chaque estimation avec son erreur type.
2. Donner à chacune un poids proportionnel à l'inverse de cette erreur au carré.
3. Diviser par la somme des poids, puis faire la moyenne.
:::

Avec des erreurs indépendantes, ces poids donnent l'estimation mélangée la plus précise. L'erreur type d'une méthode comme « dividende plus croissance » ne se calcule pas : on la fixe par jugement, et on le dit. Quand deux actifs ont des estimations proches et un doute large, on les rapproche avant de donner les chiffres à un optimiseur.

:::point id=P4 type=nombre reponse="6" unite=%
Une estimation de 9 % pèse 25 %. Une autre, de 5 %, pèse 75 %. Estimation mélangée, en % ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Quel rendement attendez-vous des actions ? »"
Une question courante en gestion d'actifs.

--- solution ---

Je donne d'abord ma méthode : le rendement du dividende, plus une croissance proche de celle de l'économie. Je compare avec la moyenne passée, en rappelant son erreur type de plusieurs points. Je termine par un chiffre arrondi et une fourchette. Je précise ce qui me ferait changer d'avis : un prix bien plus haut, ou des bénéfices plus faibles.
:::

## Récapitulatif {#S7}

:::resume
- Obligation : la promesse, moins les défauts.
- Action : dividende plus croissance.
- Passé : une moyenne et son erreur type, écart type divisé par racine des années.
- Mélange : plus de poids à l'estimation la plus précise.
:::

:::references
- [openstax-finance] couvre : rendement à l'échéance, modèle de croissance du dividende ; en anglais.
- [bkm-investments] couvre : primes historiques et rendements attendus ; ouvrage non ouvert.
- [cfa-programme] couvre : place des hypothèses de rendement dans la gestion de portefeuille ; en anglais.
:::
