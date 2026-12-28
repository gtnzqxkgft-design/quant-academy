## L'étage d'en dessous {#S1}

:::mission ref=K01 kp=MATH-108.C3:forte retour=S6 figure=tarif titre="N'importe quel tarif"
La fête ouvre dans une heure. Le manège n'avale que des jetons de $3$ € et de $5$ €, et ne rend pas la monnaie. La foraine veut un panneau où elle changera le prix chaque soir, sans jamais bloquer un client. Le caissier, lui, ne croit que ce qu'on lui prouve.
--- apres ---
Vérifier quelques prix ne dit rien des suivants. Ce qui prouve, c'est le passage d'un prix à un autre, et assez de départs pour que ce passage ne parte jamais du vide.
:::

:::predire ref=K02 kp=MATH-108.C3:mecanisme figure=pyramide titre="Cent rangées avant l'ouverture"
La foraine veut un mur de boîtes de cent rangées pour le chamboule-tout. Dans le carnet de l'an dernier, le caissier a retrouvé le compte d'un mur qui avait une rangée de moins. Tu n'as pas de formule. Tu n'en as pas besoin.
--- apres ---
Tu n'as pas recompté les $99$ premières rangées. Tu as fait **confiance** à l'étage d'en dessous, puis tu as posé le tien.
:::

:::manipuler modele=combinaison ux=3 uy=1 vx=5 vy=1 wx=19 wy=5 a=1 a_min=0 a_max=6 a_pas=1 b=3 b_min=0 b_max=4 b_pas=1 nom_a=T nom_b=C ref=K03 kp=MATH-108.C3:mecanisme titre="Un euro de plus, sans tout refaire"
Un client a posé $18$ € : un jeton de $3$ € (curseur T) et trois de $5$ € (curseur C). Le prix vient de passer à $19$ €. Vers la droite, le prix payé ; vers le haut, le nombre de jetons. Amène la flèche sur la cible.
--- apres ---
Un jeton de $5$ est devenu deux jetons de $3$ : le prix monte de $1$ €. Tu n'as pas cherché une solution neuve, tu as **réparé** l'ancienne.
:::

:::classer ref=K04 kp=MATH-108.C3:mecanisme titre="Quatre files de dominos"
Derrière la grande roue, quatre files de dominos géants, sans fin. Personne ne restera jusqu'au bout pour regarder. La foraine veut quand même des promesses.
--- apres ---
Il faut deux choses, et deux seulement : une **première poussée**, et une chute qui se **transmet** à chaque fois.
:::

:::carte ref=K05 kp=MATH-108.C3:mecanisme lire=def-recurrence titre="Le mot : récurrence"
$P(n)$ est une phrase qui parle de $n$. Si $P(1)$ est vraie (**initialisation**), et si chaque $P(n)$ vraie entraîne $P(n + 1)$ (**hérédité**), alors $P(n)$ est vraie pour **tout** $n \geq 1$. Pour monter, il faut d'abord savoir écrire l'étage du dessus.
:::

:::estompe ref=K06 kp=MATH-108.C3:mecanisme montrer=1 titre="La formule des boîtes, prouvée"
$P(n)$ : « $1 + 2 + \dots + n = \dfrac{n(n + 1)}{2}$ ». **L'idée** : la formule tient pour $n$ rangées, et on glisse une rangée de plus dessous.
--- etape but="La première poussée" ---
Une rangée, une boîte : $\dfrac{1 \times 2}{2} = 1$. $P(1)$ est vraie.
--- etape but="Glisser la rangée n + 1" ---
Le total devient $\dfrac{n(n + 1)}{2} + (n + 1)$.
--- etape but="Reconnaître l'étage du dessus" ---
$(n + 1)\left(\dfrac{n}{2} + 1\right) = \dfrac{(n + 1)(n + 2)}{2}$. C'est $P(n + 1)$.
:::

:::pont ref=K07 kp=MATH-108.C3:mecanisme domaine=physique titre="La balance du marchand de bonbons"
Sa vieille balance se trompe un peu à chaque pesée, dans un sens ou dans l'autre. Il remplit un seau en plusieurs fois et additionne. Il ne connaîtra jamais l'erreur. Peut-il quand même garantir quelque chose ?
--- apres ---
C'est un raisonnement d'ingénieur : on ignore l'erreur, on connaît son **plafond**, et ce plafond monte d'une marche à chaque étape.
:::

:::recap refs=P1,K02/2 titre="Un étage de plus, sans regarder"
:::

## Rédiger en trois temps {#S2}

