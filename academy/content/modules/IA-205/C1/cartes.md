## Ça marche chez moi {#S1}

:::mission ref=K01 kp=IA-205.C1:echange retour=S2 titre="Un ami veut essayer"
Il est dans le train, avec son téléphone.
--- apres ---
**Un service est une porte : une adresse, des règles, une réponse.** Tu sauras lire ses codes, écrire son contrat, limiter les abus, et l'essayer sans payer le modèle.
:::

:::predire ref=K02 kp=IA-205.C1:contrat titre="Neuf cents euros"
Tu avais partagé l'adresse à trois amis.
--- apres ---
Une adresse publique appelle vite des visiteurs. **Chaque appel passe par ton compte** : il faut décider qui entre, et combien de fois.
:::

## Une demande, une réponse {#S2}

:::classer ref=K03 kp=IA-205.C1:echange titre="Trois codes"
Regarde le premier chiffre.
:::

:::carte ref=K04 kp=IA-205.C1:echange figure=porte titre="De la question à la réponse"
Une porte, puis un moteur.
:::

:::exemple ref=K05/3 kp=IA-205.C1:echange pourquoi_apres=1 titre="Huit cents demandes"
40 demandes fautives, 28 pannes.
--- etape but="Ce qui te concerne" ---
Les 28 codes 500 ou plus.
--- etape but="Le taux" ---
$28 \div 800 = 3.5\ \%$. Les 40 autres parlent des demandes, pas du service.
:::

:::carte ref=K06 kp=IA-205.C1:echange titre="On réessaie, ou pas ?"
Une règle courte pour l'application qui appelle.
:::

:::piege ref=K07 kp=IA-205.C1:echange confiance=oui titre="200, « Erreur »"
Le texte est honnête. Le code, lui, dit le contraire.
--- apres ---
Quel code choisir ? **Celui qui dit qui doit agir** : 4 pour celui qui appelle, 5 pour toi.
:::

:::recap refs=P1,K05/1 kp=IA-205.C1:echange titre="L'échange"
:::

## Le contrat du service {#S3}

:::classer ref=K08 kp=IA-205.C1:contrat titre="Accepté, ou refusé ?"
Deux champs, deux langues, rien d'autre.
:::

:::carte ref=K09 kp=IA-205.C1:contrat titre="Le contrôle à la porte"
Il passe avant tout le reste.
:::

:::carte ref=K10 kp=IA-205.C1:contrat titre="Un refus qui aide"
De l'autre côté, quelqu'un cherche depuis une heure.
:::

:::exemple ref=K11/3 kp=IA-205.C1:contrat pourquoi_apres=1 titre="Deux mille demandes"
10 % sont mal formées, un appel coûte 2,5 centimes.
--- etape but="Les refus" ---
$2000 \times 0.1 = 200$ demandes.
--- etape but="L'économie" ---
$200 \times 2.5 = 500$ centimes, soit 5 € par jour. Pour deux lignes de code.
:::

:::carte ref=K12 kp=IA-205.C1:contrat titre="Changer un nom"
Le nouveau est plus clair, c'est vrai.
:::

:::piege ref=K13 kp=IA-205.C1:contrat confiance=oui titre="« C'est mon application »"
Elle ne se trompe jamais, promis.
--- apres ---
Où faut-il contrôler ? **Dans le service, toujours.** Dans l'application aussi, si tu veux répondre plus vite à la personne.
:::

:::recap refs=P2,K11/1 kp=IA-205.C1:contrat titre="Le contrat"
:::

## Clé, débit, taille {#S4}

:::classer ref=K14 kp=IA-205.C1:limites titre="Trois verrous"
Chacun ferme une porte différente.
:::

:::exemple ref=K15/3 kp=IA-205.C1:limites pourquoi_apres=1 titre="Huit par seconde"
Limite : 120 par minute.
--- etape but="Le droit" ---
120 demandes, pas une de plus.
--- etape but="Le temps" ---
$120 \div 8 = 15$ secondes. Il attend ensuite que les plus vieilles sortent de la fenêtre.
:::

