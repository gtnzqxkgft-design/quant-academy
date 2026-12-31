## Deux duos {#S1}

:::mission ref=K01 kp=IA-505.C1:accord retour=S3 titre="Deux duos"
Un assistant part bientôt chez des clients. Deux personnes doivent trier ses réponses, et deux duos se proposent.
--- apres ---
**Un taux d'accord ne se lit pas seul.** On demande d'abord ce que le hasard aurait donné, puis sur quels cas les juges s'accordent. Un duo qui accepte presque tout s'accorde souvent, sans rien repérer.
:::

:::predire ref=K02 kp=IA-505.C1:juges titre="Presque unanimes"
Le rapport tient en une ligne, et le chiffre est gros.
--- apres ---
**Un accord décrit un groupe.** Quand un modèle apprend des préférences, il apprend celles des personnes recrutées. La question « qui a jugé ? » vient avant la question « combien sont d'accord ? ».
:::

## L'accord au-delà du hasard {#S2}

:::predire ref=K03 kp=IA-505.C1:accord titre="Ils n'ont rien lu"
Deux juges pressés cochent presque la même case partout.
--- apres ---
**Le hasard fabrique de l'accord.** Plus les deux juges penchent du même côté, plus il en fabrique, même sans une seule lecture.
:::

:::carte ref=K04 kp=IA-505.C1:accord titre="Ce que donne le hasard"
Chaque juge a ses habitudes. On garde les habitudes, on retire la lecture.
:::

:::exemple ref=K05/3 kp=IA-505.C1:accord pourquoi_apres=1 titre="La part du chemin"
Accord brut : 90 %. Hasard : 60 %.
--- etape but="Le gain sur le hasard" ---
$90 - 60 = 30$ points.
--- etape but="Le gain possible" ---
$100 - 60 = 40$ points. Le kappa vaut $30 / 40 = 0{,}75$ : trois quarts du chemin entre le hasard et l'accord total.
:::

:::estompe ref=K06 kp=IA-505.C1:accord montrer=0 titre="Du tableau au kappa"
**L'idée** : quatre cas, puis trois calculs.
--- etape but="L'accord brut" ---
Quels cas sont des accords ?
--- etape but="Le hasard" ---
Compte d'abord les A de chaque juge.
--- etape but="Le kappa" ---
Le gain, sur le gain possible.
:::

:::carte ref=K07 kp=IA-505.C1:accord lire=def-kappa titre="Le kappa, en code"
Le même calcul, pour un tableau où A et B apparaissent tous les deux. Si les deux juges donnaient partout la même réponse, le kappa ne serait pas défini : le programme diviserait par zéro.
:::

:::manipuler ref=K08 kp=IA-505.C1:accord modele=fonction famille=affine m=2.5 p=-150 x=65 x_min=60 x_max=100 x_pas=1 y_min=0 y_max=100 niveau=70 nom_x="accord brut (%)" nom_y="kappa, en centièmes" sans=formule,racines masquer=antecedent titre="Viser 0,7"
Fais monter l'accord brut. Où le kappa atteint-il 70 centièmes ?
--- apres ---
**Un point d'accord brut vaut ici 2,5 centièmes de kappa.** Plus le hasard est haut, plus la droite est raide : une petite erreur de comptage déplace alors beaucoup le kappa.
:::

:::piege ref=K09 kp=IA-505.C1:accord confiance=oui titre="« Ils se trompent »"
Le chiffre vient d'un article de 2022. La conclusion vient d'un collègue.
--- apres ---
Que mesure alors ce taux ? **À quel point une préférence est partagée.** Pour mesurer des erreurs, il faut une réponse vérifiée, posée à côté des deux juges.
:::

:::recap refs=P1,K05/1 kp=IA-505.C1:accord titre="L'accord corrigé"
:::

## Quand le kappa trompe {#S3}

:::predire ref=K10 kp=IA-505.C1:tromper titre="Au-dessous de zéro ?"
Tu lis un signe moins dans le tableau. Faute de frappe ?
--- apres ---
**Zéro est le niveau du hasard, pas le minimum.** Le premier duo de la mission a 90 % d'accord et 90,5 % de hasard. Son kappa est donc légèrement négatif.
:::

:::exemple ref=K11/3 kp=IA-505.C1:tromper pourquoi_apres=1 titre="Regarder les cas rares"
4 réponses rejetées par les deux juges, 2 par un seul.
--- etape but="Compter les fiches" ---
Les 4 réponses communes donnent 8 fiches. Les 2 autres en donnent 2.
--- etape but="La part confirmée" ---
$8 / 10 = 80\,\%$. Ce nombre ignore les réponses acceptées par tous : elles ne peuvent plus le gonfler.
:::

:::estompe ref=K12 kp=IA-505.C1:tromper montrer=0 titre="Retrouver le hasard caché"
**L'idée** : raisonner sur les désaccords.
--- etape but="Les désaccords observés" ---
Ce qui manque à l'accord brut.
--- etape but="Ce qui manque au kappa" ---
La distance jusqu'à 1.
--- etape but="Le hasard" ---
Un rapport connu, un numérateur connu : que vaut le dénominateur ?
:::

:::carte ref=K13 kp=IA-505.C1:tromper titre="Le même accord, trois lots"
Les juges ne changent pas de taux d'accord. Le lot, lui, change. Chaque part de la liste est entre 0 et 1, sans les atteindre : à 0 ou à 1, le kappa n'est pas défini.
:::

