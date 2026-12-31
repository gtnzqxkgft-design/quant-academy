## Un seul entraînement {#S1}

:::mission ref=K01 kp=IA-505.C4:etapes retour=S3 titre="Un seul entraînement"
Le budget est voté. La machine est à toi pour une semaine, pas deux.
--- apres ---
**La note n'est pas jetée : elle est cachée dans le modèle.** L'écart de note entre deux réponses se lit dans leurs chances, avant et après. On économise un entraînement. On garde les défauts des juges.
:::

:::predire ref=K02 kp=IA-505.C4:derives titre="La courbe descend"
Première nuit d'entraînement. Au matin, la perte est plus basse.
--- apres ---
**La perte compare deux réponses. Elle ignore toutes les autres.** Si la rejetée s'effondre, la préférée peut baisser aussi, et la chance part ailleurs.
:::

## La cible sous pénalité {#S2}

:::predire ref=K05 kp=IA-505.C4:cible titre="Dix fois moins cher"
S'éloigner du modèle de départ a un prix.
--- apres ---
**La cible multiplie chaque chance de départ par $e^{n/\beta}$**, où $n$ est la note, puis divise par la somme. Un petit β donne des facteurs très différents, donc un grand déplacement.
:::

:::exemple ref=K03/3 kp=IA-505.C4:cible pourquoi_apres=1 titre="Repondérer"
A part de 0,1, B de 0,9. Facteurs : 12 et 2.
--- etape but="Les poids" ---
A : $0{,}1 \times 12 = 1{,}2$. B : $0{,}9 \times 2 = 1{,}8$.
--- etape but="La division" ---
La somme vaut 3. A : $1{,}2 / 3 = 0{,}4$. A est bien mieux notée, mais elle partait de loin : elle reste derrière B.
:::

:::carte ref=K04 kp=IA-505.C4:cible lire=def-cible titre="La cible, en code"
Des chances, des notes, un prix.
:::

:::estompe ref=K06 kp=IA-505.C4:cible montrer=0 titre="Tout miser sur A ?"
**L'idée** : la meilleure note n'est pas le meilleur score net.
--- etape but="Ne pas bouger" ---
Aucun éloignement, donc aucune pénalité.
--- etape but="Tout sur A" ---
La note est maximale. Et le prix ?
--- etape but="Entre les deux" ---
C'est la chance donnée par la formule de la cible.
:::

:::carte ref=K07 kp=IA-505.C4:cible titre="De tête"
Un point d'écart semble peu de chose.
:::

:::piege ref=K08 kp=IA-505.C4:cible confiance=oui titre="« Notre note est bonne »"
La réunion se termine, tout le monde approuve.
--- apres ---
Où une note se trompe-t-elle le plus ? **Souvent loin des réponses qui ont servi à l'entraîner.** Le prix β garde le modèle près de son départ. Cela ne suffit que si les réponses jugées ressemblent à celles du départ.
:::

:::recap refs=P1,K03/1 kp=IA-505.C4:cible titre="La cible"
:::

## La formule en trois étapes {#S3}

:::predire ref=K09 kp=IA-505.C4:etapes titre="La somme impossible"
Pour calculer la cible, on divise par la somme des poids de toutes les réponses.
--- apres ---
**Personne ne calculera cette somme, notée Z.** Il faut donc une formule où elle n'apparaît plus. Une soustraction suffit.
:::

:::estompe ref=K11 kp=IA-505.C4:etapes montrer=0 titre="Isoler, soustraire, remplacer"
**L'idée** : lire la cible à l'envers, des chances vers la note.
--- etape but="Isoler la note" ---
Le logarithme défait l'exponentielle.
--- etape but="Soustraire" ---
Deux réponses à la même question.
--- etape but="Remplacer" ---
La marge M : combien de fois A a été multipliée, divisé par combien de fois B l'a été.
:::

:::exemple ref=K10/3 kp=IA-505.C4:etapes pourquoi_apres=1 titre="La note cachée"
β = 0,4. A : de −30 à −26. B : de −25 à −31.
--- etape but="Les variations" ---
A monte de 4. B descend de 6.
--- etape but="L'écart de note" ---
$0{,}4 \times (4 + 6) = 4$. Au départ, B était la plus probable. Seul le chemin compte.
:::

:::manipuler ref=K12 kp=IA-505.C4:etapes modele=fonction famille=affine m=0.5 p=0 x=1 x_min=0 x_max=10 x_pas=0.5 y_min=0 y_max=5 niveau=2 nom_x="ln de la marge" nom_y="écart de note" sans=formule,racines masquer=antecedent titre="Jusqu'où aller ?"
Déplace le point. Où la droite atteint-elle l'écart voulu ?
--- apres ---
**β est la pente.** Ici, la marge vaut $e^4$, environ 55. Avec β = 0,1, il faudrait $e^{20}$, plus de 400 millions, pour le même écart de note.
:::