:::predire ref=K08 kp=MATH-108.C3:rediger confiance=oui titre="Le caissier se fâche"
Tu montres ta preuve au caissier. À la ligne « soit $n$ tel que $P(n)$ soit vraie », il pose son stylo : « C'est de la triche. » Il a un argument, et il a l'air sûr de lui.
--- apres ---
« Si ce domino tombe, le suivant tombe » ne dit pas que ce domino tombe. C'est une promesse sur le **passage**, pas sur l'étage.
:::

:::carte ref=K09 kp=MATH-108.C3:rediger titre="Les trois temps"
**Initialisation** : le premier étage. **Hérédité** : on fixe **un** $n$, on suppose $P(n)$, on arrive à $P(n + 1)$. **Conclusion** : on redit la phrase, pour tous les $n$. Le caissier a fait tomber ta copie par terre. Remets-la en ordre.
:::

:::exemple ref=K10 kp=MATH-108.C3:rediger pourquoi_apres=2 titre="La machine qui multiplie par cinq"
Une machine multiplie tes jetons par cinq. Tu entres avec un seul. « Mets-en un dans ta poche : le reste fait **toujours** quatre tas égaux », parie le forain. Avec $5$, $25$ ou $125$, il gagne. Et ensuite ?
--- etape but="Poser la phrase, prouver le premier étage" ---
$P(n)$ : « $5^n - 1$ est un multiple de $4$ ». $5^0 - 1 = 0 = 4 \times 0$ : $P(0)$ est vraie.
--- etape but="Fixer un étage" ---
Soit $n$ tel que $P(n)$ soit vraie. Il existe un entier $k$ tel que $5^n = 4k + 1$.
--- etape but="Monter" ---
$5^{n + 1} - 1 = 5(4k + 1) - 1 = 4(5k + 1)$, et $5k + 1$ est un entier : c'est $P(n + 1)$.
--- etape but="Conclure" ---
Par récurrence, $P(n)$ est vraie pour tout entier naturel $n$.
:::

:::piege ref=K11 kp=MATH-108.C3:rediger confiance=oui titre="Trois débuts, un seul bon"
L'équilibriste, la cuisinière et le gardien s'y mettent. Ils n'ont écrit qu'une ligne chacun, et le caissier a déjà débouché son feutre rouge.
--- apres ---
Fixe **un** étage, pars de lui, arrive au suivant. La lettre importe peu : $n$, $k$ ou $m$ disent la même chose.
:::

:::estompe ref=K12 kp=MATH-108.C3:rediger montrer=1 figure=chapiteau titre="Les angles du chapiteau"
Le couturier doit couper une toile à beaucoup de côtés. Il lui faut la **somme** des angles. À prouver : un polygone sans creux à $n$ côtés fait $180(n - 2)$ degrés, pour tout $n \geq 3$.
--- etape but="Le premier étage est à 3" ---
Il n'y a pas de polygone à un ou deux côtés. Un triangle : $180 \times (3 - 2) = 180$ degrés.
--- etape but="Couper un coin" ---
Soit $n \geq 3$ tel que $P(n)$ soit vraie. On prend $n + 1$ côtés et on coupe un coin d'un trait : il part un triangle, il reste $n$ côtés.
--- etape but="Additionner" ---
$180(n - 2) + 180 = 180(n - 1)$ : c'est $P(n + 1)$.
:::

:::travail duree=12 titre="Ta copie, en trois temps"
Sur papier. À prouver : pour tout entier naturel $n$, $1 + 3 + 9 + \dots + 3^n = \dfrac{3^{n + 1} - 1}{2}$. Par exemple, $1 + 3 + 9 = 13$. Écris pour le caissier : il cherche la bagarre. Range ta feuille dans ton carnet de preuves.
--- grille ---
- $P(n)$ est écrite entre guillemets avant de servir.
- L'initialisation calcule les deux côtés, pour le plus petit $n$ de l'énoncé.
- L'hérédité fixe un seul $n$ : « soit $n$… tel que $P(n)$ soit vraie ».
- La ligne qui utilise $P(n)$ est repérée d'un trait dans la marge.
- La dernière ligne redit la phrase, pour tous les $n$.
--- apres ---
Garde ta feuille : la carte suivante te laisse la comparer.
:::

