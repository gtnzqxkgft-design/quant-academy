## Signer pour toute tolérance {#S1}

:::mission ref=K01 kp=MATH-206.C3:copie retour=S7 titre="L'enveloppe fermée"
Un atelier vend des bras robots de soudure. Le client pose une enveloppe fermée sur la table. « Ma tolérance est écrite dedans. Garantissez-moi un bras **avant** que je l'ouvre. » Le stagiaire regarde B : à un millième de millimètre dès le départ. Son stylo est déjà sorti.
--- apres ---
Garde ton pari. L'ingénieure n'a encore rien signé, et l'enveloppe est toujours fermée.
:::

:::predire ref=K02 kp=MATH-206.C3:copie titre="Supposons un centième"
« Faisons un essai, dit le stagiaire. Un centième de millimètre, c'est sévère, non ? » L'ingénieure lui tend une feuille. Fais le calcul pour les deux bras.
--- apres ---
Une correction contre $40\,000$. Le stagiaire tend la main vers le contrat de B. L'ingénieure la retient : « Le centième, c'est **toi** qui l'as inventé. »
:::

:::manipuler modele=limite u="(2n + 1)/(n + 3)" limite=2 epsilon=0.5 epsilon_crans=0.1,0.25,0.5 rang=1 rang_min=1 rang_max=60 rang_pas=1 n_max=80 unite_y=mm ref=K03 kp=MATH-206.C3:copie titre="Un bras d'entraînement"
Avant A et B, un bras plus simple, qui vise $2$ mm. Règle la marge $\varepsilon$ sur $0{,}1$, puis avance le rang jusqu'à ce que plus aucun point ne sorte du couloir.
--- apres ---
Pour un dix-millième, il faudrait un écran long comme une rue. Et l'enveloppe est fermée : on ne sait même pas où régler le curseur. Il faut une réponse qui se passe de lui.
:::

:::carte ref=K04 kp=MATH-206.C3:copie lire=def-limite titre="La garantie, écrite"
$(u_n)$ **tend vers** $\ell$ : pour **toute** marge $\varepsilon > 0$, il existe un rang $N$ tel que, pour tout $n \geq N$, $\lvert u_n - \ell \rvert \leq \varepsilon$. L'enveloppe, c'est $\varepsilon$ ; le nombre de corrections, c'est $N$. Une suite **converge** si elle a pour limite un **nombre**. Sinon, elle **diverge**.
:::

:::predire ref=K05 kp=MATH-206.C3:copie titre="Répondre sans ouvrir"
L'ingénieure prend une feuille et n'y écrit aucun nombre. À la place de la tolérance, une lettre. Essaie sur le bras d'entraînement.
--- apres ---
Une formule, et l'enveloppe peut rester fermée : la réponse est prête pour tout ce qu'elle peut contenir. Reste à en faire une preuve que personne ne puisse renvoyer.
:::

## Le brouillon et la copie {#S2}

:::predire ref=K06 kp=MATH-206.C3:copie titre="La feuille tombée par terre"
Cinq lignes, tout y est. Le stagiaire a trébuché, les bandes de papier sont mélangées. Avant toute explication, remets-les debout : qui doit parler en premier ?
--- apres ---
Aucune ligne n'est difficile. Ce qui fait tomber une copie, c'est rarement le calcul : c'est une lettre qui parle avant d'avoir été présentée.
:::

:::carte ref=K07 kp=MATH-206.C3:copie figure=deux-feuilles titre="Deux feuilles, deux sens"
Mais d'où sort ce $\dfrac{5}{\varepsilon}$ ? D'une autre feuille. Au **brouillon**, on marche à l'envers : on part de l'écart que l'on veut, et on remonte jusqu'au rang. Sur la **copie**, on marche à l'endroit. Le brouillon trouve, la copie prouve.
:::

