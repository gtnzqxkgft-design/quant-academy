## Il répond, mais il ne fait rien {#S1}

:::mission ref=K01 kp=IA-204.C1:boucle retour=S2 titre="Compter, puis prévenir"
Une demande de deux lignes, au bureau, un mardi matin.
--- apres ---
**Un agent, c'est un modèle dans une boucle, avec des outils.** Tu sauras l'écrire, prévoir ce qu'il coûte, l'arrêter à temps, et dire quand une simple suite d'étapes suffit.
:::

:::predire ref=K02 kp=IA-204.C1:arret titre="Le document introuvable"
Il est minuit, et tu vas te coucher.
--- apres ---
Un agent ne se fatigue pas et ne se doute de rien. **C'est à toi de prévoir la fin**, avant de le lancer.
:::

## Observer, choisir, agir {#S2}

:::carte ref=K03 kp=IA-204.C1:boucle titre="Un tour de boucle"
Quatre gestes, toujours dans le même ordre.
:::

:::exemple ref=K04/3 kp=IA-204.C1:boucle figure=tour pourquoi_apres=1 titre="Deux outils, puis la réponse"
Un appel dure 4 s, un outil 3 s.
--- etape but="Les appels" ---
Deux pour choisir, un pour répondre : $3 \times 4 = 12$ s.
--- etape but="Les outils" ---
$2 \times 3 = 6$ s. En tout, 18 secondes.
:::

:::carte ref=K05 kp=IA-204.C1:boucle titre="Qui agit ?"
Le modèle écrit « lire les factures ». Et ensuite ?
:::

:::carte ref=K06 kp=IA-204.C1:boucle titre="Ton premier agent"
Un faux modèle, un outil, une boucle.
:::

:::piege ref=K07 kp=IA-204.C1:boucle confiance=oui titre="Il décide tout seul"
La vidéo est belle, la musique aussi.
--- apres ---
Quelles questions poser au vendeur ? **Quels outils ? Quelles limites ? Quel journal ?** Les réponses en disent plus que la vidéo.
:::

:::recap refs=P1,K04/1 kp=IA-204.C1:boucle titre="La boucle"
:::

## Ce que l'agent a sous les yeux {#S3}

:::classer ref=K08 kp=IA-204.C1:etat titre="Que mettre dans le message ?"
Entre deux appels, le modèle oublie tout.
:::

:::exemple ref=K09/3 kp=IA-204.C1:etat pourquoi_apres=1 titre="Le septième tour"
400 jetons au départ, 150 ajoutés à chaque tour.
--- etape but="Les ajouts" ---
Six tours sont passés : $6 \times 150 = 900$.
--- etape but="Le message" ---
$400 + 900 = 1300$ jetons à relire.
:::

:::carte ref=K10 kp=IA-204.C1:etat titre="Le compteur de jetons"
Une boucle pour surveiller la boucle.
:::

:::estompe ref=K11 kp=IA-204.C1:etat montrer=0 titre="Quatre tours, un message qui grossit"
**L'idée** : chaque tour relit tous les précédents.
--- etape but="Le dernier tour" ---
Combien d'ajouts avant lui ?
--- etape but="Le total" ---
Un nombre par tour, puis la somme.
--- etape but="Réduire" ---
D'où vient le texte de trop ?
:::

:::carte ref=K12 kp=IA-204.C1:etat titre="L'outil a échoué"
L'agent avait écrit la date à l'envers.
:::

:::piege ref=K13 kp=IA-204.C1:etat confiance=oui titre="« C'est envoyé »"
Le ton est rassurant, la phrase est claire.
--- apres ---
Comment éviter ce doute ? **C'est ton programme qui annonce les actions faites**, à partir du journal, et pas le modèle.
:::

:::recap refs=P2,K09/1 kp=IA-204.C1:etat titre="Le message"
:::

## Savoir s'arrêter {#S4}

:::classer ref=K14 kp=IA-204.C1:arret titre="Pourquoi s'est-il arrêté ?"
Trois fins possibles.
:::

:::exemple ref=K15/3 kp=IA-204.C1:arret pourquoi_apres=1 titre="Vingt centimes, pas plus"
Un tour coûte 0,025 €.
--- etape but="Combien de tours ?" ---
$0.2 \div 0.025 = 8$.
--- etape but="La règle" ---
Huit tours, écrits dans le code, pas dans la consigne.
:::

