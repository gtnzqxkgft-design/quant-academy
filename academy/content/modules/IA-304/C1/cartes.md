## Quatre mille deux cent dix-huit {#S1}

:::mission ref=K01 kp=IA-304.C1:chiffre retour=S2 titre="Le nombre tout seul"
Trois cents pages lues en douze secondes. Et un nombre.
--- apres ---
**Un chiffre utile porte quatre étiquettes : valeur, unité, année, périmètre.** Tu sauras lire les pièges des tableaux, contrôler par des égalités comptables, et décider quand rien ne tombe juste.
:::

:::predire ref=K02 kp=IA-304.C1:controle titre="Trouve l'intrus"
Trois nombres, un seul est faux. Le rapport est fermé.
--- apres ---
Un compte se contrôle tout seul, **si l'on connaît ses égalités**. C'est ton avantage sur ceux qui ne connaissent que l'IA.
:::

## Un chiffre complet {#S2}

:::classer ref=K03 kp=IA-304.C1:chiffre figure=etiquettes titre="L'étiquette oubliée"
Valeur, unité, année, périmètre.
:::

:::exemple ref=K04/3 kp=IA-304.C1:chiffre pourquoi_apres=1 titre="950 milliers"
Le tableau dit « en milliers d'euros ». La case dit 950.
--- etape but="Ce que cela veut dire" ---
950 milliers, soit 950 000 €.
--- etape but="En millions" ---
$950 \div 1000 = 0.95$ M€. L'unité est écrite une seule fois, tout en haut du tableau : c'est elle que le modèle oublie.
:::

:::carte ref=K05 kp=IA-304.C1:chiffre titre="Deux résultats pour la même année"
Le premier rapport est-il faux ?
:::

:::estompe ref=K06 kp=IA-304.C1:chiffre montrer=2 titre="Tout en millions"
**L'idée** : chaque unité a son diviseur.
--- etape but="La table" ---
Un million, mille, ou un.
--- etape but="La conversion" ---
La valeur, divisée par le bon nombre.
--- etape but="Et ensuite" ---
Toutes les sociétés se comparent enfin.
:::

:::piege ref=K07 kp=IA-304.C1:chiffre confiance=oui titre="« On devinera »"
Il est tard, et le client attend le tableau.
--- apres ---
Où l'unité se cache-t-elle ? **Au-dessus du tableau, ou dans la première note.** Envoie toujours cette ligne au modèle, avec les nombres.
:::

:::recap refs=P1,K04/1 kp=IA-304.C1:chiffre titre="Le chiffre"
:::

## Lire un tableau {#S3}

:::classer ref=K08 kp=IA-304.C1:tableau titre="Trois signes à connaître"
Une colonne, des parenthèses, un tiret.
:::

:::exemple ref=K09/3 kp=IA-304.C1:tableau pourquoi_apres=1 titre="Des ventes au résultat"
Ventes 875, charges (790), impôt (21).
--- etape but="Avant l'impôt" ---
$875 - 790 = 85$.
--- etape but="Le résultat" ---
$85 - 21 = 64$ M€. Si le modèle rend 790 sans son signe, tout le calcul part à l'envers.
:::

:::estompe ref=K10 kp=IA-304.C1:tableau montrer=2 titre="Du texte au nombre"
**L'idée** : on nettoie, puis on regarde le premier caractère.
--- etape but="Les espaces" ---
Ils séparent les milliers. On les enlève.
--- etape but="Le tiret" ---
Il veut dire zéro.
--- etape but="Les parenthèses" ---
On les retire, et l'on met un signe moins.
:::

:::carte ref=K11 kp=IA-304.C1:tableau titre="Le tableau coupé en deux"
La page 99 commence par un nombre.
:::

:::carte ref=K12 kp=IA-304.C1:tableau titre="Demander une preuve"
Une seule de ces consignes se vérifie.
:::

:::piege ref=K13 kp=IA-304.C1:tableau confiance=oui titre="La marge, directement"
Une seule réponse, au lieu de deux. C'est tentant.
--- apres ---
Et si l'on veut quand même la marge du modèle ? **Compare-la à celle de Python.** Deux chemins différents : si les résultats diffèrent, quelqu'un a mal lu.
:::