:::exemple ref=K08 kp=MATH-206.C3:copie pourquoi_apres=2 titre="Une copie, ligne par ligne"
À prouver : $v_n = \dfrac{4n + 1}{n + 2}$ tend vers $4$. Le brouillon a trouvé un écart de $\dfrac{7}{n + 2}$, plus petit que $\dfrac{7}{n}$ pour $n \geq 1$. Voici la copie.
--- etape but="La tolérance arrive" ---
Soit $\varepsilon > 0$. On ne la choisit pas : on la reçoit.
--- etape but="On répond" ---
On choisit un entier $N \geq \dfrac{7}{\varepsilon}$. Inutile de raconter comment on y a pensé.
--- etape but="N'importe quel rang, après N" ---
Soit $n \geq N$. On calcule : $4n + 1 - 4(n + 2) = -7$, donc $\lvert v_n - 4 \rvert = \dfrac{7}{n + 2}$. La valeur absolue avale le signe.
--- etape but="La chaîne" ---
$\dfrac{7}{n + 2} \leq \dfrac{7}{n} \leq \dfrac{7}{N} \leq \varepsilon$. Tous les maillons vont dans le même sens.
--- etape but="Fermer" ---
$\varepsilon$ était quelconque : $(v_n)$ tend vers $4$.
:::

:::estompe ref=K09 kp=MATH-206.C3:copie montrer=1 titre="Le brouillon est pour toi"
Nouveau bras, $u_n = \dfrac{6n - 1}{2n + 4}$, cible $3$. La copie est presque prête. Il lui manque ce que seul le brouillon peut trouver.
--- etape but="La tolérance arrive" ---
Soit $\varepsilon > 0$.
--- etape but="On répond" ---
On choisit un entier $N \geq \dfrac{13}{2\varepsilon}$.
--- etape but="On vérifie" ---
Soit $n \geq N$. Alors $\lvert u_n - 3 \rvert = \dfrac{13}{2n + 4} \leq \dfrac{13}{2n} \leq \dfrac{13}{2N} \leq \varepsilon$.
--- etape but="Fermer" ---
$\varepsilon$ était quelconque : $(u_n)$ tend vers $3$.
--- apres ---
À $0{,}01$, le vrai plus petit rang est $648$. La copie répond $650$, et elle est juste : on a promis **un** rang, pas le meilleur.
:::

:::piege ref=K10 kp=MATH-206.C3:copie confiance=oui titre="La copie du stagiaire"
Il est fier de lui : tous ses calculs tombent juste. Le jury lit, hoche la tête, puis rend la feuille.
--- apres ---
C'est l'erreur du premier essai, au centième. Un nombre à la place de $\varepsilon$, et la garantie ne vaut plus que pour ce nombre.
:::

:::travail duree=25 titre="Ta copie, à l'encre"
Sur papier, démontre que $u_n = \dfrac{5n + 2}{n + 4}$ tend vers $5$. Prends deux feuilles. Le brouillon d'abord, à l'envers, aussi sale que tu veux. Puis la copie, à l'endroit, sans rature.
--- grille ---
- La première ligne de la copie introduit $\varepsilon$.
- $N$ est défini à partir de $\varepsilon$, et j'ai écrit que c'est un entier.
- La ligne « soit $n \geq N$ » est écrite.
- La chaîne d'inégalités se termine par $\leq \varepsilon$, et tous ses maillons vont dans le même sens.
- Aucune ligne ne commence par ce qu'il faut démontrer.
--- apres ---
Contrôle ton brouillon : l'écart vaut $\dfrac{18}{n + 4}$, au plus $\dfrac{18}{n}$, et tout entier $N \geq \dfrac{18}{\varepsilon}$ convient. Une autre formule, plus exigeante, est juste aussi.
:::

## Remplacer l'écart par plus grand et plus simple {#S3}

:::predire ref=K11 kp=MATH-206.C3:majorer titre="Vingt corrections, puis vingt de plus"
Le stagiaire surgit : « Venez voir le nouveau bras ! » Il a pris deux photos, l'une après $20$ corrections, l'autre après $40$. Il ne veut montrer que la première.
--- apres ---
L'écart de ce bras avec $4$ vaut $\dfrac{\lvert n - 20 \rvert}{n^2 + 5}$. Il s'annule une fois, puis il repart. Toucher la cible n'est pas y rester.
:::

