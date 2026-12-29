## Une fois sur cent {#S1}

:::mission ref=K01 kp=PROB-202.C5:multiples retour=S6 titre="Une stratégie trop belle"
Un écran, une courbe qui grimpe. Elle n'a pas l'air de mentir.
--- apres ---
Une fois sur cent est rare pour un essai, banal pour deux cents. Seules des données neuves, vues une seule fois, peuvent départager.
:::

:::predire ref=K02 kp=PROB-202.C5:pvaleur confiance=oui titre="Le goûteur de cola"
Un pari entre amis, un bandeau sur les yeux.
--- apres ---
Tu viens de raisonner comme un test : supposer le hasard, puis mesurer sa surprise.
:::

:::estompe ref=K03 kp=PROB-202.C5:pvaleur montrer=1 parties=b titre="Étonnant, ou banal ?"
Et s'il s'était trompé une fois ?
--- etape but="Cinq sur cinq" ---
$\frac{1}{32} \approx 3{,}1$ %.
--- etape but="Quatre ou plus" ---
Compte toutes les façons d'y arriver.
:::

## La p-valeur {#S2}

:::exemple ref=K04 kp=PROB-202.C5:pvaleur pourquoi_apres=2 titre="La machine à sachets"
Même raisonnement, avec des grammes.
--- etape but="L'erreur-type" ---
Pour $25$ sachets.
--- etape but="L'écart" ---
Compté en erreurs-types.
--- etape but="La surprise" ---
Les deux bouts de la cloche.
:::

:::carte ref=K05/1 kp=PROB-202.C5:pvaleur lire=def-pvaleur titre="À toi : un écart réduit"
Observé, moins attendu, en erreurs-types.
:::

:::piege ref=K06 kp=PROB-202.C5:pvaleur confiance=oui figure=deux-queues titre="La phrase interdite"
--- apres ---
La p-valeur part d'une supposition. Elle ne peut pas, en plus, la juger.
:::

:::classer ref=K07 kp=PROB-202.C5:pvaleur titre="Sous le seuil ?"
Le seuil est écrit d'avance sur un papier.
--- apres ---
Un seuil de $5$ % est une habitude, pas une loi de la nature.
:::

:::recap refs=K05/2,P1 kp=PROB-202.C5:pvaleur titre="Sans regarder"
:::

## Avec un écart-type estimé {#S3}

:::estompe ref=K08 kp=PROB-202.C5:student montrer=1 parties=b titre="Aurélis, le verdict"
Trois chapitres que ce fonds nous suit.
--- etape but="Le nombre t" ---
$\frac{5}{20/4} = 1$.
--- etape but="La décision" ---
On compare au seuil de Student.
:::

:::carte ref=K09/1 kp=PROB-202.C5:student lire=prop-t titre="À toi : un t"
La question est toujours : combien d'erreurs-types depuis zéro ?
:::

:::carte ref=K10 kp=PROB-202.C5:student titre="Le test et l'intervalle"
Tu as déjà l'intervalle. As-tu besoin d'un autre calcul ?
:::

:::carte ref=K11/1 kp=PROB-202.C5:student titre="À toi : un Sharpe et du temps"
Les gérants parlent en ratio de Sharpe. Traduis.
:::

:::recap refs=K09/2,K11/2,P2 kp=PROB-202.C5:student titre="Sans regarder"
:::

## Deux façons de se tromper {#S4}

:::classer ref=K12 kp=PROB-202.C5:erreurs titre="L'alarme du radar"
Deux questions : y avait-il un danger ? L'alarme a-t-elle sonné ?
--- apres ---
Les deux erreurs n'ont presque jamais le même prix.
:::

:::predire ref=K13 kp=PROB-202.C5:erreurs confiance=oui titre="Un colonel fatigué"
Trois alertes pour rien, cette semaine.
--- apres ---
Un seuil est un curseur entre deux erreurs, pas un bouton « mieux ».
:::

:::exemple ref=K14 kp=PROB-202.C5:erreurs pourquoi_apres=1 titre="Voir ce qui existe"
Le seul moyen de gagner des deux côtés.
--- etape but="La nouvelle erreur-type" ---
$100$ sachets au lieu de $25$.
--- etape but="L'écart, vu de plus près" ---
Les mêmes $4$ g, mieux mesurés.
:::

:::carte ref=K31/1 kp=PROB-202.C5:erreurs lire=def-erreurs titre="À toi : combien de mesures ?"
On décide de la taille de l'essai avant de le lancer.
:::

:::piege ref=K15 kp=PROB-202.C5:erreurs confiance=oui titre="Huit patients"
--- apres ---
« Pas de preuve d'un effet » n'est pas « preuve qu'il n'y a pas d'effet ».
:::

