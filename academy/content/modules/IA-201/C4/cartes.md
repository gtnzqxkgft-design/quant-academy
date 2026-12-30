## Deux centimes {#S1}

:::mission ref=K01 kp=IA-201.C4:mois retour=S3 titre="La démonstration à deux centimes"
Elle marche, elle plaît, elle ne coûte presque rien. On l'ouvre à tous.
--- apres ---
Un produit d'IA a **un coût à chaque usage**, contrairement à un site ordinaire. Tu sais maintenant le calculer, trouver ce qui pèse, et réduire l'attente.
:::

:::predire ref=K02 kp=IA-201.C4:attente titre="La même durée, vraiment ?"
Deux écrans, un chronomètre, la même réponse.
--- apres ---
On ne vit pas une durée, on vit **une attente**. Retiens les deux : le temps du premier mot, et le temps du dernier.
:::

## Le prix d'un appel {#S2}

:::classer ref=K03 kp=IA-201.C4:cout titre="Payé, ou gratuit ?"
Demande-toi si le modèle a lu, ou écrit.
:::

:::carte ref=K04 kp=IA-201.C4:cout titre="La formule"
Deux sens, deux prix, un million.
:::

:::exemple ref=K08/3 kp=IA-201.C4:cout pourquoi_apres=1 titre="Mille appels d'un coup"
1 500 jetons envoyés à 4 € le million, 200 reçus à 20 €.
--- etape but="L'envoi" ---
1,5 million, à 4 € : 6 €.
--- etape but="La réponse" ---
0,2 million, à 20 € : 4 €. En tout, 10 €.
:::

:::carte ref=K06 kp=IA-201.C4:cout titre="Mille jetons de moins"
De quel côté gagnes-tu le plus ?
:::

:::carte ref=K24 kp=IA-201.C4:cout titre="Dix fois moins cher"
L'offre est tentante. Une question manque.
:::

:::carte ref=K25 kp=IA-201.C4:cout titre="Le vrai prix"
Quelqu'un répare les erreurs. Compte-le.
:::

:::recap refs=P1,K08/1 kp=IA-201.C4:cout titre="Un appel, mille appels"
:::

## Du centime au budget {#S3}

:::manipuler ref=K21 kp=IA-201.C4:mois modele=fonction famille=affine m=0.02 p=0 x=0 x_min=0 x_max=4000 x_pas=100 y_min=0 y_max=80 nom_x="questions" nom_y="dépense (€)" niveau=50 sans=formule,racines masquer=antecedent titre="Le budget du mois"
Cinquante euros, pas un de plus. Avance.
:::

:::estompe ref=K09 kp=IA-201.C4:mois montrer=0 titre="La boutique"
**L'idée** : un appel, un jour, un mois, un client.
--- etape but="Un jour" ---
Passe des centimes aux euros.
--- etape but="Un mois" ---
Trente jours.
--- etape but="Un client" ---
Partage entre tous.
:::

:::carte ref=K20 kp=IA-201.C4:mois titre="Centimes, puis euros"
Suis les trois lignes.
:::

:::exemple ref=K23/3 kp=IA-201.C4:mois pourquoi_apres=1 titre="Un abonnement à 20 €"
400 appels à 3 centimes.
--- etape but="Ce que coûtent les appels" ---
$400 \times 3 = 1200$ centimes, soit 12 €.
--- etape but="Ce qui reste" ---
$20 - 12 = 8$ €.
:::

:::carte ref=K10 kp=IA-201.C4:mois titre="La discussion entière"
Chaque question traîne les précédentes.
:::

:::piege ref=K07 kp=IA-201.C4:mois confiance=oui titre="Un cinquième de centime"
Personne ne se baisse pour le ramasser.
--- apres ---
Prends un réflexe : **multiplie toujours par mille**. « Deux euros pour mille appels » se comprend, « 0,002 € » s'oublie.
:::

:::recap refs=P2,K23/1 kp=IA-201.C4:mois titre="Un mois, un client"
:::

## Le plus gros poste {#S4}

:::carte ref=K05 kp=IA-201.C4:poste titre="Dans l'ordre"
Quatre étapes, et rien au hasard.
:::

