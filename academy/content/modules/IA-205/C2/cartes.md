## Hier, vers quinze heures {#S1}

:::mission ref=K01 kp=IA-205.C2:noter retour=S2 titre="« N'importe quoi »"
Le message est poli, mais la personne est déçue.
--- apres ---
**Un journal répond à la place de ta mémoire.** Tu sauras quoi noter, suivre une demande d'étape en étape, cacher ce qui ne doit pas rester, et en tirer une décision.
:::

:::predire ref=K02 kp=IA-205.C2:masque titre="Tout noter"
Cinq millions de lignes, et rien n'est caché.
--- apres ---
Chaque ligne en plus aide un peu, et expose un peu. **On note des faits, pas des vies.**
:::

## Quoi noter ? {#S2}

:::classer ref=K03 kp=IA-205.C2:noter titre="À noter, ou pas ?"
Quelle panne cela expliquerait-il ?
:::

:::carte ref=K04 kp=IA-205.C2:noter titre="Avant et après l'appel"
Deux moments, et un numéro pour les relier.
:::

:::carte ref=K05 kp=IA-205.C2:noter titre="Une ligne, un évènement"
Un format que les programmes relisent sans effort.
:::

:::exemple ref=K06/3 kp=IA-205.C2:noter pourquoi_apres=1 titre="Cinquante mille demandes"
400 octets par ligne, pendant 30 jours.
--- etape but="Par jour" ---
$50000 \times 400 = 20$ millions d'octets, soit 20 Mo.
--- etape but="Par mois" ---
$20 \times 30 = 600$ Mo. La place n'est pas le problème : le contenu, si.
:::

:::piege ref=K07 kp=IA-205.C2:noter confiance=oui titre="Seulement les erreurs"
Le journal serait dix fois plus court.
--- apres ---
Comment repérer une réponse fausse ? **Avec sa trace, et un échantillon relu à la main.** Le code, lui, dit que tout va bien.
:::

:::recap refs=P1,K06/1 kp=IA-205.C2:noter titre="La ligne"
:::

## Suivre une demande {#S3}

:::estompe ref=K08 kp=IA-205.C2:trace figure=trace montrer=0 titre="La demande numéro 7"
**L'idée** : un numéro relie toutes les étapes.
--- etape but="Les étapes" ---
Quelles lignes portent ce numéro ?
--- etape but="Le temps" ---
Additionne leurs durées.
--- etape but="La plus longue" ---
Laquelle fait attendre ?
:::

:::exemple ref=K09/3 kp=IA-205.C2:trace pourquoi_apres=1 titre="Le temps perdu ailleurs"
1 600 ms en tout : 160 de recherche, 1 120 de modèle.
--- etape but="Ce qui reste" ---
$1600 - 160 - 1120 = 320$ ms.
--- etape but="La part" ---
$320 \div 1600 = 20\ \%$. Un cinquième de l'attente n'a pas encore de nom.
:::

:::carte ref=K10 kp=IA-205.C2:trace titre="Le temps par étape"
Cent demandes, et une seule question : où ?
:::

:::carte ref=K11 kp=IA-205.C2:trace titre="Deux à la fois"
Les lignes arrivent dans le désordre.
:::

:::carte ref=K12 kp=IA-205.C2:trace titre="La bonne information"
La réponse cite un tarif de l'an dernier.
:::

:::piege ref=K13 kp=IA-205.C2:trace confiance=oui titre="Douze appels"
La réponse était bonne. Le prix, beaucoup moins.
--- apres ---
Que faire de cette trace ? **La garder comme exemple**, et chercher à quel tour l'agent aurait pu s'arrêter.
:::

:::recap refs=P2,K09/1 kp=IA-205.C2:trace titre="La trace"
:::

## Ce qui ne doit pas rester {#S4}

:::estompe ref=K14 kp=IA-205.C2:masque montrer=2 titre="Cacher les adresses"
**L'idée** : on remplace, on ne supprime pas la phrase.
--- etape but="Reconnaître" ---
Des signes sans espace, un `@`, encore des signes.
--- etape but="Remplacer" ---
`re.sub` prend le motif, le remplaçant, puis le texte.
--- etape but="Écrire la ligne" ---
Quel motif prend toute l'adresse ?
:::