## Cent essais {#S5}

:::estompe ref=K16 kp=PROB-202.C5:multiples montrer=1 parties=b titre="Vingt stratégies nulles"
Aucune n'a de talent. On les teste toutes.
--- etape but="En moyenne" ---
$20 \times 0{,}05 = 1$.
--- etape but="Au moins une" ---
Pars du cas contraire : aucune.
:::

:::carte ref=K17/1 kp=PROB-202.C5:multiples titre="À toi : les fausses découvertes"
Un seuil, un nombre d'essais.
:::

:::manipuler ref=K18 kp=PROB-202.C5:multiples modele=fonction famille=affine m=0.05 p=0 x=0 x_min=0 x_max=200 x_pas=10 niveau=3 nom_x="essais inutiles" nom_y="fausses découvertes" sans=formule masquer=antecedent titre="Fabriquer des découvertes"
Ajoute des essais, et regarde monter les « succès ».
:::

:::carte ref=K19/1 kp=PROB-202.C5:multiples lire=prop-bonferroni titre="À toi : un seuil partagé"
Le même gâteau de $5$ %, pour tous les essais.
:::

:::piege ref=K20 kp=PROB-202.C5:multiples confiance=oui figure=cent-etudes titre="Le tiroir"
--- apres ---
Demande toujours ce qu'il y a dans le tiroir.
:::

:::recap refs=K17/2,K19/2,P3,P4 kp=PROB-202.C5:multiples titre="Sans regarder"
:::

## Comme un quant {#S6}

:::python kp=PROB-202.C5:multiples titre="Deux cents singes"
```python
import random
random.seed(11)
resultats = []
for _ in range(200):                    # 200 stratégies tirées au sort
    x = [random.gauss(0, 1) for _ in range(250)]     # un an, aucun talent
    m = sum(x) / 250
    s = (sum((v - m) ** 2 for v in x) / 249) ** 0.5
    resultats.append(m / (s / 250 ** 0.5))           # le t de chacune
print("t au-dessus de 1,96 :", sum(t > 1.96 for t in resultats))
print("t en dessous de -1,96 :", sum(t < -1.96 for t in resultats))
print("la meilleure :", round(max(resultats), 2))
```
```sortie
t au-dessus de 1,96 : 2
t en dessous de -1,96 : 6
la meilleure : 2.46
```
--- apres ---
Passe à $2\,000$ stratégies : le $t$ de la meilleure grimpe encore, sans qu'aucune ait gagné le moindre talent.
:::

:::predire ref=K23 kp=PROB-202.C5:multiples confiance=oui titre="Ne montrer que la meilleure"
Le même écran, avec un seul résultat dessus.
--- apres ---
Un résultat seul ne dit jamais combien d'autres l'accompagnaient.
:::

:::piege ref=K30 kp=PROB-202.C5:multiples confiance=oui titre="S'arrêter au bon moment"
--- apres ---
La date de fin se choisit comme le seuil : avant de commencer.
:::

:::exemple ref=K22 kp=PROB-202.C5:importance pourquoi_apres=1 titre="Solide, mais utile ?"
Un $t$ de $3$, c'est rare. Continue à compter.
--- etape but="Après les frais" ---
Gain, moins coût.
--- etape but="La décision" ---
Ce que devient ton argent.
:::

:::carte ref=K32/1 kp=PROB-202.C5:importance titre="À toi : après les frais"
Une petite différence, répétée souvent.
:::

:::carte ref=K21 kp=PROB-202.C5:importance titre="Le bouton vert"
Dix millions de visiteurs : presque tout devient visible.
:::

:::carte ref=K25 kp=PROB-202.C5:multiples titre="Ta réponse à la quant"
Elle ne ment pas. Elle a juste oublié de compter ses essais.
:::

:::pont ref=K24 kp=PROB-202.C5:multiples domaine=physique titre="Cinq erreurs-types"
Les physiciens ont le même problème, en plus grand.
:::

:::carte ref=K26 kp=PROB-202.C5:pvaleur titre="« Comment testez-vous une idée ? »"
Quatre gestes. L'ordre fait toute la différence.
:::

:::carte ref=K28 kp=PROB-202.C5:student titre="« Au bout de combien d'années ? »"
Le jury regarde si tu penses à la racine.
:::

:::carte ref=K29 kp=PROB-202.C5:erreurs titre="« Je retire deux mauvais jours »"
Une question d'honnêteté, posée comme une question de calcul.
:::

:::carte ref=K27 kp=PROB-202.C5:erreurs titre="Relis ce candidat"
Trois phrases, une seule erreur.
:::

:::recap refs=K32/2,K31/2,K05/3 kp=PROB-202.C5:importance titre="Sans regarder"
:::