:::estompe ref=K13 kp=MATH-108.C3:rediger montrer=1 titre="Une copie que le caissier signe"
Compare avec la tienne, ligne par ligne. Un seul endroit demande de l'astuce.
--- etape but="Initialisation" ---
Pour $n = 0$ : à gauche, $1$ ; à droite, $\dfrac{3 - 1}{2} = 1$. $P(0)$ est vraie.
--- etape but="Hérédité : ajouter le terme suivant" ---
Soit $n$ tel que $P(n)$ soit vraie. La somme devient $\dfrac{3^{n + 1} - 1}{2} + 3^{n + 1}$.
--- etape but="Hérédité : regrouper" ---
$= \dfrac{3 \times 3^{n + 1} - 1}{2} = \dfrac{3^{n + 2} - 1}{2}$. C'est $P(n + 1)$.
--- etape but="Conclusion" ---
Par récurrence, l'égalité est vraie pour tout entier naturel $n$.
:::

:::recap refs=P2,K07/2 titre="Relire une copie, garantir un poids"
:::

## Chaque hypothèse sert {#S3}

:::pont ref=K14 kp=MATH-108.C3:inegalite domaine=finance titre="Dix ans de Livret A, de tête"
Pause café. Le caissier a mis $1\,000$ € de côté et veut savoir ce qu'il aura dans dix ans. Pas de calculatrice sur le comptoir. Promets-lui un **plancher** : une somme qu'il aura au moins, à coup sûr.
--- apres ---
À la calculatrice, environ $1\,183{,}61$ €. Le calcul de tête était un peu en dessous. L'est-il toujours ? « Toujours » : voilà une phrase à prouver.
:::

:::manipuler modele=fonction famille=exponentielle u0=1 taux=0.1 x=0 x_min=0 x_max=20 x_pas=1 compare=affine compare_m=0.1 compare_p=1 lettre=n nom_a="1,1 puissance n" nom_b="1 + 0,1 n" ref=K15 kp=MATH-108.C3:inegalite titre="Les intérêts des intérêts"
Un euro à $10$ % par an. En tirets, sans les intérêts des intérêts. En trait plein, avec eux : la courbe se dessine quand tu avances. Surveille l'écart entre les deux.
--- apres ---
L'écart part de zéro et s'ouvre. Mais vingt années vues ne disent rien de la vingt et unième, ni des autres taux. Il faut monter les étages.
:::

:::estompe ref=K16 kp=MATH-108.C3:inegalite montrer=1 titre="Le plancher de Bernoulli"
Si $x \geq -1$, alors $(1 + x)^n \geq 1 + nx$ pour tout entier naturel $n$. **L'idée** : multiplier par $1 + x$, puis jeter ce qui dépasse.
--- etape but="Initialisation" ---
$(1 + x)^0 = 1$ (par convention, même si $x = -1$), et $1 + 0 \times x = 1$. $P(0)$ est vraie.
--- etape but="Monter d'un étage" ---
Soit $n$ tel que $P(n)$ soit vraie. On multiplie par $1 + x$ : $(1 + x)^{n + 1} \geq (1 + nx)(1 + x)$.
--- etape but="Développer, puis jeter" ---
$(1 + nx)(1 + x) = 1 + (n + 1)x + nx^2 \geq 1 + (n + 1)x$. C'est $P(n + 1)$.
:::

:::piege ref=K17/1 kp=MATH-108.C3:inegalite confiance=oui titre="La condition effacée"
Le caissier a rayé « $x \geq -1$ » de l'énoncé : « Ça ne sert à rien. J'ai pris $x = -3$, et ça marche pour $n = 0$, $1$ et $2$. » Continue ses essais.
--- apres ---
Avec $x < -1$, on multiplie par un nombre négatif, et le sens se retourne. Dans une bonne preuve, **chaque hypothèse sert à une ligne précise**. Cherche laquelle.
:::

:::predire ref=K18 kp=MATH-108.C3:initialisation titre="La cagnotte bleue et la rouge"
Deux cagnottes, une seule à choisir. « Prends la bleue, elle paie toujours plus », souffle le forain. Au bout de dix parties, c'est vrai, et de loin. Mais « toujours » est un grand mot. Fais ton tableau.
--- apres ---
Vraie deux fois, fausse trois fois, puis vraie, dirait-on, pour de bon. « Dirait-on » : reste à le prouver, en partant du bon étage.
:::

