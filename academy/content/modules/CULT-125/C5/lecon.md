## Huit mois pour un oiseau {#S1}

:::presentation
En 1977, trois chercheurs publient un message secret et promettent cent dollars à qui le lira. Il faudra dix-sept ans, et environ 1 600 ordinateurs. De César au petit cadenas de ton navigateur, ce chapitre raconte comment on ferme un message, comment on l'ouvre sans la clé, et pourquoi le plus fragile n'est presque jamais le calcul.
:::

:::objectifs
- Coder et décoder un message en décalant les lettres.
- Expliquer pourquoi compter les lettres casse un code.
- Expliquer le principe des deux clés.
- Dire ce que le cadenas d'un site protège, et ce qu'il ne protège pas.
:::

## Trois rangs plus loin {#S2}

:::definition id=def-cle titre="Clé"
L'**information secrète** qui permet de lire un message codé. La **méthode** peut être connue de tous. Chez César, la clé est le nombre de rangs : trois.
:::

:::exemple titre="BONJOUR, à la façon de César"
Décale chaque lettre de trois rangs. Que devient BONJOUR ? Et combien de temps le code tient-il, à quatre secondes l'essai ?

--- solution ---

B donne E, O donne R, N donne Q, J donne M, O donne R, U donne X, R donne U : ERQMRXU. Il n'y a que 25 décalages utiles. 25 × 4 = 100 secondes : le secret tient moins de deux minutes.
:::

:::python
```python
def coder(mot, k):
    s = ""
    for x in mot:
        n = ord(x) - 65
        n = (n + k) % 26
        s = s + chr(n + 65)
    return s

print(coder("BONJOUR", 3))
print(coder("ERQMRXU", 23))
```
```sortie
ERQMRXU
BONJOUR
```
:::

:::attention
Un code dont la sécurité repose sur le secret de sa méthode est fragile. Une méthode connue ne se remplace pas en une minute. Une clé, si.
:::

:::point id=P1 type=nombre unite="min" reponse="10"
Un code a 40 clés. Essayer une clé prend 15 secondes. Combien de minutes pour les essayer toutes ?
:::

## Compter les lettres {#S3}

:::definition id=def-frequence titre="Analyse des fréquences"
**Compter** combien de fois revient chaque signe, puis comparer avec les **habitudes de la langue**. Le signe le plus fréquent cache sans doute la lettre la plus fréquente.
:::

:::exemple titre="Al-Kindi, au neuvième siècle"
Un code remplace chaque lettre par une autre, toujours la même. Le nombre de clés est gigantesque. Comment le casser ?

--- solution ---

Al-Kindi, savant de Bagdad, décrit la méthode : on compte les signes du message, puis les lettres d'un texte ordinaire dans la même langue, et l'on rapproche les deux listes. Aucune clé n'est essayée. Le code cachait les lettres, mais il laissait voir leurs habitudes.
:::

:::attention
La méthode marche mal sur un message très court, ou écrit exprès sans certaines lettres. Elle donne une piste, que l'on vérifie en lisant.
:::

:::point id=P2 type=nombre unite="%" reponse="15"
Dans un message de 300 lettres, un signe revient 45 fois. Quelle part des lettres représente-t-il ?
:::

## Deux clés {#S4}

:::definition id=def-deux-cles titre="Chiffrement à deux clés"
Une **clé publique**, que l'on donne à tout le monde, sert à **fermer**. Une **clé privée**, que l'on garde, sert à **ouvrir**. Connaître la première ne suffit pas, en pratique, à retrouver la seconde.
:::

:::propriete id=prop-bits titre="Un bit de plus"
Une clé de $n$ bits a $2^n$ valeurs possibles. Chaque bit ajouté **double** le travail de celui qui les essaie toutes.
:::

:::demonstration de=prop-bits
Le premier bit vaut 0 ou 1 : deux possibilités. Chaque nouveau bit se combine avec toutes les possibilités déjà comptées, et il a lui-même deux valeurs. Leur nombre est donc multiplié par 2 à chaque bit : $2 \times 2 \times \dots \times 2 = 2^n$.
:::

