## Le moteur du bus {#S1}

:::mission ref=K01 kp=IA-405.C2:iterer retour=S5 titre="Garder ou remplacer ?"
Le mécanicien attend ta réponse, clé en main.
--- apres ---
**Une décision se juge avec ce qu'elle ouvre.** Remplacer perd ce mois-ci et gagne ensuite. Le calcul tour par tour le montre : garder semble meilleur aux tours 1 et 2, puis remplacer passe devant au tour 3.
:::

:::predire ref=K02 kp=IA-405.C2:decrire titre="Une seule question"
Le dossier du bus fait trois cents pages.
--- apres ---
**L'état résume ce qui compte pour la suite.** À Madison, aux États-Unis, Harold Zurcher dirigeait l'entretien des bus. L'économiste John Rust a fait de ses choix un modèle, en 1987 : l'état y est le kilométrage du moteur.
:::

## États, actions, gains {#S2}

:::exemple ref=K03/3 kp=IA-405.C2:decrire pourquoi_apres=1 titre="Encore neuf dans deux mois ?"
Chaque mois, une chance de 0,1 de s'user.
--- etape but="Un mois" ---
Il reste neuf avec une chance de $1 - 0{,}1 = 0{,}9$.
--- etape but="Deux mois" ---
$0{,}9 \times 0{,}9 = 0{,}81$. On peut multiplier car, une fois le moteur neuf, son passé ne change plus rien.
:::

:::classer ref=K05 kp=IA-405.C2:decrire titre="Le bureau de Zurcher"
Trois éléments posés sur la table.
:::

:::carte ref=K07 kp=IA-405.C2:decrire titre="Un mois, dans l'ordre"
Le même film repasse chaque mois.
:::

:::carte ref=K04 kp=IA-405.C2:decrire lire=def-decision titre="Deux bus, un même compteur"
L'un sort de révision, l'autre l'attend depuis un an.
:::

:::carte ref=K06 kp=IA-405.C2:decrire titre="La recette, sans remplacer"
Laisse-le vieillir, et compte.
:::

:::piege ref=K08 kp=IA-405.C2:decrire confiance=oui titre="« Mettons tout dedans »"
La base de données est immense, et gratuite.
--- apres ---
Combien d'histoires possibles ? **Avec deux situations par mois, 30 mois donnent $2^{30}$ histoires, soit environ un milliard.** L'usure d'aujourd'hui, elle, tient en deux cas.
:::

:::recap refs=P1,K03/1 kp=IA-405.C2:decrire titre="Décrire"
:::

## Ce que pèse un gain futur {#S3}

:::predire ref=K09 kp=IA-405.C2:actualiser titre="Dans un an"
Deux enveloppes, le même montant, deux dates.
--- apres ---
**Le facteur d'actualisation**, noté $\gamma$ (« gamma »), est le poids d'un gain reçu dans une période. À 0, on ne voit que le présent. Près de 1, l'avenir compte presque autant.
:::

:::exemple ref=K10/3 kp=IA-405.C2:actualiser pourquoi_apres=1 titre="Trois gains, trois dates"
2 maintenant, 10 dans un mois, 100 dans deux mois. Facteur 0,8.
--- etape but="Le poids de chacun" ---
2 reste 2. Puis $0{,}8 \times 10 = 8$, et $0{,}8 \times 0{,}8 \times 100 = 64$.
--- etape but="Le total" ---
$2 + 8 + 64 = 74$. Chaque gain est ramené à aujourd'hui avant l'addition.
:::

:::manipuler ref=K11 kp=IA-405.C2:actualiser modele=fonction famille=exponentielle u0=1000 taux=-0.2 x=0 x_min=0 x_max=12 x_pas=1 y_min=0 y_max=1000 niveau=512 nom_x="mois d'attente" nom_y="poids aujourd'hui" sans=formule masquer=antecedent titre="Le poids qui fond"
Avance mois par mois. Quand la courbe atteint-elle la ligne ?
--- apres ---
**Le poids fond vite, puis lentement.** Il n'atteint pas zéro : un gain très lointain garde un poids, minuscule.
:::

:::carte ref=K12 kp=IA-405.C2:actualiser titre="Compter à l'envers"
Le dernier gain d'abord.
:::

:::estompe ref=K13 kp=IA-405.C2:actualiser montrer=0 titre="Une suite sans fin"
**L'idée** : la suite se ressemble à elle-même.
--- etape but="La suite" ---
Décale tout d'un mois.
--- etape but="Regrouper" ---
Les V d'un côté, le 4 de l'autre.
--- etape but="Résoudre" ---
Une seule division.
:::

:::piege ref=K14 kp=IA-405.C2:actualiser confiance=oui titre="0,9999, vraiment ?"
Quatre décimales, faciles à survoler.
--- apres ---
Zurcher pensait-il à dans huit siècles ? **Le modèle dit seulement que ce mois-ci et le prochain pèsent presque autant.** Regarde toujours la période d'un facteur : 0,9999 par mois et 0,9999 par an ne disent pas la même chose.
:::

:::recap refs=P2,K10/1 kp=IA-405.C2:actualiser titre="Actualiser"
:::

## L'équation de Bellman {#S4}

