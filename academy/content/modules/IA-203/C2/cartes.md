## Juste, et compté faux {#S1}

:::mission ref=K01 kp=IA-203.C2:exact retour=S2 titre="1 250 €, ou 1250 euros"
Le client serait content. Ton programme, non.
--- apres ---
**Une mesure se choisit.** Lettres, nombres, ou grille de critères selon la réponse ; précision et rappel quand il faut trouver une liste. Et toujours la même question : quelle erreur coûte le plus ?
:::

:::predire ref=K02 kp=IA-203.C2:precision titre="Deux sur deux"
Chaque mot de la réponse est vrai.
--- apres ---
Deux mots vont t'aider. La **précision** regarde ce qu'il dit. Le **rappel** regarde ce qu'il oublie.
:::

## Pareil, ou pas ? {#S2}

:::classer ref=K03 kp=IA-203.C2:exact titre="Trois comparaisons"
Des lettres, un nombre, ou une grille ?
:::

:::exemple ref=K04/3 kp=IA-203.C2:exact pourquoi_apres=1 titre="Vingt-cinq réponses"
21 sont identiques au corrigé.
--- etape but="La part" ---
$21 \div 25 = 0.84$.
--- etape but="La question suivante" ---
84 %. Les quatre autres sont-elles fausses, ou seulement écrites autrement ?
:::

:::carte ref=K05 kp=IA-203.C2:exact titre="Le nettoyage"
Majuscules et espaces ne changent pas le sens.
:::

:::estompe ref=K06 kp=IA-203.C2:exact montrer=0 titre="Dix-sept points de plus"
**L'idée** : une mauvaise mesure accuse à tort.
--- etape but="Au caractère près" ---
Seulement les identiques.
--- etape but="Après nettoyage" ---
Les identiques, et les autres justes.
--- etape but="Ce qui a changé" ---
L'assistant a-t-il bougé ?
:::

:::piege ref=K07 kp=IA-203.C2:exact confiance=oui titre="Trop gentil"
Ton programme cherche seulement les mots « 30 jours ».
--- apres ---
Comment éviter les deux excès ? **Demande une sortie rangée** : une case « délai », un seul nombre. Il n'y a plus rien à deviner, et la comparaison redevient simple.
:::

:::recap refs=P1,K04/1 kp=IA-203.C2:exact titre="Comparer"
:::

## Une grille de critères {#S3}

:::classer ref=K08 kp=IA-203.C2:criteres titre="Un bon critère ?"
Imagine deux personnes qui notent séparément.
:::

:::exemple ref=K09/3 kp=IA-203.C2:criteres pourquoi_apres=1 titre="Dix réponses, six critères"
45 cases portent un oui.
--- etape but="Toutes les cases" ---
$10 \times 6 = 60$.
--- etape but="La part" ---
$45 \div 60 = 0.75$, donc 75 %.
:::

:::carte ref=K10 kp=IA-203.C2:criteres titre="Des points inégaux"
Être juste vaut plus qu'être court.
:::

:::estompe ref=K11 kp=IA-203.C2:criteres montrer=0 titre="Belle, prouvée, fausse"
**L'idée** : certains critères ne se rachètent pas.
--- etape but="La réponse A" ---
Additionne ses points.
--- etape but="La réponse B" ---
Même barème.
--- etape but="La décision" ---
Laisserais-tu partir B ?
:::

:::manipuler ref=K12 kp=IA-203.C2:criteres modele=fonction famille=affine m=2 p=10 x=0 x_min=0 x_max=30 x_pas=1 y_min=0 y_max=72 nom_x="réponses notées" nom_y="minutes" niveau=50 sans=formule,racines masquer=antecedent titre="Cinquante minutes"
Ajoute des réponses, une par une.
:::

:::piege ref=K13 kp=IA-203.C2:criteres confiance=oui titre="Vingt-cinq critères"
La grille fait deux pages. Elle a l'air très sérieuse.
--- apres ---
Comment raccourcir ? Pour chaque critère, demande-toi : **« si c'est non, est-ce que je change quelque chose ? »** Sinon, enlève-le.
:::

:::recap refs=P2,K09/1 kp=IA-203.C2:criteres titre="La grille"
:::

## Trop, ou pas assez {#S4}

:::carte ref=K14 kp=IA-203.C2:precision titre="La précision"
Quand il montre quelque chose, a-t-il raison ?
:::

:::carte ref=K15 kp=IA-203.C2:precision figure=deux-ensembles titre="Le rappel"
Parmi tout ce qui existe, combien en trouve-t-il ?
:::

