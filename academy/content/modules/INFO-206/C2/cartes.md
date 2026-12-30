## Cinq cent quatre-vingt-huit absentes {#S1}

:::mission ref=K01 kp=INFO-206.C2:bilan retour=S2 titre="588 absentes"
Aucun message d'erreur. Le rapport est propre, et tout le monde est content.
--- apres ---
**Un bon pipeline compte ce qu'il jette.** Il contrôle avant d'écrire, il range par clé, et il redonne le même nombre sur une machine vide.
:::

:::predire ref=K02 kp=INFO-206.C2:reproduire titre="0,184 ou 0,186 ?"
Les deux écrans sont côte à côte.
--- apres ---
**Le code ne suffit pas à fixer un résultat.** Il faut aussi les versions des outils, la graine du hasard et l'ordre des fichiers.
:::

## Aucune ligne ne disparaît {#S2}

:::exemple ref=K03/3 kp=INFO-206.C2:bilan pourquoi_apres=1 titre="Le compte est bon"
12 000 lignes, 150 doublons, 80 sans prix, 20 dates impossibles.
--- etape but="Les rejets" ---
$150 + 80 + 20 = 250$ lignes, chacune avec sa raison.
--- etape but="Ce qui reste" ---
$12\,000 - 250 = 11\,750$. Le programme compte la base. S'il trouve 11 749, il s'arrête.
:::

:::carte ref=K04 kp=INFO-206.C2:bilan titre="Une ligne discrète"
Elle tient en dix caractères. Tout le monde l'écrit.
:::

:::carte ref=K06 kp=INFO-206.C2:bilan titre="Deux tas"
Cinq textes lus dans un fichier. Certains sont des nombres.
:::

:::estompe ref=K05 kp=INFO-206.C2:bilan montrer=2 titre="Le bilan"
**L'idée** : une seule fonction juge les lignes, et l'on compte ses réponses.
--- etape but="Le compteur" ---
Un compte par réponse.
--- etape but="La mise à jour" ---
Un de plus, à partir de zéro.
--- etape but="Le jugement" ---
À qui demande-t-on la raison ?
:::

:::carte ref=K08 kp=INFO-206.C2:bilan titre="Un matin, plus de rejets"
Le programme n'a pas changé. Les lignes, si.
:::

:::piege ref=K07 kp=INFO-206.C2:bilan confiance=oui titre="« Elles gênaient »"
Le calcul bloquait. Maintenant, il passe.
--- apres ---
Et si l'on hésite sur une ligne ? **On la garde, avec une marque.** Le calcul se fait avec et sans elle, et le rapport donne les deux nombres.
:::

:::recap refs=P1,K03/1 kp=INFO-206.C2:bilan titre="Le compte des lignes"
:::

## Contrôler entre les étapes {#S3}

:::exemple ref=K09/3 kp=INFO-206.C2:controle pourquoi_apres=1 titre="Un seuil, écrit à froid"
6 000 lignes. Règle : pas plus de 0,5 % de rejets.
--- etape but="Le seuil en lignes" ---
$6\,000 \times 0{,}5 / 100 = 30$ rejets au plus.
--- etape but="La décision" ---
31 rejets, et tout s'arrête. Le rapport d'hier reste en place, avec sa date.
:::

:::classer ref=K10 kp=INFO-206.C2:controle titre="Arrêter, ou signaler ?"
Trois surprises, un matin.
:::

:::carte ref=K11 kp=INFO-206.C2:controle titre="La virgule baladeuse"
101, puis 1,01, puis 102.
:::

:::carte ref=K13 kp=INFO-206.C2:controle titre="Trop peu de lignes"
Deux fichiers, un même contrôle.
:::

:::carte ref=K12 kp=INFO-206.C2:controle lire=def-controle titre="Un gardien silencieux"
Six mois sans un mot. Dort-il ?
:::

:::piege ref=K14 kp=INFO-206.C2:controle confiance=oui titre="« C'est passé »"
Le seuil était à 2 %. Il est maintenant à 10 %.
--- apres ---
Quand a-t-on le droit de changer un seuil ? **Un autre jour, avec une raison écrite.** Jamais au moment où il bloque, et jamais en silence.
:::

:::recap refs=P2,K09/1 kp=INFO-206.C2:controle titre="Les contrôles"
:::

## Ranger sans doubler {#S4}