:::estompe ref=K16 kp=IA-205.C1:limites montrer=2 titre="La fenêtre qui glisse"
**L'idée** : seule la dernière minute compte.
--- etape but="L'âge d'une demande" ---
Maintenant, moins l'heure où elle est arrivée.
--- etape but="Le tri" ---
On ne garde que les récentes, puis on les compte.
--- etape but="Écrire la condition" ---
Lesquelles gardes-tu ?
:::

:::carte ref=K17 kp=IA-205.C1:limites titre="Où ranger la clé ?"
Ton ami t'envoie son code pour un coup d'œil.
:::

:::carte ref=K18 kp=IA-205.C1:limites titre="Le pire, au centime près"
Une limite donne un prix maximum.
:::

:::piege ref=K19 kp=IA-205.C1:limites confiance=oui titre="« 429 »"
Le message est un peu sec, et tu as envie d'aider.
--- apres ---
Que lui proposer ? **Attendre un peu entre deux demandes, ou une limite plus haute, avec un prix.** Dans cet ordre.
:::

:::recap refs=P3,K15/1 kp=IA-205.C1:limites titre="Les verrous"
:::

## Essayer le service {#S5}

:::classer ref=K20 kp=IA-205.C1:essai titre="Quel code attends-tu ?"
Décide avant d'envoyer.
:::

:::exemple ref=K21/3 kp=IA-205.C1:essai pourquoi_apres=1 titre="Onze essais"
4 champs, 6 clés fautives.
--- etape but="Les refus" ---
$4 + 6 = 10$ demandes qu'il doit refuser.
--- etape but="La réussite" ---
Plus une demande correcte : 11. Dix refus pour une réussite, c'est normal.
:::

:::carte ref=K22 kp=IA-205.C1:essai titre="Le vrai modèle ?"
Cent essais à chaque changement.
:::

:::manipuler ref=K23 kp=IA-205.C1:essai modele=fonction famille=affine m=4 p=0 x=0 x_min=0 x_max=14 x_pas=1 y_min=0 y_max=60 nom_x="secondes" nom_y="demandes traitées" niveau=36 sans=formule,racines masquer=antecedent titre="Trente-six d'un coup"
Avance seconde par seconde.
:::

:::estompe ref=K24 kp=IA-205.C1:essai montrer=2 titre="La porte entière"
**L'idée** : trois sorties, dans le bon ordre.
--- etape but="La clé d'abord" ---
Un inconnu n'apprend rien de plus.
--- etape but="Puis la question" ---
Une question vide s'arrête là.
--- etape but="Enfin le moteur" ---
Comment l'appelles-tu ?
:::

:::carte ref=K25 kp=IA-205.C1:essai titre="Le moteur plante"
Une question avec un caractère très rare.
:::

:::piege ref=K26 kp=IA-205.C1:essai confiance=oui titre="Une fois, ça marche"
La page affiche une belle réponse.
--- apres ---
Quel essai ajouter en premier ? **Dix demandes en même temps.** C'est là que se cachent les surprises.
:::

:::recap refs=P4,K21/1 kp=IA-205.C1:essai titre="Les essais"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-205.C1:echange titre="Une API, sans jargon"
La personne en face dirige les ventes.
--- apres ---
Ajoute ce que cela lui apporte : **« chaque application de l'entreprise peut poser la question »**.
:::

:::predire ref=K28 kp=IA-205.C1:contrat titre="Une demande mal formée"
La question a l'air petite.
--- apres ---
Elle cherche en fait ta rigueur. **Donne un exemple de message** : « champ `langue` absent ».
:::

:::carte ref=K29 kp=IA-205.C1:limites titre="Pas de facture surprise"
La directrice financière pose son stylo.
:::

:::piege ref=K30 kp=IA-205.C1:essai confiance=oui titre="Comment le savez-vous ?"
« Ça marche » ne suffira pas.
--- apres ---
Et quand un essai échoue ? **La nouvelle version ne part pas.** Une règle, sans exception.
:::

:::recap refs=K05/2,K15/2 kp=IA-205.C1:essai titre="Avant le journal"
:::