:::carte ref=K13 kp=IA-505.C4:etapes lire=prop-marge titre="La perte, en code"
Quatre logarithmes entrent, une perte sort.
:::

:::carte ref=K14 kp=IA-505.C4:etapes titre="Au tableau, sans notes"
Cinq lignes, une seule suite possible.
:::

:::recap refs=P2,K10/1 kp=IA-505.C4:etapes titre="La formule"
:::

## Ce que la perte ne voit pas {#S4}

:::exemple ref=K15/3 kp=IA-505.C4:derives pourquoi_apres=1 titre="Où part la chance ?"
A : de 0,25 à 0,15. B : de 0,35 à 0,05.
--- etape but="Avant, après" ---
Ensemble : $0{,}6$, puis $0{,}2$.
--- etape but="Les autres" ---
Elles gagnent $0{,}4$. La marge de A sur B vaut pourtant 4,2 : la perte a baissé, et la réponse préférée sort moins souvent.
:::

:::carte ref=K16 kp=IA-505.C4:derives titre="Un seul bouton"
Trois réponses, un réglage partagé.
:::

:::carte ref=K17 kp=IA-505.C4:derives titre="Préférée, et plus rare"
Personne n'a montré C aux juges.
:::

:::carte ref=K18 kp=IA-505.C4:derives lire=prop-pentes titre="Le tableau de bord"
Trois courbes sur l'écran, ce matin.
:::

:::classer ref=K19 kp=IA-505.C4:derives titre="Distance ou direction ?"
Trois collègues, trois plaintes.
:::

:::piege ref=K20 kp=IA-505.C4:derives confiance=oui titre="« Plus rien à tromper »"
L'argument tient en une phrase, et il est séduisant.
--- apres ---
Qu'a-t-on observé ? **Une qualité qui monte, puis redescend**, avec l'optimisation directe aussi. Un article de 2026 sur les lois d'échelle le rappelle, d'après un travail de 2024.
:::

:::recap refs=P3,K15/1 kp=IA-505.C4:derives titre="Les dérives"
:::

## Comparer les méthodes {#S5}

:::predire ref=K26 kp=IA-505.C4:duel titre="La mémoire de la machine"
Avant de lancer, tu fais le compte.
--- apres ---
**L'avantage est d'abord pratique.** La copie de départ ne change pas : on peut même calculer ses chances une fois pour toutes, les enregistrer, puis la retirer de la mémoire.
:::

:::exemple ref=K21/3 kp=IA-505.C4:duel pourquoi_apres=1 titre="Des duels à la force"
Il gagne 75 % de ses duels.
--- etape but="Gagnés, perdus" ---
75 gagnés pour 25 perdus.
--- etape but="La force" ---
$75 / 25 = 3$. Vérifie : $3 / (3 + 1) = 0{,}75$. La référence a une force de 1.
:::

:::carte ref=K22 kp=IA-505.C4:duel titre="61 % des duels"
Le chiffre vient de l'article de 2023 qui présente la méthode, chaque méthode étant réglée à sa meilleure température.
:::

:::estompe ref=K23 kp=IA-505.C4:duel montrer=0 titre="Un duel qui n'a pas eu lieu"
**L'idée** : la référence sert d'étalon commun.
--- etape but="Une force" ---
Gagnés sur perdus.
--- etape but="Le duel prédit" ---
Une force, sur la somme des deux.
--- etape but="Ce que l'on peut écrire" ---
D'où vient ce nombre ?
:::

:::carte ref=K25 kp=IA-505.C4:duel titre="Qui tient le sifflet ?"
Des duels en série, et personne dans la salle.
:::

:::piege ref=K24 kp=IA-505.C4:duel confiance=oui titre="« Elle résiste mieux »"
Même article, autres textes, température 0.
--- apres ---
Que demanderais-tu à l'auteur de la phrase ? **D'autres types de textes, d'autres juges, et la taille de l'échantillon.** Un écart observé une fois est un indice.
:::

:::recap refs=P4,K21/1 kp=IA-505.C4:duel titre="Les duels"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-505.C4:cible titre="« Et si β est minuscule ? »"
Elle a écrit la lettre au tableau, sans rien d'autre.
--- apres ---
Ajoute un nombre : **« Avec β = 0,1, un point de note multiplie un rapport de chances par vingt mille environ. »** Il montre que tu sais ce que fait l'exponentielle.
:::

:::carte ref=K28 kp=IA-505.C4:etapes titre="« En secret, un modèle de note »"
Il a lu le titre, et te regarde.
:::

:::carte ref=K29 kp=IA-505.C4:derives titre="« Quand arrêtez-vous ? »"
Une question de praticien.
:::

:::carte ref=K30 kp=IA-505.C4:duel titre="« Vous le garderiez ? »"
Tu viens de défendre la méthode directe. Elle retourne la question.
:::

:::recap refs=K03/2,K10/2 kp=IA-505.C4:etapes titre="Avant de partir"
:::
