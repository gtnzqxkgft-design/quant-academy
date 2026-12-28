## Sept sur dix {#S1}

:::mission ref=K01 kp=PROB-202.C3:vraisemblance retour=S6 titre="La question de l'assureur"
Dix lancements, trois explosions. Le onzième vol emporte un satellite, et il faut l'assurer.
--- apres ---
La valeur la plus vraisemblable est $0{,}7$ : celle qui rend ces dix vols les moins étonnants. Et la courbe autour dit combien d'autres valeurs restent possibles.
:::

:::predire ref=K02 kp=PROB-202.C3:vraisemblance confiance=oui titre="La moins étonnante"
Trois ingénieurs, trois avis.
--- apres ---
Faisons ce choix avec un calcul, sur un cas plus petit.
:::

:::exemple ref=K03 kp=PROB-202.C3:vraisemblance pourquoi_apres=2 titre="Quelle pièce as-tu en main ?"
Tu ne vois pas la pièce. Tu ne vois que ses résultats.
--- etape but="Si elle est honnête" ---
Trois lancers indépendants : on multiplie.
--- etape but="Si elle est truquée" ---
Le même calcul, avec l'autre probabilité.
--- etape but="Le choix" ---
La plus grande des deux.
:::

## La vraisemblance {#S2}

:::estompe ref=K04 kp=PROB-202.C3:vraisemblance montrer=1 parties=b,c titre="Trois valeurs à l'essai"
Cette fois, $p$ peut prendre toutes les valeurs. On en essaie trois.
--- etape but="p = 0,5" ---
$0{,}5^3 \times 0{,}5 = 0{,}0625$.
--- etape but="p = 0,8" ---
Trois réussites, puis un échec.
--- etape but="p = 0,9" ---
Même calcul.
:::

:::carte ref=K05/1 kp=PROB-202.C3:vraisemblance lire=def-vraisemblance titre="À toi : une vraisemblance"
Une réussite et un échec ne comptent pas pareil.
:::

:::piege ref=K06 kp=PROB-202.C3:vraisemblance confiance=oui titre="Dix pour cent de chances ?"
--- apres ---
Les données sont connues, le paramètre non. La vraisemblance fait varier le paramètre et regarde les données.
:::

:::predire ref=K07 kp=PROB-202.C3:vraisemblance confiance=oui titre="Deux mille vols"
On multiplie, encore et encore.
--- apres ---
Un produit de mille termes devient une somme de mille termes. Tout s'allège.
:::

:::recap refs=K05/2,P1 kp=PROB-202.C3:vraisemblance titre="Sans regarder"
:::

## Le sommet {#S3}

:::exemple ref=K08 kp=PROB-202.C3:proportion pourquoi_apres=2 titre="Monter jusqu'en haut"
Plus besoin d'essayer des valeurs une par une : la dérivée montre la montée.
--- etape but="Au milieu" ---
$\frac{3}{0{,}5} - \frac{1}{0{,}5}$.
--- etape but="Le sens" ---
Le signe de la dérivée.
--- etape but="Le sommet" ---
Là où elle s'annule.
:::

:::carte ref=K09/1 kp=PROB-202.C3:proportion lire=prop-proportion titre="À toi : la plus vraisemblable"
Cette fois, sans refaire toute la dérivée.
:::

:::piege ref=K10 kp=PROB-202.C3:proportion confiance=oui titre="Trois vols sur trois"
--- apres ---
Le maximum de vraisemblance croit tout ce qu'il voit. À toi de savoir s'il a assez vu.
:::

:::recap refs=K09/2,P2 kp=PROB-202.C3:proportion titre="Sans regarder"
:::

## Des durées, des cloches {#S4}

:::predire ref=K11 kp=PROB-202.C3:duree confiance=oui titre="Trois pompes"
Une station spatiale en a besoin d'une quatrième.
--- apres ---
Une panne arrive au hasard, à un certain rythme. C'est ce rythme que l'on cherche.
:::

:::estompe ref=K13 kp=PROB-202.C3:duree montrer=1 parties=b,c titre="Le rythme des pannes"
La même recette : logarithme, dérivée, zéro.
--- etape but="La durée totale" ---
$2 + 3 + 7 = 12$ ans.
--- etape but="Le rythme" ---
La dérivée s'annule.
--- etape but="La durée moyenne" ---
L'inverse du rythme.
:::

:::carte ref=K14/1 kp=PROB-202.C3:duree lire=prop-duree titre="À toi : un rythme"
Combien de pannes, en combien d'années ?
:::

:::piege ref=K15 kp=PROB-202.C3:duree confiance=oui titre="Celles qui brillent encore"
--- apres ---
Les données absentes ne sont jamais absentes par hasard.
:::

:::carte ref=K12 kp=PROB-202.C3:cloche figure=deux-cloches-points titre="Trois points, deux cloches"
La même question, avec des mesures.
:::

