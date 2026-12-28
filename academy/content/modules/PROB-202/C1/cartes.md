## Douze bons mois {#S1}

:::mission ref=K01 kp=PROB-202.C1:hasard retour=S7 titre="La preuve du gérant"
Bureau vitré, café, graphique qui monte. Le gérant d'Aurélis te regarde.
--- apres ---
Tu sais maintenant répondre sans l'accuser et sans le croire : combien de hasard y a-t-il dans cette moyenne ? Avec douze mois, il y en a trop pour conclure.
:::

:::predire ref=K02 kp=PROB-202.C1:erreur_type confiance=oui titre="Les douze mois qui n'ont pas eu lieu"
On rejoue la même année, avec un autre hasard.
--- apres ---
Une moyenne calculée a elle aussi une moyenne, un écart-type, une courbe.
:::

:::carte ref=K03 kp=PROB-202.C1:erreur_type titre="Deux fonds, une moyenne"
Regarde ce qu'il y a derrière le même chiffre.
:::

## Ce qu'on voit, ce qu'on cherche {#S2}

:::classer ref=K04 kp=PROB-202.C1:echantillon titre="Cinquante batteries"
Tester une batterie la détruit : on ne peut pas toutes les essayer.
--- apres ---
Population, échantillon, estimation : ce qu'on cherche, ce qu'on voit, ce qu'on calcule.
:::

:::piege ref=K05 kp=PROB-202.C1:echantillon confiance=oui titre="Quarante fonds gagnants"
--- apres ---
On l'appelle le **biais des survivants**. Il se cache dans presque toutes les publicités de placement.
:::

:::carte ref=K06 kp=PROB-202.C1:echantillon lire=def-echantillon titre="Le marathon"
Beaucoup de réponses, et toutes du même genre de personnes.
:::

## L'erreur-type {#S3}

:::exemple ref=K07 kp=PROB-202.C1:erreur_type pourquoi_apres=1 titre="Seize mois d'Aurélis"
Tu connais déjà la formule : l'écart-type d'une moyenne est divisé par $\sqrt{n}$.
--- etape but="La racine" ---
On compte les mois.
--- etape but="L'erreur-type" ---
Écart-type d'un mois, divisé par cette racine.
:::

:::piege ref=K08 kp=PROB-202.C1:erreur_type confiance=oui figure=deux-cloches titre="Deux écarts, deux sens"
--- apres ---
Avant de lire un « plus ou moins », demande : plus ou moins **quoi** ?
:::

:::carte ref=K09/1 kp=PROB-202.C1:erreur_type lire=prop-erreur titre="À toi : l'erreur-type"
Un écart-type, une racine.
:::

:::predire ref=K10 kp=PROB-202.C1:erreur_type confiance=oui titre="Deux fois plus précis"
Combien de mois en plus ?
--- apres ---
C'est le prix du hasard : chaque chiffre de précision coûte cent fois plus de données.
:::

:::carte ref=K11/1 kp=PROB-202.C1:erreur_type titre="À toi : combien de mesures ?"
On connaît la précision voulue, on cherche $n$.
:::

:::recap refs=K09/2,P1 kp=PROB-202.C1:erreur_type titre="Sans regarder"
:::

## Talent ou hasard ? {#S4}

:::estompe ref=K12 kp=PROB-202.C1:hasard montrer=1 parties=b,c figure=queue-du-hasard titre="Et s'il n'avait aucun talent ?"
On suppose le pire, et l'on regarde si le résultat est étonnant.
--- etape but="L'erreur-type" ---
$\frac{4}{\sqrt{16}} = 1$ %.
--- etape but="La distance à zéro" ---
On compte en erreurs-types.
--- etape but="La part du hasard" ---
C'est la zone grise.
:::

:::carte ref=K13 kp=PROB-202.C1:hasard titre="Deux cents gérants"
Un seul gérant est venu te voir. Pourquoi lui ?
:::

:::carte ref=K14/1 kp=PROB-202.C1:hasard titre="À toi : la distance à zéro"
Un même calcul, pour tous les résultats du monde.
:::

:::piege ref=K15 kp=PROB-202.C1:hasard confiance=oui titre="« Donc 84 % de talent »"
--- apres ---
C'est l'erreur la plus répandue de toute la statistique, même dans des articles sérieux.
:::

:::carte ref=K30 kp=PROB-202.C1:hasard titre="Et après cinq ans ?"
Le gérant revient, avec plus de mois.
:::

:::recap refs=K14/2,P2 kp=PROB-202.C1:hasard titre="Sans regarder"
:::

