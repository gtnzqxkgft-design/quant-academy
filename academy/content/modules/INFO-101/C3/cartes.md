## Poser une question à Python {#S1}

:::mission ref=K01 kp=INFO-101.C3:branche retour=S3 titre="L'alerte qui se tait"
Aucune erreur, aucun message rouge. Et pourtant, personne n'a été prévenu. À la section 3, tu répares cette alerte en échangeant deux nombres.
--- apres ---
Dans une suite de questions, Python prend la **première** qui dit oui. L'ordre des lignes est donc une décision.
:::

:::predire ref=K02 kp=INFO-101.C3:comparer titre="Plus grand, ou égal"
Une comparaison est une question. Python répond `True` pour oui, `False` pour non.
--- apres ---
Quatre signes : `<`, `<=`, `>`, `>=`. Le petit `=` en plus change une seule chose : l'égalité est acceptée.
:::

:::carte ref=K03 kp=INFO-101.C3:comparer lire=def-comparaison titre="Pareil, ou différent"
`==` demande « est-ce égal ? ». Son contraire s'écrit `!=`. Les deux marchent aussi avec des textes.
:::

:::carte ref=K04 kp=INFO-101.C3:comparer titre="Garder la réponse"
Une réponse est une valeur comme une autre : elle se range sous un nom.
:::

:::piege ref=K05 kp=INFO-101.C3:comparer confiance=oui titre="Le fichier envoie du texte"
Tu l'as vu au chapitre précédent : un fichier n'envoie que du texte. Cette fois, on compare.
--- apres ---
Convertis avant de comparer : `int(prix) > 100`. Ici, Python t'aide en s'arrêtant. Avec `==`, il se tairait.
:::

:::carte ref=K07 kp=INFO-101.C3:comparer titre="Entre deux bornes"
Un prix entre 45 et 50. En Python, on l'écrit comme en maths.
:::

:::recap refs=K06/1,P1 kp=INFO-101.C3:comparer titre="Sans regarder"
:::

## Deux questions à la fois {#S2}

:::predire ref=K08 kp=INFO-101.C3:combiner titre="Et, ou"
Le prix est bon **et** j'ai l'argent. Python a un mot pour ça, en anglais.
--- apres ---
`and` : les deux doivent dire oui. `or` : une seule suffit, et deux conviennent aussi.
:::

:::exemple ref=K09 kp=INFO-101.C3:combiner pourquoi_apres=2 titre="Lire une longue condition"
`p <= 50 and nb * p <= cash`, avec `p` = 48, `nb` = 25 et `cash` = 1000 (exemple fictif). D'un bloc, elle fait peur. En trois temps, elle devient facile.
--- etape but="Fais les calculs" ---
`25 * 48` vaut 1200.
--- etape but="Réponds à chaque comparaison" ---
`48 <= 50` : vrai. `1200 <= 1000` : faux.
--- etape but="Relie les réponses" ---
Vrai **et** faux : c'est `False`. L'achat est refusé.
:::

:::carte ref=K10 kp=INFO-101.C3:combiner lire=def-operateurs-logiques titre="Le feu vert"
Deux conditions, une seule réponse. C'est toi qui l'écris.
:::

:::carte ref=K11 kp=INFO-101.C3:combiner lire=prop-priorites titre="Le contraire"
Un troisième mot : `not`. Il passe après la comparaison, et avant `and`.
:::

:::piege ref=K12 kp=INFO-101.C3:combiner confiance=oui titre="Le contraire de « et »"
Pense à une porte à deux serrures. Que suffit-il pour rester dehors ?
--- apres ---
Le contraire de « A et B », c'est « pas A **ou** pas B ». Le `and` devient `or`, et chaque signe se retourne.
:::

:::carte ref=K13 kp=INFO-101.C3:combiner lire=prop-court-circuit titre="La question qui protège"
Python est économe : dès qu'il connaît la réponse, il arrête de lire.
:::

:::recap refs=K14/1,P2 kp=INFO-101.C3:combiner titre="Sans regarder"
:::

## Décider {#S3}

:::predire ref=K15 kp=INFO-101.C3:branche titre="Si…"
`if` veut dire « si ». Quatre espaces, et une ligne ne dépend plus que de la réponse.
--- apres ---
Deux signes ouvrent un bloc : `:` à la fin du `if`, puis le **décalage** des lignes suivantes. Une ligne revenue au bord ferme le bloc.
:::

:::carte ref=K16 kp=INFO-101.C3:branche lire=def-if titre="…sinon"
Un programme peut avoir deux chemins. Il n'en prend qu'un.
:::

:::predire ref=K17 kp=INFO-101.C3:branche titre="Une mention perdue"
Le lycée d'un élève a écrit ce programme. L'élève a eu 15.
--- apres ---
C'est la panne de ta mission : la question la plus large est passée devant. Elle a tout attrapé.
:::

