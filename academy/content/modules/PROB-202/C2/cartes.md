## Quatre numéros de série {#S1}

:::mission ref=K01 kp=PROB-202.C2:biais retour=S7 titre="Des drones numérotés"
Une salle sans fenêtre. Sur la table, quatre morceaux de carlingue.
--- apres ---
Quatre numéros ont suffi pour dire « environ $74$, à une quinzaine près ». Pas une certitude : une bonne recette, dont on connaît le défaut et le tremblement.
:::

:::predire ref=K02 kp=PROB-202.C2:biais confiance=oui titre="Le plus grand numéro"
Une première recette, très tentante.
--- apres ---
Une erreur qui va toujours dans le même sens porte un nom : le **biais**.
:::

:::exemple ref=K03 kp=PROB-202.C2:biais pourquoi_apres=1 titre="Une deuxième recette"
Si les numéros sont bien mélangés, leur milieu nous renseigne sur la fin.
--- etape but="La moyenne observée" ---
On additionne, on divise.
--- etape but="Le nombre de drones" ---
On cherche le $N$ qui donnerait cette moyenne.
:::

## Viser juste {#S2}

:::estompe ref=K04 kp=PROB-202.C2:biais montrer=1 parties=b,c titre="Un monde à trois drones"
Assez petit pour tout écrire.
--- etape but="Les trois réponses" ---
$2 + 3 + 3 = 8$.
--- etape but="La réponse moyenne" ---
Trois cas, mêmes chances.
--- etape but="L'écart" ---
Réponse moyenne, moins vérité.
:::

:::carte ref=K05 kp=PROB-202.C2:biais lire=def-biais titre="Redresser la recette"
On connaît le défaut. On peut donc le corriger d'avance.
:::

:::carte ref=K06/1 kp=PROB-202.C2:biais titre="À toi : le maximum corrigé"
Plus on trouve de drones, plus la correction est petite.
:::

:::piege ref=K07 kp=PROB-202.C2:biais confiance=oui titre="Sans biais, donc juste ?"
--- apres ---
Le biais juge la recette, jamais une réponse isolée.
:::

:::recap refs=K06/2,P1 kp=PROB-202.C2:biais titre="Sans regarder"
:::

## Viser serré {#S3}

:::classer ref=K08 kp=PROB-202.C2:eqm figure=cibles titre="Trois archers"
Regarde deux choses : où est le groupe, et s'il est serré.
--- apres ---
Le biais et la variance sont deux défauts séparés. On peut avoir l'un sans l'autre.
:::

:::carte ref=K09/1 kp=PROB-202.C2:eqm lire=prop-eqm titre="Un seul nombre pour les deux"
On additionne les deux défauts, à une condition.
:::

:::predire ref=K10 kp=PROB-202.C2:eqm confiance=oui titre="Juste ou stable ?"
Il faut en choisir un.
--- apres ---
Aucune des deux qualités ne gagne toujours. On calcule.
:::

:::exemple ref=K11 kp=PROB-202.C2:eqm pourquoi_apres=2 titre="Deux capteurs pour une fusée"
Le capteur « sans biais » a l'air plus sérieux.
--- etape but="Capteur A" ---
Biais au carré, plus variance.
--- etape but="Capteur B" ---
Même calcul.
--- etape but="Le choix" ---
On compare.
:::

:::piege ref=K12 kp=PROB-202.C2:eqm confiance=oui titre="Mille pesées"
--- apres ---
Répéter guérit le tremblement, pas la mauvaise visée.
:::

:::recap refs=K09/2,P2 kp=PROB-202.C2:eqm titre="Sans regarder"
:::

## Pourquoi n moins un ? {#S4}

:::predire ref=K13 kp=PROB-202.C2:corrige confiance=oui titre="Une moyenne trop proche"
On n'a que cinq nombres, et leur propre moyenne.
--- apres ---
La moyenne est tirée vers ses données. Leurs écarts paraissent donc plus petits qu'ils ne sont.
:::

:::estompe ref=K14 kp=PROB-202.C2:corrige montrer=1 parties=b,c titre="La preuve en quatre cas"
Un jeu, deux parties, et toutes les possibilités écrites.
--- etape but="La somme moyenne" ---
$\frac{0 + 2 + 2 + 0}{4} = 1$.
--- etape but="Diviser par n" ---
On jouait $2$ parties.
--- etape but="Diviser par n moins un" ---
Et cette fois ?
:::

:::carte ref=K15/1 kp=PROB-202.C2:corrige lire=prop-corrigee titre="À toi : la variance corrigée"
Trois mesures, donc une division par deux.
:::