:::carte ref=K16 kp=IA-204.C1:arret titre="Il tourne en rond"
Trois fois la même question à la même base.
:::

:::carte ref=K17 kp=IA-204.C1:arret titre="Le budget est épuisé"
Quelqu'un attend une réponse.
:::

:::estompe ref=K18 kp=IA-204.C1:arret montrer=0 titre="Quel maximum ?"
**L'idée** : pars de l'habitude, garde de la place.
--- etape but="Le nombre de tours" ---
Trois fois l'habitude.
--- etape but="Le pire prix" ---
Tous les tours, au prix d'un tour.
--- etape but="Trop souvent atteint" ---
Que te dit ce signal ?
:::

:::piege ref=K19 kp=IA-204.C1:arret confiance=oui titre="Payer, puis réessayer"
La connexion a coupé au pire moment.
--- apres ---
Quelles actions sont sans danger ? **Celles qui lisent.** Celles qui paient, envoient ou effacent demandent un numéro unique, ou un accord humain.
:::

:::recap refs=P3,K15/1 kp=IA-204.C1:arret titre="Les limites"
:::

## Agent, ou suite fixe ? {#S5}

:::classer ref=K20 kp=IA-204.C1:quand titre="Le bon outil"
Demande-toi : est-ce que je connais le chemin ?
:::

:::carte ref=K22 kp=IA-204.C1:quand titre="C'est plus moderne"
Trois étapes, toujours les mêmes.
:::

:::exemple ref=K21/3 kp=IA-204.C1:quand pourquoi_apres=1 titre="Le prix de la liberté"
0,01 € contre 0,04 €, pour 3 000 demandes.
--- etape but="Par demande" ---
$0.04 - 0.01 = 0.03$ € de plus.
--- etape but="Par mois" ---
$0.03 \times 3000 = 90$ € de plus.
:::

:::manipuler ref=K23 kp=IA-204.C1:quand modele=fonction famille=affine m=5 p=30 x=0 x_min=0 x_max=12 x_pas=1 y_min=0 y_max=100 nom_x="jours" nom_y="euros dépensés" niveau=70 sans=formule,racines masquer=antecedent titre="Jusqu'à soixante-dix euros"
Avance jour après jour.
:::

:::estompe ref=K24 kp=IA-204.C1:quand montrer=0 titre="Six points de mieux, six fois plus cher"
**L'idée** : compare le surcoût au prix des échecs évités.
--- etape but="Les réussites en plus" ---
La différence des deux taux.
--- etape but="Le surcoût" ---
La différence des deux prix.
--- etape but="La décision" ---
Que vaut un échec évité ?
:::

:::carte ref=K25 kp=IA-204.C1:quand titre="Expliquer une erreur"
Ton chef veut comprendre ce qui s'est passé.
:::

:::piege ref=K26 kp=IA-204.C1:quand confiance=oui titre="Des agents partout"
Le budget est voté, tout le monde est pressé.
--- apres ---
Par où commencer ? **Par la tâche la plus répétée, avec le chemin le plus connu.** Tu auras des nombres à montrer en deux semaines.
:::

:::recap refs=P4,K21/1 kp=IA-204.C1:quand titre="Le choix"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-204.C1:boucle titre="Un agent, en une phrase"
La personne en face n'est pas informaticienne.
--- apres ---
Garde un exemple prêt : **« il lit les factures, compte les retards, puis écrit au comptable »**. Tout le monde comprend.
:::

:::predire ref=K28 kp=IA-204.C1:arret titre="Toute la nuit"
Elle a déjà reçu une facture de 4 000 €.
--- apres ---
Donne tes nombres : **douze tours au plus, vingt-quatre centimes au plus**. Une limite chiffrée rassure plus qu'une promesse.
:::

:::carte ref=K29 kp=IA-204.C1:etat titre="Hier, 14 h"
Un client a reçu deux fois le même message.
:::

:::piege ref=K30 kp=IA-204.C1:quand confiance=oui titre="Pourquoi un agent ?"
La question est courte, le silence est long.
--- apres ---
Que montre ta réponse ? **Que tu choisis l'outil d'après le problème**, et pas d'après la mode. C'est ce qu'on attend de toi.
:::

:::recap refs=K09/2,K21/2 kp=IA-204.C1:quand titre="Avant les outils"
:::
