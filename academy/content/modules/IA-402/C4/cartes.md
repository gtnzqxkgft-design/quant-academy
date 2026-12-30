## La machine {#S1}

:::mission ref=K01 kp=IA-402.C4:remonter retour=S3 titre="La machine"
Cent pièces, une notice, une seule soirée.
--- apres ---
**On vérifie chaque pièce avant de poser la suivante.** Dans ce chapitre, tu écris un vrai transformeur. Une pente fausse ne fait pas planter le programme : il apprend mal, en silence. D'où un contrôle à chaque pièce.
:::

:::predire ref=K02 kp=IA-402.C4:suivre titre="Vingt sur vingt"
Le professeur relit la copie deux fois.
--- apres ---
**Trop beau, trop vite : cherche la fuite.** Un modèle qui voit la réponse pendant l'entraînement a une perte magnifique, et n'écrit que du charabia. Tu vas le provoquer.
:::

## Assembler le modèle {#S2}

:::exemple ref=K03/3 kp=IA-402.C4:assembler pourquoi_apres=1 titre="Les deux premiers tableaux"
50 lettres, 14 places, 8 nombres.
--- etape but="Les lignes" ---
Une par lettre, une par place : $50 + 14 = 64$.
--- etape but="Les cases" ---
$64 \times 8 = 512$. On lit une ligne dans chaque tableau, et on additionne : voilà ce que le modèle sait d'une lettre et de sa place.
:::

:::carte ref=K05 kp=IA-402.C4:assembler titre="L'aller"
Tu connais déjà toutes les pièces.
:::

:::carte ref=K07 kp=IA-402.C4:assembler titre="Pourquoi la place ?"
« Rat », « art », « tra ».
:::

:::estompe ref=K04 kp=IA-402.C4:assembler montrer=0 titre="Suivre les tailles"
**L'idée** : à chaque ligne de code, dire la taille du tableau.
--- etape but="Traduire" ---
Textes, lettres, nombres.
--- etape but="Regarder" ---
Chaque lettre, chaque lettre.
--- etape but="Masquer" ---
La première en voit une, la deuxième deux…
:::

:::carte ref=K06 kp=IA-402.C4:assembler titre="Lire un tableau par numéros"
La première ligne du vrai programme.
:::

:::carte ref=K09 kp=IA-402.C4:assembler titre="Une réponse par place"
Il devine partout à la fois.
:::

:::piege ref=K08 kp=IA-402.C4:assembler confiance=oui titre="« Il tourne sans erreur »"
Pas une ligne rouge à l'écran.
--- apres ---
Comment tester un masque ? **Change la dernière lettre d'un texte.** Si une réponse calculée avant elle bouge, il y a une fuite.
:::

:::recap refs=P1,K03/1 kp=IA-402.C4:assembler titre="L'assemblage"
:::

## Remonter la pente {#S3}

:::exemple ref=K10/3 kp=IA-402.C4:remonter figure=retour pourquoi_apres=1 titre="Ce qui part en arrière"
La bonne lettre a reçu 0,4.
--- etape but="La vérité" ---
Elle aurait dû recevoir 1.
--- etape but="L'erreur" ---
$0{,}4 - 1 = -0{,}6$. Les autres lettres se partagent $+0{,}6$. Tout le reste du retour part de cette seule ligne.
:::

:::carte ref=K11 kp=IA-402.C4:remonter titre="Au croisement"
Un chemin direct, un chemin par le calcul.
:::

:::estompe ref=K12 kp=IA-402.C4:remonter montrer=2 titre="Le vérificateur"
**L'idée** : bouger un poids d'un rien, et regarder la perte.
--- etape but="À droite" ---
La valeur un peu après.
--- etape but="À gauche" ---
La valeur un peu avant.
--- etape but="La pente" ---
La différence, divisée par quelle distance ?
:::

:::carte ref=K14 kp=IA-402.C4:remonter titre="0,24 ou 0,12 ?"
La formule et la mesure ne sont pas d'accord.
:::

:::piege ref=K15 kp=IA-402.C4:remonter confiance=oui titre="« La perte descend »"
Tout semble marcher. On passe à la suite ?
--- apres ---
Combien de poids faut-il contrôler ? **Deux ou trois par tableau, tirés au hasard.** S'ils tombent juste, tout le tableau est presque sûrement juste.
:::

:::recap refs=P2,K10/1 kp=IA-402.C4:remonter titre="Le retour"
:::

## Suivre la perte {#S4}

