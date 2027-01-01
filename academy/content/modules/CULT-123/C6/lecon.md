## Le chronomètre à l'envers {#S1}

:::presentation
Dans des discours politiques étudiés en 1982, on trouve moitié plus de silence que dans des entretiens. Parler en public, c'est donc aussi se taire. Ce dernier chapitre met ton texte debout : les silences, la vitesse, le trac, les répétitions. À la fin, tu enregistres ton discours de trois minutes, deux fois, à une semaine d'écart.
:::

:::objectifs
- Compter les mots que tes silences remplacent.
- Mesurer ta vitesse et couper ce qui dépasse.
- Donner un autre nom au trac.
- Étaler tes répétitions dans un calendrier.
:::

## Le silence {#S2}

:::definition id=def-silence titre="Le silence"
Un arrêt **voulu**, après ce qui compte. Il laisse à la salle **le temps de comprendre**. Un « euh » bouche le même trou, sans rien donner.
:::

:::exemple titre="Démosthène et les cailloux"
On raconte que Démosthène parlait avec des cailloux dans la bouche pour soigner sa voix. Peux-tu le citer dans un discours ?

--- solution ---

Oui, avec « on raconte que ». L'histoire vient de Plutarque, qui écrit environ quatre siècles après. Démosthène n'en parle jamais. Il reconnaît une voix faible, et il critique même l'entraînement. Il est donc un drôle de modèle pour un cours comme celui-ci.
:::

:::attention
Trois secondes de silence te paraissent très longues. Compte-les sur ton enregistrement avant de les juger.
:::

:::point id=P1 type=nombre unite="mots" reponse="26"
Tu parles à 130 mots par minute. Tu prévois 6 silences de 2 secondes. Combien de mots dois-tu enlever ?
:::

## La vitesse et la voix {#S3}

:::definition id=def-debit titre="Le débit"
Le nombre de **mots par minute**. En anglais, un cours d'université tourne autour de 145, une conférence filmée autour de 169. **Mesure le tien**, dans ta langue.
:::

:::propriete id=prop-ecrire titre="Combien de mots écrire"
Tu parles à $w$ mots par minute, pendant $m$ minutes, dont $s$ secondes de silence. Écris $w \times (60 \times m - s) \div 60$ mots.
:::

:::demonstration de=prop-ecrire
En tout, tu as $60 \times m$ secondes. Il en reste $60 \times m - s$ pour parler. En une seconde, tu dis $w \div 60$ mots. On multiplie les deux. Par exemple, à 145 mots par minute, trois minutes et 15 secondes de silence : $145 \times 165 \div 60$, soit environ 399 mots, au lieu de 435.
:::

:::exemple titre="Sept, trente-huit, cinquante-cinq"
On lit partout que 93 % d'un message passe par la voix et le visage. D'où vient ce nombre ?

--- solution ---

De deux études de 1967. On y jugeait un sentiment, et l'une d'elles portait sur des mots isolés. On a additionné 38 % pour la voix et 55 % pour le visage. Cela ne vaut que pour l'expression d'un sentiment, pas pour une explication, un horaire ou un argument.
:::

:::python
```python
def mots(w, m, s):
    t = m * 60 - s
    return t * w // 60

print(mots(145, 3, 0))
print(mots(145, 3, 15))
print(38 + 55)
```
```sortie
435
398
93
```
:::

:::attention
Le trac accélère la voix. Prévois un texte un peu plus court que ton calcul.
:::

:::point id=P2 type=nombre unite="mots" reponse="130"
Ta feuille a 580 mots. Tu parles à 150 mots par minute, pendant 3 minutes. Combien de mots dois-tu enlever ?
:::

## Le trac {#S4}

:::definition id=def-trac titre="Le trac"
Le corps se prépare à un moment important : **le cœur accélère**, les mains sont moites. C'est **de l'énergie**. Elle ne dit pas que tu es mauvais.
:::

:::exemple titre="J'ai hâte"
En 2014, une chercheuse demande à 140 personnes de préparer un discours. Les unes se disent calmes, les autres impatientes. Que trouve-t-elle ?

