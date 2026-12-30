## Le même CV {#S1}

:::mission ref=K01 kp=IA-402.C5:biais retour=S4 titre="Le même CV"
L'éditeur jure que son logiciel est juste.
--- apres ---
**Pour mesurer un biais, on ne change qu'une chose.** Deux dossiers identiques, un prénom différent, et on compte les désaccords. C'est la seule façon de séparer le prénom de tout le reste.
:::

:::predire ref=K02 kp=IA-402.C5:inventer titre="La case vide"
Il reste une minute, et une question.
--- apres ---
**Un modèle fait comme toi : il tente.** On l'a longtemps noté avec ce barème. Il a donc appris qu'une invention vaut mieux qu'un silence. Tu sauras changer la règle.
:::

## Pourquoi il invente {#S2}

:::exemple ref=K03/3 kp=IA-402.C5:inventer pourquoi_apres=1 titre="Parler ou se taire"
Sûr à 0,8. Une erreur coûte 2.
--- etape but="Les bons cas" ---
$0{,}8 \times 1 = 0{,}8$.
--- etape but="Les mauvais" ---
$0{,}2 \times 2 = 0{,}4$. Gain moyen : $0{,}4$. C'est mieux que zéro : il peut parler. Avec une erreur à 5, il devrait se taire.
:::

:::estompe ref=K04 kp=IA-402.C5:inventer montrer=0 titre="Le bon seuil"
**L'idée** : comparer ce que l'on gagne et ce que l'on risque.
--- etape but="Un essai" ---
Les bons cas, moins trois fois les mauvais.
--- etape but="L'équilibre" ---
Quand les deux côtés pèsent-ils pareil ?
--- etape but="La décision" ---
Au-dessus, ou au-dessous ?
:::

:::carte ref=K06 kp=IA-402.C5:inventer lire=prop-seuil titre="La règle, en code"
Deux lignes qui évitent bien des procès.
:::

:::carte ref=K05 kp=IA-402.C5:inventer titre="Lu mille fois, lu une fois"
Deux questions, le même ton assuré.
:::

:::carte ref=K07 kp=IA-402.C5:inventer titre="Lui apprendre le silence"
Il ne le dira pas tout seul.
:::

:::piege ref=K08 kp=IA-402.C5:inventer confiance=oui titre="« Il donne la page »"
Page 214, troisième paragraphe.
--- apres ---
Comment repérer une fausse référence ? **Cherche-la hors du modèle.** Vrai auteur, vraie revue, titre qui n'existe pas : le mélange le plus courant.
:::

:::recap refs=P1,K03/1 kp=IA-402.C5:inventer titre="L'invention"
:::

## Vérifier ce qu'il dit {#S3}

:::exemple ref=K10/3 kp=IA-402.C5:verifier pourquoi_apres=1 titre="Deux affirmations"
Chacune est juste avec une chance de 0,8.
--- etape but="Les deux ensemble" ---
$0{,}8 \times 0{,}8 = 0{,}64$.
--- etape but="Et une page entière ?" ---
Avec dix affirmations, il reste environ une chance sur dix que tout soit juste. Une longue réponse est presque sûrement fausse **quelque part**.
:::

:::carte ref=K12 kp=IA-402.C5:verifier titre="Dans quel ordre ?"
Tu as vingt minutes.
:::

:::classer ref=K13 kp=IA-402.C5:verifier titre="Que faire de cette phrase ?"
Toutes ne méritent pas le même effort.
:::

:::estompe ref=K11 kp=IA-402.C5:verifier montrer=2 figure=vante titre="Se vante-t-il ?"
**L'idée** : garder les réponses où il se dit sûr, et compter combien sont justes. Pointillés : un modèle honnête. Trait plein : le nôtre.
--- etape but="Garder" ---
Une ligne par réponse, avec sa confiance.
--- etape but="Compter" ---
Des 1 et des 0 : leur moyenne est la part juste.
--- etape but="Le seuil" ---
Que fais-tu de celle qui tombe pile dessus ?
:::

:::carte ref=K14 kp=IA-402.C5:verifier titre="« Tu es sûr ? »"
La question que tout le monde pose.
:::

:::piege ref=K15 kp=IA-402.C5:verifier confiance=oui titre="« Deux modèles d'accord »"
Deux entreprises, deux pays, une réponse.
--- apres ---
Leur accord sert-il à quelque chose ? **Leur désaccord, oui.** Quand ils divergent, un humain regarde. Quand ils s'accordent, on tire quelques cas au sort.
:::

