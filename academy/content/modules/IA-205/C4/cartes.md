## Rien n'a changé, et pourtant {#S1}

:::mission ref=K01 kp=IA-205.C4:derive retour=S2 titre="Trois mois plus tard"
Le même code, la même consigne, le même modèle.
--- apres ---
**Un système en ligne vieillit même si on n'y touche pas.** Tu sauras d'où vient le changement, comment le mesurer, quand sonner l'alerte, et quoi faire ensuite.
:::

:::predire ref=K02 kp=IA-205.C4:alerte titre="Deux cents alertes"
Les trois utiles sont bien là, quelque part.
--- apres ---
Trop d'alertes ou aucune, le résultat est le même : **personne ne regarde**.
:::

## Ce qui change sans prévenir {#S2}

:::classer ref=K03 kp=IA-205.C4:derive figure=sources titre="Trois sources"
Le moteur est au milieu, et il ne bouge pas.
:::

:::exemple ref=K04/3 kp=IA-205.C4:derive pourquoi_apres=1 titre="Quinze points de moins"
De 95 à 80 %, sur 800 questions par jour.
--- etape but="La baisse" ---
$95 - 80 = 15$ points.
--- etape but="Les personnes" ---
$800 \times 0.15 = 120$ mauvaises réponses de plus, chaque jour.
:::

:::carte ref=K05 kp=IA-205.C4:derive titre="Une règle pour la baisse"
Écrite avant de regarder les chiffres.
:::

:::carte ref=K06 kp=IA-205.C4:derive titre="91 %, et des plaintes"
Le jeu de test date du lancement.
:::

:::piege ref=K07 kp=IA-205.C4:derive confiance=oui titre="« Tout est figé »"
La version du modèle est écrite en dur, c'est bien fait.
--- apres ---
Comment garder les documents à jour ? **Une date sur chacun, et une liste de ceux qui expirent ce mois-ci.** Le plus simple marche très bien.
:::

:::recap refs=P1,K04/1 kp=IA-205.C4:derive titre="Les sources"
:::

## Mesurer un changement {#S3}

:::estompe ref=K08 kp=IA-205.C4:ecart montrer=0 titre="De mars à avril"
**L'idée** : comparer deux répartitions, ligne par ligne.
--- etape but="Le plus grand écart" ---
Dans un sens ou dans l'autre.
--- etape but="En points" ---
La part d'avril, moins celle de mars.
--- etape but="La suite" ---
De quoi as-tu besoin pour répondre à ces demandes ?
:::

:::carte ref=K09 kp=IA-205.C4:ecart titre="Un seul nombre par semaine"
Des hausses et des baisses, mélangées.
:::

:::exemple ref=K10/3 kp=IA-205.C4:ecart pourquoi_apres=1 titre="Sans réponse"
50 sur 2 500, puis 140 sur 2 000.
--- etape but="Deux parts" ---
$50 \div 2500 = 2\ \%$ et $140 \div 2000 = 7\ \%$.
--- etape but="La hausse" ---
Cinq points de plus. C'est souvent le premier signe d'un sujet nouveau.
:::

:::carte ref=K11 kp=IA-205.C4:ecart titre="Deux sur dix"
Il est 8 h 20, le service vient d'ouvrir.
:::

:::carte ref=K12 kp=IA-205.C4:ecart titre="Un mois pas comme les autres"
Les retours triplent. Est-ce une dérive ?
:::

:::piege ref=K13 kp=IA-205.C4:ecart confiance=oui titre="« La moyenne est stable »"
88 % en mars, 88 % en avril.
--- apres ---
Quel tableau demander ? **La justesse par sujet, avec le nombre de demandes.** Une ligne rouge s'y voit tout de suite.
:::

:::recap refs=P2,K10/1 kp=IA-205.C4:ecart titre="L'écart"
:::

## Une alerte utile {#S4}

:::classer ref=K14 kp=IA-205.C4:alerte titre="Réveiller quelqu'un ?"
Demande-toi ce que cette personne pourrait faire.
:::

