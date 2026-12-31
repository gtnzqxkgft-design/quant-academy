## Le moteur du bus {#S1}

:::presentation
Garder un moteur usé rapporte un peu, tout de suite. Le remplacer coûte, puis rapporte longtemps. Tu apprends à décrire ce genre de problème, à peser l'avenir, et à calculer la meilleure conduite, tour par tour. Les nombres du bus sont inventés.
:::

:::objectifs
- Décrire un problème par ses états, ses actions et ses gains.
- Ramener des gains futurs à aujourd'hui.
- Écrire l'équation de Bellman d'un petit problème.
- Faire deux tours d'itération sur la valeur à la main, et savoir quand s'arrêter.
:::

## États, actions, gains {#S2}

:::definition id=def-decision titre="Processus de décision markovien"
Il se décrit par des états, des actions, un gain $g(s, a)$ pour l'action $a$ dans l'état $s$, et la chance $P(s' \mid s, a)$ d'arriver ensuite dans l'état $s'$. « Markovien » veut dire que cette chance dépend de l'état présent et de l'action, et pas du reste du passé. Une **conduite** (ou politique) fixe une action pour chaque état.
:::

Le bus du chapitre a deux états et deux actions :

- **neuf** : il rapporte 10, puis s'use une fois sur deux ;
- **usé, on garde** : il rapporte 4, et reste usé ;
- **usé, on remplace** : on perd 2, et il est neuf le mois suivant.

Pour un moteur neuf, la seule action utile est de le garder.

:::attention
La propriété de Markov dépend de l'état que tu as choisi. Si la dernière révision change la chance de panne, le kilométrage seul ne suffit pas : ajoute la révision à l'état.
:::

:::point id=P1 type=nombre reponse="8.2"
Un moteur neuf rapporte 10 par mois, un usé 4. Il y a 30 % de chances que le tien soit usé le mois prochain ; sinon, il sera neuf. Combien rapportera-t-il en moyenne ce mois-là ?
:::

## Ce que pèse un gain futur {#S3}

:::definition id=def-actualisation titre="Facteur d'actualisation"
Un nombre $\gamma$ entre 0 et 1. Un gain reçu dans $n$ périodes est multiplié par $\gamma^n$. La suite de gains $g_0, g_1, g_2, \dots$ vaut aujourd'hui $g_0 + \gamma g_1 + \gamma^2 g_2 + \dots$
:::

:::propriete id=prop-constante titre="Un gain constant, sans fin"
Si $\gamma < 1$, un gain $g$ reçu à chaque période, dès aujourd'hui et sans fin, vaut $\frac{g}{1 - \gamma}$.
:::

:::demonstration de=prop-constante
Comme $\gamma < 1$, la somme est finie : appelons-la $V$. À partir de la deuxième période, la suite est la même, avec une période de retard : elle vaut $\gamma V$. Donc $V = g + \gamma V$, puis $(1 - \gamma)V = g$. Il reste à diviser par $1 - \gamma$, qui n'est pas nul.
:::

Dans son modèle, John Rust retient 0,9999 par mois. Cela donne le poids de $1/0{,}0001 = 10\,000$ mois pleins, plus de huit siècles. Ce nombre ne dit pas que quelqu'un prévoit si loin. Il dit que le mois prochain pèse presque autant que celui-ci.

:::point id=P2 type=nombre reponse="30"
Un gain de 6 chaque mois, sans fin, dès aujourd'hui. Le facteur vaut 0,8. Quelle est la valeur totale ?
:::

## L'équation de Bellman {#S4}

:::definition id=def-bellman titre="Équation de Bellman"
La valeur $V(s)$ d'un état est le total actualisé moyen que l'on obtient en décidant au mieux à partir de lui. Elle vérifie
$$V(s) = \max_a \left[ g(s, a) + \gamma \sum_{s'} P(s' \mid s, a)\, V(s') \right].$$
On prend une moyenne sur ce que l'on subit, et un maximum sur ce que l'on choisit.
:::

Pour le bus, avec $\gamma = 0{,}9$ :

$$V(\text{neuf}) = 10 + 0{,}9 \times \frac{V(\text{neuf}) + V(\text{usé})}{2}$$

$$V(\text{usé}) = \max\left(4 + 0{,}9\,V(\text{usé}),\ -2 + 0{,}9\,V(\text{neuf})\right)$$

:::exemple titre="Résoudre, si l'on devine la conduite"
Supposons qu'il faille remplacer dès que le moteur est usé. Quelles sont les deux valeurs ?

--- solution ---

$V(\text{usé}) = -2 + 0{,}9\,V(\text{neuf})$. On remplace dans la première équation : $V(\text{neuf}) = 10 + 0{,}45\,V(\text{neuf}) - 0{,}9 + 0{,}405\,V(\text{neuf})$. Donc $0{,}145\,V(\text{neuf}) = 9{,}1$, et $V(\text{neuf}) \approx 62{,}76$. Puis $V(\text{usé}) \approx 54{,}48$.

On vérifie l'hypothèse : garder un mois de plus donnerait $4 + 0{,}9 \times 54{,}48 \approx 53{,}03$. C'est moins que 54,48, donc remplacer est bien le meilleur choix.
:::

:::attention
Un modèle peut retrouver les choix d'une personne sans décrire sa façon de penser. Les travaux sur Zurcher disent que ses choix ne ressemblent pas à ceux d'un gérant sans avenir. Ils ne disent pas qu'il résolvait une équation.
:::

:::point id=P3 type=nombre reponse="53"
Une action rapporte 8 ce mois-ci, puis mène à coup sûr dans un état de valeur 50. Le facteur vaut 0,9. Que vaut cette action ?
:::

## L'itération sur la valeur {#S5}

:::methode titre="Itérer sur la valeur"
1. Mets zéro dans tous les états.
2. Dans chaque état, évalue chaque action avec les valeurs du tour d'avant.
3. Garde la plus grande.
4. Remplace toutes les anciennes valeurs. Note $D$, le plus grand changement de valeur pendant ce tour.
5. Calcule l'erreur possible $e = \frac{\gamma}{1 - \gamma} D$. Évalue les actions avec les nouvelles valeurs : si, dans chaque état, la meilleure devance les autres de plus de $2\gamma e$, arrête. Sinon, refais un tour.
:::

:::propriete id=prop-contraction titre="L'erreur fond à chaque tour"
Soit $E$ la plus grande erreur sur les valeurs, tous états confondus. Après un tour, elle ne dépasse pas $\gamma E$. Après $n$ tours, elle ne dépasse pas $\gamma^n E$.
:::

:::demonstration de=prop-contraction
Prenons une action. La moyenne des valeurs d'arrivée est fausse de $E$ au plus, car une moyenne d'erreurs ne dépasse pas la plus grande. Multipliée par $\gamma$, elle est fausse de $\gamma E$ au plus. Le gain est connu exactement : il n'ajoute rien.

Chaque action est donc évaluée à $\gamma E$ près. Le maximum aussi : si aucun nombre ne monte ni ne descend de plus de $\gamma E$, le plus grand non plus. Or les vraies valeurs vérifient l'équation de Bellman : un tour ne les change pas. L'écart avec elles est donc passé de $E$ à $\gamma E$ au plus. On recommence $n$ fois. Si $\gamma < 1$, l'erreur tend vers zéro.
:::

Cette erreur $E$ se mesure par rapport aux vraies valeurs, que l'on ne connaît pas. Le changement $D$ entre deux tours, lui, se lit dans le tableau. Il suffit à borner l'erreur.

:::propriete id=prop-arret titre="Une règle d'arrêt calculable"
On suppose $\gamma < 1$. Soit $D$ le plus grand changement de valeur pendant le dernier tour.

- L'erreur restante ne dépasse pas $e = \frac{\gamma}{1 - \gamma} D$.
- Si, dans un état, une action calculée avec ces valeurs devance toutes les autres de plus de $2\gamma e$, elle est vraiment la meilleure dans cet état.
:::

:::demonstration de=prop-arret
Notons $E_{\text{avant}}$ et $E_{\text{après}}$ la plus grande erreur avant et après le dernier tour. Aucune valeur n'a bougé de plus de $D$, donc $E_{\text{avant}} \le D + E_{\text{après}}$. L'erreur fond à chaque tour, donc
$$E_{\text{après}} \le \gamma E_{\text{avant}} \le \gamma \left( D + E_{\text{après}} \right).$$
On regroupe : $(1 - \gamma) E_{\text{après}} \le \gamma D$. On divise par $1 - \gamma$, qui est positif.

Avec des valeurs fausses de $e$ au plus, chaque action est évaluée à $\gamma e$ près. Au pire, la première est trop haute de $\gamma e$, et une autre trop basse de $\gamma e$ : leur écart est faux de $2\gamma e$ au plus. S'il dépasse ce nombre, l'ordre des deux actions ne peut pas s'inverser.
:::

:::python
```python
neuf, use = 0, 0
for t in range(1, 101):
    m = (neuf + use) / 2
    gard = 4 + 0.9 * use
    remp = -2 + 0.9 * neuf
    neuf = 10 + 0.9 * m
    use = max(gard, remp)
    if t in (1, 2, 3, 100):
        print(t, round(neuf, 2))
        print('  garder', round(gard, 2))
        print('  remplacer', round(remp, 2))
```
:::

Aux tours 1 et 2, garder l'emporte : 4 contre −2, puis 7,6 contre 7. Au tour 3, remplacer passe devant : 12,67 contre 10,84. Voir deux fois le même choix ne prouve donc pas qu'il est bon. Après 100 tours, on retrouve les valeurs calculées à la main.

:::exemple titre="Quand arrêter, pour le bus ?"
Le facteur vaut 0,9. Le choix du tour 3 est-il déjà sûr ? Sinon, quand le devient-il ?

--- solution ---

Au tour 2, l'état neuf passe de 10 à 16,3 et l'état usé de 4 à 7,6. Donc $D = 6{,}3$, et $e = \frac{0{,}9}{0{,}1} \times 6{,}3 = 56{,}7$. Il faudrait un écart de plus de $2 \times 0{,}9 \times 56{,}7 \approx 102$. Au tour 3, il vaut $12{,}67 - 10{,}84 = 1{,}83$. Rien n'est sûr.

On continue. Au tour 41, $D \approx 0{,}085$, donc $e \approx 0{,}77$, et il faut un écart de plus de 1,38 environ. Avec ces valeurs, remplacer devance garder de 1,45 environ : le choix est sûr, et on arrête. Un tour plus tôt, il fallait encore plus de 1,53.

Remplacer était en tête depuis le tour 3. Les tours suivants n'ont pas changé le choix : ils ont permis de le garantir.
:::

Ce programme applique la règle. Il affiche le tour où la comparaison devient sûre : le 42, qui utilise les valeurs du tour 41.

:::python
```python
f = 0.9
neuf, use = 0, 0
e = None                      # pas encore de tour, pas de borne
for t in range(1, 101):
    m = (neuf + use) / 2
    gard = 4 + f * use
    remp = -2 + f * neuf
    ecart = abs(remp - gard)
    if e is not None and ecart > 2 * f * e:
        print('sûr au tour', t)
        print('écart', round(ecart, 2))
        break
    neuf2 = 10 + f * m
    use2 = max(gard, remp)
    D = max(abs(neuf2 - neuf), abs(use2 - use))
    e = f * D / (1 - f)
    neuf, use = neuf2, use2
```
:::

La bonne conduite dépend aussi du facteur. Pour ce bus, garder est le meilleur choix quand $\gamma$ est plus petit que deux tiers, et remplacer quand il est plus grand.

:::attention
Si deux actions se valent exactement, leur écart tend vers zéro et la règle ne se déclenche pas. Fixe alors une précision : arrête quand $e$ est assez petit pour ton problème. Les deux actions sont presque aussi bonnes l'une que l'autre.
:::

:::attention
Bellman a raconté avoir choisi le nom « programmation dynamique » pour masquer l'aspect mathématique de son travail, en visant le ministre Wilson. Mais le terme était déjà imprimé en 1952, des mois avant l'arrivée de ce ministre. Un souvenir écrit bien après les faits se vérifie, lui aussi.
:::

:::point id=P4 type=nombre reponse="12"
Après le tour 1, l'état neuf vaut 8 (son gain du mois) et l'état usé 2. Un moteur neuf s'use une fois sur deux. Le facteur vaut 0,8. Que vaut l'état neuf après le tour 2 ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Quand faut-il changer nos machines ? »"
Une usine change ses machines dès qu'une panne arrive. Le directeur demande s'il existe une meilleure règle. Par quoi commences-tu ?

--- solution ---

Commence par décrire, avant tout calcul. L'état : l'âge de la machine, et peut-être la date de la dernière révision. Les actions : garder, réviser, remplacer. Les gains : la production du mois, moins les réparations. Il faut ensuite estimer la chance de panne pour chaque état, à partir du registre de l'usine.

Puis dis-le en deux phrases : « Je compare, pour chaque âge, le gain du mois plus la valeur de la machine que l'on aura le mois prochain. La règle obtenue dépend du facteur et des chances de panne, donc je vérifie qu'elle tient quand je les change un peu. »
:::

## Récapitulatif {#S7}

:::resume
- Un bon état contient ce qui, dans le passé, aide à prévoir la suite.
- Valeur d'une action : le gain du mois, plus la suite actualisée.
- Valeur d'un état : celle de sa meilleure action.
- Chaque tour multiplie l'erreur par $\gamma$, au plus.
- Erreur restante : au plus $\frac{\gamma}{1 - \gamma} D$.
- Le même choix deux tours de suite ne suffit pas.
:::

:::references
- [rust-1987] couvre : le modèle de remplacement des moteurs de bus, tiré des décisions de Harold Zurcher. En anglais.
- [queens-1467] couvre : la reprise des calculs de Rust, et la question d'une décision à courte vue. En anglais.
- [illinois-dynprog] couvre : la programmation dynamique, et l'origine discutée de son nom. En anglais.
:::
