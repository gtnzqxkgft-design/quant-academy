## La clé qui reste {#S1}

:::mission ref=K01 kp=IA-102.C5:secret retour=S2 titre="Effacée, vraiment ?"
L'IA a mis la clé dans le code, et le code est parti en ligne.
--- apres ---
Une clé publiée est **une clé morte** : on la désactive, on en crée une autre, et on la range hors du code. Effacer la ligne vient après, et ne suffit jamais.
:::

:::predire ref=K02 kp=IA-102.C5:injection titre="Un nom vraiment bizarre"
Le programme attend un nom. On lui donne autre chose.
--- apres ---
Le visiteur n'a rien cassé. Il a **terminé la phrase du programme** à sa façon. Tout ce chapitre tient dans cette idée : qui écrit la commande ?
:::

## Un secret dans le code {#S2}

:::classer ref=K03 kp=IA-102.C5:secret titre="Secret, ou pas ?"
Demande-toi ce qu'un inconnu pourrait en faire.
:::

:::carte ref=K06 kp=IA-102.C5:secret titre="La bonne cachette"
Le programme en a besoin, le code non.
:::

:::exemple ref=K08/3 kp=IA-102.C5:secret pourquoi_apres=1 titre="Cinq chiffres"
Un robot essaie 500 codes par seconde.
--- etape but="Les codes possibles" ---
$10^5 = 100\,000$.
--- etape but="Le temps" ---
$100\,000 \div 500 = 200$ secondes.
:::

:::carte ref=K04 kp=IA-102.C5:secret titre="Le gardien"
Il relit chaque ligne avant l'envoi.
:::

:::carte ref=K05 kp=IA-102.C5:secret titre="Les premières minutes"
La clé est dehors. Le chronomètre tourne.
:::

:::piege ref=K07 kp=IA-102.C5:secret confiance=oui titre="« C'est privé »"
L'argument est fréquent, et presque convaincant.
--- apres ---
Comment vérifier un vieux projet ? Cherche dans **tout l'historique**, pas seulement dans la dernière version. Des outils gratuits savent le faire.
:::

:::recap refs=P1,K08/1 kp=IA-102.C5:secret titre="Un secret tient à peu"
:::

## Quand la donnée devient une commande {#S3}

:::estompe ref=K09 kp=IA-102.C5:injection montrer=0 figure=collage titre="Trois morceaux collés"
**L'idée** : le programme colle, et la base lit le tout comme une seule phrase.
--- etape but="Un visiteur ordinaire" ---
Colle les trois morceaux.
--- etape but="Un visiteur malin" ---
Colle de la même façon.
--- etape but="Le résultat" ---
Lis la condition comme la base la lit.
:::

:::carte ref=K10 kp=IA-102.C5:injection titre="Donner le nom à part"
Un point d'interrogation, et la valeur dans une autre enveloppe.
:::

:::exemple ref=K13/3 kp=IA-102.C5:injection pourquoi_apres=1 titre="1 200 clients, une seconde"
30 % ont laissé un numéro.
--- etape but="Ce que rend la requête" ---
Toute la table : 1 200 lignes.
--- etape but="Les numéros" ---
$1200 \times 30 \div 100 = 360$ numéros.
:::

:::carte ref=K12 kp=IA-102.C5:injection titre="Code, ou donnée ?"
Le même texte, trois destins.
:::

:::carte ref=K11 kp=IA-102.C5:injection titre="Le client L'Hermitte"
Un bogue minuscule, un seul client touché.
:::

:::piege ref=K14 kp=IA-102.C5:injection confiance=oui titre="Le mot interdit"
L'attaque utilisait `OR`. L'IA retire `OR`.
--- apres ---
Quelle est la bonne question ? Pas « quel mot interdire », mais **« pourquoi sa saisie touche-t-elle ma commande ? »**.
:::

:::recap refs=P2,K13/1 kp=IA-102.C5:injection titre="Deux enveloppes"
:::

## Une bibliothèque qui n'existe pas {#S4}

:::estompe ref=K15 kp=IA-102.C5:dependance montrer=0 titre="Trois noms inconnus"
**L'idée** : installer une bibliothèque, c'est lancer le code d'un inconnu.
--- etape but="Première" ---
Existe-t-elle ?
--- etape but="Deuxième" ---
Qui l'a écrite, et quand ?
--- etape but="Troisième" ---
En as-tu besoin ?
:::

:::carte ref=K16 kp=IA-102.C5:dependance titre="Une liste trop belle"
L'IA répond toujours avec la même assurance.
:::

:::exemple ref=K17/3 kp=IA-102.C5:dependance pourquoi_apres=1 titre="Un oui, dix-neuf équipes"
Elle en installe 3, qui en installent 5 chacune.
--- etape but="Les étages" ---
1, puis 3, puis $3 \times 5 = 15$.
--- etape but="Le total" ---
$1 + 3 + 15 = 19$.
:::

