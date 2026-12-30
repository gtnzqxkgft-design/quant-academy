## L'assistant sans mémoire {#S1}

:::mission ref=K01 kp=IA-201.C1:memoire retour=S3 titre="Comment je m'appelle ?"
Deux appels, l'un après l'autre, au même modèle.
--- apres ---
Un modèle ne se souvient de rien. L'impression de discuter vient de **ton programme**, qui tient le carnet et le renvoie en entier à chaque question.
:::

:::predire ref=K02 kp=IA-201.C1:limite titre="La dixième question"
Devine ce qui part vraiment vers le modèle.
--- apres ---
Une question de cinq mots peut donc envoyer **des pages entières**. Tu comprendras bientôt pourquoi une longue discussion coûte cher.
:::

## Qui parle ? {#S2}

:::classer ref=K03 kp=IA-201.C1:roles titre="Trois voix"
Chaque message a un auteur. Trouve-le.
:::

:::carte ref=K05 kp=IA-201.C1:roles titre="Le musée"
Remets la conversation dans l'ordre.
:::

:::carte ref=K04 kp=IA-201.C1:roles titre="Ta première liste"
Voici ce qu'un programme envoie vraiment.
:::

:::exemple ref=K06 kp=IA-201.C1:roles pourquoi_apres=1 titre="Une règle pour tous"
Un assistant répond à cent questions par jour.
--- etape but="La règle vaut-elle une seule fois ?" ---
Non, pour les cent.
--- etape but="Qui l'écrit ?" ---
Toi, l'auteur du programme. Pas le visiteur, pas le modèle.
:::

:::piege ref=K07 kp=IA-201.C1:roles confiance=oui titre="« Je lui ai interdit »"
La règle est claire, bien écrite, en première ligne.
--- apres ---
Comment en être sûr, alors ? **Le programme vérifie** la réponse avant de l'afficher, et refuse ce qui sort du cadre.
:::

:::carte ref=K26 kp=IA-201.C1:roles titre="Le visiteur malin"
Son message ressemble à une consigne.
:::

:::recap refs=P1 kp=IA-201.C1:roles titre="Les rôles"
:::

## Tenir le carnet {#S3}

:::estompe ref=K09 kp=IA-201.C1:memoire montrer=0 figure=carnet titre="Suis la liste"
**L'idée** : on ajoute tout, et on renvoie tout.
--- etape but="Premier appel" ---
Compte ce qui est dans la liste.
--- etape but="Deuxième appel" ---
Ajoute la réponse, puis la question.
--- etape but="L'oubli classique" ---
Relis la liste sans la réponse.
:::

:::carte ref=K08 kp=IA-201.C1:memoire titre="Ça grandit vite"
Deux messages de plus à chaque tour.
:::

:::carte ref=K10 kp=IA-201.C1:memoire titre="Le cœur de l'assistant"
Trois lignes, et ton programme sait discuter.
:::

:::classer ref=K12 kp=IA-201.C1:memoire titre="Il le lit, ou il le sait ?"
Deux sources possibles, et parfois aucune.
:::

:::carte ref=K11 kp=IA-201.C1:memoire titre="« Pareil, mais en anglais »"
Une demande simple, une réponse absurde.
:::

:::recap refs=P2,K08/3 kp=IA-201.C1:memoire titre="Compter les messages"
:::

## Trop long {#S4}

:::manipuler ref=K21 kp=IA-201.C1:limite modele=fonction famille=affine m=300 p=200 x=0 x_min=0 x_max=14 x_pas=1 y_min=0 y_max=4500 nom_x="échanges" nom_y="jetons envoyés" niveau=3200 sans=formule,racines masquer=antecedent titre="La conversation qui gonfle"
La personne continue de parler. Avance.
:::

:::exemple ref=K13/3 kp=IA-201.C1:limite pourquoi_apres=1 titre="La troisième question"
Consigne de 500 jetons, échanges de 250, question de 40.
--- etape but="Le passé" ---
Deux échanges terminés : $2 \times 250 = 500$.
--- etape but="Tout l'envoi" ---
$500 + 500 + 40 = 1040$ jetons.
:::