:::manipuler modele=limite u="(4n^2 + n)/(n^2 + 5)" limite=4 epsilon=0.02 epsilon_crans=0.01,0.02 rang=14 rang_min=14 rang_max=100 rang_pas=1 n_min=14 n_max=120 y_min=3.965 y_max=4.025 unite_y=mm ref=K12 kp=MATH-206.C3:majorer titre="Elle entre, elle ressort"
Règle la marge sur $0{,}01$. Suis les points de gauche à droite : ils entrent, ils ressortent, ils reviennent. Où placer le rang pour que plus **rien** ne sorte ?
--- apres ---
Seul compte le dernier retour. Et si le client passait à un millième ? Le stagiaire refuse de recommencer à la main : il ouvre un éditeur de code.
:::

:::python kp=MATH-206.C3:majorer titre="Le raccourci du stagiaire"
```python
# distance à la cible
def ecart(n):
    u = (4*n*n + n) / (n*n + 5)
    return abs(u - 4)

n = 1
# tant qu'on est trop loin
while ecart(n) > 0.01:
    n = n + 1
print(n)
```
```sortie
18
```
--- apres ---
Ton curseur avait trouvé un autre nombre. Le programme n'a pas de bogue : il a répondu, sans se tromper, à une autre question que la tienne.
:::

:::piege ref=K13 kp=MATH-206.C3:copie confiance=oui titre="Que prouve cet affichage ?"
Le stagiaire recopie le nombre dans le contrat : « C'est l'ordinateur qui le dit. » Que dit-il exactement ?
--- apres ---
Et une boucle jusqu'à un milliard ? Elle dirait tout du premier milliard de termes, et rien des suivants. Pour **tous** les rangs à la fois, il faut une inégalité.
:::

:::carte ref=K14 kp=MATH-206.C3:majorer lire=prop-majorer titre="Plus grand, mais plus simple"
Résoudre $\dfrac{\lvert n - 20 \rvert}{n^2 + 5} \leq \varepsilon$ ? Pénible, et inutile. On **majore** : on remplace l'écart par quelque chose de plus **grand**, de plus **simple**, et qui passe quand même sous toute tolérance. Si le grand est sous $\varepsilon$, le petit y est aussi.
:::

:::estompe ref=K15 kp=MATH-206.C3:majorer montrer=1 titre="Un rang, deux conditions"
La copie du bras qui ressort. **L'idée** : attendre d'avoir passé $20$, puis remplacer l'écart par $\dfrac{1}{n}$.
--- etape but="La tolérance arrive" ---
Soit $\varepsilon > 0$.
--- etape but="On répond" ---
On choisit un entier $N$ tel que $N \geq 20$ et $N \geq \dfrac{1}{\varepsilon}$ : au moins la plus grande des deux valeurs.
--- etape but="Se débarrasser de la valeur absolue" ---
Soit $n \geq N$. Comme $n \geq 20$, l'écart vaut $\dfrac{n - 20}{n^2 + 5}$.
--- etape but="Grandir le haut, rétrécir le bas" ---
$\dfrac{n - 20}{n^2 + 5} \leq \dfrac{n}{n^2} = \dfrac{1}{n} \leq \dfrac{1}{N} \leq \varepsilon$.
--- etape but="Fermer" ---
$\varepsilon$ était quelconque : $(u_n)$ tend vers $4$.
:::

:::piege ref=K16 kp=MATH-206.C3:majorer confiance=oui titre="« On garde le plus simple »"
Le stagiaire a compris le truc et l'applique partout : « Je barre ce qui dépasse. » Relis sa chaîne, maillon par maillon.
--- apres ---
Barrer un $+\,3$ en bas agrandit la fraction : permis. Barrer un $-\,3$ la rapetisse : interdit. Avant chaque maillon, une seule question : est-ce que je **grandis** ?
:::

:::pont ref=K18 kp=MATH-206.C3:majorer domaine=physique titre="La pesanteur, là-haut"
Plus on monte, moins on pèse. L'équipe d'un ballon-sonde veut pourtant garder la valeur du sol dans ses calculs. L'erreur exacte est une fraction pénible. Une physicienne la remplace d'un trait de crayon.
--- apres ---
Les physiciens passent leur temps à faire cela : ils ne calculent pas l'erreur, ils la **majorent** par quelque chose que l'on calcule de tête.
:::