:::carte ref=K18 kp=IA-102.C5:dependance titre="La liste permise"
Beaucoup d'entreprises en tiennent une.
:::

:::carte ref=K19 kp=IA-102.C5:dependance titre="Lis lettre par lettre"
Dix lettres environ. Prends ton temps.
:::

:::piege ref=K20 kp=IA-102.C5:dependance confiance=oui titre="Version 2.4.1"
Un nom, un numéro, un exemple : tout y est.
--- apres ---
Pourquoi des pirates s'y intéressent-ils ? Un nom que les IA inventent **souvent** peut être publié par quelqu'un, avec un code malveillant dedans.
:::

:::recap refs=P3,K17/1 kp=IA-102.C5:dependance titre="Compter les étages"
:::

## Décider, et borner les dégâts {#S5}

:::manipuler ref=K21 kp=IA-102.C5:refuser modele=fonction famille=affine m=40 p=0 x=0 x_min=0 x_max=20 x_pas=0.5 y_min=0 y_max=800 nom_x="heures" nom_y="facture (€)" niveau=500 sans=formule,racines masquer=antecedent titre="La nuit de la clé volée"
Personne ne regarde. Avance les heures.
:::

:::estompe ref=K22 kp=IA-102.C5:refuser montrer=0 titre="Juste ce qu'il faut"
**L'idée** : un programme ne peut pas abîmer ce qu'il n'a pas le droit de toucher.
--- etape but="Les factures" ---
Que doit-il en faire ?
--- etape but="La messagerie" ---
Sa mission en parle-t-elle ?
--- etape but="Le ménage" ---
Compte les accès inutiles.
:::

:::exemple ref=K23/3 kp=IA-102.C5:refuser pourquoi_apres=1 titre="Une chance sur 400"
Un accident à 20 000 €.
--- etape but="Par mois, en moyenne" ---
$20\,000 \div 400 = 50$ €.
--- etape but="Par an" ---
$12 \times 50 = 600$ €. Une protection à 200 € vaut le coup.
:::

:::carte ref=K25 kp=IA-102.C5:refuser titre="Le plafond"
Le vol a eu lieu. Combien coûte-t-il vraiment ?
:::

:::carte ref=K24 kp=IA-102.C5:refuser titre="Par où commencer"
Quatre problèmes, une seule urgence.
:::

:::piege ref=K26 kp=IA-102.C5:refuser confiance=oui titre="Dans une heure"
Le client attend. Tout marche. Presque tout.
--- apres ---
Et si l'heure est trop courte ? **Livre en retard, et dis pourquoi.** Personne n'a jamais perdu un bon client pour avoir protégé ses données.
:::

:::recap refs=P4,K23/1 kp=IA-102.C5:refuser titre="Le coût moyen"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-102.C5:injection titre="Sans un mot technique"
On te demande d'être clair, pas savant.
--- apres ---
Entraîne-toi à voix haute. Savoir **expliquer un risque à un non-technicien** est une compétence rare, et très demandée.
:::

:::predire ref=K28 kp=IA-102.C5:dependance titre="La bibliothèque inconnue"
On vérifie si tu installes les yeux fermés.
--- apres ---
Une étude de 2025, menée sur seize modèles d'IA, décrit ces inventions comme courantes. Ce n'est donc pas une question piège : **cela t'arrivera**.
:::

:::carte ref=K29 kp=IA-102.C5:secret titre="Le mot de passe d'un collègue"
Une question sur ton tact autant que sur la sécurité.
:::

:::piege ref=K30 kp=IA-102.C5:refuser confiance=oui titre="Le code d'une IA, en service"
Les deux réponses extrêmes sont tentantes.
--- apres ---
Quelle phrase ajouter ? **« Et je sais expliquer chaque ligne. »** Puis tiens-toi prêt : on t'en montrera une.
:::

:::travail duree=60 titre="Ton outil, prêt à être montré"
Termine l'outil en ligne de commande de ce module, écrit avec un assistant. Passe-le au contrôle, puis présente-le.
--- grille ---
- Aucun secret dans le code, ni dans l'historique Git.
- Aucune saisie collée dans une commande ou une requête.
- Chaque bibliothèque est justifiée en une phrase, page officielle vue.
- Les essais des chapitres 3 et 4 passent tous.
- L'historique montre de petits changements, avec un message clair.
- Tu expliques trois lignes choisies au hasard, sans aide.
--- apres ---
C'est le premier projet du parcours que tu peux montrer. Ajoute une page qui dit ce que l'outil fait, ce qu'il ne fait pas, et ce que l'IA a écrit.
:::

:::recap refs=K08/2,K23/2 kp=IA-102.C5:refuser titre="Avant de livrer"
:::