--- solution ---

Celles qui se disent impatientes sont jugées plus convaincantes. L'idée : il est plus facile de donner un autre nom à l'énergie que de l'éteindre. C'est une seule étude, dans une seule situation. Essaie, et garde si cela t'aide.
:::

:::attention
Un trac qui t'empêche de dormir, de sortir ou de travailler n'est pas une affaire de technique. Parles-en à un médecin.
:::

:::point id=P3 type=nombre unite="%" reponse="32"
Données fictives : un cœur passe de 75 à 99 battements par minute. De combien de pour cent accélère-t-il ?
:::

## Répéter, de loin en loin {#S5}

:::definition id=def-etaler titre="Étaler"
Mettre **des jours entre les répétitions**, au lieu de tout faire d'un coup. On oublie un peu, on retrouve, et l'on retient mieux.
:::

:::exemple titre="Un rêve déjà dit"
En 2006, des chercheurs réunissent 317 expériences sur la mémoire : étaler les séances aide. Et Martin Luther King, en août 1963, avait-il écrit son rêve la veille ?

--- solution ---

La matière du rêve n'était pas neuve : il la disait déjà dans d'autres discours depuis des années. Elle avait été répétée, devant des salles, de loin en loin. On raconte aussi qu'une chanteuse lui aurait crié d'en parler ce jour-là. C'est discuté, et l'on ne peut pas le donner comme sûr.
:::

:::methode titre="Le projet : deux enregistrements"
1. Écris ton discours, et compte les mots.
2. Lis-le debout, avec une montre, puis coupe.
3. Enregistre-toi une première fois.
4. Écoute, et note deux choses à changer.
5. Répète trois ou quatre fois dans la semaine.
6. Enregistre-toi de nouveau, et compare.
:::

:::attention
Cinq répétitions font quatre intervalles, comme cinq piquets font quatre trous.
:::

:::point id=P4 type=nombre unite="jours" reponse="3"
Tu répètes 6 fois. La première est aujourd'hui, la dernière dans 15 jours, à intervalles égaux. Combien de jours entre deux répétitions ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La robe verte"
Au mariage de ma sœur, mon grand-père a demandé la parole. Il avait quatre-vingt-six ans, et il ne parlait jamais en public. Il s'est levé en s'appuyant sur la table. On a fait taire la musique. Il n'a rien dit. Qu'as-tu envie de faire, à cet instant ?

--- solution ---

Ma mère a voulu l'aider. Elle s'est levée à moitié, et il a fait un petit signe de la main. Il y avait cent vingt personnes, et l'on entendait les glaçons. Il regardait une chaise, près de lui. Elle était vide, et je venais seulement de le voir. « Ta grand-mère aurait mis sa robe verte », a-t-il dit. Puis il s'est rassis. C'était tout son discours. Ma sœur est venue s'asseoir sur la chaise, avec sa grande robe blanche qui débordait de partout. Il lui a dit quelque chose à l'oreille. Elle n'a jamais voulu nous répéter quoi. Elle dit que ce n'est pas à elle de couper son silence.
:::

## Récapitulatif {#S7}

:::resume
Un silence après l'essentiel vaut mieux qu'un « euh ». Mesure ta vitesse, enlève les mots qui dépassent, et laisse de la place aux silences. Le trac est une énergie : donne-lui un autre nom. Étale tes répétitions. Et méfie-toi des nombres célèbres : ils ont souvent perdu leur étiquette.
:::

:::references
- [pauses-duez-1982] couvre : le silence des discours et des entretiens.
- [demosthene-galets] couvre : les cailloux de Démosthène.
- [debit-wingrove-2017] couvre : 145 et 169 mots par minute.
- [mehrabian-yaffe] couvre : les 7, 38 et 55 %.
- [trac-brooks-2014] couvre : calme ou impatient.
- [cepeda-2006-espacement] couvre : les 317 expériences.
- [king-reve-1963] couvre : le rêve déjà dit.
:::