:::manipuler ref=K16 kp=PROB-202.C3:cloche modele=fonction famille=trinome a=4 b=-40 c=130 x=2 x_min=0 x_max=10 x_pas=0.5 nom_x="μ" nom_y="somme des carrés" sans=racines,delta,formule masquer=sommet titre="Le centre de la cloche"
Déplace le centre, et cherche la cloche qui colle le mieux.
:::

:::carte ref=K17 kp=PROB-202.C3:cloche lire=prop-cloche titre="Une vieille connaissance"
Tu as déjà fait ce calcul, dans un autre module.
:::

:::carte ref=K18 kp=PROB-202.C3:cloche titre="Et la largeur ?"
Le centre est trouvé. Reste la variance.
:::

:::carte ref=K31/1 kp=PROB-202.C3:cloche titre="À toi : la variance"
La plus vraisemblable, pas la corrigée.
:::

:::classer ref=K19 kp=PROB-202.C3:duree titre="Trois modèles"
Demande-toi d'abord ce que l'on a mesuré.
--- apres ---
Tu n'as rien à apprendre par cœur : compter ou faire une moyenne suffit, une fois le modèle choisi.
:::

:::recap refs=K14/2,P3 kp=PROB-202.C3:duree titre="Sans regarder"
:::

## Une recette plus rapide {#S5}

:::estompe ref=K20 kp=PROB-202.C3:moments montrer=1 parties=b,c titre="À l'arrêt de bus"
Pas de dérivée ici : juste une égalité.
--- etape but="La moyenne observée" ---
$\frac{1 + 2 + 9}{3} = 4$.
--- etape but="La moyenne du modèle" ---
On les rend égales.
--- etape but="Un coup d'œil" ---
On confronte la réponse aux données.
:::

:::carte ref=K32/1 kp=PROB-202.C3:moments lire=def-moments titre="À toi : un autre bus"
Une moyenne, une égalité.
:::

:::carte ref=K21 kp=PROB-202.C3:moments titre="Le même bus, autrement"
La vraisemblance, elle, regarde chaque attente.
:::

:::piege ref=K22 kp=PROB-202.C3:cloche confiance=oui titre="Le meilleur modèle ?"
--- apres ---
Avant d'ajuster un modèle, regarde un dessin des données.
:::

:::recap refs=K32/2,P4 kp=PROB-202.C3:moments titre="Sans regarder"
:::

## Comme un quant {#S6}

:::python kp=PROB-202.C3:proportion titre="Cent vols, quatre-vingt-dix-neuf essais"
```python
from math import log, exp

reussis, rates = 70, 30

def score(p):               # le logarithme de la vraisemblance
    return reussis * log(p) + rates * log(1 - p)

essais = [i / 100 for i in range(1, 100)]
meilleur = max(essais, key=score)
print("la plus vraisemblable :", meilleur)
for p in (0.5, 0.6, 0.7, 0.8):
    print(p, "->", round(exp(score(p) - score(meilleur)), 3))
```
```sortie
la plus vraisemblable : 0.7
0.5 -> 0.0
0.6 -> 0.115
0.7 -> 1.0
0.8 -> 0.06
```
--- apres ---
Remplace $70$ et $30$ par $7$ et $3$ : la meilleure valeur ne change pas, mais les autres remontent.
:::

:::carte ref=K23 kp=PROB-202.C3:vraisemblance titre="Lire la sortie"
Chaque nombre compare une hypothèse à la meilleure.
:::

:::carte ref=K24 kp=PROB-202.C3:vraisemblance figure=deux-sommets titre="Dix vols ou cent"
Même taux de réussite, deux courbes bien différentes.
:::

:::exemple ref=K25 kp=PROB-202.C3:proportion pourquoi_apres=1 titre="Ta réponse à l'assureur"
Dix vols, une valeur, et une phrase honnête.
--- etape but="La valeur" ---
Réussites, divisées par vols.
--- etape but="La phrase" ---
Ce que dix vols ne permettent pas d'écarter.
:::

:::pont ref=K26 kp=PROB-202.C3:vraisemblance domaine=ia titre="Le mot suivant"
Comment une IA apprend-elle à écrire ?
:::

:::carte ref=K27 kp=PROB-202.C3:vraisemblance titre="« Comment faites-vous ? »"
Quatre étapes, dans l'ordre.
:::

:::carte ref=K28 kp=PROB-202.C3:proportion titre="« Et deux fois de suite ? »"
Une petite question, juste après la grande.
:::

:::carte ref=K29 kp=PROB-202.C3:duree titre="« Des ordres au hasard »"
Un nouveau modèle, la même recette.
:::

:::carte ref=K30 kp=PROB-202.C3:vraisemblance titre="Relis ce candidat"
Trois phrases, une seule erreur.
:::

:::recap refs=K31/2,K05/3 kp=PROB-202.C3:cloche titre="Sans regarder"
:::