:::estompe ref=K18 kp=INFO-101.C3:branche montrer=2 titre="Réparer l'alerte"
Douze pour cent de perte : cette fois, le fonds doit être prévenu.
--- etape but="Trouver la question la plus exigeante" ---
« Plus de 10 % » laisse passer moins de cas que « plus de 2 % ».
--- etape but="La poser en premier" ---
Une grosse perte est arrêtée tout de suite, avec le bon mot.
--- etape but="Laisser le reste aux suivantes" ---
Le `elif` ne voit que les pertes de 10 % ou moins.
:::

:::carte ref=K19 kp=INFO-101.C3:branche titre="Remettre dans l'ordre"
Cinq morceaux. Le décalage t'aide : une ligne décalée a toujours une ligne en `:` au-dessus d'elle.
:::

:::piege ref=K20 kp=INFO-101.C3:branche confiance=oui titre="Un mot de moins"
Presque le même programme que l'alerte. Seul `elif` a changé.
--- apres ---
`elif` : les cas s'excluent, un seul bloc est lu. Plusieurs `if` : chaque règle est vérifiée, et plusieurs alertes peuvent sonner.
:::

:::recap refs=K21/1,P3 kp=INFO-101.C3:branche titre="Sans regarder"
:::

## Quand le bloc est mal écrit {#S4}

:::predire ref=K22 kp=INFO-101.C3:message titre="Un message un peu long"
Lis la dernière partie. « Expected » veut dire « attendu ».
--- apres ---
Python montre la ligne où il est **surpris**, pas toujours celle où tu t'es trompé. Regarde aussi juste au-dessus.
:::

:::carte ref=K23 kp=INFO-101.C3:message titre="Deux fautes, une ligne"
Les deux oublis les plus fréquents, réunis pour toi.
:::

:::piege ref=K24 kp=INFO-101.C3:message confiance=oui titre="48 ou 50"
En français, la phrase est claire. Python la découpe autrement.
--- apres ---
De chaque côté de `or`, il faut une question **entière** : `prix == 48 or prix == 50`.
:::

:::carte ref=K25 kp=INFO-101.C3:message lire=def-erreur-logique titre="La faute sans message"
Le programme démarre, tourne, et se termine. Le stagiaire est content.
:::

:::recap refs=K26/1,P4 kp=INFO-101.C3:message titre="Sans regarder"
:::

## Écrire une règle {#S5}

:::predire ref=K27 kp=INFO-101.C3:regle titre="Pile 20 %"
Une règle écrite en français, et un programme qui prétend la suivre.
--- apres ---
« À partir de » et « au moins » acceptent l'égalité : `>=`. « Plus de » et « dépasse » la refusent : `>`.
:::

:::estompe ref=K28 kp=INFO-101.C3:regle montrer=2 titre="Trois catégories, deux questions"
Baisse, modérée, forte. Dessine une droite, et place 0 et 20.
--- etape but="Partir d'un bout" ---
Tout ce qui est sous 0 : `v < 0`.
--- etape but="Avancer jusqu'à la borne suivante" ---
Il reste 0 et plus. On coupe à 20 : `v < 20`.
--- etape but="Laisser le dernier morceau" ---
`else` prend tout ce qui reste, donc 20 et plus.
:::

:::carte ref=K29 kp=INFO-101.C3:regle titre="Passer un ordre"
Page blanche. Une phrase en français, et six lignes à écrire. Relis la règle avant chaque question.
:::

:::carte ref=K30 kp=INFO-101.C3:regle titre="Trois essais"
Un programme juste sur un exemple n'est pas un programme juste.
:::

:::recap refs=K31/1,P5 kp=INFO-101.C3:regle titre="Sans regarder"
:::

## Comme en entretien {#S6}

:::carte ref=K32 kp=INFO-101.C3:branche lire=prop-premiere-branche titre="Une question de vocabulaire"
On te demande de l'expliquer à voix haute. Une phrase suffit.
:::

:::predire ref=K33 kp=INFO-101.C3:branche titre="Le candidat trop pressé"
Voici FizzBuzz, un classique des entretiens de programmation. Ce candidat a tout écrit, dans le mauvais ordre.
--- apres ---
`%` donne le reste. Un reste nul : le nombre se divise pile. Ici, le cas le plus exigeant est arrivé trop tard.
:::

:::carte ref=K34 kp=INFO-101.C3:branche titre="FizzBuzz, par toi"
Tu as tout ce qu'il faut : le reste, `and`, et l'ordre des questions.
:::

:::carte ref=K35 kp=INFO-101.C3:combiner titre="Trouver la phrase fausse"
Trois affirmations dites avec assurance. Cherche une valeur qui en fait tomber une.
:::

:::carte ref=K36 kp=INFO-101.C3:regle titre="Un seul essai"
C'est ici qu'on reconnaît quelqu'un qui teste vraiment son travail.
:::

:::recap refs=K37,P6 kp=INFO-101.C3:branche titre="Sans regarder"
:::
