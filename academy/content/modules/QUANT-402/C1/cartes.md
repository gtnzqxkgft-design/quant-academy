## Un test trop beau {#S1}

:::mission ref=K01 kp=QUANT-402.C1:decalage retour=S6 titre="La stratégie qui ne perd jamais"
Cherche ce que le programme sait, et à quel moment.
--- apres ---
Un backtest rejoue une stratégie sur le passé. Dans ce chapitre, tu en construis un qui ne triche pas.
:::

:::predire ref=K02 kp=QUANT-402.C1:decalage titre="Lundi soir"
La cloche a sonné, le marché est fermé.
--- apres ---
Règle d'or : la position choisie ce soir ne touche que le rendement de demain.
:::

## Séparer les étapes {#S2}

:::carte ref=K03 kp=QUANT-402.C1:etapes lire=def-backtest titre="De la donnée au résultat"
Demande-toi de quoi chaque étape a besoin.
:::

:::classer ref=K04 kp=QUANT-402.C1:etapes titre="Trois lignes, trois étapes"
Décider, doser, ou compter ?
:::

:::exemple ref=K05/1 kp=QUANT-402.C1:etapes pourquoi_apres=1 titre="Doser une position"
Budget 700 €, cours 60 €.
--- etape but="Diviser" ---
$700 \div 60 \approx 11{,}7$.
--- etape but="Arrondir vers le bas" ---
11 titres, pour 660 €.
--- etape but="Garder le reste" ---
40 € restent sur le compte.
:::

:::carte ref=K06 kp=QUANT-402.C1:etapes titre="Programmer un signal"
La fonction ne fait qu'une chose : dire oui ou non, chaque soir.
:::

:::piege ref=K07 kp=QUANT-402.C1:etapes confiance=oui titre="300 lignes d'un coup"
Imagine que tu cherches une erreur dedans.
--- apres ---
Qui vérifie un résultat agréable ? Presque personne. Des morceaux courts se testent un par un, même quand tout va bien.
:::

:::recap refs=P1,K08/1 kp=QUANT-402.C1:etapes titre="Dose et moyenne"
:::

## Décaler le signal {#S3}

:::predire ref=K09 kp=QUANT-402.C1:decalage titre="Trois jours, deux ordres"
Suis tes titres, soir après soir.
--- apres ---
Chaque matin, une seule question : quelle position avais-tu choisie hier soir ?
:::

:::carte ref=K10/1 kp=QUANT-402.C1:decalage figure=decalage lire=prop-decalage titre="Hier soir fois aujourd'hui"
Le soir, tu choisis. Le lendemain, tu touches.
:::

:::estompe ref=K12 kp=QUANT-402.C1:decalage montrer=0 titre="À la main, d'abord"
**L'idée** : avancer d'un jour, une position à la fois.
--- etape but="Premier lendemain" ---
Position du premier soir.
--- etape but="Deuxième lendemain" ---
Position du deuxième soir.
--- etape but="Dernier lendemain" ---
Position du troisième soir.
:::

:::carte ref=K11 kp=QUANT-402.C1:decalage titre="Le moteur en cinq lignes"
Tout tient dans un indice.
:::

:::piege ref=K13 kp=QUANT-402.C1:decalage confiance=oui titre="De 45 % à 3 %"
Un seul jour de retard a tout changé.
--- apres ---
Que gagnait le programme, avant ? Surtout des hausses déjà passées. Le test du décalage prend une minute : fais-le toujours.
:::

:::recap refs=P2,K14/1 kp=QUANT-402.C1:decalage titre="Trois soirs, trois lendemains"
:::

## Tenir les comptes {#S4}

:::predire ref=K15 kp=QUANT-402.C1:comptes titre="Juste après l'achat"
Tu échanges de l'argent contre des titres.
--- apres ---
Acheter ne change pas ta fortune. Seuls les mouvements du cours et les frais la changent.
:::

:::carte ref=K16/1 kp=QUANT-402.C1:comptes lire=def-fortune titre="Ce que vaut ton portefeuille"
Deux morceaux à additionner.
:::

:::carte ref=K17 kp=QUANT-402.C1:comptes titre="Le compte, jour après jour"
Un ordre, c'est une différence.
:::

:::estompe ref=K18 kp=QUANT-402.C1:comptes montrer=0 titre="Trois jours de comptes"
**L'idée** : le compte et les titres, séparément.
--- etape but="Lundi soir" ---
L'achat, et ses frais.
--- etape but="Mardi soir" ---
Le compte, plus les titres.
--- etape but="Mercredi soir" ---
La vente, et ses frais.
:::

:::piege ref=K19 kp=QUANT-402.C1:comptes confiance=oui titre="Un million d'un coup"
Compare l'ordre et le marché.
--- apres ---
Que vaut un cours affiché ? Il vaut pour de petites quantités. On limite souvent un ordre à quelques % du volume du jour.
:::

:::recap refs=P3,K20/1 kp=QUANT-402.C1:comptes titre="Le gain d'une journée"
:::

## Refaire le même test {#S5}

:::predire ref=K21 kp=QUANT-402.C1:refaire titre="12 %, puis 9 %"
Le code n'a pas bougé. Quoi d'autre ?
--- apres ---
Un résultat dépend du code **et** des données. On garde les deux.
:::

:::carte ref=K22 kp=QUANT-402.C1:refaire titre="Une graine de hasard"
Compare les trois nombres tirés.
:::

:::carte ref=K25 kp=QUANT-402.C1:refaire lire=met-refaire titre="Dans un an"
Un résultat qu'on ne peut pas refaire ne prouve rien.
:::

:::piege ref=K23 kp=QUANT-402.C1:refaire confiance=oui titre="La seule qui gagne"
Pense à une pièce lancée quarante fois.
--- apres ---
Pourquoi compter les échecs ? Parce qu'à force d'essayer, le hasard finit par produire un beau résultat. Le chapitre suivant y revient.
:::

:::recap refs=P4,K24/1 kp=QUANT-402.C1:refaire titre="Combien de faux espoirs ?"
:::

## Comme un quant {#S6}

:::carte ref=K26/1 kp=QUANT-402.C1:decalage titre="L'écart de la nuit"
Le marché rouvre rarement au même prix.
:::

:::carte ref=K27 kp=QUANT-402.C1:comptes titre="Trois ordres, trois soirs"
Suis `cash` et `q` ligne par ligne.
:::

:::carte ref=K28 kp=QUANT-402.C1:etapes titre="Tout assembler"
Signal, position, compte : les trois étapes en onze lignes.
:::

:::carte ref=K29 kp=QUANT-402.C1:refaire titre="Une belle graine"
Reproductible ne veut pas dire vrai.
:::

:::carte ref=K30/1 kp=QUANT-402.C1:comptes titre="Vendre sans posséder"
Ta position est négative.
:::

:::recap refs=K14/2,K26/2 kp=QUANT-402.C1:decalage titre="Deux derniers contrôles"
:::