:::exemple ref=K15/3 kp=INFO-206.C2:base pourquoi_apres=1 titre="Relancer sans peur"
50 titres, 20 jours, deux passages.
--- etape but="Le premier passage" ---
$50 \times 20 = 1\,000$ lignes.
--- etape but="Le second" ---
Chaque ligne trouve sa clé déjà là, et la remplace. Toujours 1 000 lignes. Sans clé, il y en aurait 2 000, et chaque somme serait doublée.
:::

:::carte ref=K16 kp=INFO-206.C2:base titre="Le bon ordre"
Cinq étapes, et un gardien à placer.
:::

:::carte ref=K18 kp=INFO-206.C2:base titre="Deux lundis"
Un prix, puis sa correction.
:::

:::estompe ref=K17 kp=INFO-206.C2:base montrer=2 titre="Les jours qui manquent"
**L'idée** : on part de ce que l'on attendait.
--- etape but="Les présents" ---
Un ensemble, pour répondre vite.
--- etape but="Le parcours" ---
Un par un, les jours attendus.
--- etape but="Le tri" ---
Lesquels garde-t-on ?
:::

:::carte ref=K19 kp=INFO-206.C2:base titre="La panne"
Trois secondes d'écriture. La lumière s'éteint à la deuxième.
:::

:::piege ref=K20 kp=INFO-206.C2:base confiance=oui titre="« J'ajoute à la fin »"
Simple, rapide, et juste depuis un an.
--- apres ---
Comment voir un doublon déjà présent ? **Compte les lignes, puis les clés différentes.** Si les deux nombres diffèrent, une relance a laissé des traces.
:::

:::recap refs=P3,K15/1 kp=INFO-206.C2:base titre="La base"
:::

## Le même résultat ailleurs {#S5}

:::exemple ref=K21/3 kp=INFO-206.C2:reproduire pourquoi_apres=1 titre="Six outils, deux versions"
Six outils, et seulement deux versions possibles pour chacun.
--- etape but="Le compte" ---
$2^6 = 64$ mélanges.
--- etape but="Le remède" ---
Un fichier de six lignes donne le nom et la version exacte de chaque outil. Il ne reste qu'un mélange, le même pour tous.
:::

:::classer ref=K22 kp=INFO-206.C2:reproduire titre="Quel remède ?"
Trois fuites, trois bouchons.
:::

:::manipuler modele=fonction famille=exponentielle ref=K25 kp=INFO-206.C2:reproduire titre="Un outil de plus" u0=1 taux=3 x=0 x_min=0 x_max=6 x_pas=1 y_min=0 y_max=1200 nom_x="outils" nom_y="mélanges possibles" niveau=1024 sans=formule masquer=antecedent
Ajoute les outils un par un. Quand arrives-tu au trait ?
--- apres ---
**Chaque outil multiplie les mélanges.** Avec dix outils, on dépasse le million. Et un seul mélange a été testé : le tien.
:::

:::carte ref=K23 kp=INFO-206.C2:reproduire titre="Deux jumeaux"
La même graine. Puis l'un prend de l'avance.
:::

:::carte ref=K24 kp=INFO-206.C2:reproduire titre="Jusqu'à aujourd'hui"
Un mot simple, et une date qui bouge.
:::

:::piege ref=K26 kp=INFO-206.C2:reproduire confiance=oui titre="« Dix fois pareil »"
Dix lancements, dix fois le même nombre.
--- apres ---
Pas d'autre machine sous la main ? **Un service en ligne en prête une neuve**, à chaque envoi du code. Tu l'as vu avec les tests automatiques.
:::

:::recap refs=P4,K21/1 kp=INFO-206.C2:reproduire titre="Reproduire"
:::

## Comme un quant {#S6}

:::predire ref=K27 kp=INFO-206.C2:bilan titre="« Combien, et pourquoi ? »"
Il a vu ton graphique. Il s'intéresse à ce qui n'y est pas.
--- apres ---
Apprends **trois nombres de ton projet** : les lignes reçues, les lignes gardées, la première cause de rejet. Peu de candidats les connaissent.
:::

:::predire ref=K28 kp=INFO-206.C2:controle titre="« Deux fois moins de lignes »"
Le ton est léger. La question ne l'est pas.
--- apres ---
Redis à voix haute **ce que ton programme fait dans trois cas** : fichier vide, fichier trop court, fichier d'hier renvoyé aujourd'hui.
:::

:::carte ref=K29 kp=INFO-206.C2:base titre="« Et deux fois ? »"
Il a déjà la main sur le clavier.
:::

:::carte ref=K30 kp=INFO-206.C2:reproduire titre="« Prouvez-le »"
Deux minutes, un terminal.
:::

:::recap refs=K03/2,K15/2 kp=INFO-206.C2:base titre="Avant de partir"
:::
