## Vendredi, 19 h {#S1}

:::mission ref=K01 kp=INFO-301.C5:script retour=S6 titre="Trois contrôles, un vendredi soir"
Tout le monde veut partir.
--- apres ---
Ce qui compte doit se lancer tout seul. Ce chapitre construit ce filet, du script jusqu'au serveur.
:::

:::predire ref=K02 kp=INFO-301.C5:script titre="Deux commandes en une"
Un linter et des essais.
--- apres ---
Un script de contrôle fait partie du projet. On l'écrit une fois, toute l'équipe s'en sert.
:::

## Une commande pour tout {#S2}

:::classer ref=K04 kp=INFO-301.C5:script titre="Qui voit quoi ?"
Trois défauts, trois surveillants.
:::

:::carte ref=K03 kp=INFO-301.C5:script lire=def-controle titre="Le premier script de contrôle"
Deux lignes suffisent.
:::

:::predire ref=K05 kp=INFO-301.C5:script titre="2, 10 ou 90 secondes"
Le script s'arrête au premier échec.
--- apres ---
Savoir vite. Un contrôle rapide en tête te rend la main presque aussitôt.
:::

:::carte ref=K06 kp=INFO-301.C5:script titre="Quatre lignes à ranger"
Le script complet.
:::

:::exemple ref=K07/1 kp=INFO-301.C5:script pourquoi_apres=1 titre="Est-ce rentable ?"
À la main : 2 minutes, 6 fois par jour. Écrire le script : 48 minutes.
--- etape but="Le temps perdu chaque jour" ---
$2 \times 6 = 12$ minutes.
--- etape but="Le temps à regagner" ---
48 minutes.
--- etape but="Le nombre de jours" ---
$48 \div 12 = 4$ jours. Ensuite, tout est gagné.
:::

:::recap refs=P1,K07/2 kp=INFO-301.C5:script titre="Le temps du script"
:::

## Vert ou rouge {#S3}

:::classer ref=K09 kp=INFO-301.C5:sortie titre="0, 1 et 127"
Trois nombres rendus par des commandes.
:::

:::piege ref=K08 kp=INFO-301.C5:sortie confiance=oui titre="Le linter se plaint, et pourtant"
Deux contrôles dans un script. Le premier échoue.
--- apres ---
Un script qui oublie un échec est pire que pas de script : il rassure à tort.
:::

:::estompe ref=K10 kp=INFO-301.C5:sortie montrer=2 titre="S'arrêter au premier échec"
**L'idée** : aucun échec ne doit passer inaperçu.
--- etape but="Le problème" ---
Le code du script est celui de la dernière commande.
--- etape but="Ce que l'on veut" ---
Dès qu'une commande échoue, le script s'arrête avec son code.
--- etape but="La ligne à ajouter" ---
Tout en haut, avant le premier contrôle.
:::

:::carte ref=K12 kp=INFO-301.C5:sortie lire=def-sortie titre="Le droit de partir"
Un envoi qui dépend du contrôle.
:::

:::piege ref=K13 kp=INFO-301.C5:sortie confiance=oui titre="« || true »"
Une petite ligne, trouvée dans beaucoup de scripts.
--- apres ---
On l'écrit un soir pour « débloquer », et elle reste des années. Cherche-la quand tu relis.
:::

:::recap refs=P2,K11/1 kp=INFO-301.C5:sortie titre="Lancés, ou pas"
:::

## Avant chaque commit {#S4}

:::predire ref=K14 kp=INFO-301.C5:crochet titre="Sans y penser"
Tu tapes `git commit`, et le contrôle part.
--- apres ---
Git cherche ses crochets dans `.git/hooks`. S'il y trouve `pre-commit`, il le lance d'abord.
:::

:::carte ref=K15 kp=INFO-301.C5:crochet lire=def-crochet titre="Le commit refusé"
Un essai échoue. Git doit dire non.
:::

:::predire ref=K17 kp=INFO-301.C5:crochet titre="Quatre minutes à chaque fois"
Un crochet très complet.
--- apres ---
Un bon crochet dure quelques secondes : la forme, les types, deux ou trois essais rapides.
:::

:::piege ref=K16 kp=INFO-301.C5:crochet confiance=oui titre="La collègue qui clone"
Le crochet marche chez toi.
--- apres ---
Un crochet aide une personne. Il ne protège pas une équipe.
:::

:::recap refs=P3,K18/1 kp=INFO-301.C5:crochet titre="Refusés, forcés, patients"
:::

## La machine qui vérifie toujours {#S5}

:::predire ref=K19 kp=INFO-301.C5:continu titre="Un endroit où tout passe"
Pas de crochet ici, un crochet sauté là.
--- apres ---
**Intégration continue** : une machine reçoit chaque envoi, lance le contrôle, et répond vert ou rouge.
:::

:::carte ref=K20 kp=INFO-301.C5:continu titre="Après git push"
Cinq étapes, sans personne.
:::

:::classer ref=K21 kp=INFO-301.C5:continu titre="Quand, où, quoi"
Trois lignes d'un fichier GitHub Actions.
:::

:::piege ref=K22 kp=INFO-301.C5:continu confiance=oui titre="« Chez moi, ça marche »"
Vert ici, rouge là-bas.
--- apres ---
La machine neuve joue le rôle de la collègue qui vient d'arriver : elle n'a que le dépôt.
:::

:::carte ref=K23 kp=INFO-301.C5:continu lire=def-continu titre="Rien ne doit manquer"
Un fichier changé, un fichier nouveau.
:::

:::carte ref=K24 kp=INFO-301.C5:continu titre="main est rouge"
Trois personnes attendent.
:::

:::carte ref=K27 kp=INFO-301.C5:continu titre="La clé de la base"
Le contrôle en a besoin.
:::

:::recap refs=P4,K26/1 kp=INFO-301.C5:continu titre="Fausses alertes"
:::

## Comme en entretien {#S6}

:::estompe ref=K32 kp=INFO-301.C5:continu montrer=2 titre="Tous les échecs d'un coup"
**L'idée** : tout lancer, et se souvenir d'un échec.
--- etape but="Au départ" ---
`R=0` : rien n'a échoué.
--- etape but="Après le linter" ---
`|| R=1` : s'il échoue, on le note, et on continue.
--- etape but="Après les essais" ---
La même note, puis le script rend `R`.
:::

:::carte ref=K25 kp=INFO-301.C5:continu titre="L'essai capricieux"
Vert, vert, rouge, vert.
:::

:::carte ref=K31 kp=INFO-301.C5:crochet titre="Ici ou là-bas ?"
Un choix souvent discuté.
:::

:::piege ref=K28 kp=INFO-301.C5:continu confiance=oui titre="Tout est vert"
Le changement est-il juste ?
--- apres ---
Le vert dit : « rien de ce que je surveille n'a cassé ». À toi de surveiller les bonnes choses.
:::

:::carte ref=K29 kp=INFO-301.C5:continu titre="Rien de cassé ?"
La réponse tient en trois filets.
:::

:::recap refs=K18/2,K26/2 kp=INFO-301.C5:continu titre="Minutes et alertes"
:::