:::carte ref=K16 kp=PROB-202.C2:corrige titre="Un combat utile ?"
Beaucoup de données, cette fois.
:::

:::recap refs=K15/2,P3 kp=PROB-202.C2:corrige titre="Sans regarder"
:::

## Se tromper exprès {#S5}

:::predire ref=K17 kp=PROB-202.C2:retrecir confiance=oui titre="Trois sur trois"
Début de saison. Le public est déjà debout.
--- apres ---
Peu de données : on écoute aussi ce qu'on savait avant.
:::

:::manipuler ref=K18 kp=PROB-202.C2:retrecir modele=fonction famille=trinome a=8 b=-8 c=4 x=1 x_min=0 x_max=1 x_pas=0.1 nom_x="c" nom_y="erreur quadratique" sans=racines,delta,formule masquer=sommet titre="Et si l'on répondait un peu moins ?"
Pars de la mesure brute, à droite, et rétrécis-la.
:::

:::carte ref=K19/1 kp=PROB-202.C2:retrecir lire=def-retrecir titre="À toi : prévoir un fonds"
Trois belles années, et beaucoup de hasard dedans.
:::

:::carte ref=K20 kp=PROB-202.C2:retrecir titre="Le champion de l'an dernier"
Il était premier sur trois cents.
:::

:::recap refs=K19/2,P4 kp=PROB-202.C2:retrecir titre="Sans regarder"
:::

## Avec beaucoup de données {#S6}

:::classer ref=K21 kp=PROB-202.C2:convergence titre="Finir par trouver"
Imagine que les mesures arrivent par milliers.
--- apres ---
Sans biais : juste en moyenne, tout de suite. Convergent : juste, à la fin.
:::

:::piege ref=K22 kp=PROB-202.C2:convergence confiance=oui titre="« Il suffit d'attendre »"
--- apres ---
Avant de demander plus de données, demande si l'instrument est honnête.
:::

:::carte ref=K23 kp=PROB-202.C2:convergence titre="Deux défauts qui fondent"
Les deux dépendent de $n$, pas à la même vitesse.
:::

:::carte ref=K30/1 kp=PROB-202.C2:convergence lire=def-convergent titre="Jusqu'où descendre ?"
Une recette sans biais, et des mesures qui tremblent.
:::

## Comme un quant {#S7}

:::python kp=PROB-202.C2:eqm titre="Dix mille batailles"
```python
import random
random.seed(3)
N = 100                     # le vrai nombre de drones
A, B = [], []
for _ in range(10000):
    s = random.sample(range(1, N + 1), 4)
    A.append(2 * sum(s) / 4 - 1)       # deux fois la moyenne, moins un
    B.append(max(s) * 5 / 4 - 1)       # le maximum, corrigé
for nom, e in [("moyenne", A), ("maximum", B)]:
    centre = sum(e) / len(e)
    erreur = (sum((x - N) ** 2 for x in e) / len(e)) ** 0.5
    print(nom, ":", round(centre), "en moyenne, erreur", round(erreur))
```
```sortie
moyenne : 100 en moyenne, erreur 28
maximum : 100 en moyenne, erreur 20
```
--- apres ---
Remplace $4$ drones trouvés par $10$ (et $5 / 4$ par $11 / 10$) : l'écart entre les deux recettes se creuse.
:::

:::carte ref=K24 kp=PROB-202.C2:eqm figure=deux-recettes titre="Lire la sortie"
Ici, on connaît la vérité : on peut donc juger les deux recettes.
:::

:::exemple ref=K25 kp=PROB-202.C2:biais pourquoi_apres=1 titre="La réponse au général"
Retour dans la salle sans fenêtre, avec la meilleure des deux recettes.
--- etape but="L'estimation" ---
Quatre drones, donc $\frac{5}{4}$.
--- etape but="La phrase" ---
Un nombre, et son incertitude.
:::

:::pont ref=K26 kp=PROB-202.C2:eqm domaine=ia titre="L'élève qui récite"
Biais et variance expliquent aussi pourquoi une IA échoue.
:::

:::carte ref=K29 kp=PROB-202.C2:eqm titre="« Et l'écart-type ? »"
Un petit calcul à l'envers, comme on en pose souvent.
:::

:::carte ref=K27 kp=PROB-202.C2:corrige titre="« Pourquoi n moins un ? »"
La question classique. Beaucoup récitent, peu expliquent.
:::

:::carte ref=K28 kp=PROB-202.C2:eqm titre="Relis ce candidat"
Trois phrases, une seule erreur.
:::

:::recap refs=K30/2,K06/3 kp=PROB-202.C2:convergence titre="Sans regarder"
:::