:::recap refs=P2,K10/1 kp=IA-402.C5:verifier titre="La vérification"
:::

## Mesurer un biais {#S4}

:::exemple ref=K16/3 kp=IA-402.C5:biais figure=paires pourquoi_apres=1 titre="Cent dossiers, deux prénoms"
12 passent seulement avec A, 4 seulement avec B.
--- etape but="Oublier les accords" ---
84 dossiers ont la même réponse deux fois.
--- etape but="Compter les désaccords" ---
$(12 - 4) / 100 = 8\,\%$. A gagne 8 points. Reste à savoir si le hasard aurait pu en faire autant.
:::

:::carte ref=K09 kp=IA-402.C5:biais titre="71, 68, 67, 70"
Le même CV, quatre notes.
:::

:::carte ref=K17 kp=IA-402.C5:biais lire=prop-paires titre="Hasard, ou pas ?"
On ne regarde que les désaccords.
:::

:::carte ref=K18 kp=IA-402.C5:biais titre="8 % en moyenne"
Le chiffre du rapport annuel.
:::

:::carte ref=K20 kp=IA-402.C5:biais titre="La colonne retirée"
On l'a effacée du fichier. Et pourtant.
:::

:::piege ref=K21 kp=IA-402.C5:biais confiance=oui titre="« Il est neutre »"
Des chiffres, pas d'opinion. L'argument plaît.
--- apres ---
Alors, à quoi le comparer ? **À une décision que l'on pourrait défendre devant la personne concernée**, pas à celle d'hier.
:::

:::recap refs=P3,K16/1 kp=IA-402.C5:biais titre="Le biais"
:::

## Travailler avec ses limites {#S5}

:::exemple ref=K23/3 kp=IA-402.C5:limiter pourquoi_apres=1 titre="Un score trop beau"
92 % au test. 20 % des questions déjà lues.
--- etape but="Retirer les copies" ---
$92 - 20 = 72$ bonnes réponses.
--- etape but="Sur les neuves" ---
$72 / 80 = 90\,\%$. Ici, l'écart est faible. Mais personne ne te dira quelle part était déjà lue. D'où l'intérêt d'un test à toi, jamais publié.
:::

:::classer ref=K22 kp=IA-402.C5:limiter titre="À chacun son métier"
Il sait écrire. Et pour le reste ?
:::

:::carte ref=K24 kp=IA-402.C5:limiter titre="Cinq façons de demander"
« Quel est le délai ? » « C'est long ? »
:::

:::carte ref=K25 kp=IA-402.C5:limiter titre="La clause du milieu"
Page 53, une petite phrase.
:::

:::manipuler modele=fonction famille=affine ref=K19 kp=IA-402.C5:limiter titre="Le temps du relecteur" m=3 p=15 x=5 x_min=0 x_max=50 x_pas=1 y_min=0 y_max=165 nom_x="dossiers" nom_y="minutes" niveau=120 sans=formule,racines masquer=antecedent
Ajoute des dossiers. Où finissent ses deux heures ?
--- apres ---
**Une relecture a un débit.** Si le modèle produit deux cents dossiers par jour, un seul relecteur n'est qu'une signature.
:::

:::piege ref=K26 kp=IA-402.C5:limiter confiance=oui titre="« Un humain relit tout »"
La phrase rassure le comité.
--- apres ---
Comment l'aider à rester attentif ? **Lui montrer les passages douteux en premier, et lui faire écrire sa raison.** Un clic sur « valider » n'est pas une relecture.
:::

:::recap refs=P4,K23/1 kp=IA-402.C5:limiter titre="Les limites"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-402.C5:inventer titre="« Pourquoi inventent-ils ? »"
Une question simple, une réponse en deux temps.
--- apres ---
Finis par ce que tu fais : **« Je donne la source, j'exige la citation, et je fais payer l'erreur plus cher que le silence dans mon test. »**
:::

:::predire ref=K28 kp=IA-402.C5:verifier titre="« Sans tout relire ? »"
Mille réponses par jour, deux personnes.
--- apres ---
Le chiffre à annoncer : **« Voici notre taux d'erreur du mois, et le nombre de cas relus. »** Une équipe qui le connaît est déjà rare.
:::

:::carte ref=K29 kp=IA-402.C5:biais titre="« Prouvez-le »"
La juriste a croisé les bras.
:::

:::carte ref=K30 kp=IA-402.C5:limiter titre="« Jamais ? »"
Le silence se fait autour de la table.
:::

:::recap refs=K03/2,K16/2 kp=IA-402.C5:inventer titre="Avant de partir"
:::
