## Cent fois de suite {#S1}

:::mission ref=K01 kp=IA-201.C3:attendre retour=S3 titre="Insister"
Tout marchait à la démonstration. Ce matin, le service déborde.
--- apres ---
Une panne arrivera, c'est certain. La question est ce que fait **ton programme** pendant ce temps : il trie, il attend, il renonce à temps, et il propose autre chose.
:::

:::predire ref=K02 kp=IA-201.C3:trier titre="Accès refusé"
Une autre erreur, le même réflexe ?
--- apres ---
Tout commence donc par un tri. Réessayer une erreur définitive ne fait que **retarder le moment où quelqu'un la corrige**.
:::

## Passagère, ou définitive ? {#S2}

:::classer ref=K03 kp=IA-201.C3:trier titre="Trois erreurs, trois gestes"
Imagine que tu renvoies la même chose dans une minute.
:::

:::carte ref=K04 kp=IA-201.C3:trier titre="Le tri en une ligne"
Trois chiffres suffisent pour décider.
:::

:::carte ref=K20 kp=IA-201.C3:trier titre="Compte les passagères"
Suis la boucle, code par code.
:::

:::estompe ref=K22 kp=IA-201.C3:trier montrer=0 titre="Le journal parle"
**L'idée** : regroupe les codes avant de chercher une cause.
--- etape but="Les passagères" ---
Applique ta règle du tri.
--- etape but="Le tournant" ---
Que change la ligne de 10:05 ?
--- etape but="La réparation" ---
Pourquoi y a-t-il trois lignes, et pas une ?
:::

:::exemple ref=K23/3 kp=IA-201.C3:trier pourquoi_apres=1 titre="Mille appels, 6 % d'erreurs"
60 % de ces erreurs sont passagères.
--- etape but="Toutes les erreurs" ---
$1000 \times 6 \div 100 = 60$.
--- etape but="Celles à corriger" ---
40 % de 60, soit 24.
:::

:::carte ref=K11 kp=IA-201.C3:trier titre="La réponse coupée"
Elle n'est pas arrivée entière. Passager, ou pas ?
:::

:::recap refs=P1,K23/1 kp=IA-201.C3:trier titre="Le tri"
:::

## Attendre de mieux en mieux {#S3}

:::carte ref=K05 kp=IA-201.C3:attendre titre="Avant de renvoyer"
Quatre gestes, un ordre.
:::

:::manipuler ref=K21 kp=IA-201.C3:attendre modele=fonction famille=exponentielle u0=1 taux=1 x=0 x_min=0 x_max=7 x_pas=1 y_min=0 y_max=140 niveau=64 nom_x="essais ratés" nom_y="attente (s)" lettre=n sans=formule masquer=antecedent titre="L'attente qui double"
Chaque échec double l'attente. Avance.
:::

:::exemple ref=K08/3 kp=IA-201.C3:attendre pourquoi_apres=1 titre="Partir d'une demi-seconde"
Cinq attentes, doublées à chaque fois.
--- etape but="La suite" ---
0,5 ; 1 ; 2 ; 4 ; 8 secondes.
--- etape but="Le total" ---
$0.5 \times (2^5 - 1) = 15.5$ secondes.
:::

:::piege ref=K07 kp=IA-201.C3:attendre confiance=oui titre="Une seconde pour tous"
Une règle simple, la même pour chaque téléphone.
--- apres ---
Et si tu es seul à utiliser ton programme ? Le hasard sert quand même : **tes propres tâches**, lancées ensemble, reviennent ensemble.
:::

:::estompe ref=K09 kp=IA-201.C3:attendre montrer=0 titre="La recette complète"
**L'idée** : laisser le service respirer, et ne pas revenir en troupeau.
--- etape but="Doubler" ---
Continue la suite.
--- etape but="Plafonner" ---
Compare au maximum permis.
--- etape but="Mélanger" ---
Pense aux autres programmes qui attendent.
:::

:::carte ref=K10 kp=IA-201.C3:attendre figure=vagues titre="La liste des attentes"
Écris les attentes. Le hasard s'ajoute ensuite, et il change tout.
:::

:::carte ref=K06 kp=IA-201.C3:attendre titre="« Revenez dans 20 secondes »"
Le service répond non, mais poliment.
:::