## Compter des oui et des non {#S5}

:::manipuler ref=K16 kp=PROB-202.C1:proportion modele=frequence famille=piece p=0.42 graine=11 n=0 n_min=0 n_max=1000 n_pas=50 nom_a="gagnantes" nom_b="perdantes" experience="opérations du robot" masquer=probabilite titre="Un robot de bourse"
Gagne-t-il plus d'une fois sur deux ?
:::

:::exemple ref=K17 kp=PROB-202.C1:proportion pourquoi_apres=1 titre="Des zéros et des uns"
Une proportion n'est qu'une moyenne déguisée.
--- etape but="Une seule opération" ---
$\sqrt{p(1-p)}$.
--- etape but="Cent opérations" ---
On divise par la racine de $100$.
:::

:::carte ref=K18/1 kp=PROB-202.C1:proportion lire=prop-proportion titre="À toi : une proportion"
Produit, division, racine.
:::

:::predire ref=K19 kp=PROB-202.C1:proportion confiance=oui titre="La ville et le pays"
Mille personnes, tirées au sort à chaque fois.
--- apres ---
Voilà comment mille réponses peuvent parler pour des millions de gens, si le tirage est honnête.
:::

:::recap refs=K18/2,P3 kp=PROB-202.C1:proportion titre="Sans regarder"
:::

## Beaucoup de données, peu d'informations {#S6}

:::predire ref=K20 kp=PROB-202.C1:dependance confiance=oui titre="Douze gagnants d'un coup"
Même jour, mêmes actions.
--- apres ---
Avant de compter les données, compte les **informations différentes**.
:::

:::estompe ref=K21 kp=PROB-202.C1:dependance montrer=1 parties=b titre="Regarder tous les jours"
Deux cent cinquante-six données au lieu d'une : on devrait y gagner beaucoup.
--- etape but="L'erreur sur un jour" ---
$\frac{1}{\sqrt{256}} = \frac{1}{16} = 0{,}0625$ %.
--- etape but="L'erreur sur l'année" ---
Une année, c'est $256$ jours ajoutés.
:::

:::carte ref=K22 kp=PROB-202.C1:dependance titre="La patience d'un siècle"
Combien d'années pour connaître un rendement moyen ?
:::

:::piege ref=K23 kp=PROB-202.C1:dependance confiance=oui titre="Cent mille données"
--- apres ---
Regarder souvent aide à mesurer combien un prix **bouge**. Pas où il va.
:::

:::carte ref=K29/1 kp=PROB-202.C1:hasard titre="Comparer deux fonds"
Deux moyennes incertaines : leur différence l'est encore plus.
:::

:::recap refs=P4,K29/2 kp=PROB-202.C1:dependance titre="Sans regarder"
:::

## Comme un quant {#S7}

:::python kp=PROB-202.C1:hasard titre="Dix mille gérants inventés"
```python
import random
random.seed(7)
# des gérants sans talent : vraie moyenne 0, écart-type 4
def moyenne(n):
    return sum(random.gauss(0, 4) for _ in range(n)) / n

chanceux = sum(moyenne(16) >= 1 for _ in range(10000))
print("font au moins +1 % :", chanceux / 100, "%")
```
```sortie
font au moins +1 % : 15.89 %
```
--- apres ---
Remplace $16$ par $60$ mois, et regarde combien de chanceux il reste.
:::

:::carte ref=K24 kp=PROB-202.C1:hasard titre="Lire la sortie"
Un ordinateur peut inventer autant de gérants qu'il veut.
:::

:::exemple ref=K28 kp=PROB-202.C1:hasard pourquoi_apres=3 titre="Retour chez Aurélis"
Le gérant attend ta réponse. Cette fois, avec ses vrais douze mois.
--- etape but="L'erreur-type" ---
Douze mois, pas seize.
--- etape but="La distance à zéro" ---
Sa moyenne, comptée en erreurs-types.
--- etape but="La réponse" ---
Ni oui, ni non.
:::

:::pont ref=K25 kp=PROB-202.C1:proportion domaine=ia titre="Noter une IA"
Un score de test est une proportion. Il a donc, lui aussi, une erreur-type.
:::

:::carte ref=K26 kp=PROB-202.C1:hasard titre="« Comment réagissez-vous ? »"
En entretien, on attend une méthode, pas une opinion.
:::

:::carte ref=K27 kp=PROB-202.C1:echantillon titre="Relis ce candidat"
Trois phrases, une seule erreur.
:::

:::recap refs=K11/2,K18/3 kp=PROB-202.C1:erreur_type titre="Sans regarder"
:::
