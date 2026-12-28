## « Et si ? » {#S1}

:::mission ref=K01 kp=FIN-206.C5:repli retour=S6 titre="La question de la banquière"
Une seule ligne fait vivre tout ton plan : un contrat de 100 M€, pas encore signé.
--- apres ---
Tu sais maintenant répondre en trente secondes : l'événement, la caisse, la clause, la décision. Le modèle ne prédit rien. Il te laisse vivre la mauvaise année **avant** qu'elle arrive, quand il est encore temps de choisir.
:::

:::predire ref=K02 kp=FIN-206.C5:clause confiance=oui titre="Dix pour cent de moins"
Le contrat est perdu. L'usine tourne au ralenti.
--- apres ---
Les ventes ont baissé d'un dixième, et la caisse a perdu 13,5 M€. Les machines et la banque, elles, n'ont pas baissé.
:::

:::estompe ref=K03 kp=FIN-206.C5:clause montrer=1 parties=b,c titre="Refais le chemin"
Ventes 450, marge 16 %. Dotations 30, intérêts 10, impôt 25 %.
--- etape but="L'EBITDA" ---
$450 \times 0{,}16 = 72$ M€.
--- etape but="Le résultat net" ---
Retire les dotations et les intérêts, puis l'impôt.
--- etape but="La caisse" ---
Départ 30. BFR en hausse de 7,5. Machines 40, banque 40.
:::

## Une histoire, pas un pourcentage {#S2}

:::classer ref=K04 kp=FIN-206.C5:histoire titre="Est-ce une histoire ?"
Cherche l'événement qui relie les hypothèses.
--- apres ---
Un bon scénario tient en une phrase, et la phrase explique chaque nombre.
:::

:::piege ref=K05 kp=FIN-206.C5:histoire confiance=oui titre="Moins dix pour cent partout"
--- apres ---
Cherche ce qui peut casser dans **cette** entreprise : un client, un fournisseur, une machine, un retard.
:::

:::carte ref=K06/1 kp=FIN-206.C5:histoire lire=def-scenario titre="De la phrase au nombre"
« Un second contrat arrive » : croissance de 35 %, même marge.
:::

:::predire ref=K32 kp=FIN-206.C5:histoire confiance=oui titre="Pourquoi un scénario haut ?"
Si tout va mieux que prévu, où est le problème ?
--- apres ---
Beaucoup de jeunes entreprises meurent en grandissant : les commandes arrivent plus vite que l'argent.
:::

:::recap refs=K06/2,P1 kp=FIN-206.C5:histoire titre="Sans regarder"
:::

## Un modèle, trois avenirs {#S3}

:::carte ref=K07 kp=FIN-206.C5:selecteur figure=selecteur titre="La case qui fait tout basculer"
Trois colonnes d'hypothèses, une seule case active. Le modèle, lui, ne change pas.
:::

:::piege ref=K08 kp=FIN-206.C5:selecteur confiance=oui titre="Trois copies du fichier"
--- apres ---
Un modèle, plusieurs jeux d'hypothèses. Jamais plusieurs modèles.
:::

:::carte ref=K09 kp=FIN-206.C5:selecteur titre="Dans l'ordre"
Le tableur arrive tard : d'abord, on réfléchit.
:::

:::carte ref=K10 kp=FIN-206.C5:selecteur titre="La case oubliée"
Il est tard, tu appuies sur « envoyer ».
:::

## La caisse et la clause {#S4}

:::carte ref=K11/1 kp=FIN-206.C5:clause lire=def-clause titre="Le ratio que la banque surveille"
Combien d'années d'EBITDA faudrait-il pour rembourser toute la dette nette ?
:::

:::piege ref=K12 kp=FIN-206.C5:clause confiance=oui titre="Une caisse sous zéro"
--- apres ---
Dans le pire scénario, la caisse aggrave la dette au lieu de l'alléger.
:::

:::exemple ref=K13 kp=FIN-206.C5:clause pourquoi_apres=1 titre="La clause tient-elle ?"
Clause : la dette nette ne dépasse jamais 2 fois l'EBITDA.
--- etape but="Calculer le ratio" ---
Dette nette en haut, EBITDA en bas.
--- etape but="Mesurer ce qui manque" ---
On cherche la dette nette qui donnerait exactement 2.
:::

:::predire ref=K14 kp=FIN-206.C5:clause confiance=oui titre="Et si tout va bien ?"
Quarante millions de ventes en plus !
--- apres ---
Avec Orvaline, l'argent d'une vente de plus part tout entier dans les stocks et les clients. Il revient plus tard.
:::

:::piege ref=K15 kp=FIN-206.C5:clause confiance=oui figure=trois-caisses titre="La moyenne des trois"
--- apres ---
On regarde chaque courbe, une par une. La plus basse décide.
:::

:::recap refs=K11/2,P2 kp=FIN-206.C5:clause titre="Sans regarder"
:::

## Une hypothèse à la fois {#S5}

:::predire ref=K16 kp=FIN-206.C5:sensibilite confiance=oui titre="Laquelle ne compte pas ?"
Tout le monde discute de la croissance. Et si l'on discutait du mauvais nombre ?
--- apres ---
C'est vrai ici, en année 1, avec cette marge et ce délai. On ne le devine pas : on le **mesure**.
:::