:::carte ref=K15 kp=IA-205.C2:masque titre="Un numéro à la place du nom"
La table est dans une autre base, bien gardée.
:::

:::exemple ref=K16/3 kp=IA-205.C2:masque pourquoi_apres=1 titre="Six mois de journal"
800 lignes par jour, 180 jours gardés.
--- etape but="Le compte" ---
$800 \times 180 = 144000$ lignes.
--- etape but="Et après ?" ---
Le nombre ne bouge plus : une journée entre, une journée sort.
:::

:::carte ref=K17 kp=IA-205.C2:masque titre="Deux durées"
Deux mois pour les conversations, davantage pour le journal.
:::

:::carte ref=K18 kp=IA-205.C2:masque titre="98 % de réussite"
Le masque est bon. Compte quand même.
:::

:::piege ref=K19 kp=IA-205.C2:masque confiance=oui titre="« C'est interne »"
La phrase clôt souvent la discussion.
--- apres ---
Quel test faire avant de noter ? **« Et si ce fichier était envoyé par erreur à un client ? »** Si la réponse te gêne, n'écris pas.
:::

:::recap refs=P3,K16/1 kp=IA-205.C2:masque titre="Ce qui reste"
:::

## Faire parler le journal {#S5}

:::carte ref=K20 kp=IA-205.C2:lire titre="La question du matin"
Avant le premier café, un seul nombre.
:::

:::exemple ref=K21/3 kp=IA-205.C2:lire pourquoi_apres=1 titre="D'un jour à l'autre"
6 pannes sur 400, puis 20 sur 800.
--- etape but="Deux taux" ---
$6 \div 400 = 1.5\ \%$ et $20 \div 800 = 2.5\ \%$.
--- etape but="La hausse" ---
Un point de plus. Trois fois plus de pannes, mais aussi deux fois plus de demandes.
:::

:::carte ref=K22 kp=IA-205.C2:lire titre="Depuis mardi"
Lundi, tout allait bien.
:::

:::manipuler ref=K23 kp=IA-205.C2:lire modele=fonction famille=affine m=5 p=0 x=0 x_min=0 x_max=16 x_pas=1 y_min=0 y_max=85 nom_x="semaines" nom_y="gigaoctets" niveau=60 sans=formule,racines masquer=antecedent titre="Le disque se remplit"
Avance semaine par semaine.
:::

:::carte ref=K24 kp=IA-205.C2:lire titre="v1 contre v2"
La nouvelle version est en ligne depuis ce matin.
:::

:::carte ref=K25 kp=IA-205.C2:lire titre="Personne ne le lit"
Il est complet, bien rangé, et oublié.
:::

:::piege ref=K26 kp=IA-205.C2:lire confiance=oui titre="Dix jours sans erreur"
Le tableau est tout vert, depuis dix jours.
--- apres ---
Comment éviter ce doute ? **Provoque une petite erreur chaque nuit**, et vérifie au matin qu'elle est dans le journal.
:::

:::recap refs=P4,K21/1 kp=IA-205.C2:lire titre="La lecture"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-205.C2:noter titre="Que notez-vous ?"
Une liste courte vaut mieux qu'une longue.
--- apres ---
Dis aussi **ce que tu ne notes pas** : c'est là que l'on t'attend.
:::

:::predire ref=K28 kp=IA-205.C2:trace titre="Une enquête"
On te donne un numéro et une heure.
--- apres ---
Termine par la suite logique : **la question rejoint ton jeu de test**. L'erreur ne reviendra pas en silence.
:::

:::carte ref=K29 kp=IA-205.C2:masque titre="Et nos clients ?"
La personne chargée des données lève la main.
:::

:::piege ref=K30 kp=IA-205.C2:lire confiance=oui titre="Un exemple, s'il te plaît"
Les grandes phrases n'aident plus.
--- apres ---
Et si tu n'as pas encore d'exemple ? **Lance ton moteur cent fois, lis le journal, et décris ce que tu as trouvé.** Une heure suffit.
:::

:::recap refs=K06/2,K21/2 kp=IA-205.C2:lire titre="Avant l'attente"
:::
