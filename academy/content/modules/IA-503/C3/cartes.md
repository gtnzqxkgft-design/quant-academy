## Quarante-sept, ou treize ? {#S1}

:::mission ref=K01 kp=IA-503.C3:actifs retour=S2 titre="Une seule machine"
Le modèle s'appelle Mixtral 8x7B. Un jeton est un morceau de mot.
--- apres ---
**Actif veut dire « qui calcule », pas « qui est rangé en mémoire ».** Un mélange d'experts économise du calcul à chaque jeton. Il n'économise pas de place, et il demande de surveiller la charge de chacun.
:::

:::predire ref=K02 kp=IA-503.C3:charge titre="Un peu d'avance"
Un expert est un petit bloc de calcul. Il apprend avec les jetons qu'il reçoit.
--- apres ---
**Un petit avantage peut grossir tout seul.** Les autres experts occupent alors de la mémoire sans servir. Il faut donc mesurer la charge, puis la corriger.
:::

## Stockés, ou actifs {#S2}

:::predire ref=K07 kp=IA-503.C3:actifs titre="Deux sur huit"
L'attention, par exemple, sert à chaque jeton.
--- apres ---
**La part active mélange deux populations.** Les parties communes travaillent à 100 %, les experts à 25 %. Le résultat est entre les deux.
:::

:::exemple ref=K03/3 kp=IA-503.C3:actifs pourquoi_apres=1 titre="Ce qui travaille"
2 milliards communs, 8 experts de 5 milliards, 3 appelés.
--- etape but="Les experts appelés" ---
$3 \times 5 = 15$ milliards.
--- etape but="Avec les parties communes" ---
$15 + 2 = 17$ milliards actifs. Le modèle en stocke $2 + 8 \times 5 = 42$. Les 25 autres attendent, en mémoire.
:::

:::estompe ref=K05 kp=IA-503.C3:actifs montrer=0 titre="Démonter Mixtral"
**L'idée** : comparer ce qui est stocké et ce qui est actif.
--- etape but="Ce qui dort" ---
La différence ne contient que des experts.
--- etape but="Un expert" ---
Combien d'experts dorment ?
--- etape but="Le commun" ---
Retire les experts des 13 milliards.
--- etape but="La part active" ---
Compare-la à 2 sur 8.
:::

:::carte ref=K06 kp=IA-503.C3:actifs lire=def-actifs titre="La part active, en code"
Quatre nombres suffisent.
:::

:::manipuler ref=K04 kp=IA-503.C3:actifs modele=fonction famille=affine m=2 p=6 x=2 x_min=0 x_max=16 x_pas=1 y_min=0 y_max=40 niveau=22 nom_x="experts appelés" nom_y="milliards actifs" sans=formule,racines masquer=antecedent titre="Un budget par jeton"
Appelle plus d'experts. Où s'arrête le budget ?
--- apres ---
**La droite ne part pas de zéro.** Même sans aucun expert, chaque jeton paie les parties communes.
:::

:::piege ref=K08 kp=IA-503.C3:actifs confiance=oui titre="« Garder les utiles »"
Le disque est presque plein.
--- apres ---
Comment savoir si un expert est vraiment inutile ? **On compte ses appels sur beaucoup de textes variés.** Un seul jeton ne dit rien des autres.
:::

:::recap refs=P1,K03/1 kp=IA-503.C3:actifs titre="Les actifs"
:::

## Le routeur choisit {#S3}

:::predire ref=K09 kp=IA-503.C3:routage titre="Deux gardés, deux écartés"
Le routeur est un petit calcul qui note les experts pour chaque jeton.
--- apres ---
**On partage de nouveau le poids entre ceux qui restent.** Ici, 0,5 devient 0,625, et 0,3 devient 0,375.
:::

:::exemple ref=K10/3 kp=IA-503.C3:routage pourquoi_apres=1 titre="Mélanger deux sorties"
Forces 1 et 4. Sorties 20 et 10.
--- etape but="Les poids" ---
$1 / 5 = 0{,}2$ et $4 / 5 = 0{,}8$.
--- etape but="Le mélange" ---
$0{,}2 \times 20 + 0{,}8 \times 10 = 12$. Le résultat est entre 10 et 20, plus près de l'expert le plus fort.
:::

:::carte ref=K11 kp=IA-503.C3:routage titre="Le trajet d'un jeton"
Il entre dans la couche. Il en ressort transformé.
:::

:::carte ref=K12 kp=IA-503.C3:routage lire=def-routeur titre="Le routeur, en code"
Une liste de forces entre, une liste de poids sort.
:::

:::carte ref=K13 kp=IA-503.C3:routage titre="Un lot sans lui"
Un lot est un paquet de textes traités ensemble.
:::

:::piege ref=K14 kp=IA-503.C3:routage confiance=oui titre="« Un médecin, un poète »"
Le dessin montre trois petits personnages.
--- apres ---
Comment vérifier ? **On note, jeton par jeton, quel expert est appelé, puis on cherche un motif.** S'il y en a un, il peut être très différent d'un métier.
:::