:::recap refs=P2,K09/1 kp=IA-304.C1:tableau titre="Le tableau"
:::

## Contrôler par une égalité {#S4}

:::classer ref=K14 kp=IA-304.C1:controle titre="La bonne égalité"
Trois groupes de nombres, trois liens.
:::

:::exemple ref=K15/3 kp=IA-304.C1:controle pourquoi_apres=1 titre="Soixante-douze de trop"
Actif 2 140. Capitaux propres 905, dettes 1 163.
--- etape but="Le passif" ---
$905 + 1163 = 2068$.
--- etape but="L'écart" ---
$2140 - 2068 = 72$. C'est huit fois neuf : deux chiffres ont peut-être été échangés. Commence par relire 1 163.
:::

:::estompe ref=K16 kp=IA-304.C1:controle montrer=2 titre="Le bilan tombe-t-il juste ?"
**L'idée** : un écart, puis une petite tolérance.
--- etape but="L'écart" ---
L'actif, moins tout le reste.
--- etape but="La tolérance" ---
Un écart positif ou négatif, d'une unité au plus.
--- etape but="Le verdict" ---
Vrai ou faux, sans discussion.
:::

:::carte ref=K17 kp=IA-304.C1:controle titre="Mille et un"
Un tout petit écart. Faut-il s'inquiéter ?
:::

:::carte ref=K18 kp=IA-304.C1:controle titre="Deux erreurs qui s'annulent"
Dix de trop d'un côté, dix de trop de l'autre.
:::

:::piege ref=K19 kp=IA-304.C1:controle confiance=oui titre="« Le contrôle passe »"
La case est verte. On respire.
--- apres ---
Que faut-il ajouter à l'égalité ? **L'année de l'en-tête, et quelques nombres relus au hasard.** Trois petits contrôles différents valent mieux qu'un gros.
:::

:::recap refs=P3,K15/1 kp=IA-304.C1:controle titre="Le contrôle"
:::

## Quand ça ne tombe pas juste {#S5}

:::carte ref=K20 kp=IA-304.C1:doute titre="Le contrôle échoue"
Garde ton calme, et suis la piste.
:::

:::carte ref=K21 kp=IA-304.C1:doute titre="Le temps de relire"
Pas tous les nombres : seulement ceux qui sont signalés.
:::

:::carte ref=K22 kp=IA-304.C1:doute titre="Divisible par neuf"
Un vieux truc de comptable.
:::

:::carte ref=K23 kp=IA-304.C1:doute titre="L'écart a un visage"
Tu l'as déjà vu, dans une autre case.
:::

:::carte ref=K24 kp=IA-304.C1:doute titre="Le détective"
L'écart raconte ce qui s'est passé.
:::

:::carte ref=K25 kp=IA-304.C1:doute titre="La page mal scannée"
Une tache noire, juste sur le nombre.
:::

:::piege ref=K26 kp=IA-304.C1:doute confiance=oui titre="Quatre-vingt-dix-neuf pour cent"
Un score superbe, sur deux mille nombres.
--- apres ---
Comment trouver ces vingt-là sans tout relire ? **Les égalités en signalent la plupart**, et un échantillon te dit combien il en reste.
:::

:::recap refs=P4,K21/2 kp=IA-304.C1:doute titre="Le doute"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-304.C1:chiffre titre="« Comment faites-vous ? »"
Il connaît la comptabilité. Il ne connaît pas l'IA.
--- apres ---
Parle-lui de l'unité et du périmètre : **ce sont ses problèmes de tous les jours.** Il voit que tu connais son métier.
:::

:::predire ref=K28 kp=IA-304.C1:tableau titre="« Qui calcule ? »"
Une question courte, qui sépare les candidats.
--- apres ---
Le modèle lit, le programme calcule. **Cette séparation rassure tous ceux qui signent des comptes.**
:::

:::carte ref=K29 kp=IA-304.C1:controle titre="« C'est juste ? »"
Dis ce que tu contrôles, et ce que tu ne contrôles pas.
:::

:::carte ref=K30 kp=IA-304.C1:doute titre="« Et un chiffre douteux ? »"
On cherche ton honnêteté.
:::

:::recap refs=K04/2,K21/3 kp=IA-304.C1:doute titre="Avant de partir"
:::