:::recap refs=P2,K08/1 kp=IA-201.C3:attendre titre="Doubler"
:::

## Savoir s'arrêter {#S4}

:::carte ref=K17 kp=IA-201.C3:borner titre="Dix minutes de silence"
Pas d'erreur, pas de réponse, rien.
:::

:::exemple ref=K13/3 kp=IA-201.C3:borner pourquoi_apres=1 titre="Deux essais de 30 secondes"
Une seconde d'attente entre les deux.
--- etape but="Les essais" ---
$2 \times 30 = 60$ secondes.
--- etape but="Le total" ---
$60 + 1 = 61$ secondes : trop long pour une personne.
:::

:::carte ref=K14 kp=IA-201.C3:borner titre="L'appel solide"
Tout ce que tu sais, en neuf lignes.
:::

:::estompe ref=K15 kp=IA-201.C3:borner montrer=0 titre="Vingt secondes, pas plus"
**L'idée** : pars du temps que la personne accepte, puis remplis-le.
--- etape but="Deux essais" ---
N'oublie pas l'attente.
--- etape but="Un troisième ?" ---
Ajoute la deuxième attente, puis l'essai.
--- etape but="La décision" ---
Compare à la limite.
:::

:::carte ref=K25 kp=IA-201.C3:borner titre="Le débit permis"
Mieux vaut ralentir que se faire refuser.
:::

:::piege ref=K26 kp=IA-201.C3:borner confiance=oui titre="Dix essais"
Plus on essaie, plus on réussit. C'est mathématique.
--- apres ---
Le bon nombre dépend de **qui attend**. Une personne : quelques secondes. Un traitement de nuit : des heures, sans problème.
:::

:::recap refs=P3,K13/1 kp=IA-201.C3:borner titre="Le pire des cas"
:::

## Le plan B {#S5}

:::classer ref=K12 kp=IA-201.C3:secours titre="Trois usages, trois secours"
Pense à ce que coûterait une erreur.
:::

:::exemple ref=K16/3 kp=IA-201.C3:secours pourquoi_apres=1 titre="Deux services moyens"
20 000 demandes ; 5 % d'échecs, puis 3 % sur le second.
--- etape but="Ce que rate le premier" ---
$20\,000 \times 5 \div 100 = 1000$.
--- etape but="Ce que rate aussi le second" ---
$1000 \times 3 \div 100 = 30$.
:::

:::carte ref=K19 kp=IA-201.C3:secours titre="Le disjoncteur"
Comme à la maison : on coupe avant l'incendie.
:::

:::carte ref=K24 kp=IA-201.C3:secours titre="Ce que lit la personne"
Elle a écrit dix minutes. Elle a peur de tout perdre.
:::

:::piege ref=K18 kp=IA-201.C3:secours confiance=oui titre="Payé, ou pas ?"
Le délai est dépassé. L'écran attend ta décision.
--- apres ---
Ce doute vaut pour toute action : envoyer un message, créer un compte. Avant de recommencer, **demande au service ce qu'il a fait**.
:::

:::recap refs=P4,K16/1 kp=IA-201.C3:secours titre="Les deux à la fois"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-201.C3:trier titre="La question ouverte"
Deux mots suffisent pour bien commencer.
--- apres ---
Donne aussitôt deux exemples, un de chaque famille. **Un tri sans exemple** ressemble à une phrase apprise.
:::

:::predire ref=K28 kp=IA-201.C3:secours titre="Une heure de panne"
On te parle du client, pas du code.
--- apres ---
Parle aussi du retour : quand le service revient, **qui reprend les demandes en attente**, et à quel rythme ?
:::

:::carte ref=K29 kp=IA-201.C3:attendre titre="Pourquoi le hasard ?"
Le détail qui montre que tu as déjà eu une panne.
:::

:::piege ref=K30 kp=IA-201.C3:secours confiance=oui titre="Une panne très rare"
Le plan est écrit, le code est relu.
--- apres ---
Comment provoquer une panne sans danger ? Un **faux modèle** qui échoue sur commande. Tu l'écris au dernier chapitre de ce module.
:::

:::recap refs=K08/2,K13/2 kp=IA-201.C3:borner titre="Avant la mise en service"
:::