:::carte ref=K17 kp=FIN-206.C5:sensibilite lire=def-sensibilite figure=tornade titre="Lire une tornade"
Chaque barre montre jusqu'où va la caisse quand une seule hypothèse bouge. On range les barres de la plus longue à la plus courte.
:::

:::manipuler ref=K18 kp=FIN-206.C5:sensibilite modele=fonction famille=affine m=3.75 p=-65 x=20 x_min=14 x_max=22 x_pas=1 nom_x="marge d'EBITDA" nom_y="caisse, fin d'année 1" unite_x=% unite_y=M€ sans=formule masquer=racines titre="Jusqu'où peut-on descendre ?"
Baisse la marge, point par point.
:::

:::estompe ref=K19 kp=FIN-206.C5:sensibilite montrer=1 parties=b titre="Une semaine de retard"
Ventes 500, caisse prévue 10. Les clients traînent.
--- etape but="Le prix d'un jour" ---
$\frac{500}{360} \approx 1{,}39$ M€ bloqués par jour de retard.
--- etape but="Le nombre de jours supportables" ---
Divise, puis arrondis du côté prudent.
:::

:::carte ref=K20 kp=FIN-206.C5:sensibilite titre="Deux outils, deux questions"
« Où est mon point faible ? » et « Que se passe-t-il si… ? »
:::

:::piege ref=K21 kp=FIN-206.C5:sensibilite confiance=oui titre="Le même pourcentage pour tous"
--- apres ---
Une barre n'a de sens que si sa variation est crédible.
:::

:::recap refs=K06/3,P3 kp=FIN-206.C5:sensibilite titre="Sans regarder"
:::

## Décider avant {#S6}

:::estompe ref=K24 kp=FIN-206.C5:repli montrer=1 parties=b,c titre="Le plan de repli"
On repousse 20 M€ de machines.
--- etape but="La caisse" ---
$-3{,}5 + 20 = 16{,}5$ M€.
--- etape but="Le ratio" ---
La dette reste à 160, l'EBITDA à 72.
--- etape but="Juger le plan" ---
La clause est à 2. Es-tu tranquille ?
:::

:::predire ref=K25 kp=FIN-206.C5:repli confiance=oui titre="Demander du temps à la banque"
Moins à rembourser cette année : la caisse respire.
--- apres ---
Étaler une dette donne du temps, pas de l'argent.
:::

:::classer ref=K26 kp=FIN-206.C5:repli titre="Quel levier répare quoi ?"
Demande-toi : la dette monte-t-elle aussi ?
--- apres ---
En réunion, donne toujours les deux effets d'un levier.
:::

:::carte ref=K27 kp=FIN-206.C5:repli titre="Quand appuyer sur le bouton ?"
Un plan sans déclencheur est un vœu.
:::

:::fichier nom=orvaline-scenarios.xlsx ref=K22 kp=FIN-206.C5:selecteur titre="À toi : trois scénarios" corrige=orvaline-scenarios-corrige.xlsx
Sur ordinateur, environ 40 minutes. Branche croissance et marge avec `=CHOISIR(Scénarios!$B$1;…)`, écris la dette nette et le ratio, puis fais tourner les trois scénarios et remplis la synthèse.
--- apres ---
Une case, et tout le modèle raconte une autre histoire. C'est cette case que l'on te demandera de bouger en réunion.
:::

:::carte ref=K23 kp=FIN-206.C5:repli titre="Teste ton plan dans le classeur"
Une seule ligne d'hypothèses à changer. Remets ensuite 40, 45 et 45.
:::

:::recap refs=K11/3,P4 kp=FIN-206.C5:repli titre="Sans regarder"
:::

## Comme en entretien {#S7}

:::exemple ref=K28 kp=FIN-206.C5:clause pourquoi_apres=1 titre="De tête, devant le jury"
Une société, un choc, une clause. Trois calculs, une phrase.
--- etape but="L'EBITDA après le choc" ---
Ventes : $200 \times 0{,}85 = 170$. Marge : $20 - 5 = 15$ %.
--- etape but="Le ratio" ---
Dette nette divisée par le nouvel EBITDA, puis on compare à 2,5.
:::

:::carte ref=K30 kp=FIN-206.C5:repli titre="Trente secondes"
Trois réponses justes sur le fond. Une seule aide à décider.
:::

:::pont ref=K31 kp=FIN-206.C5:sensibilite domaine=physique titre="Le pont et la clause"
Un ingénieur ne construit jamais un pont pour la charge prévue, exactement.
:::

:::carte ref=K29 kp=FIN-206.C5:clause titre="Relis ce candidat"
Trois phrases, une seule erreur.
:::

:::travail duree=30 titre="Le scénario bas d'une vraie société"
Choisis une société cotée que tu aimes. Lis ses « facteurs de risque » dans son document annuel, et garde un seul événement.
--- grille ---
- L'événement tient en une phrase, et il est propre à cette société.
- Deux ou trois hypothèses en découlent, chacune avec sa raison.
- Tu dis quel signal, visible tôt, annoncerait cet événement.
- Tu proposes une décision, avec son effet sur la caisse et sur la dette nette.
--- apres ---
Garde ce travail : bien raconté, c'est une très bonne réponse à « parlez-moi d'une entreprise que vous suivez ».
:::
