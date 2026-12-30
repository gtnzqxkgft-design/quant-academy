## Un essai qui dit toujours oui {#S1}

:::mission ref=K01 kp=IA-102.C3:vide retour=S4 titre="Essai réussi"
La ligne est verte, l'IA est contente. Lis-la quand même.
--- apres ---
Un essai utile compare la fonction à **une réponse que tu connais déjà**, et il a échoué au moins une fois. Sans ces deux choses, le vert ne veut rien dire.
:::

:::predire ref=K02 kp=IA-102.C3:choisir titre="Trois essais, trois réussites"
Une erreur se cache dans la deuxième ligne.
--- apres ---
Les trois essais se ressemblaient : **que des nombres positifs**. Un bon essai cherche l'entrée que le code n'attendait pas.
:::

## Une entrée, une réponse {#S2}

:::estompe ref=K03 kp=IA-102.C3:essai montrer=0 titre="Lire un essai"
**L'idée** : j'affirme que cette entrée donne cette réponse.
--- etape but="L'entrée" ---
Ce que reçoit la fonction.
--- etape but="La réponse attendue" ---
Ce que tu as calculé, toi.
--- etape but="Et si c'est faux ?" ---
Imagine que `double(4)` renvoie 16.
:::

:::carte ref=K04 kp=IA-102.C3:essai titre="Fabrique ton essai"
Une seule ligne, sans `assert`.
:::

:::exemple ref=K05/3 kp=IA-102.C3:essai pourquoi_apres=1 titre="La réponse avant le code"
8 € de livraison, 2 articles à 35 €.
--- etape but="Les articles" ---
$2 \times 35 = 70$ €.
--- etape but="La réponse attendue" ---
$70 + 8 = 78$ €.
:::

:::carte ref=K06 kp=IA-102.C3:essai titre="L'essai d'abord"
Cinq gestes. L'un d'eux a l'air absurde.
:::

:::predire ref=K07 kp=IA-102.C3:essai titre="Lancer pour échouer"
La fonction est vide. Tu lances quand même.
--- apres ---
S'il passe à ce moment-là, **c'est l'essai qui est faux**. Tu viens de gagner une soirée.
:::

:::piege ref=K08 kp=IA-102.C3:essai confiance=oui titre="118, vraiment ?"
Le nombre est là, à l'écran. Il suffit de le recopier.
--- apres ---
Quand a-t-on le droit de recopier ? Quand tu veux seulement savoir **si quelque chose change**, sur un vieux programme dont on accepte déjà les résultats.
:::

:::recap refs=P1,K05/1 kp=IA-102.C3:essai titre="La réponse attendue"
:::

## Les essais qui démasquent {#S3}

:::estompe ref=K09 kp=IA-102.C3:choisir montrer=0 titre="Compter les mots"
**L'idée** : imaginer une erreur probable, puis chercher l'entrée qui la montre.
--- etape but="Un espace" ---
Coupe à l'espace.
--- etape but="Deux espaces de suite" ---
Coupe à chaque espace.
--- etape but="L'essai utile" ---
Où A et B se séparent-elles ?
:::

:::carte ref=K10 kp=IA-102.C3:choisir titre="Une liste d'essais"
Plusieurs couples, une seule boucle.
:::

:::exemple ref=K12/3 kp=IA-102.C3:choisir pourquoi_apres=1 titre="Faux 40 fois sur 100"
Deux essais, tirés au hasard.
--- etape but="Un essai passe à côté" ---
$100 - 40 = 60$ %.
--- etape but="Les deux passent à côté" ---
60 % de 60 % : 36 %.
:::

:::manipuler ref=K11 kp=IA-102.C3:choisir modele=fonction famille=exponentielle u0=100 taux=-0.1 x=0 x_min=0 x_max=40 x_pas=1 y_min=0 y_max=105 nom_x="essais au hasard" nom_y="l'erreur échappe (%)" niveau=5 sans=formule masquer=antecedent lettre=n titre="Essayer au hasard"
Une entrée sur dix donne un mauvais résultat.
:::

:::carte ref=K13 kp=IA-102.C3:choisir titre="Passer partout"
Suis le chemin d'un enfant, puis des autres.
:::

:::piege ref=K14 kp=IA-102.C3:choisir confiance=oui titre="100 %, en vert"
Le chiffre préféré des tableaux de bord.
--- apres ---
Ce chiffre est-il inutile ? Non : **à 40 %, tu sais que des lignes n'ont jamais été lues**. Il dit ce qui manque, jamais ce qui est juste.
:::

:::recap refs=P2,K12/1 kp=IA-102.C3:choisir titre="Bien choisis"
:::

## Les essais vides {#S4}

