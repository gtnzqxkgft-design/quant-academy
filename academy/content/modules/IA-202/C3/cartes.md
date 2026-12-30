## Douze fois « le » {#S1}

:::mission ref=K01 kp=IA-202.C3:frequence retour=S2 titre="Le moteur naïf"
Deux passages, une question de deux mots.
--- apres ---
Compter tous les mots pareil ne marche pas. **Un mot rare dit plus qu'un mot courant**, et un long texte ne doit pas gagner parce qu'il est long. Ton programme va apprendre les deux.
:::

:::predire ref=K02 kp=IA-202.C3:rarete titre="Le mot qui trie"
Un mot partout, un mot presque nulle part.
--- apres ---
L'idée est ancienne, et elle reste au cœur des moteurs de recherche : **un mot vaut par ce qu'il élimine**.
:::

## Compter un mot {#S2}

:::exemple ref=K03/3 kp=IA-202.C3:frequence pourquoi_apres=1 titre="Vingt fois en quatre cents mots"
Un passage de 400 mots dit 20 fois « coupon ».
--- etape but="Quelle part ?" ---
$20 \div 400 = 0.05$.
--- etape but="En pourcentage" ---
5 % des mots de ce passage.
:::

:::estompe ref=K04 kp=IA-202.C3:frequence montrer=0 titre="Cinq fois, ou trois fois ?"
**L'idée** : le nombre ne suffit pas, il faut la longueur.
--- etape but="Le long passage" ---
Divise par tous ses mots.
--- etape but="Le court" ---
Même geste.
--- etape but="Le verdict" ---
Compare les parts, pas les comptes.
:::

:::carte ref=K05 kp=IA-202.C3:frequence titre="La fréquence en trois lignes"
Couper, compter, diviser.
:::

:::piege ref=K07 kp=IA-202.C3:frequence confiance=oui titre="Cinquante fois « coupon »"
Il en parle beaucoup, c'est certain.
--- apres ---
Comment éviter qu'il écrase tout ? On **plafonne** : la note monte vite au début, puis presque plus. La carte suivante montre comment.
:::

:::carte ref=K06 kp=IA-202.C3:frequence figure=plafond titre="Une note qui se calme"
Double le nombre, puis divise par un de plus.
:::

:::recap refs=P1,K03/1 kp=IA-202.C3:frequence titre="La fréquence"
:::

## Les mots rares comptent plus {#S3}

:::classer ref=K08 kp=IA-202.C3:rarete titre="Il trie, ou il ne trie pas ?"
Demande-toi combien de passages il reste.
:::

:::manipuler ref=K31 kp=IA-202.C3:rarete modele=fonction famille=exponentielle u0=8 taux=1 x=0 x_min=0 x_max=8 x_pas=1 y_min=0 y_max=1100 nom_x="doublements" nom_y="passages" niveau=512 sans=formule masquer=antecedent titre="Double, encore"
Avance d'un doublement à la fois.
:::

:::exemple ref=K09/3 kp=IA-202.C3:rarete pourquoi_apres=1 titre="Huit passages sur 2 048"
La rareté compte les doublements.
--- etape but="Le quotient" ---
$2048 \div 8 = 256$.
--- etape but="Combien de fois 2 ?" ---
$2^8 = 256$. La rareté vaut 8.
:::

:::carte ref=K10 kp=IA-202.C3:rarete titre="Le mot qui est partout"
Il est dans chaque passage, sans exception.
:::

:::carte ref=K11 kp=IA-202.C3:rarete titre="La rareté, programmée"
Compte les passages qui ont le mot, puis conclus.
:::

:::piege ref=K12 kp=IA-202.C3:rarete confiance=oui titre="La liste des petits mots"
Beaucoup de programmes commencent par les retirer.
--- apres ---
Que faire, alors ? Souvent, **rien du tout** : la rareté donne déjà presque zéro aux mots très courants. Aucune liste à tenir, et la négation survit.
:::

:::recap refs=P2,K09/1 kp=IA-202.C3:rarete titre="La rareté"
:::

## Noter un passage {#S4}

:::exemple ref=K13/3 kp=IA-202.C3:score pourquoi_apres=1 titre="Deux mots, une note"
« Coupon » vaut 7, « taux » vaut 1. Le passage contient 2 coupons et 5 taux.
--- etape but="Un produit par mot" ---
$2 \times 7 = 14$ et $5 \times 1 = 5$.
--- etape but="La somme" ---
$14 + 5 = 19$.
:::