:::carte ref=K17/1 kp=MATH-206.C3:majorer titre="À toi, sans aide : deux coups de ciseaux"
Dernier bras de la série. En haut, quelque chose à barrer ; en bas aussi. Avant chaque coup, vérifie que la fraction grandit. Puis donne ton rang.
:::

## Une seule arrivée, et des termes rangés {#S4}

:::predire ref=K19 kp=MATH-206.C3:unicite titre="Deux notes de service"
Lundi matin, deux notes sur le même bras, deux limites différentes, deux signatures. « L'une est peut-être un peu moins vraie », propose le stagiaire. L'ingénieure prend deux couleurs et trace deux couloirs.
--- apres ---
Avec cette marge, à partir d'un certain rang, la pointe devrait être dans les deux couloirs à la fois. Ils ne se touchent pas. L'une des notes est fausse. Et remarque : la marge est le **tiers** de $0{,}06$.
:::

:::estompe ref=K20 kp=MATH-206.C3:unicite montrer=1 figure=deux-couloirs titre="Jamais deux limites"
**L'idée** : si une suite avait deux limites, deux couloirs assez étroits se disputeraient les mêmes termes.
--- etape but="Supposer le contraire" ---
Soit $\ell \neq \ell'$ deux limites, et $d = \lvert \ell - \ell' \rvert > 0$. On prend $\varepsilon = \dfrac{d}{3}$.
--- etape but="Un rang pour les deux" ---
$N_1$ convient pour $\ell$, $N_2$ pour $\ell'$. Au rang $n = \max(N_1, N_2)$, le plus grand des deux, les deux promesses tiennent.
--- etape but="Passer par le terme" ---
$d \leq \lvert \ell - u_n \rvert + \lvert u_n - \ell' \rvert \leq 2\varepsilon = \dfrac{2d}{3}$.
--- etape but="Conclure" ---
Avec $d > 0$, c'est impossible. Une suite a **au plus une** limite.
:::

:::classer ref=K21 kp=MATH-206.C3:unicite titre="Qui tient le stylo ?"
Quelque chose a changé. Jusqu'ici, $\varepsilon$ tombait de l'enveloppe. Dans la dernière preuve, **on** a écrit $\dfrac{d}{3}$, et personne n'a protesté. De la triche ? Regarde qui a promis quoi.
--- apres ---
Quand une garantie est déjà signée, c'est toi le client. Le même mot, « limite », te fait changer de chaise.
:::

:::estompe ref=K22 kp=MATH-206.C3:bornee montrer=2 titre="Un milliard au démarrage"
Un terme à un milliard empêche-t-il de converger ? Non : seule compte la fin. Mais alors, une suite convergente peut-elle s'échapper aussi loin qu'elle veut ? **L'idée** : ranger le début à part.
--- etape but="Poser une question à la limite" ---
$(u_n)$ tend vers $\ell$. On choisit $\varepsilon = 1$ : il existe $N$ tel que $\lvert u_n - \ell \rvert \leq 1$ dès que $n \geq N$.
--- etape but="Ranger la fin" ---
Pour ces rangs, $\lvert u_n \rvert \leq \lvert u_n - \ell \rvert + \lvert \ell \rvert \leq \lvert \ell \rvert + 1$.
--- etape but="Ranger le début" ---
Avant $N$, il ne reste que $\lvert u_0 \rvert, \dots, \lvert u_{N-1} \rvert$ : une liste **finie**, qui a un plus grand nombre.
--- etape but="Réunir" ---
$M$ est le plus grand nombre de cette liste, complétée par $\lvert \ell \rvert + 1$. Alors $\lvert u_n \rvert \leq M$ pour tout $n$ : la suite est **bornée**.
:::