:::exemple ref=K16/3 kp=IA-402.C4:suivre pourquoi_apres=1 titre="Avant le premier tour"
16 lettres possibles.
--- etape but="Au hasard" ---
Une chance sur 16 pour chacune.
--- etape but="En bits" ---
$2^4 = 16$, donc 4 bits. Tu connais ce nombre **avant** de lancer. S'il ne s'affiche pas au premier tour, arrête tout.
:::

:::classer ref=K13 kp=IA-402.C4:suivre titre="Trois écrans"
Trois amis t'envoient leurs résultats.
:::

:::carte ref=K17 kp=IA-402.C4:suivre titre="L'écart"
Deux pertes, deux façons d'hésiter.
:::

:::carte ref=K18 kp=IA-402.C4:suivre titre="Des montagnes russes"
Et soudain, plus de nombre du tout.
:::

:::manipuler modele=fonction famille=affine ref=K19 kp=IA-402.C4:suivre titre="Une minute de calcul" m=5 p=10 x=1 x_min=0 x_max=16 x_pas=1 y_min=0 y_max=90 nom_x="centaines de tours" nom_y="secondes" niveau=60 sans=formule,racines masquer=antecedent
Ajoute des tours. Où s'arrête la minute ?
--- apres ---
**Le temps de calcul est un budget.** Un essai de dix secondes, puis un essai d'une minute, puis la nuit. Jamais la nuit d'abord.
:::

:::carte ref=K20 kp=IA-402.C4:suivre titre="Savoir s'arrêter"
La meilleure mesure est peut-être derrière toi.
:::

:::piege ref=K21 kp=IA-402.C4:suivre confiance=oui titre="« Il est prêt »"
0,05. Le chiffre est affiché en grand.
--- apres ---
À partir de quand le croire ? **Quand le texte neuf vient d'ailleurs** : un autre auteur, une autre date. Un morceau du même livre lui ressemble trop.
:::

:::recap refs=P3,K16/1 kp=IA-402.C4:suivre titre="La perte"
:::

## Le faire parler {#S5}

:::exemple ref=K23/3 kp=IA-402.C4:ecrire pourquoi_apres=1 titre="Lettre après lettre"
Un début de 16 lettres, un texte de 200.
--- etape but="Ce qui manque" ---
$200 - 16 = 184$ lettres.
--- etape but="Le travail" ---
184 passages, chacun à travers tout le modèle. C'est pour cela que les réponses s'affichent peu à peu : elles s'écrivent vraiment sous tes yeux.
:::

:::carte ref=K22 kp=IA-402.C4:ecrire titre="La boucle"
Cinq gestes, répétés cent fois.
:::

:::carte ref=K24 kp=IA-402.C4:ecrire titre="La fenêtre"
Il ne lit que la fin.
:::

:::carte ref=K25 kp=IA-402.C4:ecrire titre="Plus long que la fenêtre"
Page un : « Il était veuf. » Page neuf…
:::

:::piege ref=K26 kp=IA-402.C4:ecrire confiance=oui titre="« Il a compris »"
Pas une faute. Tu as envie d'y croire.
--- apres ---
Et s'il n'en recopie qu'un bout ? **Cherche la plus longue suite de lettres commune avec le livre.** Dix lettres, c'est de la langue. Quarante, c'est une copie.
:::

:::recap refs=P4,K23/1 kp=IA-402.C4:ecrire titre="L'écriture"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-402.C4:assembler titre="« En avez-vous écrit un ? »"
Il pose son stylo et t'écoute.
--- apres ---
Ne le dis qu'après l'avoir réécrit seul, page vide. Puis donne la limite : **« Il apprend une fable, pas une langue. Mais je sais ce que fait chaque ligne. »**
:::

:::predire ref=K28 kp=IA-402.C4:remonter titre="« Comment vérifiez-vous ? »"
C'est la vraie question technique de l'entretien.
--- apres ---
Raconte une erreur trouvée ainsi. **« J'avais oublié un raccourci au retour. La mesure me l'a montré en une minute. »** N'en parle que si c'est vrai.
:::

:::carte ref=K29 kp=IA-402.C4:suivre titre="« Trop belle ? »"
Ton collègue a déjà commandé le champagne.
:::

:::carte ref=K30 kp=IA-402.C4:ecrire titre="« Que changer ? »"
Il lit tout haut : « maître per poie ».
:::

:::recap refs=K11/2,K16/2 kp=IA-402.C4:remonter titre="Avant de partir"
:::