:::recap refs=P2,K10/1 kp=IA-503.C3:routage titre="Le routeur"
:::

## Un expert surchargé {#S4}

:::exemple ref=K15/3 kp=IA-503.C3:charge pourquoi_apres=1 titre="Mesurer la surcharge"
1 000 jetons, 2 appels chacun, 10 experts. Le plus demandé en reçoit 360.
--- etape but="La charge juste" ---
$1000 \times 2 / 10 = 200$ jetons par expert.
--- etape but="La surcharge" ---
$360 / 200 = 1{,}8$. Il travaille presque deux fois plus que sa part.
:::

:::carte ref=K16 kp=IA-503.C3:charge titre="Compter les appels"
Chaque jeton laisse deux numéros d'experts.
:::

:::carte ref=K17 kp=IA-503.C3:charge titre="Qui attend qui ?"
La couche suivante a besoin de tous les jetons.
:::

:::estompe ref=K18 kp=IA-503.C3:charge montrer=0 titre="La boule de neige"
**L'idée** : suivre le rapport des deux forces.
--- etape but="Un lot" ---
Calcule les deux parts, puis les deux forces.
--- etape but="Encore un lot" ---
Les parts ont changé.
--- etape but="Le départ égal" ---
Essaie avec un rapport de 1, puis de 1,01.
:::

:::carte ref=K19 kp=IA-503.C3:charge titre="Quatre lots plus tard"
À la main, c'est long. En code, une boucle.
:::

:::piege ref=K20 kp=IA-503.C3:charge confiance=oui titre="« 100 chacun »"
Le tableau du soir est bien rempli.
--- apres ---
Que perd-on ici ? **Chaque lot dure le temps de 90 jetons, au lieu de 50.** Une moyenne juste peut cacher une attente à chaque pas.
:::

:::recap refs=P3,K15/1 kp=IA-503.C3:charge titre="La charge"
:::

## Corriger l'équilibre {#S5}

:::predire ref=K21 kp=IA-503.C3:equilibre titre="Un peu moins lui"
Les sept autres attendent du travail.
--- apres ---
**On ajoute au score un petit nombre, le biais.** Négatif, il freine un expert. Positif, il l'aide à être choisi.
:::

:::exemple ref=K23/3 kp=IA-503.C3:equilibre pourquoi_apres=1 titre="L'avance fond"
A : 2,5. B : 1. Le pas vaut 0,2, pendant 3 lots.
--- etape but="L'avance de départ" ---
$2{,}5 - 1 = 1{,}5$.
--- etape but="Ce qu'elle perd" ---
Chaque lot retire $0{,}4$ : A descend de 0,2, B monte de 0,2. Après 3 lots, il reste $1{,}5 - 1{,}2 = 0{,}3$.
:::

:::carte ref=K24 kp=IA-503.C3:equilibre titre="Régler les biais"
Un lot vient de finir. Les charges sont comptées.
:::

:::estompe ref=K22 kp=IA-503.C3:equilibre montrer=0 titre="Pourquoi des carrés ?"
**L'idée** : mesurer chaque part par son écart à 0,25.
--- etape but="À parts égales" ---
Quatre carrés identiques.
--- etape but="Les écarts" ---
Les parts font 1 en tout.
--- etape but="Développer" ---
Un carré, un double produit, un carré.
--- etape but="Vérifier" ---
Passe par les écarts, ou calcule directement.
:::

:::classer ref=K25 kp=IA-503.C3:equilibre titre="Trois outils"
La perte, les scores, les jetons.
:::

:::piege ref=K26 kp=IA-503.C3:equilibre confiance=oui titre="« La pénalité abîme »"
Trois lignes dans un tableau.
--- apres ---
Pourquoi l'échelle compterait-elle ? Une explication possible : **un texte qui ne contient que du code a peut-être besoin de peu d'experts.** L'obliger à les utiliser tous gêne le routeur. Un lot varié laisse plus de liberté.
:::

:::recap refs=P4,K23/1 kp=IA-503.C3:equilibre titre="L'équilibre"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-503.C3:actifs titre="« De tête ? »"
Pas de calculatrice sur la table.
--- apres ---
Dis ton calcul à voix haute : **« 37 fois 20 font 740, c'est un peu trop, donc 18. »** Puis donne la limite : les 671 milliards restent à loger.
:::

:::carte ref=K28 kp=IA-503.C3:routage titre="« Pourquoi des experts ? »"
Elle attend un avantage, et son prix.
:::

:::carte ref=K29 kp=IA-503.C3:charge titre="« Tout a ralenti »"
Il te montre une courbe de perte bien lisse.
:::

:::carte ref=K30 kp=IA-503.C3:equilibre titre="« Pénalité ou biais ? »"
Les deux réponses se défendent. Il veut ta méthode.
:::

:::recap refs=K10/2,K15/2 kp=IA-503.C3:routage titre="Avant de partir"
:::