:::predire ref=K15 kp=IA-405.C2:bellman titre="Si l'on connaissait demain"
Quelqu'un te tend une feuille : un état par ligne, une valeur en face.
--- apres ---
**La valeur d'un état** est le total actualisé que l'on peut en attendre, en décidant bien. Elle résume tout l'avenir en un nombre : une longue suite de décisions devient une seule décision, répétée.
:::

:::exemple ref=K16/3 kp=IA-405.C2:bellman pourquoi_apres=1 titre="Ce que vaut une action"
Gain 6. Puis 40 avec une chance de 0,7, sinon 20. Facteur 0,8.
--- etape but="La moyenne d'arrivée" ---
$0{,}7 \times 40 + 0{,}3 \times 20 = 34$.
--- etape but="La valeur de l'action" ---
$6 + 0{,}8 \times 34 = 33{,}2$. Le gain est immédiat, la moyenne attend un mois.
:::

:::estompe ref=K17 kp=IA-405.C2:bellman montrer=0 titre="Garder contre remplacer"
**L'idée** : évaluer chaque action, puis choisir.
--- etape but="Garder" ---
Un gain, puis un moteur usé.
--- etape but="Remplacer" ---
Un coût, puis un moteur neuf.
--- etape but="L'état" ---
Que vaut-il si tu décides bien ?
:::

:::carte ref=K20 kp=IA-405.C2:bellman lire=def-bellman titre="Moyenne ici, maximum là"
Deux opérations dans la même ligne.
:::

:::carte ref=K19 kp=IA-405.C2:bellman titre="Une action, en code"
Chaque arrivée possible apporte sa part.
:::

:::piege ref=K18 kp=IA-405.C2:bellman confiance=oui titre="« Dans sa tête »"
La phrase vient d'un exposé, dit très sûrement.
--- apres ---
Que sait-on vraiment ? **Une reprise des calculs de Rust confirme que Zurcher ne semble pas décider à courte vue.** Elle parle de ses choix, pas de ses pensées.
:::

:::recap refs=P3,K16/1 kp=IA-405.C2:bellman titre="Bellman"
:::

## L'itération sur la valeur {#S5}

:::exemple ref=K21/3 kp=IA-405.C2:iterer pourquoi_apres=1 titre="Un tour de plus"
Après le tour 1 : neuf 30, usé 10. Usure 0,1. Facteur 0,5.
--- etape but="La moyenne du tour 1" ---
$0{,}9 \times 30 + 0{,}1 \times 10 = 28$.
--- etape but="Le tour 2" ---
$30 + 0{,}5 \times 28 = 44$. Au tour 1, on voyait un mois. Au tour 2, on en voit deux.
:::

:::estompe ref=K22 kp=IA-405.C2:iterer montrer=0 titre="Le bus, à la main"
**L'idée** : les valeurs d'un tour servent au suivant.
--- etape but="Neuf, tour 2" ---
La moyenne de 10 et 4, puis le facteur.
--- etape but="Usé, tour 2" ---
Deux actions à comparer.
--- etape but="Usé, tour 3" ---
Reprends tes deux résultats.
:::

:::carte ref=K26 kp=IA-405.C2:iterer titre="La recette complète"
Elle marche pour deux états comme pour mille.
:::

:::carte ref=K24 kp=IA-405.C2:iterer titre="Le bus, en code"
Neuf lignes remplacent la feuille de calcul.
:::

:::estompe ref=K25 kp=IA-405.C2:iterer montrer=0 titre="Pourquoi cela converge"
**L'idée** : suivre l'erreur à travers un tour.
--- etape but="La moyenne" ---
Peut-elle aggraver la pire erreur ?
--- etape but="Le facteur" ---
Il agit aussi sur l'erreur.
--- etape but="Le maximum" ---
Décale les deux nombres, et regarde.
--- etape but="Encore un tour" ---
La même règle.
:::

:::piege ref=K23 kp=IA-405.C2:iterer confiance=oui titre="Quand s'arrêter ?"
Il est tard, et remplacer vient de passer devant.
--- apres ---
Et « deux fois le même choix » ? **Cette règle échoue ici** : garder menait aux tours 1 et 2. La règle sûre : l'écart entre les actions dépasse $2\gamma$ fois l'erreur possible. Pour le bus, il faut les valeurs du tour 41. Le choix était bon dès le tour 3, mais on ne pouvait pas encore le garantir.
:::

:::recap refs=P4,K21/1 kp=IA-405.C2:iterer titre="Itérer"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-405.C2:decrire titre="« Markov ? »"
Elle pose son stylo et attend.
--- apres ---
Donne un exemple où cela casse : **« Le kilométrage seul, si la révision compte aussi. »** Puis la réparation : ajouter la révision à l'état.
:::

:::predire ref=K28 kp=IA-405.C2:actualiser titre="« Pourquoi pas 1 ? »"
Il a écrit un grand 1 au tableau.
--- apres ---
Ajoute la nuance : **avec une fin certaine, un facteur de 1 convient.** Vingt mois de gains font un total fini.
:::

:::carte ref=K29 kp=IA-405.C2:bellman titre="« Sans formule »"
Le tableau vient d'être effacé.
:::

:::carte ref=K30 kp=IA-405.C2:iterer titre="« Dix capteurs »"
Une vraie machine, cette fois.
:::

:::recap refs=K10/2,K21/2 kp=IA-405.C2:iterer titre="Avant de partir"
:::
