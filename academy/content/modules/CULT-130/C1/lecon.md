## Il ne voit rien, alors il compte {#S1}

:::presentation
Ce chapitre suit le sang. Il refait le calcul de William Harvey, qui a prouvé en 1628 que le sang tourne, sans l'avoir vu tourner. Il compte ce que le cœur pousse en un jour. Il suit une goutte à travers les deux pompes. Enfin, il regarde ce que ce calcul ne montre pas, et une couleur qui trompe l'œil.
:::

:::objectifs
- Calculer ce que le cœur pousse en une minute, en une heure, en un jour.
- Suivre une goutte de sang le long d'un tour complet.
- Dire pourquoi un calcul grossier peut suffire à prouver.
- Séparer ce qu'une preuve montre et ce qu'elle laisse dans l'ombre.
:::

## Compter pour prouver {#S2}

:::definition id=def-circuit titre="Une circulation"
Un trajet **fermé**. Ce qui part **revient** à son départ. Le sang n'est pas fabriqué puis perdu : le même sang repasse.
:::

:::exemple titre="Le calcul de 1628"
William Harvey, médecin anglais, estime que le cœur pousse 2 onces de sang à chaque battement, et qu'il bat 72 fois par minute. Que trouve-t-il pour une heure ?

--- solution ---

$2 \times 72 \times 60 = 8\,640$ onces, soit 540 livres, environ 245 kg. C'est trois fois et demie le poids d'un homme. Aucun corps ne fabrique cela en une heure, et aucun ne pourrait le garder. Il reste une seule possibilité : c'est le même sang qui revient. Harvey n'a rien vu tourner. Il l'a démontré.
:::

:::attention
Ce cours explique un corps qui marche normalement. Il ne sert pas à juger le tien. Une question sur ton cœur se pose à un médecin.
:::

:::point id=P1 type=nombre unite="litres" reponse="84"
Une pompe fictive pousse 7 cl à chaque coup, 60 coups par minute, pendant 20 minutes. Combien de litres ?
:::

## Sept mille litres par jour {#S3}

:::definition id=def-debit titre="Le débit du cœur"
Le **volume poussé en une minute** : ce qui sort à chaque battement, multiplié par le nombre de battements. Au repos, il est d'environ **5 litres par minute**.
:::

:::methode titre="D'une minute à un jour"
1. Compte tes battements pendant 30 secondes, assis, au calme.
2. Multiplie par 2 : tu as une minute.
3. Multiplie par 1 440 : tu as un jour, à ce rythme.
4. Écris « environ » devant. Tu ne restes pas assis toute la journée.
:::

:::python
```python
coups = 70
litres = 5
minutes = 60 * 24
print(coups * minutes)
print(litres * minutes)
print(round(litres * 100 / coups, 1))
```
```sortie
100800
7200
7.1
```
:::

:::exemple titre="Lire la sortie"
Le programme donne des battements, des litres, puis des centilitres. Que raconte la dernière ligne ?

--- solution ---

À chaque battement, environ 7 cl, moins d'un demi-verre. Les deux premiers nombres sont énormes, le dernier est minuscule. Tout le travail tient dans la répétition. À l'effort, le débit peut monter jusqu'à cinq fois plus, parce que le cœur bat plus vite et pousse plus à chaque fois.
:::

:::attention
Ces nombres sont des moyennes, au repos. Deux personnes en bonne santé peuvent en avoir d'assez différents.
:::

:::point id=P2 type=nombre unite="battements" reponse="95040"
En 30 secondes, quelqu'un compte 33 battements. Combien en un jour, à ce rythme ?
:::

## Deux pompes, un seul circuit {#S4}

:::definition id=def-huit titre="Le circuit en huit"
Le **côté droit** du cœur envoie le sang aux **poumons**, où il prend de l'oxygène. Il revient au **côté gauche**, qui l'envoie au **reste du corps**. Puis il retourne à droite. Le cœur est au croisement.
:::

:::propriete id=prop-egal titre="Les deux côtés poussent autant"
Sur un circuit fermé, si deux pompes se suivent et que rien ne s'accumule, alors elles ont le même débit.
:::