:::piege ref=K23 kp=MATH-206.C3:bornee confiance=oui titre="Dans un sens, dans l'autre"
« Convergente, donc bornée. » Le stagiaire recopie la phrase dans son carnet, puis en tire quatre autres. Toutes ne se valent pas.
--- apres ---
Sortir de tout plafond, c'est diverger à coup sûr. Rester sous un plafond ne promet rien : le bras B, lui aussi, est borné. Garde-le en tête.
:::

:::recap refs=P1,P3,K22/2 titre="Trois retours en arrière"
:::

## Prouver qu'il n'y a pas de limite {#S5}

:::manipuler modele=limite u="(-1)^n" limite=0.5 epsilon=2 epsilon_crans=0.5,1,1.5,2 rang=1 rang_min=1 rang_max=20 rang_pas=1 n_max=24 y_min=-3 y_max=3 sans_limite=oui ref=K24 kp=MATH-206.C3:nier titre="Change de chaise"
C'est toi le client. On te vend $(-1)^n$ en jurant qu'elle « tend vers $0{,}5$ ». Essaie chaque marge, promène le rang, et cherche celles que le vendeur ne peut **jamais** honorer.
--- apres ---
Une marge sans réponse, et $0{,}5$ est éliminé. Un candidat de moins. Il reste… tous les autres réels. Tu ne vas pas les essayer un par un.
:::

:::estompe ref=K25 kp=MATH-206.C3:nier montrer=1 titre="Une infinité de candidats, une seule marge"
**L'idée** : ne pas demander au candidat qui il est. Si les termes se serrent autour de lui, ils se serrent aussi **entre eux**.
--- etape but="Un candidat sans nom" ---
Supposons que $(-1)^n$ tende vers un réel $\ell$. On n'en sait rien de plus.
--- etape but="Choisir la marge" ---
On prend $\varepsilon = \dfrac{1}{2}$ : il existe $N$ tel que $\lvert u_n - \ell \rvert \leq \dfrac{1}{2}$ dès que $n \geq N$.
--- etape but="Comparer deux voisins" ---
Pour $n \geq N$ : $\lvert u_{n+1} - u_n \rvert \leq \lvert u_{n+1} - \ell \rvert + \lvert \ell - u_n \rvert \leq 1$.
--- etape but="Regarder la suite" ---
Or deux voisins sont à $2$ l'un de l'autre. Contradiction : aucun réel ne convient.
--- apres ---
Une seule marge a éliminé tous les réels d'un coup, et tu n'as jamais eu besoin de savoir où était $\ell$.
:::

:::carte ref=K26 kp=MATH-206.C3:nier lire=def-negation titre="Le refus, mot à mot"
Refuser une garantie s'écrit avec le même soin que la donner. Chaque « pour tout » devient « il existe », chaque « il existe » devient « pour tout », et l'inégalité finale se retourne. L'erreur classique : n'en changer qu'un sur trois.
:::

:::piege ref=K27 kp=MATH-206.C3:nier confiance=oui titre="Des éclairs de plus en plus rares"
Une machine clignote : éteinte presque tout le temps, allumée aux rangs $1$, $2$, $4$, $8$, $16$… Au bout d'un moment, on jurerait qu'elle est morte. Compte les éclairs, puis tranche.
--- apres ---
**Presque tous** ne veut pas dire « tous, à partir d'un rang ». Pour qu'une suite converge, il faut un **dernier** intrus. Ici, il y en a toujours un autre plus loin.
:::

:::pont ref=K28 kp=MATH-206.C3:nier domaine=finance titre="Stable, en moyenne"
Un solde fait la navette entre deux montants, sans jamais se fatiguer. Une note de synthèse annonce qu'il « tend vers $50$ € ». Sors ta marge la plus large.
--- apres ---
La moyenne vaut bien $50$ €. Mais le jour où l'on retire l'argent, on trouve $100$ ou $0$, jamais la moyenne. **Moyenne** et **limite** ne répondent pas à la même question.
:::

:::recap refs=P2,P5,K24/2 titre="Une promesse à tenir, deux à casser"
:::

## Plus haut que tout plancher {#S6}

