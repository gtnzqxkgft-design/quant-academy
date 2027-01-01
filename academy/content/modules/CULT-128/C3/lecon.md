## Un stylo, et une ligne vide {#S1}

:::presentation
On dit souvent que le président décide de tout. Ce chapitre regarde ce qu'il signe seul, ce qu'il signe à deux, et ce qu'on lui refuse. On y verra un texte rejeté à la télévision et voté vingt-trois jours plus tard, un gouvernement renversé une nuit d'octobre, et un autre tombé pour avoir posé une question. Les dirigeants sont cités par leur fonction.
:::

:::objectifs
- Distinguer ce que le président signe seul et ce qu'il partage.
- Expliquer une cohabitation.
- Compter les voix qui renversent un gouvernement.
- Dire d'où vient la force d'un président.
:::

## La deuxième signature {#S2}

:::definition id=def-contreseing titre="Le contreseing"
La **signature du Premier ministre ou d'un ministre**, à côté de celle du président. Celui qui la donne **répond** du texte devant l'Assemblée.
:::

:::methode titre="Seul, ou à deux ?"
1. Demande quel pouvoir est utilisé.
2. **Seul** : dissoudre l'Assemblée, consulter le pays par référendum dans les cas prévus, prendre des mesures exceptionnelles en cas de crise grave.
3. **À deux** : hors de ces pouvoirs propres, cherche la signature d'un ministre.
4. Demande enfin s'il faut aussi un **vote** des députés.
:::

:::exemple titre="Trois souhaits un lundi matin"
Un président voudrait dissoudre l'Assemblée, signer un décret, et changer les impôts. Que peut-il faire seul ?

--- solution ---

Dissoudre : oui, c'est l'un de ses pouvoirs propres. Le décret : il lui faut aussi la signature d'un ministre. Les impôts : il faut une loi, donc un vote du Parlement. Un seul souhait sur trois tient avec un seul stylo.
:::

:::attention
« Le président a décidé » est souvent un raccourci de journal. Cherche qui a signé à côté, et qui a voté.
:::

:::point id=P1 type=nombre unite="signatures" reponse="54"
Un président fictif reçoit 30 textes. Il en signe 6 seul. Les autres demandent deux signatures. Combien de signatures, en tout ?
:::

## Retarder, ou arrêter {#S3}

:::definition id=def-cohabitation titre="La cohabitation"
Le président est **d'un camp**, et la majorité de l'Assemblée **de l'autre**. C'est arrivé trois fois : 1986-1988, 1993-1995 et 1997-2002.
:::

:::exemple titre="L'été 1986"
Le 14 juillet 1986, le président annonce qu'il ne signera pas un texte du gouvernement sur les privatisations. Le Premier ministre vient de l'autre camp. Le président a-t-il gagné ?

--- solution ---

Le gouvernement transforme le texte en projet de loi le 23 juillet. Le 24, il engage sa responsabilité devant l'Assemblée. La loi est datée du 6 août. Le président a donc retardé le texte de vingt-trois jours. Il a aussi dit non devant le pays. Chacun peut dire qu'il a tenu son rôle, et les deux ont raison.
:::

:::attention
Ne confonds pas **retarder** et **arrêter**. Pour arrêter une loi, il faut une majorité contre elle, ou un juge.
:::

:::point id=P2 type=nombre unite="jours" reponse="26"
Un président fictif refuse un texte le 10 juillet. Le même contenu devient une loi le 5 août. Combien de jours a-t-il gagné ?
:::

## L'Assemblée renverse {#S4}

:::definition id=def-censure titre="La motion de censure"
Un **vote de l'Assemblée pour renverser le gouvernement**. Il faut **plus de la moitié de tous les députés**, présents ou non. Le président, lui, reste en place.
:::

:::propriete id=prop-moitie titre="Plus de la moitié"
Dans une assemblée de $n$ députés, avec $n$ pair, il faut au moins $n \div 2 + 1$ voix.
:::

:::demonstration de=prop-moitie
Avec $n \div 2$ voix, ceux qui votent la censure sont exactement aussi nombreux que les autres. Ce n'est pas plus que la moitié. Une voix est le plus petit ajout possible. Avec $n \div 2 + 1$ voix, il reste $n \div 2 - 1$ députés en face : ils sont moins nombreux. C'est donc le plus petit nombre qui suffit.
:::

