## Un chiffre sans marge {#S1}

:::mission ref=K01 kp=PROB-202.C4:student retour=S6 titre="Seize ans à plus cinq"
Une plaquette sur papier épais. Une courbe qui monte, un sourire.
--- apres ---
Le calcul donne un rendement entre $-6$ et $+16$ % : zéro est dedans, dix aussi. Seize ans, avec de tels écarts, ne départagent pas le talent et la chance.
:::

:::predire ref=K02 kp=PROB-202.C4:proportion confiance=oui titre="La veille de l'élection"
Tu lis le journal au petit-déjeuner.
--- apres ---
Un résultat sans marge est une moitié de résultat.
:::

:::exemple ref=K03 kp=PROB-202.C4:marge pourquoi_apres=2 titre="Peser un cristal"
Un cas simple : on connaît très bien la balance.
--- etape but="L'erreur-type" ---
L'écart-type, divisé par la racine du nombre de pesées.
--- etape but="La marge" ---
$1{,}96$ fois l'erreur-type.
--- etape but="L'intervalle" ---
La moyenne, moins puis plus la marge.
:::

:::carte ref=K04/1 kp=PROB-202.C4:marge lire=prop-connu titre="À toi : une marge"
Deux gestes, dans l'ordre.
:::

:::recap refs=K04/2,P1 kp=PROB-202.C4:marge titre="Sans regarder"
:::

## Que veut dire 95 % ? {#S2}

:::predire ref=K05 kp=PROB-202.C4:sens confiance=oui titre="Cent labos, un cristal"
Tous suivent la même recette, sans se tromper.
--- apres ---
Voilà le sens exact des $95$ % : une promesse sur la recette.
:::

:::piege ref=K06 kp=PROB-202.C4:sens confiance=oui figure=vingt-labos titre="La phrase que tout le monde dit"
--- apres ---
Avant l'expérience, on parle de chances. Après, on parle de confiance dans la méthode.
:::

:::classer ref=K07 kp=PROB-202.C4:sens titre="Trois boutons"
On tourne un bouton à la fois.
--- apres ---
On ne choisit pas souvent l'instrument. On choisit presque toujours le nombre de mesures.
:::

:::carte ref=K31/1 kp=PROB-202.C4:sens titre="À toi : les ratés honnêtes"
Des équipes sérieuses, et des ratés quand même.
:::

:::carte ref=K08/1 kp=PROB-202.C4:marge titre="À toi : le prix de la précision"
Le chef veut une marge plus petite. Combien cela va-t-il coûter ?
:::

:::recap refs=K31/2,K08/2 kp=PROB-202.C4:sens titre="Sans regarder"
:::

## Quand la balance est inconnue {#S3}

:::predire ref=K09 kp=PROB-202.C4:student confiance=oui titre="Un écart-type deviné"
Cinq mesures, rien d'autre.
--- apres ---
Deux choses tremblent maintenant : la moyenne, et l'écart-type lui-même.
:::

:::carte ref=K10 kp=PROB-202.C4:student figure=student titre="Le nombre de Student"
Ce statisticien travaillait dans une brasserie, avec de tout petits échantillons.
:::

:::estompe ref=K11 kp=PROB-202.C4:student montrer=1 parties=b,c titre="La marge du gérant"
Tout est prêt pour lui répondre.
--- etape but="L'erreur-type" ---
$\frac{20}{4} = 5$ %.
--- etape but="La marge" ---
Avec le nombre de Student.
--- etape but="Le bas" ---
La moyenne, moins la marge.
:::

:::carte ref=K12/1 kp=PROB-202.C4:student lire=prop-student titre="À toi : le bas de l'intervalle"
La même recette, un autre nombre.
:::

:::piege ref=K13 kp=PROB-202.C4:student confiance=oui titre="Zéro est dedans"
--- apres ---
« Je n'ai pas vu de chat » et « il n'y a pas de chat » sont deux phrases différentes.
:::

:::recap refs=K12/2,P2 kp=PROB-202.C4:student titre="Sans regarder"
:::

## La marge d'une variance {#S4}

:::exemple ref=K14 kp=PROB-202.C4:khideux pourquoi_apres=1 titre="Une somme de carrés"
Une variance, c'est une histoire de carrés. Regardons-les de près.
--- etape but="Un seul carré" ---
La variance de $Z$ donne la réponse.
--- etape but="Neuf carrés" ---
On additionne les espérances.
:::

:::carte ref=K15 kp=PROB-202.C4:khideux lire=def-khideux titre="Le dernier est forcé"
Une tache de café cache un nombre. Tant mieux.
:::

