## L'alarme qui sonne {#S1}

:::mission ref=K01 kp=IA-304.C3:rare retour=S2 titre="Quatre-vingt-dix-neuf fois sur cent"
Une carte bancaire, un paiement, une alarme.
--- apres ---
**Quand un événement est rare, même un bon détecteur sonne surtout pour rien.** Ce qui compte : combien de fraudes trouvées, combien d'alertes pour cela, et le prix de chaque erreur.
:::

:::predire ref=K02 kp=IA-304.C3:cout titre="Cinquante alertes pour une fraude"
Sors ta calculatrice avant ton avis.
--- apres ---
Un détecteur se juge **en euros**, pas en politesse. Avec d'autres prix, la réponse changerait.
:::

## Quand c'est rare {#S2}

:::exemple ref=K03/3 kp=IA-304.C3:rare pourquoi_apres=1 titre="Quatre pour mille"
50 000 paiements, 4 fraudes sur 1 000, 90 % trouvées.
--- etape but="Les fraudes" ---
$50000 \times 4 \div 1000 = 200$.
--- etape but="Celles trouvées" ---
90 % de 200 : 180. Les 20 autres passent sans bruit. Personne ne les compte, sauf si on les cherche.
:::

:::estompe ref=K04 kp=IA-304.C3:rare figure=foule montrer=0 titre="La foule honnête"
**L'idée** : un petit % d'une foule fait encore une foule.
--- etape but="Toutes les alertes" ---
Les vraies et les fausses.
--- etape but="Les oubliées" ---
Celles qui n'ont pas sonné.
--- etape but="A-t-il souvent raison ?" ---
Les vraies, sur toutes les alertes.
:::

:::carte ref=K05 kp=IA-304.C3:rare titre="Le détecteur qui dort"
Une note superbe, sans rien faire.
:::

:::carte ref=K06 kp=IA-304.C3:rare titre="La précision"
Quand il sonne, a-t-il raison ?
:::

:::piege ref=K07 kp=IA-304.C3:rare confiance=oui titre="« 99,9 % »"
Le vendeur a mis le nombre en très gros.
--- apres ---
Comment répondre au vendeur ? **Demande la note d'un outil qui dit toujours « non ».** Elle est de 99,9 % aussi.
:::

:::recap refs=P1,K03/1 kp=IA-304.C3:rare titre="Le rare"
:::

## Bouger le seuil {#S3}

:::classer ref=K08 kp=IA-304.C3:seuil titre="De 80 à 50"
Trois nombres bougent. Dans quel sens ?
:::

:::exemple ref=K09/3 kp=IA-304.C3:seuil pourquoi_apres=1 titre="Quarante alertes de plus"
Seuil 80 : 300 alertes, 70 fraudes. Seuil 60 : 1 500 alertes, 100 fraudes.
--- etape but="Ce qui s'ajoute" ---
1 200 alertes, et 30 fraudes.
--- etape but="Pour chaque fraude de plus" ---
$1200 \div 30 = 40$ alertes. La moyenne, elle, dit 15 : elle cache le prix des dernières fraudes.
:::

:::carte ref=K10 kp=IA-304.C3:seuil titre="Le rappel"
Sur toutes les fraudes, combien en trouve-t-il ?
:::

:::carte ref=K11 kp=IA-304.C3:seuil titre="Zéro fraude manquée"
Un directeur te le demande. Est-ce possible ?
:::

:::estompe ref=K12 kp=IA-304.C3:seuil montrer=2 titre="Essayer un seuil"
**L'idée** : on garde ce qui atteint le seuil, puis on compte.
--- etape but="Garder" ---
Une condition sur le score.
--- etape but="Compter les alertes" ---
La longueur de la liste.
--- etape but="Compter les fraudes" ---
Une fraude vaut 1, un paiement honnête vaut 0 : la somme suffit.
:::

:::piege ref=K13 kp=IA-304.C3:seuil confiance=oui titre="« Le milieu »"
Cinquante, cela paraît juste.
--- apres ---
Par où commencer, alors ? **Par le prix d'une fraude manquée et celui d'une alerte.** Le seuil vient après.
:::