:::demonstration de=prop-egal
Soit $a$ le débit de la pompe gauche, et $b$ celui de la droite, en litres par minute. Entre la sortie de la gauche et l'entrée de la droite, il arrive $a$ litres et il en part $b$, chaque minute. Après $t$ minutes, il s'y est donc ajouté $(a - b) \times t$ litres. Si $a$ dépasse $b$, même de très peu, ce nombre grandit sans fin. Or un corps n'a que quelques litres de sang. Il faut donc $a = b$, en moyenne.
:::

:::exemple titre="Quatre siècles plus tôt, en Égypte"
Vers 1242, le médecin Ibn al-Nafis écrit que le sang passe du côté droit au côté gauche du cœur par les poumons. Il contredit Galien, que tout le monde suivait. Pourquoi associe-t-on surtout Harvey à cette histoire ?

--- solution ---

En partie parce que le texte d'Ibn al-Nafis n'a été retrouvé qu'en 1924, dans une bibliothèque de Berlin. En partie parce qu'il décrivait le petit trajet, et Harvey le tour complet, avec un calcul. Une idée peut être juste, écrite, et dormir sept siècles sur une étagère. Il faut aussi quelqu'un pour ouvrir le livre.
:::

:::attention
Le côté droit n'est pas la pompe du bras droit. Les deux pompes servent tout le corps, l'une après l'autre.
:::

:::point id=P3 type=nombre unite="litres" reponse="6"
Dans un circuit fictif, une pompe pousse 5 litres par minute, et l'autre 3 % de moins. Combien de litres manquent après 40 minutes ?
:::

## Ce que l'on ne voit pas {#S5}

:::definition id=def-marge titre="La marge d'un calcul"
Le nombre de **fois** dont on pourrait **se tromper** sans changer la conclusion. Une grande marge permet de prouver avec des mesures grossières.
:::

:::exemple titre="Des veines bleues"
Sous la peau du poignet, les veines paraissent bleues. Le sang qu'elles portent est rouge. D'où vient le bleu ?

--- solution ---

De la lumière et de l'œil. La peau ne renvoie pas toutes les couleurs de la même façon, la veine est un peu profonde, et l'œil compare avec ce qui l'entoure. Tu ne vois pas le sang : tu vois de la peau, avec du sang dessous. Pour vérifier, il faut un autre moyen, comme le tube d'une prise de sang.
:::

:::attention
Harvey a prouvé un tour. Il n'a pas pu montrer par où le sang passe des artères aux veines. Une preuve solide a un bord, et il est honnête de le dessiner.
:::

:::point id=P4 type=nombre unite="fois" reponse="50"
Un savant fictif calcule 350 litres. Sa conclusion tient dès que l'on dépasse 7 litres. Par combien son calcul pourrait-il être trop grand sans rien changer ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Quatre inconnus"
Mon père donnait son sang. Il y allait à vélo, entre deux courses, et il revenait avec un petit pansement et un biscuit pour nous. Nous lui demandions à qui il l'avait donné. Il disait : « Je ne sais pas. À quelqu'un. » Cela ne lui semblait pas une question. Et puis, un jour de pluie, une voiture ne l'a pas vu. Que s'est-il passé ?

--- solution ---

On lui a passé quatre poches, cette nuit-là. Quand il s'est réveillé, il a regardé le tuyau un long moment. « Ça me fait drôle, a-t-il dit. Il y a quatre personnes là-dedans. » Il parlait doucement, comme pour ne pas les réveiller. Il n'a plus eu le droit de donner. Alors nous y sommes allés, ma mère, mes frères et moi, à vélo, un samedi. Nous avions peur de l'aiguille. Il nous attendait dans l'entrée, avec sa canne. Il a pris les biscuits, et il les a distribués, un par personne. Ma petite sœur a demandé à qui nous l'avions donné. Nous avons tous répondu en même temps.
:::

## Récapitulatif {#S7}

:::resume
Harvey a compté ce que le cœur pousse : bien trop pour un corps, donc le même sang revient. Au repos, environ cinq litres par minute, sept mille par jour. Deux pompes se suivent, l'une vers les poumons, l'autre vers le corps, et poussent autant. Une grande marge permet de prouver sans tout voir.
:::

:::references
- [harvey-1628] couvre : le calcul et sa conclusion.
- [cleveland-coeur] couvre : le nombre de battements par jour.
- [chuv-coeur] couvre : les deux pompes, le débit au repos et à l'effort.
- [ibn-al-nafis] couvre : le passage par les poumons, écrit au treizième siècle.
- [kienle-veines-1996] couvre : la couleur des veines sous la peau.
:::