:::classer ref=K15 kp=IA-102.C3:vide titre="Utile, faible, ou toujours vrai"
Trois essais pour une fonction qui range une liste.
:::

:::exemple ref=K17/3 kp=IA-102.C3:vide pourquoi_apres=1 titre="Cinquante versions cassées"
Cinq passent tous tes essais.
--- etape but="Les versions attrapées" ---
$50 - 5 = 45$.
--- etape but="La note de tes essais" ---
$45 \div 50 = 90$ %.
:::

:::carte ref=K16 kp=IA-102.C3:vide titre="Casser pour vérifier"
Attention au sens : ici, un essai qui passe est une mauvaise nouvelle.
:::

:::carte ref=K18 kp=IA-102.C3:vide titre="Le silence"
Lis ligne par ligne, y compris les dernières.
:::

:::piege ref=K19 kp=IA-102.C3:vide confiance=oui titre="Le code et ses essais, livrés ensemble"
Vingt lignes de code, dix essais, tout passe.
--- apres ---
Faut-il refuser les essais d'une IA ? Non, elle pense à des cas que tu oublies. **Garde les entrées, recalcule les réponses.**
:::

:::recap refs=P3,K17/2 kp=IA-102.C3:vide titre="La note des essais"
:::

## Vérifier sans connaître la réponse {#S5}

:::estompe ref=K20 kp=IA-102.C3:propriete montrer=0 titre="Mille nombres à ranger"
**L'idée** : une propriété est une phrase vraie pour toutes les entrées.
--- etape but="Bien rangé" ---
Que dit chaque voisin ?
--- etape but="Rien de perdu" ---
Combien à la sortie ?
--- etape but="Une seule suffit-elle ?" ---
Pense à une fonction paresseuse.
:::

:::carte ref=K21 kp=IA-102.C3:propriete titre="Bien rangé, en code"
Un seul voisin mal placé, et c'est non.
:::

:::exemple ref=K22/3 kp=IA-102.C3:propriete pourquoi_apres=1 titre="Aller fois 1,5, retour fois 0,5"
On part de 100.
--- etape but="L'aller" ---
$100 \times 1{,}5 = 150$.
--- etape but="Le retour" ---
$150 \times 0{,}5 = 75$. On devait retomber sur 100.
:::

:::carte ref=K24 kp=IA-102.C3:propriete titre="Les nombres perdus"
L'aller-retour, essayé sur beaucoup de nombres.
:::

:::carte ref=K23 kp=IA-102.C3:propriete titre="Une phrase vraie pour tous les prix"
Tu ne connais pas la remise. Que sais-tu quand même ?
:::

:::piege ref=K25 kp=IA-102.C3:propriete confiance=oui titre="Mille essais au hasard"
Aucun échec. C'est énorme, mille.
--- apres ---
Comment bien faire ? **Les bords à la main, le reste au hasard.** Les deux se complètent.
:::

:::recap refs=P4,K22/1 kp=IA-102.C3:propriete titre="Aller, puis retour"
:::

## Comme en entretien {#S6}

:::predire ref=K26 kp=IA-102.C3:essai titre="La question la plus simple"
Elle vient souvent juste après ta démonstration.
--- apres ---
Ajoute toujours **une limite** : « je n'ai pas essayé les fichiers de plus d'un million de lignes ». C'est elle qui te rend crédible.
:::

:::carte ref=K27 kp=IA-102.C3:choisir titre="L'essai qui manque"
Deux essais justes, et un trou.
:::

:::carte ref=K28 kp=IA-102.C3:choisir titre="Pas le temps de tester"
Réponds avec des minutes.
:::

:::carte ref=K30 kp=IA-102.C3:propriete titre="Tester sans la réponse"
Cherche une phrase toujours vraie.
:::

:::piege ref=K29 kp=IA-102.C3:vide confiance=oui titre="Tout est vert"
L'équipe est fière de son écran.
--- apres ---
Comment le dire sans vexer ? Propose de le faire ensemble : **on casse une ligne, on regarde si l'écran devient rouge**. Une minute suffit.
:::

:::travail duree=45 titre="Les essais de ton outil"
Reprends le premier morceau de ton outil. Écris ses essais à la main, puis demande le code.
--- grille ---
- Cinq essais au moins, avec les réponses calculées à la main.
- Deux essais sont des cas limites écrits dans ton contrat.
- Tous les essais ont échoué une fois, avant que le code n'existe.
- Tu as cassé le code de trois façons : note combien sont attrapées.
- Une propriété vraie pour toutes les entrées est écrite en une phrase.
--- apres ---
Garde ces essais dans un fichier à part, relancé à chaque changement. Ils serviront dès le chapitre suivant, pour trouver un bogue.
:::

:::recap refs=K05/2,K12/2 kp=IA-102.C3:essai titre="Avant de demander le code"
:::
