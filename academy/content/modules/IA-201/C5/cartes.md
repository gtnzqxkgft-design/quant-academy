## Quatre mille fois la même question {#S1}

:::mission ref=K01 kp=IA-201.C5:garder retour=S2 titre="Vous ouvrez à quelle heure ?"
La réponse tient en une ligne. La facture, non.
--- apres ---
On appelle cela **un cache** : une réserve de réponses déjà payées. L'idée est simple, les pièges sont ailleurs : reconnaître la même demande, jeter à temps, et ne pas donner à l'un la réponse de l'autre.
:::

:::predire ref=K02 kp=IA-201.C5:perimer titre="Pour toujours"
Plus aucun appel à payer. Le rêve ?
--- apres ---
Toute réserve demande donc **une date de péremption**. Tu apprendras à la choisir, et à jeter avant quand tu sais que la réponse a changé.
:::

## Garder une réponse {#S2}

:::classer ref=K03 kp=IA-201.C5:garder titre="Pour tous, pour un seul, pour personne"
Imagine que ton voisin pose la même question.
:::

:::carte ref=K20 kp=IA-201.C5:garder titre="Un dictionnaire suffit"
Suis les quatre questions.
:::

:::carte ref=K05 kp=IA-201.C5:garder titre="Le trajet d'une question"
Cinq gestes, dans l'ordre.
:::

:::manipuler ref=K21 kp=IA-201.C5:garder modele=fonction famille=affine m=-5 p=500 x=0 x_min=0 x_max=100 x_pas=5 y_min=0 y_max=520 nom_x="déjà vues (%)" nom_y="facture (€)" niveau=200 sans=formule,racines masquer=antecedent titre="La facture descend"
Plus les questions se répètent, moins tu paies.
:::

:::carte ref=K04 kp=IA-201.C5:garder titre="Compter avant de construire"
Que rapporterait une réserve ? Demande à ton journal.
:::

:::exemple ref=K08/3 kp=IA-201.C5:garder pourquoi_apres=1 titre="Deux cent mille questions"
4 € les mille, 25 % déjà vues.
--- etape but="Sans réserve" ---
$200 \times 4 = 800$ €.
--- etape but="Avec" ---
Il reste 75 % à payer : 600 €.
:::

:::carte ref=K13 kp=IA-201.C5:garder titre="Du temps, aussi"
Deux vitesses, et une moyenne.
:::

:::recap refs=P1,K08/1 kp=IA-201.C5:garder titre="Seulement les nouvelles"
:::

## La clé {#S3}

:::carte ref=K06 kp=IA-201.C5:cle titre="Pareil, ou pas pareil ?"
Pour toi, c'est évident. Pour Python…
:::

:::estompe ref=K22 kp=IA-201.C5:cle montrer=0 titre="Le journal du matin"
**L'idée** : deux textes, une clé, si la réponse doit être la même.
--- etape but="Le texte exact" ---
Cherche les vraies copies.
--- etape but="Sans majuscules" ---
Refais le compte.
--- etape but="Par le sens" ---
Trouve deux questions voisines et deux réponses différentes.
:::

:::piege ref=K07 kp=IA-201.C5:cle confiance=oui titre="La consigne qui ne change rien"
Tu l'as améliorée hier soir. Ce matin, tu regardes les réponses.
--- apres ---
Un bon réflexe quand « rien ne change » : **vider la réserve et réessayer**. Des heures de recherche s'arrêtent là.
:::

:::carte ref=K10 kp=IA-201.C5:cle titre="Fabriquer la clé"
Tout ce qui compte, dans l'ordre.
:::

:::exemple ref=K23/3 kp=IA-201.C5:cle pourquoi_apres=1 titre="Deux modèles, quatre consignes"
Et 25 questions différentes.
--- etape but="Pour un modèle" ---
$4 \times 25 = 100$ clés.
--- etape but="Pour les deux" ---
$2 \times 100 = 200$ clés.
:::

:::carte ref=K24 kp=IA-201.C5:cle figure=ordre titre="Le fixe et le variable"
Une autre réserve, chez le fournisseur cette fois.
:::

:::recap refs=P2,K23/1 kp=IA-201.C5:cle titre="Les combinaisons"
:::

## La date de péremption {#S4}