:::estompe ref=K14 kp=IA-202.C3:score montrer=0 titre="Sept mots contre cinq"
**L'idée** : on additionne des valeurs, pas des mots.
--- etape but="La note de A" ---
Un coupon, six prix.
--- etape but="La note de B" ---
Deux coupons, trois prix.
--- etape but="Le classement" ---
Compare les deux notes.
:::

:::carte ref=K15 kp=IA-202.C3:score titre="Le cœur du moteur"
Une ligne manque. Tout le reste est prêt.
:::

:::estompe ref=K16 kp=IA-202.C3:score montrer=0 titre="Trop long pour gagner"
**L'idée** : la longueur se corrige après la note.
--- etape but="Le long" ---
Combien de fois la moyenne ?
--- etape but="Le court" ---
Même calcul, attention au sens.
--- etape but="Le classement" ---
Compare les notes corrigées.
:::

:::carte ref=K17 kp=IA-202.C3:score titre="De la question au classement"
Remets les cinq gestes dans l'ordre.
:::

:::piege ref=K18 kp=IA-202.C3:score confiance=oui titre="14 contre 9"
Deux jours, deux questions, deux notes.
--- apres ---
À quoi sert la note, alors ? À **ranger les passages d'une même question**. Pour savoir quand se taire, il faudra un seuil réglé sur des exemples.
:::

:::recap refs=P3,K13/1 kp=IA-202.C3:score titre="La note"
:::

## Le moteur et ses limites {#S5}

:::carte ref=K22 kp=IA-202.C3:moteur titre="Trois fois le même mot ?"
Pour toi, oui. Pour ton programme ?
:::

:::carte ref=K23 kp=IA-202.C3:moteur titre="Le grand nettoyage"
Un signe de ponctuation collé suffit à tout rater.
:::

:::carte ref=K19 kp=IA-202.C3:moteur titre="L'index à la fin du livre"
Au lieu de lire tous les passages, ouvre la bonne liste.
:::

:::carte ref=K20 kp=IA-202.C3:moteur titre="Presque rien à lire"
Dix mille passages, et deux petites listes.
:::

:::carte ref=K21 kp=IA-202.C3:moteur titre="Les meilleurs, sans les zéros"
Trier, garder, écarter.
:::

:::carte ref=K24 kp=IA-202.C3:moteur titre="Deux façons de le dire"
Un humain voit tout de suite le lien.
:::

:::carte ref=K25 kp=IA-202.C3:moteur titre="KX-4471"
Un code, un seul bon résultat.
:::

:::piege ref=K26 kp=IA-202.C3:moteur confiance=oui titre="Zéro résultat"
L'écran est vide. La conclusion paraît évidente.
--- apres ---
Que faire avant de conclure ? Reformule **avec les mots du document**, ou cherche par le sens : c'est le chapitre suivant.
:::

:::recap refs=P4,K20/2 kp=IA-202.C3:moteur titre="L'index"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-202.C3:rarete titre="Le mot rare"
Trois réponses, une seule raison.
--- apres ---
Le nom technique : **IDF**, de l'anglais *inverse document frequency*. La fréquence s'appelle **TF**. Leur produit, TF-IDF, est ce que tu viens de programmer.
:::

:::predire ref=K28 kp=IA-202.C3:score titre="Sans une formule"
La personne en face vend, elle ne programme pas.
--- apres ---
Garde la version savante pour l'ingénieur : **BM25**, c'est la rareté, une fréquence plafonnée et une correction de longueur. Tu connais les trois.
:::

:::carte ref=K29 kp=IA-202.C3:moteur titre="La première brique"
Tout le monde veut commencer par le plus moderne.
:::

:::piege ref=K30 kp=IA-202.C3:moteur confiance=oui titre="Une lettre oubliée"
Une faute de frappe, comme il y en a mille par jour.
--- apres ---
Que proposer ? Comparer **par groupes de trois lettres**, ou demander « voulais-tu dire… ». Une faute de frappe ne doit pas finir en « je ne trouve pas ».
:::

:::recap refs=K13/2,K09/2 kp=IA-202.C3:score titre="Avant de trier"
:::