:::carte ref=K14 kp=IA-201.C1:limite titre="La facture entière"
Le dernier appel ne dit pas tout. Additionne-les.
:::

:::estompe ref=K15 kp=IA-201.C1:limite montrer=0 titre="Faire tenir dans 1 000"
**L'idée** : la consigne d'abord, puis le passé, du plus récent au plus ancien.
--- etape but="La place" ---
Retire ce qui part toujours.
--- etape but="Le tri" ---
Additionne tant que ça tient.
--- etape but="Le prix de la coupe" ---
Qu'as-tu perdu ?
:::

:::carte ref=K16 kp=IA-201.C1:limite titre="Couper sans trouer"
Le gros message du milieu pose un problème.
:::

:::carte ref=K17 kp=IA-201.C1:limite titre="L'intouchable"
Une seule chose ne se coupe pas.
:::

:::piege ref=K18 kp=IA-201.C1:limite confiance=oui titre="La limite géante"
L'argument plaît beaucoup aux équipes pressées.
--- apres ---
Comment le montrer à une équipe ? **Compare deux factures** : l'historique entier, puis le même coupé aux cinq derniers échanges.
:::

:::recap refs=P3,K13/1 kp=IA-201.C1:limite titre="Le poids du passé"
:::

## Lire l'étiquette {#S5}

:::carte ref=K24 kp=IA-201.C1:reponse titre="Un virement de 1 €"
La phrase a l'air normale. Presque.
:::

:::estompe ref=K22 kp=IA-201.C1:reponse montrer=0 titre="Tout ce que dit une réponse"
**L'idée** : lis l'étiquette avant le texte.
--- etape but="Est-elle entière ?" ---
Cherche la raison d'arrêt.
--- etape but="Combien a-t-elle pesé ?" ---
Les deux sens comptent.
--- etape but="Que faire ?" ---
Change quelque chose avant de recommencer.
:::

:::exemple ref=K19/3 kp=IA-201.C1:reponse pourquoi_apres=1 titre="900 jetons, combien de mots ?"
Un mot pèse 1,5 jeton dans ce modèle inventé.
--- etape but="Plus de mots, ou moins ?" ---
Moins, puisque chaque mot coûte plus d'un jeton.
--- etape but="Le calcul" ---
$900 \div 1.5 = 600$ mots.
:::

:::carte ref=K20 kp=IA-201.C1:reponse titre="Le programme lit pour toi"
Une condition, avant d'afficher.
:::

:::carte ref=K23 kp=IA-201.C1:reponse titre="N'accepter que la fin"
Il existe plusieurs mauvaises raisons d'arrêt.
:::

:::piege ref=K25 kp=IA-201.C1:reponse confiance=oui titre="Deux fois la même question"
Rien n'a changé entre les deux appels.
--- apres ---
Que vérifier, si les mots changent ? **Ce qui doit rester vrai** : le format, le prix, la longueur. Un prochain chapitre en fait une méthode.
:::

:::recap refs=P4,K19/1 kp=IA-201.C1:reponse titre="Place et longueur"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-201.C1:memoire titre="La question qui trie les candidats"
Beaucoup de gens utilisent un assistant. Peu savent dire ceci.
--- apres ---
On te demandera sans doute la suite : « et si la conversation est trop longue ? » **Tu as déjà la réponse** : couper, résumer, noter les faits à part.
:::

:::predire ref=K28 kp=IA-201.C1:limite titre="Lent et cher après une heure"
Le premier message partait en une seconde.
--- apres ---
Donne le chiffre qui frappe : **doubler la durée d'une discussion multiplie presque la facture par quatre**, si on renvoie tout.
:::

:::carte ref=K29 kp=IA-201.C1:reponse titre="Le journal des appels"
Assez pour comprendre, pas assez pour espionner.
:::

:::piege ref=K30 kp=IA-201.C1:roles confiance=oui titre="Le secret dans la consigne"
Le visiteur ne voit pas la consigne. Alors, pourquoi pas ?
--- apres ---
Où va le secret, alors ? **Dans le programme**, qui fait lui-même l'action protégée et ne donne au modèle que le résultat utile.
:::

:::recap refs=K08/2,K13/2 kp=IA-201.C1:limite titre="Avant d'envoyer"
:::