:::classer ref=K12 kp=IA-201.C5:perimer titre="Trois réponses, trois durées"
Combien de temps restera-t-elle vraie ?
:::

:::estompe ref=K09 kp=IA-201.C5:perimer montrer=0 titre="Le prix change à 10 h"
**L'idée** : la réserve regarde sa montre, pas le magasin.
--- etape but="Son âge" ---
Compte depuis le rangement.
--- etape but="Ce qu'on voit" ---
A-t-elle expiré ?
--- etape but="La fenêtre d'erreur" ---
Du changement à l'expiration.
:::

:::carte ref=K14 kp=IA-201.C5:perimer titre="Encore bonne ?"
Attention à la seconde exacte.
:::

:::exemple ref=K25/3 kp=IA-201.C5:perimer pourquoi_apres=1 titre="Dix minutes suffisent"
La question arrive sans arrêt.
--- etape but="Un jour en minutes" ---
$24 \times 60 = 1440$.
--- etape but="Les expirations" ---
$1440 \div 10 = 144$ appels, au lieu de milliers.
:::

:::carte ref=K11 kp=IA-201.C5:perimer titre="Deux fois par an"
Rare ne veut pas dire jamais.
:::

:::piege ref=K26 kp=IA-201.C5:perimer confiance=oui titre="Un an de réserve"
Le calcul de l'économie est juste.
--- apres ---
Au-delà d'une certaine durée, on ne gagne **presque plus rien** : la question revenait déjà dix fois par heure. Le risque, lui, continue de monter.
:::

:::recap refs=P3,K25/1 kp=IA-201.C5:perimer titre="Une fois par durée"
:::

## Ce qu'on ne garde pas {#S5}

:::estompe ref=K15 kp=IA-201.C5:risque montrer=0 titre="Le colis d'Alice"
**L'idée** : demande-toi toujours qui recevra la réponse gardée.
--- etape but="Le deuxième client" ---
Compare les deux clés.
--- etape but="La réparation" ---
Qu'est-ce qui distingue Alice de Bruno ?
--- etape but="Sans excès" ---
Toutes les questions en ont-elles besoin ?
:::

:::exemple ref=K16/3 kp=IA-201.C5:risque pourquoi_apres=1 titre="L'erreur copiée"
50 fois par heure, découverte après 6 heures.
--- etape but="Heure par heure" ---
50, 100, 150…
--- etape but="Le total" ---
$50 \times 6 = 300$ personnes.
:::

:::piege ref=K18 kp=IA-201.C5:risque confiance=oui titre="La panne rangée"
Le service a hoqueté dix secondes. Tout est revenu.
--- apres ---
Ne range que **des réponses contrôlées**. Une panne, une réponse coupée, un format faux : on les note dans le journal, jamais dans la réserve.
:::

:::carte ref=K19 kp=IA-201.C5:risque titre="Le gardien"
Il se tient devant la réserve.
:::

:::carte ref=K17 kp=IA-201.C5:risque titre="Une vieille réponse, un jour de panne"
Souviens-toi du plan de secours.
:::

:::recap refs=P4,K16/1 kp=IA-201.C5:risque titre="Combien l'ont lue ?"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-201.C5:garder titre="Moins cher, même modèle"
Ta première phrase doit porter l'idée.
--- apres ---
Ajoute ton chiffre : « dans notre journal, **un tiers des questions se répète** ». Une idée mesurée ne ressemble pas à une idée lue.
:::

:::predire ref=K28 kp=IA-201.C5:risque titre="Le danger"
On vérifie que tu ne vois pas que l'économie.
--- apres ---
Raconte l'histoire du colis : **la clé oubliait le client**. Un exemple précis reste en mémoire bien après l'entretien.
:::

:::carte ref=K29 kp=IA-201.C5:cle titre="La clé, en une phrase"
Ni trop courte, ni trop longue.
:::

:::piege ref=K30 kp=IA-201.C5:garder confiance=oui titre="Trois pour cent"
Tout le monde parle de réserves. Pourquoi pas nous ?
--- apres ---
Savoir **ne pas construire** est une compétence. Garde le calcul, et refais-le quand l'usage aura grandi.
:::

:::recap refs=K08/2,K25/2 kp=IA-201.C5:garder titre="Avant de construire"
:::