:::estompe ref=K19 kp=MATH-108.C3:initialisation montrer=1 titre="Partir du bon étage"
À prouver : pour tout entier $n \geq 5$, $2^n > n^2$.
--- etape but="Initialisation, à l'étage 5" ---
$2^5 = 32$ et $5^2 = 25$ : $P(5)$ est vraie.
--- etape but="Hérédité : doubler" ---
Soit $n \geq 5$ tel que $2^n > n^2$. En doublant, $2^{n + 1} > 2n^2$.
--- etape but="Hérédité : comparer au but" ---
$2n^2 - (n + 1)^2 = (n - 1)^2 - 2$, positif dès que $n \geq 3$, donc ici. Ainsi $2^{n + 1} > (n + 1)^2$.
--- etape but="Conclusion" ---
Par récurrence, $2^n > n^2$ pour tout $n \geq 5$.
:::

:::piege ref=K20 kp=MATH-108.C3:initialisation confiance=oui titre="Une marche irréprochable"
Le caissier tient sa revanche. $P(n)$ : « $n(n + 1)$ est impair ». Il suppose $P(n)$, puis calcule : $(n + 1)(n + 2) = n(n + 1) + 2(n + 1)$, un impair plus un pair, donc un impair. « $P(n + 1)$ est vraie. Terminé. »
--- apres ---
Une longue file de dominos, bien rangée, que personne n'a poussée. Une hérédité seule dit : « **si** un étage tenait, les suivants tiendraient. »
:::

:::recap refs=P3,K17/2 titre="Un départ, une condition"
:::

## Trouver la marche cassée {#S4}

:::predire ref=K21 kp=MATH-108.C3:fausse-recurrence figure=fils-cinq titre="Les fils de l'équilibriste"
L'équilibriste tend un fil entre **chaque paire** de piquets, puis peint chaque zone de la piste d'une couleur différente. Elle vient de planter le cinquième piquet. Elle en veut un sixième, et c'est toi qui commandes la peinture.
--- apres ---
Cinq confirmations, et le sixième cas casse tout. Personne n'avait montré que l'on **double** d'un piquet au suivant. Il n'y avait pas de marche, juste une impression.
:::

:::carte ref=K22 kp=MATH-108.C3:mecanisme figure=fils-six titre="Ce qu'apporte vraiment un fil"
Compte sur la figure. Un fil neuf qui en croise $k$ autres traverse $k + 1$ zones, et coupe chacune en deux. Chaque fil ajoute donc une zone, **plus une par croisement**. Avec six piquets : $1 + 15 + 15$. Voilà une marche, une vraie.
:::

:::predire ref=K23 kp=MATH-108.C3:fausse-recurrence titre="Tous de la même couleur"
Le vendeur de ballons aussi a une preuve. Elle est écrite en trois temps, comme les tiennes. Sa conclusion : tous les ballons de la fête ont la même couleur. Devant toi, un rouge et un bleu. Quelle ligne triche ?
--- apres ---
La preuve casse de $1$ à $2$, et nulle part ailleurs. Tous les autres passages tiennent. Un seul domino trop loin, et la file s'arrête.
:::

:::carte ref=K24 kp=MATH-108.C3:fausse-recurrence figure=ballons titre="Jouer la preuve au plus petit étage"
Devant une récurrence louche, ne relis pas : **joue-la**, avec le plus petit passage possible. Ici, compte les ballons qui sont dans les deux groupes à la fois. Tout l'argument repose sur eux.
:::

:::pont ref=K25 kp=MATH-108.C3:fausse-recurrence domaine=finance titre="Un euro de plus ne change rien"
Un client du stand raisonne tout haut : « Une dette de $1$ €, je peux la rembourser. Et si je peux rembourser $n$ €, un euro de plus ne changera rien. Donc je peux rembourser n'importe quoi. » Il demande un million.
--- apres ---
Il y a donc une dette de trop, à un euro près, même si personne ne sait dire laquelle. Un plafond écrit dans un contrat sert aussi à cela : décider où la file s'arrête.
:::

:::recap refs=P4,K14/2 titre="La marche qui cède, et un plancher"
:::

## Quand une seule marche ne suffit pas {#S5}

:::predire ref=K26 kp=MATH-108.C3:forte titre="Casser quatre-vingt-quatre"
Au stand de casse, on casse un nombre en un produit de plus petits, jusqu'à n'avoir que des nombres **premiers** : ceux que seuls $1$ et eux-mêmes divisent, à partir de $2$. Tu as cassé tous les nombres jusqu'à $83$. Au suivant.
--- apres ---
L'étage juste en dessous ne sert à rien. Ce sont $7$ et $12$, bien plus bas, qui portent $84$.
:::

:::carte ref=K27 kp=MATH-108.C3:forte lire=def-forte titre="Le mot : récurrence forte"
Pour bâtir l'étage $n + 1$, tu as le droit de t'appuyer sur **tous** les étages déjà construits, du premier jusqu'à $n$. Rien n'est volé : quand on arrive en haut, ils sont tous prouvés. Écris la bonne première ligne.
:::