:::piege ref=K14 kp=IA-505.C1:tromper confiance=oui titre="« Ils travaillent mal »"
Le chef de projet veut remplacer les deux juges.
--- apres ---
Les chercheurs en débattent aussi. Pour McHugh, l'accord brut peut suffire si les juges sont bien formés et devinent peu. Gwet juge le kappa biaisé, surtout quand l'accord est élevé. **Teste plutôt les juges sur un lot qui contient assez de mauvaises réponses.**
:::

:::recap refs=P2,K11/1 kp=IA-505.C1:tromper titre="Les cas rares"
:::

## Estimer des forces {#S4}

:::predire ref=K15 kp=IA-505.C1:forces titre="Huit sur dix"
Cette fois, on connaît les résultats. On cherche les forces.
--- apres ---
**Le rapport des forces est celui des victoires aux défaites.** Ce modèle porte les noms de Bradley et Terry : une force par réponse, et des chances qui n'en dépendent que par leur rapport.
:::

:::estompe ref=K16 kp=IA-505.C1:forces montrer=0 titre="Pourquoi ce rapport ?"
**L'idée** : choisir la chance qui rend les résultats les moins surprenants.
--- etape but="Un premier essai" ---
Cinq duels indépendants : on multiplie.
--- etape but="Un second essai" ---
Trois victoires, deux défaites. Est-ce mieux ?
--- etape but="Le sommet" ---
Au sommet, la pente est nulle.
--- etape but="Les forces" ---
Passe de la chance au rapport.
:::

:::carte ref=K17 kp=IA-505.C1:forces lire=prop-erreur titre="Un écart, et son erreur"
Trente contre dix, ou trois cents contre cent : est-ce la même chose ?
:::

:::exemple ref=K18/3 kp=IA-505.C1:forces pourquoi_apres=1 titre="Un duel qui n'a pas eu lieu"
A contre B : 7 pour 1. B contre C : 7 pour 1.
--- etape but="Une échelle commune" ---
C vaut 1, B vaut 7, A vaut $7 \times 7 = 49$.
--- etape but="La chance de A contre C" ---
$49 / 50 = 0{,}98$. Le modèle prédit un duel jamais joué. C'est sa force, et une hypothèse à vérifier.
:::

:::carte ref=K19 kp=IA-505.C1:forces titre="Aucune défaite"
Dix duels, dix victoires. Le programme cherche encore.
:::

:::carte ref=K20 kp=IA-505.C1:forces titre="Plusieurs adversaires"
Avec trois réponses ou plus, on corrige les forces par petits tours.
:::

:::piege ref=K21 kp=IA-505.C1:forces confiance=oui titre="« Le calcul a convergé »"
Trois réponses tournent en rond, comme à pierre, feuille, ciseaux.
--- apres ---
Comment repérer un cycle ? **On compare, duel par duel, les victoires prévues et observées.** Un cycle peut venir de juges différents, ou de critères différents d'une paire à l'autre.
:::

:::recap refs=P3,K18/1 kp=IA-505.C1:forces titre="Les forces"
:::

## Choisir les juges {#S5}

:::predire ref=K22 kp=IA-505.C1:juges titre="Match nul"
Le tableau affiche une égalité. La réunion va passer au sujet suivant.
--- apres ---
**Une moyenne efface les camps.** Fais rejuger la paire par les mêmes personnes : si chacun redonne le même avis, il y a deux camps. S'ils changent, ils hésitent.
:::

:::exemple ref=K23/3 kp=IA-505.C1:juges pourquoi_apres=1 titre="Redonner son poids à chacun"
Experts : 60 % pour A. Débutants : 90 %. Parmi les utilisateurs, 30 % d'experts.
--- etape but="Les experts" ---
$0{,}3 \times 60 = 18$ points.
--- etape but="Les débutants" ---
$0{,}7 \times 90 = 63$ points. Total : 81 %. Un panel fait surtout d'experts aurait annoncé un chiffre plus bas.
:::

:::classer ref=K24 kp=IA-505.C1:juges titre="Trois diagnostics"
Un nombre bas ou haut ne dit pas encore quoi faire.
:::

:::carte ref=K25 kp=IA-505.C1:juges titre="Le panel"
Le recrutement commence lundi. Par quoi commences-tu ?
:::

:::piege ref=K26 kp=IA-505.C1:juges confiance=oui titre="« Celle de tout le monde »"
Deux groupes de juges, deux taux voisins, une grande conclusion.
--- apres ---
Que montrent ces chiffres ? **Des juges absents de l'entraînement s'accordent aussi souvent entre eux.** Les marges sont de 1,5 et 1,3 point. Pour un autre public, il faut d'autres juges.
:::

:::recap refs=P4,K23/1 kp=IA-505.C1:juges titre="Le poids des groupes"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-505.C1:accord titre="« 85 %, c'est bien ? »"
Elle attend un oui ou un non.
--- apres ---
En deux phrases : **« Je ne peux pas le dire sans l'accord attendu par hasard. Donnez-moi les quatre cas du tableau, et je calcule le kappa. »**
:::

:::predire ref=K28 kp=IA-505.C1:tromper titre="« Lequel des deux ? »"
Il n'y a qu'une ligne de libre dans le rapport.
--- apres ---
En deux phrases : **« L'accord est fréquent, mais le hasard en explique une grande part, car les rejets sont rares. Je montre donc aussi l'accord sur les rejets. »**
:::

:::carte ref=K29 kp=IA-505.C1:forces titre="« De tête ? »"
Pas de calculatrice. Un ordre de grandeur suffit.
:::

:::carte ref=K30 kp=IA-505.C1:juges titre="« Une fois ou deux ? »"
Le budget est fixe. Chaque choix enlève quelque chose.
:::

:::recap refs=K05/2,K18/2 kp=IA-505.C1:forces titre="Avant de partir"
:::