:::exemple titre="Un nombre de 129 chiffres"
Le défi de 1977 reposait sur un nombre, produit de deux nombres premiers. Pourquoi était-il si difficile ?

--- solution ---

Multiplier deux nombres est rapide. Retrouver les deux morceaux à partir du résultat est très long quand ils sont grands. En 1994, il a fallu huit mois et environ 1 600 ordinateurs. En 2015, le même nombre a cédé en un jour environ, pour à peu près trente dollars de calcul loué. Les clés d'aujourd'hui sont donc bien plus longues.
:::

:::attention
« Impossible à casser » veut dire : trop long avec les machines et les idées connues. Cela se révise.
:::

:::point id=P3 type=nombre unite="fois" reponse="256"
Une clé gagne 8 bits. Combien de fois plus de clés possibles ?
:::

## Qui est au bout {#S5}

:::definition id=def-certificat titre="Certificat"
Une **attestation signée** par une entreprise que ton navigateur connaît. Elle dit : **cette clé appartient bien à ce site**. Elle ne dit pas que le site est honnête.
:::

:::methode titre="Devant un site qui demande quelque chose"
1. Lis l'adresse, lettre par lettre.
2. Demande-toi comment tu es arrivé là : en la tapant, ou par un lien ?
3. Rappelle-toi ce que dit le cadenas : personne n'écoute en chemin.
4. En cas de doute, passe par un autre chemin : l'adresse que tu connais, le numéro que tu avais déjà.
:::

:::exemple titre="DigiNotar, 2011"
Une entreprise néerlandaise qui délivre des certificats est piratée. Un faux certificat au nom de Google est fabriqué le 10 juillet, et annulé le 29 août. Qu'est-ce que cela change ?

--- solution ---

Pendant cinquante jours, quelqu'un a pu se faire passer pour Google. Environ 300 000 adresses, presque toutes en Iran, ont rencontré le faux. Aucun calcul n'avait été cassé. Ceux qui défendent le chiffrement ont raison : il protège le trajet. Ceux qui le critiquent aussi : tout repose sur la confiance dans ceux qui signent.
:::

:::attention
En 2023, le navigateur Chrome a remplacé le cadenas par un autre dessin. Trop de gens croyaient qu'il garantissait l'honnêteté du site.
:::

:::point id=P4 type=nombre unite="jours" reponse="23"
Un faux certificat est fabriqué le 12 juin, et annulé le 5 juillet. Juin a 30 jours. Combien de jours a-t-il servi ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Deux pressions"
Ma grand-mère était devenue sourde, puis presque aveugle. Mon grand-père lui parlait dans la main. Une pression : je suis là. Deux pressions : je t'aime. Trois : ta fille est venue. Quand il est mort, personne n'a su comment le lui dire. C'est ma mère qui s'est assise près d'elle. Qu'a-t-elle fait ?

--- solution ---

Elle lui a pris la main, et elle n'a rien fait du tout. Elle a attendu. Ma grand-mère a serré une fois, pour demander. Ma mère n'a pas pu répondre. Ma grand-mère a serré encore. Puis elle a posé son autre main par-dessus, et elle a serré deux fois, lentement. Ce n'était pas une question. Nous avons tous appris le code, cet hiver-là. Il n'a que trois mots. Je m'en sers encore, au cinéma, quand il fait noir.
:::

## Récapitulatif {#S7}

:::resume
Un bon code garde sa clé secrète, et non sa méthode. Décaler les lettres laisse trop peu de clés. Les remplacer laisse voir leurs habitudes. Avec deux clés, ce qui ferme est public et ce qui ouvre reste caché. Le cadenas d'un site protège le chemin : il ne dit rien de celui qui t'attend au bout.
:::

:::references
- [rsa-129] couvre : le défi de 1977, sa solution en 1994, le calcul de 2015.
- [cesar-chiffre] couvre : César et al-Kindi.
- [chrome-cadenas-2023] couvre : la fin du cadenas dans le navigateur.
- [diginotar-2011] couvre : le faux certificat de 2011.
:::