:::exemple ref=K15/3 kp=IA-203.C2:precision pourquoi_apres=1 titre="Vingt-cinq échéances"
L'assistant en montre 16, dont 12 vraies.
--- etape but="Le bon total" ---
Toutes celles qui existent : 25.
--- etape but="Le rappel" ---
$12 \div 25 = 0.48$. Il en oublie plus de la moitié.
:::

:::estompe ref=K16 kp=IA-203.C2:precision montrer=0 titre="Les clauses à risque"
**L'idée** : un seul nombre en haut, deux en bas.
--- etape but="La précision" ---
Sur ce qu'il signale.
--- etape but="Le rappel" ---
Sur ce qui existe.
--- etape but="En français" ---
Que comprendra le juriste ?
:::

:::carte ref=K17 kp=IA-203.C2:precision titre="Les deux en cinq lignes"
Deux ensembles, et ce qu'ils ont en commun.
:::

:::carte ref=K18 kp=IA-203.C2:precision titre="Cinq mille euros, ou cinq minutes"
Les deux erreurs n'ont pas le même prix.
:::

:::piege ref=K19 kp=IA-203.C2:precision confiance=oui titre="100 % des fraudes"
Le chiffre est vrai, vérifié, et inutile.
--- apres ---
Que demander, face à un tel chiffre ? **« Et combien de fausses alertes ? »** Les deux mesures vont toujours ensemble.
:::

:::recap refs=P3,K14/2 kp=IA-203.C2:precision titre="Précision et rappel"
:::

## Choisir sa mesure {#S5}

:::classer ref=K20 kp=IA-203.C2:choix titre="Trois métiers"
Cherche l'erreur qui fait le plus mal.
:::

:::carte ref=K21 kp=IA-203.C2:choix titre="Une moyenne sévère"
Quand les deux mesures comptent autant, on les réunit en une seule.
:::

:::estompe ref=K22 kp=IA-203.C2:choix montrer=0 titre="50 % partout ?"
**L'idée** : F1 reste près de la plus basse des deux.
--- etape but="La moyenne simple" ---
De 90 et 10.
--- etape but="Le score F1" ---
En décimal, puis en pourcentage.
--- etape but="La leçon" ---
Compare avec l'outil B.
:::

:::exemple ref=K23/3 kp=IA-203.C2:choix pourquoi_apres=1 titre="Le prix des erreurs"
6 oublis à 500 €, 20 fausses alertes à 10 €.
--- etape but="Les oublis" ---
$6 \times 500 = 3000$ €.
--- etape but="Les fausses alertes" ---
$20 \times 10 = 200$ €, donc 3 200 € en tout.
:::

:::carte ref=K25 kp=IA-203.C2:choix titre="Le bouton « prudence »"
Tu ne gardes que les cas dont il est très sûr.
:::

:::carte ref=K24 kp=IA-203.C2:choix titre="Avant de mesurer"
Cinq étapes. Le test vient en dernier.
:::

:::piege ref=K26 kp=IA-203.C2:choix confiance=oui titre="99 % de réponses justes"
Dix fraudes, neuf cent quatre-vingt-dix opérations normales.
--- apres ---
Quel réflexe prendre ? **Compare toujours au plus bête des outils**, celui qui répond toujours pareil. S'il fait aussi bien, ta mesure ne vaut rien.
:::

:::recap refs=P4,K21/2 kp=IA-203.C2:choix titre="La bonne mesure"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-203.C2:exact titre="Mot à mot ?"
La question a l'air naïve.
--- apres ---
Donne **un exemple de chaque** : un numéro de facture, un montant, une explication. En trois phrases, on voit que tu l'as fait.
:::

:::predire ref=K28 kp=IA-203.C2:precision titre="95 %, et puis ?"
On te tend une perche.
--- apres ---
Explique ensuite **ce que tu fais des oublis** : une relecture humaine, un second passage, ou un réglage moins prudent.
:::

:::carte ref=K29 kp=IA-203.C2:criteres titre="La grille, s'il vous plaît"
Elle doit tenir sur un écran de téléphone.
:::

:::piege ref=K30 kp=IA-203.C2:choix confiance=oui titre="Un seul chiffre"
La directrice regarde déjà sa montre.
--- apres ---
Et le reste ? Garde-le **sur la page suivante**. Un chiffre pour décider, les autres pour comprendre.
:::

:::recap refs=K04/2,K23/2 kp=IA-203.C2:choix titre="Avant le juge"
:::