:::recap refs=P2,K10/2 kp=IA-304.C3:seuil titre="Le seuil"
:::

## Le seuil le moins cher {#S4}

:::exemple ref=K14/3 kp=IA-304.C3:cout pourquoi_apres=1 titre="Deux factures"
35 fraudes manquées à 180 €. 400 alertes à 6 €.
--- etape but="Les fraudes" ---
$35 \times 180 = 6300$ €.
--- etape but="Le total" ---
$6300 + 400 \times 6 = 8700$ €. La première facture se voit dans les comptes. La seconde se cache dans des heures de travail.
:::

:::estompe ref=K15 kp=IA-304.C3:cout montrer=0 titre="Haut, ou bas ?"
**L'idée** : le même calcul, deux fois.
--- etape but="Le seuil haut" ---
Beaucoup de manquées, peu d'alertes.
--- etape but="Le seuil bas" ---
Peu de manquées, beaucoup d'alertes.
--- etape but="Le choix" ---
Le total le plus petit.
:::

:::carte ref=K16 kp=IA-304.C3:cout titre="Combien d'alertes par fraude ?"
Une fraude évitée paie combien de vérifications ?
:::

:::carte ref=K17 kp=IA-304.C3:cout titre="Le creux"
La courbe descend, puis remonte.
:::

:::carte ref=K18 kp=IA-304.C3:cout titre="Le meilleur seuil"
Trois essais, un gagnant. Et si les prix changent ?
:::

:::piege ref=K19 kp=IA-304.C3:cout confiance=oui titre="« Ça ne coûte rien »"
La carte est refusée devant la caisse. La file attend.
--- apres ---
Comment chiffrer un client vexé ? **Compte les clients partis dans le mois qui suit une fausse alerte**, et compare avec les autres.
:::

:::recap refs=P3,K14/1 kp=IA-304.C3:cout titre="Le coût"
:::

## L'équipe, le client, le fraudeur {#S5}

:::carte ref=K20 kp=IA-304.C3:terrain titre="La pile du soir"
Derrière chaque alerte, il y a quelqu'un.
:::

:::carte ref=K21 kp=IA-304.C3:terrain titre="Cent vingt de trop"
Tous les jours. Que fais-tu lundi ?
:::

:::carte ref=K22 kp=IA-304.C3:terrain titre="Deux fois moins"
Rien n'a changé dans le programme.
:::

:::carte ref=K23 kp=IA-304.C3:terrain titre="Ce qu'il n'apprendra pas"
Il apprend avec des exemples. Lesquels manquent ?
:::

:::carte ref=K24 kp=IA-304.C3:terrain titre="« Pourquoi ma carte ? »"
Un client pressé, et peut-être un fraudeur qui écoute.
:::

:::carte ref=K25 kp=IA-304.C3:terrain titre="Dans quel ordre ?"
Le risque compte. Le montant aussi.
:::

:::piege ref=K26 kp=IA-304.C3:terrain confiance=oui titre="« Sans personne »"
Plus d'attente, plus d'équipe. Sur le papier, c'est tentant.
--- apres ---
Que montrer au client bloqué ? **Un numéro, une raison simple, et un moyen de dire « c'était moi »** en moins d'une minute.
:::

:::recap refs=P4,K20/2 kp=IA-304.C3:terrain titre="Le terrain"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-304.C3:rare titre="« Sept pour cent ? »"
Il fronce les sourcils. Tu restes calme.
--- apres ---
Compare toujours avec le hasard : **soixante-dix fois mieux que tirer un paiement au sort.**
:::

:::predire ref=K28 kp=IA-304.C3:seuil titre="« En français, s'il vous plaît »"
Le directeur n'a jamais entendu ces deux mots.
--- apres ---
Deux questions courtes. **Si la personne en face peut les répéter, tu as gagné.**
:::

:::carte ref=K29 kp=IA-304.C3:cout titre="« Et le seuil ? »"
La question qui montre si tu as vraiment travaillé.
:::

:::carte ref=K30 kp=IA-304.C3:terrain titre="« Dans six mois ? »"
En face, quelqu'un apprend.
:::

:::recap refs=K14/2,K03/2 kp=IA-304.C3:cout titre="Avant de partir"
:::