:::estompe ref=K22 kp=IA-201.C4:poste montrer=0 figure=postes titre="Qui coûte le plus ?"
**L'idée** : des jetons, puis des euros, puis une comparaison.
--- etape but="L'envoi" ---
Additionne ce que le modèle lit.
--- etape but="La réponse" ---
Attention au prix.
--- etape but="Le coupable" ---
Compare poste par poste, en euros.
:::

:::carte ref=K14 kp=IA-201.C4:poste titre="Le programme désigne"
Il compare les coûts, pas les noms.
:::

:::exemple ref=K13/3 kp=IA-201.C4:poste pourquoi_apres=1 titre="Moins 30 % sur l'envoi"
Facture de 1 000 €, dont 90 % d'envoi.
--- etape but="Ce qui change" ---
900 € deviennent 630 €.
--- etape but="Ce qui ne change pas" ---
Les 100 € de réponses. Total : 730 €.
:::

:::classer ref=K12 kp=IA-201.C4:poste titre="À chaque mal son remède"
Cherche la cause avant le remède.
:::

:::carte ref=K11 kp=IA-201.C4:poste titre="Quarante pour cent de plus"
Les visiteurs n'y sont pour rien.
:::

:::piege ref=K26 kp=IA-201.C4:poste confiance=oui titre="Deux jours de travail"
L'équipe est fière : la consigne est devenue toute petite.
--- apres ---
Avant de commencer, calcule **le gain maximal** : « même à zéro, combien je gagne ? » Si la réponse est minuscule, passe au poste suivant.
:::

:::recap refs=P3,K13/1 kp=IA-201.C4:poste titre="La nouvelle facture"
:::

## Le temps d'attendre {#S5}

:::estompe ref=K15 kp=IA-201.C4:attente montrer=0 titre="Du premier mot au dernier"
**L'idée** : un départ, puis une vitesse.
--- etape but="L'écriture" ---
Des jetons, et des jetons par seconde.
--- etape but="Le total" ---
Ajoute le départ.
--- etape but="Écrire moins" ---
Refais les deux calculs.
:::

:::carte ref=K17 kp=IA-201.C4:attente titre="Mot à mot"
Beaucoup d'assistants le font. Pourquoi ?
:::

:::exemple ref=K16/3 kp=IA-201.C4:attente pourquoi_apres=1 titre="900 jetons"
Départ : 2 secondes. Vitesse : 90 jetons par seconde.
--- etape but="L'écriture" ---
$900 \div 90 = 10$ secondes.
--- etape but="Le total" ---
$2 + 10 = 12$ secondes.
:::

:::carte ref=K19 kp=IA-201.C4:attente titre="Les appels trop lents"
Une part, pas un nombre.
:::

:::piege ref=K18 kp=IA-201.C4:attente confiance=oui titre="Deux secondes en moyenne"
Le chiffre est vrai. Les clients se plaignent quand même.
--- apres ---
Quel chiffre suivre, alors ? Le temps que **neuf appels sur dix** ne dépassent pas. Les exercices te font écrire ce calcul.
:::

:::recap refs=P4,K16/1 kp=IA-201.C4:attente titre="Départ et vitesse"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-201.C4:mois titre="Le prix de ton idée"
On veut un chiffre, et comment tu l'as obtenu.
--- apres ---
Prépare ce calcul pour **ton propre projet**. Un candidat qui connaît le coût de ce qu'il a construit sort du lot.
:::

:::predire ref=K28 kp=IA-201.C4:poste titre="Moitié moins cher"
Tout le monde a une idée. On cherche une méthode.
--- apres ---
Enchaîne avec un exemple : « la dernière fois, **l'historique pesait près de la moitié** ; je l'ai résumé ». C'est exactement ce que tu viens de faire.
:::

:::carte ref=K29 kp=IA-201.C4:attente titre="« C'est lent »"
Une plainte vague, deux réglages précis.
:::

:::piege ref=K30 kp=IA-201.C4:cout confiance=oui titre="Les prix baissent"
C'est souvent vrai. Est-ce une raison ?
--- apres ---
Suis deux courbes : **le prix d'un jeton, et le nombre de jetons**. Seul leur produit arrive sur la facture.
:::

:::recap refs=K08/2,K13/2 kp=IA-201.C4:poste titre="Le coût en deux calculs"
:::