:::predire ref=K29 kp=MATH-206.C3:infini titre="D'abord dans le trou"
L'atelier fait ses comptes. Aux premiers bras livrés, il perd de l'argent. Puis le vent tourne. La banque attend un seuil, dépassé une fois pour toutes. Méfie-toi : cela se joue à presque rien.
--- apres ---
À $37$ bras, il manquait un seul millier. Mais la banque change d'avis : elle double le seuil, puis le décuple. Tu connais ce jeu. Il faut encore une réponse écrite d'avance.
:::

:::carte ref=K30 kp=MATH-206.C3:infini lire=def-infini titre="Un plancher à la place du couloir"
$(u_n)$ **tend vers $+\infty$** : pour **tout** plancher $A$, il existe un rang $N$ tel que, pour tout $n \geq N$, $u_n \geq A$. Plus de marge, plus de cible : l'adversaire monte le plancher autant qu'il veut. $+\infty$ n'est pas un nombre : cette suite **diverge**.
:::

:::estompe ref=K31 kp=MATH-206.C3:infini montrer=1 titre="Plus petit, plus simple, et qui monte encore"
Un écart, on le majore. Une suite qui monte, on la **minore**. **L'idée** : sacrifier la moitié de $n^2$ pour éponger $10n$.
--- etape but="Le plancher arrive" ---
Soit $A$ un réel, aussi grand que l'adversaire veut.
--- etape but="On répond" ---
On choisit un entier $N$ tel que $N \geq 20$ et $\dfrac{N^2}{2} \geq A$.
--- etape but="On minore" ---
Soit $n \geq N$. Comme $n \geq 20$, $10n \leq \dfrac{n^2}{2}$, donc $u_n = n^2 - 10n \geq \dfrac{n^2}{2}$.
--- etape but="La chaîne" ---
$u_n \geq \dfrac{n^2}{2} \geq \dfrac{N^2}{2} \geq A$. Le plancher était quelconque : $(u_n)$ tend vers $+\infty$.
:::

:::piege ref=K32 kp=MATH-206.C3:infini confiance=oui titre="Elle dépasse tout, donc…"
$2$, puis $1$, puis $4$, puis $1$, puis $6$… Le stagiaire parcourt la liste : un million y est, un milliard aussi. Il referme le dossier.
--- apres ---
**Non majorée** : elle dépasse tout plancher, au moins une fois. **Tend vers $+\infty$** : elle finit par rester au-dessus. Entrer, rester : c'est la même différence depuis le début du chapitre.
:::

:::recap refs=P4,P6,K17/2 titre="Grandir, rapetisser"
:::

## Comme un quant {#S7}

:::carte ref=K33 kp=MATH-206.C3:copie titre="À toi : deux fautes dans six lignes"
Corriger la copie d'un autre se fait avec des nombres, pas avec des impressions. Choisis un $\varepsilon$, choisis un $n$, et fais passer chaque ligne au contrôle.
:::

:::carte ref=K34 kp=MATH-206.C3:copie titre="À toi : changer un mot"
L'avocat du client retouche la garantie : ici un $3$, là un $<$. « C'est presque la même chose », dit-il. Presque, ou exactement ?
:::

:::carte ref=K35 kp=MATH-206.C3:unicite titre="À toi : rien que des entiers"
Une suite qui n'a le droit de se poser que sur les entiers, et qui converge. Aucune formule. La question te laisse choisir la marge : c'est toi le client.
:::

:::carte ref=K36 kp=MATH-206.C3:bornee confiance=oui titre="À toi : battre un paquet infini"
Toutes les preuves du chapitre parlent de rangs, donc d'ordre. Et voilà que quelqu'un mélange tout. L'intuition crie au désastre. Compte les intrus.
:::

:::pont ref=K37 kp=MATH-206.C3:copie domaine=pro titre="Dix mille essais réussis"
Le client a perdu patience, et il a des chiffres. Dans un dossier, une règle qui a marché dix mille fois a l'air d'une preuve. Choisis ce que tu lui réponds, puis dis-le à voix haute, en deux phrases.
--- apres ---
« Testé » et « démontré » sont deux tampons différents. On peut décider de se contenter du premier, à condition de savoir lequel on signe. L'enveloppe est encore sur la table : ouvre-la.
:::