:::exemple titre="La nuit du 4 au 5 octobre 1962"
L'Assemblée compte 480 députés, et 280 votent la censure. Que se passe-t-il ?

--- solution ---

Il fallait $480 \div 2 + 1 = 241$ voix. Le gouvernement est renversé. Le 9 octobre, le président dissout l'Assemblée. Le 28, son référendum obtient 62,25 % de oui. Chacun a joué la carte que la Constitution lui donne, et c'est le pays qui a départagé.
:::

:::python
```python
n = 480
pour = 280
seuil = n // 2 + 1
print(seuil)
print(pour - seuil)
```
```sortie
241
39
```
:::

:::attention
Aujourd'hui, l'Assemblée compte 577 sièges. C'est un nombre impair : plus de la moitié, c'est 289 voix quand tous les sièges sont occupés.
:::

:::point id=P3 type=nombre unite="voix" reponse="261"
Une assemblée fictive compte 520 députés. Il faut plus de la moitié d'entre eux. Combien de voix, au moins ?
:::

## D'où vient sa force {#S5}

:::definition id=def-forces titre="Deux sources de force"
La **Constitution** donne au président des pouvoirs propres. Une **majorité de députés** fait voter ses projets. Sans la seconde, la première sert surtout à surveiller, à retarder et à rendre la parole au pays.
:::

:::exemple titre="Le 8 septembre 2025"
Le gouvernement demande la confiance de l'Assemblée. Il obtient 194 voix pour, 364 contre et 15 abstentions. Que nous apprend ce vote ?

--- solution ---

$364 \div (364 + 194)$ fait environ 65 % de non. Le gouvernement doit démissionner. C'est la première chute par ce vote depuis 1958. Ceux qui disent « la Ve République donne tout au président » ont des arguments : il dissout, il consulte. Ceux qui répondent « sans députés, il ne fait pas voter ses projets » en ont aussi : voilà un gouvernement qu'il avait nommé, et qui tombe en un après-midi.
:::

:::attention
Pour une part des voix exprimées, laisse les abstentions dehors. Pour la censure, c'est différent : on compte sur tous les députés.
:::

:::point id=P4 type=nombre unite="%" reponse="62"
Un gouvernement fictif demande la confiance : 310 non, 190 oui, 60 abstentions. Quelle part des voix exprimées dit non, en pour cent ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le capitaine du canapé"
Le samedi soir, mon grand-père choisissait le film. Il était le plus vieux, il avait la télécommande, et il choisissait toujours un western. Nous étions huit sur le canapé et par terre. Un soir, il a annoncé le titre, et personne n'a bougé. Il s'est retourné. Mes cousins jouaient aux cartes, ma mère lisait, et ma grand-mère s'était endormie. Il avait la télécommande, et plus de public. Qu'est-ce qui lui manquait ?

--- solution ---

Nous. Il l'a compris avant que l'on parle. Il a posé la télécommande au milieu de la table basse, et il a demandé à la plus petite. Elle avait cinq ans. Elle a choisi un dessin animé avec un canard. Mon grand-père l'a regardé jusqu'au bout, les bras croisés. À un moment, le canard est resté seul sous la pluie, et il a dit : « Il a perdu les siens. » La petite a grimpé sur ses genoux. Le samedi suivant, c'est elle qui a pris la télécommande. Elle la lui a tendue, et elle a dit : « Un avec des chevaux. »
:::

## Récapitulatif {#S7}

:::resume
Le président signe seul quelques grands pouvoirs, comme la dissolution. Pour le reste, il lui faut un ministre, et souvent des députés. En 1986, son refus a retardé un texte sans l'arrêter. L'Assemblée peut renverser le gouvernement, pas le président. Sa force vient de la Constitution et d'une majorité qui le suit.
:::

:::references
- [pouvoirs-president] couvre : ce que le président signe seul, et ce qu'il partage.
- [cohabitations] couvre : les trois périodes et leurs dates.
- [ordonnances-1986] couvre : le refus de signer de juillet 1986 et la suite.
- [censure-1962] couvre : la censure, la dissolution et le référendum de 1962.
- [confiance-2025] couvre : le vote du 8 septembre 2025.
:::