:::estompe ref=K16 kp=PROB-202.C4:khideux montrer=1 parties=b,c titre="Encadrer une variance"
On retourne la phrase : le khi-deux est encadré, donc la variance aussi.
--- etape but="La somme des carrés" ---
$9 \times 4 = 36$.
--- etape but="Le bas" ---
On divise par le plus grand nombre.
--- etape but="Le haut" ---
On divise par le plus petit.
:::

:::carte ref=K17 kp=PROB-202.C4:khideux titre="Un drôle d'intervalle"
Place $4$ sur une ligne, puis les deux bords.
:::

:::carte ref=K19/1 kp=PROB-202.C4:khideux titre="À toi : la plus petite variance"
Le grand nombre de la table donne le petit bord.
:::

:::piege ref=K18 kp=PROB-202.C4:khideux confiance=oui titre="Trois décimales"
--- apres ---
Une moyenne se devine mal, une variance encore plus mal.
:::

:::recap refs=K19/2,P3 kp=PROB-202.C4:khideux titre="Sans regarder"
:::

## Sondages {#S5}

:::exemple ref=K20 kp=PROB-202.C4:proportion pourquoi_apres=1 titre="La candidate à 52 %"
Une proportion est une moyenne de zéros et de uns.
--- etape but="L'erreur-type" ---
La formule, puis en points.
--- etape but="La marge" ---
$1{,}96$ fois plus.
:::

:::carte ref=K21/1 kp=PROB-202.C4:proportion lire=prop-proportion titre="À toi : l'astuce des sondeurs"
Une division, de tête.
:::

:::manipuler ref=K23 kp=PROB-202.C4:proportion modele=frequence famille=piece p=0.52 graine=21 n=0 n_min=0 n_max=1000 n_pas=20 nom_a="oui" nom_b="non" experience="une personne appelée" titre="Appel après appel"
Fais avancer le sondage, de zéro à mille personnes.
:::

:::piege ref=K22 kp=PROB-202.C4:proportion confiance=oui titre="Un pays cent fois plus grand"
--- apres ---
Ce qui compte, c'est le nombre de personnes interrogées, et la façon de les choisir.
:::

:::carte ref=K24 kp=PROB-202.C4:proportion titre="Quarante mille réponses"
Un très beau chiffre, en haut d'une page d'accueil.
:::

:::recap refs=K21/2,P4 kp=PROB-202.C4:proportion titre="Sans regarder"
:::

## Comme un quant {#S6}

:::python kp=PROB-202.C4:student titre="Vingt mille mondes"
```python
import random
random.seed(7)
vrai, ecart, n = 5, 20, 16        # vraie moyenne, écart-type, nombre d'années
touche = {"1,96": 0, "2,13": 0}
for _ in range(20000):
    x = [random.gauss(vrai, ecart) for _ in range(n)]
    m = sum(x) / n
    s = (sum((v - m) ** 2 for v in x) / (n - 1)) ** 0.5
    for nom, t in [("1,96", 1.96), ("2,13", 2.131)]:
        marge = t * s / n ** 0.5
        if m - marge <= vrai <= m + marge:
            touche[nom] += 1
for nom in touche:
    print("avec", nom, ":", round(100 * touche[nom] / 20000, 1), "%")
```
```sortie
avec 1,96 : 93.0 %
avec 2,13 : 94.8 %
```
--- apres ---
Passe à $5$ années (`n = 5`, et $2{,}776$ au lieu de $2{,}131$) : l'écart entre les deux lignes se creuse nettement.
:::

:::carte ref=K25 kp=PROB-202.C4:student titre="Lire la sortie"
Ici, on connaît la vérité : on peut compter les ratés.
:::

:::carte ref=K27 kp=PROB-202.C4:student titre="Combien d'années, alors ?"
Le gérant te demande ce qui te convaincrait.
:::

:::carte ref=K26 kp=PROB-202.C4:student titre="Ta réponse au gérant"
Il a refermé la plaquette. Il attend.
:::

:::pont ref=K28 kp=PROB-202.C4:sens domaine=physique titre="Viser Mars"
Une marge peut coûter une mission.
:::

:::carte ref=K29 kp=PROB-202.C4:student titre="« Donnez-moi un intervalle »"
Quatre gestes, dans l'ordre.
:::

:::carte ref=K30 kp=PROB-202.C4:sens titre="Relis ce candidat"
Trois phrases, une seule erreur.
:::

:::recap refs=K12/3,K08/3 kp=PROB-202.C4:student titre="Sans regarder"
:::
