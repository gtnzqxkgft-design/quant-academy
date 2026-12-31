## Une possibilité sérieuse {#S1}

:::presentation
« La situation est préoccupante. » « Une crise n'est pas à exclure. » Ces phrases ont l'air de dire quelque chose. Elles ne peuvent jamais avoir tort. Tu vas faire l'inverse : écrire une prévision que n'importe qui peut vérifier, y mettre un nombre, puis te donner une note. C'est un peu humiliant au début. C'est aussi la seule façon connue de devenir meilleur. Les concours et les personnes cités sont vrais. Les autres pays sont inventés.
:::

:::objectifs
- Écrire une prévision vérifiable.
- Partir des cas semblables.
- Calculer son score.
- Se corriger sans tricher.
:::

## Une phrase qui peut avoir tort {#S2}

:::exemple titre="Deux voyants"
Le premier : « Des tensions apparaîtront dans la région. » Le second : « Le détroit fermera au moins 24 heures avant le 1er juillet. » Lequel est le plus utile ?

--- solution ---

Le second, même s'il se trompe. Le 1er juillet, on saura. Le premier aura toujours raison, donc il ne nous apprend rien.
:::

:::definition id=def-verifiable titre="Une prévision vérifiable"
Un **fait** précis, une **date** limite, et une **probabilité**. Deux personnes qui se détestent doivent pouvoir dire ensemble, à la fin : « oui », ou « non ».
:::

:::point id=P1 type=nombre reponse="25" unite="%"
Dans un article inventé, 10 phrases sur 40 peuvent être vérifiées un jour. Quel pourcentage ?
:::

## Un nombre, pas un mot {#S3}

:::exemple titre="1951, deux mots de trop"
Des analystes américains écrivent qu'une attaque contre la Yougoslavie est « une possibilité sérieuse ». Sherman Kent, qui a dirigé la note, pensait à 65 %. Il demande à ses propres collègues ce qu'ils avaient compris. Leur réponse ?

--- solution ---

De 20 % à 80 %. Ils avaient tous signé la **même phrase**. Depuis, il réclamait des nombres. On ne l'a pas beaucoup écouté.
:::

:::definition id=def-base titre="Le taux de base"
Avant de regarder ton cas, compte les **cas semblables**. Combien de fois est-ce arrivé ? Pars de ce nombre. Puis **ajuste un peu**, avec ce que ton cas a de spécial.
:::

:::point id=P2 type=nombre reponse="15" unite="%"
Sur 60 crises semblables, dans une liste inventée, 9 ont tourné à la guerre. Quel est le taux de base ?
:::

## La note {#S4}

:::exemple titre="Il pleut, tu avais dit 70 %"
Tu avais annoncé 0,7. Il pleut : on écrit 1. Quel est ton écart ? Et ta note ?

--- solution ---

L'écart fait $1 - 0{,}7 = 0{,}3$. La note, c'est l'écart **au carré** : $0{,}09$. Zéro, c'est le mieux. Un, c'est le pire : tu étais certain, et tu avais tort.
:::

:::definition id=def-brier titre="Le score de Brier"
L'écart entre ta probabilité et ce qui est arrivé (1 pour oui, 0 pour non), **mis au carré**. Puis la **moyenne** de toutes tes prévisions. **Plus c'est petit, mieux c'est.** Répondre toujours 50 % donne $0{,}25$.
:::

:::point id=P3 type=nombre reponse="0.04" unite="point"
Tu annonces 0,8. Cela arrive. Quel est ton score ?
:::

## Se corriger {#S5}

:::exemple titre="Le renard et le hérisson"
Philip Tetlock a noté des centaines d'experts pendant des années. Certains expliquent tout avec une seule grande idée. D'autres en essaient plusieurs, et doutent. Qui prévoit le mieux ?

--- solution ---

Ceux qui doutent. Il les appelle les renards. Le hérisson, lui, passe mieux à la télévision. Plus tard, une équipe de volontaires menée par Tetlock a gagné un concours de prévisions organisé pour le renseignement américain.
:::

:::methode titre="Le carnet de prévisions"
- Une ligne : le **fait**, la **date**, le **nombre**.
- Une nouvelle arrive : tu **changes le nombre**, un peu, et tu gardes l'ancien.
- La date passe : tu écris **oui ou non**, puis ton score.
- Tous les vingt essais : quand tu dis 70 %, est-ce que cela arrive **7 fois sur 10** ?
:::

:::point id=P4 type=nombre reponse="70" unite="%"
Tu as dit « 70 % » vingt fois. C'est arrivé 14 fois. Quel pourcentage ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Ce sera prêt en juin ? »"
« Oui, sûrement. » Que peut-on répondre de mieux ?

--- solution ---

« J'y crois à 60 %. Sur nos dix derniers projets, quatre étaient à l'heure. Pour monter à 80, il me faut une personne de plus en avril. » On vient de passer d'un mot gentil à une décision.
:::

## Récapitulatif {#S7}

:::resume
- Un fait, une date, un nombre.
- Pars des cas semblables, puis ajuste un peu.
- Score : l'écart au carré, puis la moyenne.
- Zéro est le meilleur score ; toujours 50 % donne 0,25.
- Garde tes anciennes prévisions, surtout les mauvaises.
:::

:::references
- [kent-mots] couvre : la note de 1951.
- [tetlock-wharton] couvre : les experts trop sûrs d'eux.
- [tetlock-wiki] couvre : le concours et son équipe gagnante.
- [tetlock-tournois] couvre : l'intérêt des tournois.
- [aiimpacts-previsions] couvre : ce que font les meilleurs.
:::