:::exemple ref=K15/3 kp=IA-205.C4:alerte pourquoi_apres=1 titre="Vingt heures par semaine"
250 alertes, 10 utiles, 5 minutes chacune.
--- etape but="Les inutiles" ---
$250 - 10 = 240$ alertes.
--- etape but="Le temps" ---
$240 \times 5 = 1200$ minutes, soit 20 heures. La moitié d'un emploi, pour rien.
:::

:::estompe ref=K16 kp=IA-205.C4:alerte montrer=2 titre="Trois mesures de suite"
**L'idée** : un pic isolé ne réveille personne.
--- etape but="Les trois dernières" ---
`taux[-3:]` les prend, dans l'ordre.
--- etape but="Toutes, ou une seule ?" ---
`all` les veut toutes, `any` se contente d'une.
--- etape but="Écrire la condition" ---
Que doit vérifier chacune ?
:::

:::carte ref=K17 kp=IA-205.C4:alerte titre="Où mettre le seuil ?"
Trois mois de journal sont sous tes yeux.
:::

:::carte ref=K18 kp=IA-205.C4:alerte titre="Du normal à l'alerte"
Un service sain a aussi ses petites pannes.
:::

:::carte ref=K19 kp=IA-205.C4:alerte titre="Trois heures du matin"
Tu lis ce message d'un seul œil.
:::

:::piege ref=K20 kp=IA-205.C4:alerte confiance=oui titre="« Sur tout »"
Qui oserait refuser plus de sécurité ?
--- apres ---
Combien d'alertes garder pour commencer ? **Trois : les pannes, l'attente, le coût.** Tu en ajouteras quand une panne t'aura échappé.
:::

:::recap refs=P3,K15/1 kp=IA-205.C4:alerte titre="L'alerte"
:::

## Quand ça sonne {#S5}

:::carte ref=K21 kp=IA-205.C4:reagir titre="Quatre gestes"
Le téléphone vibre. Respire.
:::

:::classer ref=K22 kp=IA-205.C4:reagir titre="Un remède par source"
Répare ce qui a bougé, laisse le reste.
:::

:::manipuler ref=K23 kp=IA-205.C4:reagir modele=fonction famille=affine m=-2 p=92 x=0 x_min=0 x_max=12 x_pas=1 y_min=60 y_max=100 nom_x="semaines" nom_y="bonnes réponses, %" niveau=80 sans=formule,racines masquer=antecedent titre="La lente descente"
Avance semaine par semaine.
:::

:::carte ref=K24 kp=IA-205.C4:reagir titre="Trois niveaux"
Décidés à l'avance, au calme.
:::

:::carte ref=K25 kp=IA-205.C4:reagir titre="Trente réponses, le vendredi"
Un quart d'heure, un café, aucun tableau.
:::

:::piege ref=K26 kp=IA-205.C4:reagir confiance=oui titre="Corriger en ligne"
La nouvelle phrase a l'air bien meilleure.
--- apres ---
Et si c'est vraiment urgent ? **On revient à la version d'avant**, qui est connue. Puis on prépare la correction sans courir.
:::

:::recap refs=P4,K04/2 kp=IA-205.C4:reagir titre="La réaction"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-205.C4:derive titre="Pourquoi surveiller ?"
Il a l'air sincèrement étonné.
--- apres ---
Donne un exemple d'une ligne : **« un tarif change le lundi, et la réponse est fausse le lundi »**.
:::

:::predire ref=K28 kp=IA-205.C4:ecart titre="Les questions changent"
Une méthode, pas une impression.
--- apres ---
Ajoute le geste qui suit : **« et les sujets nouveaux entrent dans le jeu de test »**.
:::

:::carte ref=K29 kp=IA-205.C4:alerte titre="Les fausses alertes"
L'équipe d'avant en recevait mille par jour.
:::

:::piege ref=K30 kp=IA-205.C4:reagir confiance=oui titre="Raconte une alerte"
On attend une histoire courte, avec une fin.
--- apres ---
Que montre cette histoire ? **Que tu sais arrêter une panne avant de l'expliquer.** Peu de candidats le disent dans cet ordre.
:::

:::recap refs=K10/2,K18/2 kp=IA-205.C4:reagir titre="Avant de publier"
:::