:::carte ref=K28 kp=MATH-108.C3:forte lire=prop-premiers titre="Tout nombre se casse"
Ton premier grand théorème : tout entier $n \geq 2$ est un produit de nombres premiers. Un nombre premier compte comme un produit à **un seul** facteur. Le caissier a encore fait tomber les lignes.
:::

:::estompe ref=K29/1 kp=MATH-108.C3:forte montrer=1 figure=trois-files titre="N'importe quel tarif, enfin"
Retour au manège : jetons de $3$ € et de $5$ €. À prouver : tout prix entier à partir de $8$ se paie. **L'idée** : pour payer un prix, paie d'abord $3$ € de moins.
--- etape but="Trois départs" ---
$8 = 3 + 5$ ; $9 = 3 + 3 + 3$ ; $10 = 5 + 5$.
--- etape but="Reculer de trois" ---
Soit $n \geq 10$. On suppose que tous les prix de $8$ à $n$ se paient. Or $n + 1 - 3 = n - 2$ est entre $8$ et $n$ : il se paie.
--- etape but="Ajouter un jeton" ---
Un jeton de $3$ € de plus, et $n + 1$ est payé. Par récurrence forte, tout prix à partir de $8$ se paie.
:::

:::piege ref=K30/1 kp=MATH-108.C3:forte confiance=oui titre="Un seul départ, pour aller plus vite"
Le caissier abrège ta copie : « $8$ se paie. Et si un prix se paie, $3$ € de plus aussi. Donc tout se paie à partir de $8$. » Sa conclusion est vraie. Sa preuve, non : il a oublié des dominos.
--- apres ---
Reculer de $3$ demande **trois** départs. Reculer de $2$, deux. Compte les files : chacune veut sa première poussée.
:::

:::python kp=MATH-108.C3:forte titre="Une boucle qui relit ses étages"
```python
paye = [0]                          # prix payables
refus = []                          # prix refusés
for n in range(1, 61):              # n va de 1 à 60
    if n - 3 in paye or n - 5 in paye:
        paye.append(n)              # n se paie aussi
    else:
        refus.append(n)
print(refus)
```
```sortie
[1, 2, 4, 7]
```
--- apres ---
`n - 3 in paye` demande : « ce prix, plus bas, est-il déjà payé ? » La machine s'arrête à $60$ et ne dit rien de $61$. Ta preuve, elle, ne s'arrête pas.
:::

:::pont ref=K31 kp=MATH-108.C3:mecanisme domaine=info titre="Un milliard de tours, sans rien lancer"
Une borne de jeu tourne toute la nuit en répétant le même geste. Pour savoir ce qu'elle fera, une ingénieure ne la regarde pas tourner : elle cherche une phrase vraie **avant** le premier tour, que chaque tour conserve.
--- apres ---
Vraie avant, conservée à chaque tour : c'est une récurrence. On prouve ainsi qu'un programme est juste, sans l'essayer partout.
:::

:::recap refs=P5,K32,K30/2 titre="Avant la fermeture"
:::

## Comme un quant {#S6}

:::carte ref=K33 kp=MATH-108.C3:forte titre="À toi : une seconde preuve, pour vérifier la première"
Deux preuves valent mieux qu'une : si la première cache une erreur, la seconde la trahit. Reviens à l'échange du début, celui qui ajoutait un euro. Et si le client n'a **aucun** jeton de $5$ € ?
:::

:::carte ref=K34 kp=MATH-108.C3:mecanisme titre="À toi : la tour et ses huit disques"
Un grand classique d'entretien. Personne n'attend que tu déplaces les disques. On regarde si tu cherches l'étage d'en dessous.
:::

:::carte ref=K35/1 kp=MATH-108.C3:forte titre="À toi : le dernier jeton"
Fermeture. Il reste des jetons sur le comptoir, et la foraine te propose un duel. Ne calcule pas toutes les parties : commence par les plus petites.
:::

:::carte ref=K36 kp=MATH-108.C3:forte titre="À toi : le manège d'à côté"
Il n'accepte que des jetons de $4$ € et de $7$ €. Même machine à prouver, autres rouages.
:::

:::carte ref=K37 kp=MATH-108.C3:fausse-recurrence confiance=oui titre="À toi : tout vaut un"
Le vendeur de ballons revient avec une récurrence **forte**. Elle prouverait que $7^3 = 1$. Trouve l'étage où elle s'appuie sur du vide.
:::
