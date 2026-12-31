# Langues : grammaire et format

Référence du contenu de la partie « Langues » : ce qu'on écrit dans `academy/content/langues/`, ce que le compilateur vérifie, ce que l'app reçoit. Les types exacts des fichiers reçus sont dans `app/src/content/langues.ts`. Une semaine couvre sept jours : S1 les jours 1 à 7, S2 les jours 8 à 14, et ainsi de suite.

**Une règle passe avant les autres : on écoute, on essaie, on dit, et le texte vient en dernier.** Aucun caractère chinois ni aucun pinyin ne s'affiche avant la première réponse.

## 1. Fichiers

```
academy/content/langues/zh/
  langue.toml          nom de la langue, noms des voix A et B, cases à changer
  sources.toml         licence et auteurs de chaque fichier et de chaque son
  mots.tsv             un mot par ligne
  phrases.tsv          une phrase par ligne
  dialogues.tsv        une réplique par ligne
  paires.tsv           deux mots qui ne diffèrent que par un son
  prix.tsv             un prix par ligne (facultatif)
  S1/cartes.md         les cartes, jour par jour
  S1/cartes.toml       titre de la semaine, questions, mots annoncés
  S1/sons/sons.tsv     un son par ligne
  S1/sons/*.m4a        les sons
```

Une langue sans aucun `S<n>/cartes.md` ne publie aucune leçon. Si elle a une `fiche.toml`, l'app lui garde une place et dit que son cours n'est pas écrit (partie 10). Un jour sans carte n'est pas publié non plus, et ses mots non plus : on peut écrire les jours un par un.

```
python3 -m academy.tools.langues                          contrôles, sans rien écrire
python3 -m academy.tools.langues --racine D --out S       lit D/langues/, écrit S/langues/ et S/sons/
npm run content --prefix app                              tout le contenu de l'app, langues comprises
```

`--racine` vaut `academy/content` par défaut. Un seul problème arrête l'export entier. Chaque message donne le fichier, la ligne et un code : L001 fichier ou colonne, L002 donnée, L003 carte ou question, L004 son, L005 licence, L006 relecture obligatoire, L007 texte à l'écran.

**Les images** sont dans `academy/content/illustrations/` : `langue-<code>/couverture.svg` pour une langue, `langue-<code>/S<n>.svg` pour une semaine, `mots/<sens>.svg` pour un mot. Le nom d'une image de mot est son premier sens français, sans accent (`porte-d-entree.svg`) : la même image sert donc à toutes les langues. Un mot qui ne se dessine pas n'en a pas. Elle se montre avec le mot nouveau, dans « Mes mots », et en révision après la réponse ; avant la réponse seulement quand la question part du français. Le mot d'une seule langue, un lieu ou un plat, a son image dans `langues/<code>/images/`.

## 2. Données

Fichiers `.tsv` : une tabulation entre les colonnes, UTF-8 sans BOM, fins de ligne Unix, aucun guillemet. Les colonnes sont celles-ci, avec ces noms.

| Fichier | Colonnes |
|---|---|
| `mots.tsv` | `mot pinyin francais jour semaine sens voix theme` |
| `phrases.tsv` | `n jour semaine chinois pinyin francais role theme attestation relu_le` |
| `dialogues.tsv` | `jour genre titre rang role chinois pinyin francais relu_le` |
| `paires.tsv` | `contraste mot_1 pinyin_1 mot_2 pinyin_2 fichier_audio_1 fichier_audio_2 jour`, puis si l'on veut `francais_1 francais_2` |
| `prix.tsv` | `valeur chinois pinyin jour` |
| `sons.tsv` | `cle fichier genre chinois pinyin voix auteur licence source relu_le retouches`, puis si l'on veut `francais ecart` |

- **`jour`** : un entier à partir de 1, le jour du cours et non une date. `semaine` doit lui correspondre : S1 pour les jours 1 à 7. Un mot ou une phrase sans jour est lu, jamais publié.
- **`mots.tsv`** : `sens` vaut 2 pour un mot à dire, 1 pour un mot à comprendre seulement. Dans `francais`, un point-virgule sépare deux sens.
- **`phrases.tsv`** : `role` vaut `dire` ou `entendre`. `attestation` nomme le corpus où la phrase existe, ou reste vide.
- **`prix.tsv`** : `valeur` est un entier de 1 à 9999, une seule fois ; `jour`, le jour où le prix apparaît la première fois. S'il existe, il est nommé dans `sources.toml` comme les autres fichiers. Exemple : `35`, `三十五块`, `sānshíwǔ kuài`, `16`.
- Dans les colonnes `francais`, l'espace devant « ? », « ! », « : » et « ; » devient insécable à la compilation.
- **`dialogues.tsv`** : un dialogue au plus par jour, `genre` vaut `dialogue` ou `scène`, les rangs se suivent. B est toujours l'étudiant.
- **`paires.tsv`** : `contraste` vaut `tons`, commence par `souffle` (b/p, d/t, g/k…), ou nomme un autre contraste. L'identifiant d'une paire se lit dans son pinyin : `mǎi` et `mài` donnent `mai3-mai4`, `ü` s'écrit `v`.
- **Le prénom** s'écrit `……` en chinois, `…` en pinyin et en français, autant de fois dans les trois. Les voix disent leur nom de `langue.toml`. À l'écran, A porte le nom de sa voix et B le prénom de l'étudiant.
- **Les cases à changer** (`[[case]]` de `langue.toml`) : le premier choix est celui des phrases et des sons. Le compilateur écrit les autres versions de chaque phrase. Le son reste le modèle, sauf s'il en existe un pour la version choisie.

```toml
[[case]]
id = 'motif'
titre = 'Motif du séjour'
choix = [
  { id = 'etudes', chinois = '留学生', pinyin = 'liúxuéshēng', francais = 'étudiant étranger' },
  { id = 'stage', chinois = '实习生', pinyin = 'shíxíshēng', francais = 'stagiaire' },
]
```

### Licences

Chaque fichier de données est nommé dans `fichiers` d'au moins une `[[source]]` de `sources.toml`, avec ses auteurs, sa licence et l'adresse du texte de la licence (`licence_url`, obligatoire pour une licence Creative Commons). Chaque son nomme sa source, son auteur et la même licence qu'elle. Sans cela, rien ne se publie. L'app affiche la liste sous « Sources et licences ».

## 3. Relue, ou pas encore relue

La colonne `relu_le` porte une date, `2026-12-20`, ou les mots `non relu`. **La date est celle où une personne de langue chinoise a lu la phrase, ou écouté le son.** Un contrôle par programme, un dictionnaire ou une phrase trouvée dans un corpus ne comptent pas.

| État | Ce que l'app affiche sous la phrase |
|---|---|
| Une date | « Relue le 20 décembre 2026 par une personne de langue chinoise. » |
| `non relu` | « Pas encore relue par une personne. » « Moi » dit une fois ce que cela veut dire. |
| Son de synthèse, en plus | « Voix de synthèse. » |

- Une phrase corrigée redevient `non relu`.
- Une phrase d'allergie, de santé ou d'urgence qui n'est **ni relue ni attestée** est refusée : phrases 73 à 76, 96 à 102, 105 et 106. Les dialogues des jours 29, 30, 36 et 37 doivent être relus.
- Les autres se publient avec leur état, qui reste visible.
- La date vaut pour la phrase écrite dans le fichier. Une version tirée d'une case à changer (`variantes`) s'affiche toujours « Pas encore relue ».

## 4. Sons

Un fichier par son : AAC mono dans un `.m4a`, 80 Ko au plus, de 0,15 à 15 s, sans titre, auteur, lieu ni date à l'intérieur. Le nom du fichier s'écrit en minuscules, chiffres, `-` et `_`.

```
ffmpeg -i source.wav -ac 1 -c:a aac -b:a 48k -map_metadata -1 -movflags +faststart m-xiexie.m4a
```

| Genre | Clé | Exemple |
|---|---|---|
| `mot` | `zh.m.` et le mot | `zh.m.谢谢` |
| `phrase` | `zh.p` et le numéro sur trois chiffres | `zh.p001` |
| `réplique` | `zh.d`, le jour, le rang | `zh.d01.2` |
| `fragment` | `zh.f`, le jour, le morceau à répéter | `zh.f01.我叫` |
| `forme` | `zh.r`, le jour, la forme à reconnaître sans la dire | `zh.r05.拜拜` |
| `syllabe` | `zh.s.` et la syllabe, son ton en chiffre | `zh.s.ma1` |
| `paire` | `zh.o.`, la paire, 1 ou 2 | `zh.o.mai3-mai4.1` |
| `prix` | `zh.prix.` et la valeur, puis `.2` pour une seconde voix | `zh.prix.35`, `zh.prix.35.2` |

- `voix` vaut `voix réelle` ou `voix de synthèse`. **Jamais de synthèse pour un mot, une forme, une syllabe ou une paire** : dit seul, son ton 2 ne monte presque pas.
- `chinois` et `pinyin` disent ce qu'on entend, prénom compris. Ils doivent être ceux de la phrase ou du mot.
- Chaque prix d'un jour publié a son son `prix`, qui dit les mêmes caractères et le même pinyin. La voix de synthèse y est admise, et l'écran le dit.
- Deux sons d'une paire de `tons` ont la même durée, sinon on reconnaît la longueur et non la mélodie. `ecart` est l'écart de hauteur mesuré après cette retouche, en demi-tons : 0,5 au plus, obligatoire pour ces sons.
- `retouches` dit ce qu'on a changé au fichier d'origine.
- Les phrases, répliques, fragments et prix en chinois sont dits par deux voix ElevenLabs, modèle `eleven_v4` : **Sage** pour le rôle A (`première voix`), **Evan Zhao** pour le rôle B (`seconde voix`). Le modèle parle à 5 ou 6 syllabes par seconde : on ralentit ensuite sans toucher la hauteur, à 3,6 pour une phrase à apprendre, 4,6 pour `débit normal`, 2,7 pour `débit lent`. Une phrase que la reconnaissance vocale ne relit pas, tons compris, est refaite.
- **Une phrase a toujours un son.** Une réplique sans le sien prend celui d'une réplique du même rôle, d'une phrase ou d'un mot qui dit les mêmes caractères. Un mot sans le sien prend celui de la phrase la plus courte de son jour qui le contient, et l'app le sait (`son_de`).

## 5. Cartes

```
## Jour 1. Saluer {#J1}

### Séance : essayer, 5 min
```

Un titre par jour, avec son numéro deux fois. Puis les étapes : un moment, un nom, des minutes.

- Moments : `Séance` seule pour la journée, ou `Matin`, `Midi`, `Soir` dans cet ordre.
- Étapes : `réviser`, `écouter`, `répéter`, `essayer`, `comprendre`, `parler`, `avec une personne`, `point de départ`. Réviser n'a pas de carte : c'est la file de l'app. Les autres en ont au moins une.
- **Les minutes sont celles qu'un débutant passe vraiment sur les cartes**, mesurées puis arrondies vers le haut. L'app les affiche et les compte dans la semaine : une durée gonflée retire du temps aux autres cours.
- « Jour court » : réviser, essayer, comprendre, répéter et parler gardent leurs minutes. L'écoute, le midi, le temps avec une personne et le point de départ sautent.

Une carte s'ouvre par `:::type` et ses attributs, se ferme par `:::` seul. **60 mots au plus**, texte d'après la réponse compris. `titre="…"` est permis partout. Une valeur qui contient une espace va entre guillemets, une liste s'écrit avec des virgules et sans espace.

| Carte | Attributs | Partie obligatoire |
|---|---|---|
| `carte` | `montre=` | |
| `ecouter` | `ref=`, ou `paires=`, ou `tons=`, ou `prix=` ; `ecoutes=20` (12 avec `prix`) | `--- apres ---` avec `ref` |
| `predire` | `ref=` | `--- apres ---` |
| `repeter` | `montre=`, `fois=3` | |
| `dialogue` | `ref=`, `passes=` | |
| `dire` | `phrases=`, ou `dialogue=` et `role=B`, ou `libre=oui` ; `prises=3`, `minutes=` | `--- grille ---` |
| `recap` | `refs=`, cinq au plus | |

Les cartes `tracer`, `classer`, `memo`, `mission` et `montrer`, le micro et la frappe du pinyin viendront dans des lots suivants : le compilateur les refuse en le disant.

### carte : une explication

`montre` liste des mots, des phrases, des fragments, des formes ou des syllabes, chacun avec son bouton de son. `montre=mots` prend les mots neufs du jour.

```
:::carte titre="Tes mots du jour" montre=mots
Une mélodie s'apprend avec son mot.
:::
```

### ecouter : une question, ou une série

Avec `ref`, une question de `cartes.toml` qui fait entendre un ou deux sons.

```
:::ecouter ref=K02 titre="Elle tient, ou elle tombe ?"
Écoute deux fois avant de répondre.
--- apres ---
骂 mà tombe, 妈 mā tient. Seule la mélodie change, et le sens avec elle.
:::
```

Avec `paires`, l'app tire un son d'une des paires et propose ses deux réponses, `ecoutes` fois (4 à 60). Les réponses sont écrites en français par le compilateur : « Elle tient », « Elle monte », « Elle reste en bas », « Elle tombe », ou « p, avec souffle ».

```
:::ecouter paires=ma1-ma4 ecoutes=12 titre="Deux sons à la suite"
Un son, deux réponses. Ne cherche pas le sens.
:::
```

Avec `tons`, elle mélange des syllabes seules et propose les tons présents.

```
:::ecouter tons=zh.o.ma1-ma4.1,zh.o.ma1-ma4.2 ecoutes=20 titre="Les mélodies mélangées"
Une syllabe à la fois : que fait la voix ?
:::
```

Avec `prix`, un intervalle de valeurs : l'app tire parmi les prix de `prix.tsv` qui y sont et dont le jour est au plus celui de la carte, `ecoutes` fois (4 à 30), sans reprendre un prix tant que tous ne sont pas passés. L'étudiant écrit le nombre en chiffres. Il faut 6 prix au moins.

```
:::ecouter prix=5-99 ecoutes=12 titre="Combien ?"
Écris le prix en chiffres.
:::
```

À l'écran, rien ne montre le prix avant la réponse. Les espaces, « ¥ », « 元 » et « 块 » sont ignorés ; un champ sans chiffre n'est pas compté. Une réponse fausse reçoit la partie qui ne va pas (chiffres inversés, 十 oublié, milliers, centaines, dizaine, unité), le son revient et on essaie une seconde fois ; puis vient la réponse, découpée comme elle se dit (« 3-10-5 »). Le bilan compte les prix justes au premier essai.

### predire : essayer avant toute explication

```
:::predire ref=K01 titre="On te lance un mot"
Écoute, puis choisis une réponse à l'oreille.
--- apres ---
你好 nǐ hǎo, bonjour. Les deux tons 3 se suivent : le premier monte.
:::
```

### repeter : redire après la voix

```
:::repeter montre=zh.f01.我叫,zh.p001 fois=5 titre="Bloc par bloc"
D'abord à voix basse, puis à voix normale.
:::
```

### dialogue : plusieurs passages d'une scène

Les passages s'enchaînent : `ecoute` sans texte, `replique` une réplique à la fois en imitant, `A` ou `B` l'étudiant dit ce rôle et l'app l'autre, `ensemble` en même temps que la voix, `seul` sans son. `ecoute:3` le fait trois fois.

```
:::dialogue ref=zh.d01 passes=ecoute:3,replique,B,seul titre="Le dialogue d'hier"
D'abord sans texte.
:::
```

### dire : parler, puis se réécouter

L'étudiant s'enregistre avec son téléphone et coche lui-même la grille, de deux à cinq critères. L'app ne note rien. Une phrase à entendre est refusée ici.

```
:::dire phrases=zh.p001 prises=3 titre="Bonjour, et ton nom"
Trois prises avec le dictaphone de ton téléphone. Garde la dernière.
--- grille ---
- J'ai parlé sans lire.
- Je n'ai pas eu de blanc de plus de deux secondes.
- En réécoutant, je reconnais chaque mot.
:::
```

```
:::dire libre=oui prises=1 minutes=1 titre="Ton point de départ"
Dis tout ce que tu sais déjà en chinois, pendant une minute.
--- grille ---
- L'enregistrement est gardé.
- Je l'ai daté.
:::
```

### recap : quelques questions pour finir

```
:::recap refs=K03
:::
```

## 6. Questions

Dans `S1/cartes.toml`. Un seul type pour l'instant, `qcm` : de deux à quatre choix, un seul juste. `type = 'texte'` est interdit, son correcteur efface les tons.

```toml
titre = 'Se présenter'

[[annonce]]
mot = '个'
jour = 5

[[question]]
id = 'K01'
type = 'qcm'
enonce = 'On te dit cela en entrant. Que réponds-tu ?'
sons = ['zh.d01.1']
solution = 'À un bonjour, on répond par un bonjour.'
[[question.choix]]
son = 'zh.d01.1'
correct = true
[[question.choix]]
son = 'zh.m.谢谢'
retour = "C'est merci : personne ne t'a encore aidé."
```

- `sons` : un ou deux sons, entendus avant de répondre. Un choix a un `texte`, un `son`, ou les deux. Sans texte, l'app affiche « Son 1 », « Son 2 » dans l'ordre où elle les montre.
- `indices` et `retour` sont facultatifs. Énoncé et solution : 60 mots au plus à eux deux.
- L'énoncé et les choix se lisent avant la réponse : ni chinois ni pinyin. Si c'est voulu, la carte porte `texte=oui`.
- Une phrase ne contient que des mots appris ce jour-là ou avant. `[[annonce]]` fait exception pour un mot qu'une carte explique.

## 7. Ce que l'app reçoit

| Fichier | Contenu | Type |
|---|---|---|
| `langues/index.json` | langues, semaines, jours, cases, sources | `IndexLangues` |
| `langues/zh/S1.json` | une semaine entière ; la clé `prix` n'y est que si elle a des prix | `Semaine` |
| `sons/zh/S1.<empreinte>.bin` | les `.m4a` de la semaine, bout à bout | `PaquetSons` dans `Semaine.sons` |
| `fichiers.json` | deux clés de plus, `langues` et `sons` | `FichiersLangues` |

- Un son se lit entre `debut` et `debut + octets` du paquet : c'est un `.m4a` entier, de type `audio/mp4`.
- Le nom du paquet porte son empreinte. Un son corrigé change d'adresse, et l'ancien paquet peut être effacé.
- `fichiers` et `classeurs` ne changent pas : une app déjà installée ignore les deux clés neuves.
- `manifest.json` ne parle pas des langues.
- Le rendu entoure chaque suite de caractères chinois de `<span lang="zh-Hans">` : sans cela, un téléphone peut les dessiner à la japonaise. L'app fait de même pour `chinois`.

## 8. Semaine d'exemple

`tests/academy/fixtures/semaine_zh/` : deux jours, une carte de chaque sorte, des sifflements à la place des voix. Sa version compilée est dans `app/tests/langues/contenu/`, pour les tests de l'app. Après un changement du compilateur ou de l'exemple :

```
python3 -m academy.tools.langues --racine tests/academy/fixtures/semaine_zh --out app/tests/langues/contenu
node app/scripts/render-content.mjs app/tests/langues/contenu
```

`tests/academy/fixtures/semaine_zh_s2/` ne contient qu'un dossier `S2/` (le jour 8) ; ses mots, sa phrase et sa paire sont dans les `.tsv` de `semaine_zh`. Posé sur l'exemple, il donne deux semaines, compilées dans `app/tests/langues/contenu2/` :

```
T=$(mktemp -d)
cp -r tests/academy/fixtures/semaine_zh/. tests/academy/fixtures/semaine_zh_s2/. "$T"
python3 -m academy.tools.langues --racine "$T" --out app/tests/langues/contenu2
node app/scripts/render-content.mjs app/tests/langues/contenu2
```

## 9. Dans l'app

| Adresse | Écran | Fichier |
|---|---|---|
| `#/langues` | premières questions, jour à faire, liste des jours | `app/src/screens/langues/Langues.tsx` |
| `#/langues/zh/J1` | la séance, carte par carte | `Seance.tsx`, `Cartes.tsx` |
| `#/langues/zh/oreille` | séries chronométrées, paires les plus ratées | `Oreille.tsx`, `Serie.tsx` |
| `#/langues/zh/mots` | les mots, dans les deux sens | `MesMots.tsx`, `Revision.tsx` |

**Journal.** Cinq genres d'événements, relus par `app/src/store/langues.ts`. Aucun n'est une carte, une notion ni une révision de cours.

| Genre | Quand | Charge utile |
|---|---|---|
| `word_reviewed` | un mot revu, dans un sens | `item`, `sens` (1 entendre, 2 dire), `note`, `duree_ms` |
| `listen_answered` | une série finie, jamais un son | `serie`, `ecoutes`, `reussites`, `paires_ratees`, `duree_ms` |
| `scene_checked` | une liste cochée | `scene`, `genre`, `criteres`, `sur`, `par` (`moi` ou `une personne`) |
| `dose_done` | un jour fini | `langue`, `jour`, `court` (`oui` ou `non`), `duree_ms` |
| `time_declared` | des minutes parlées hors de l'app | `type` (`langue`), `minutes`, `jour` |

- **Une journée va jusqu'à 4 h du matin** (`NUIT_MS`). Une séance finie après minuit compte pour la veille, et le jour suivant s'ouvre au matin. Le même jour fini deux fois dans la même journée, sur deux onglets ou deux appareils, compte une fois.
- Les parties du jour se font dans l'ordre qu'on veut. Le jour est fini quand toutes le sont, jamais avant.
- Une série tire sa liste entière à l'avance (`app/src/engine/langues/tirage.ts`) : autant de chaque réponse, au hasard, jamais plus de quatre identiques de suite. Aucune réponse ne se devine d'après la précédente.
- La date de départ, le motif et la place du chinois sont des réglages (`settings_changed`) : ils suivent le compte.
- Le prénom, le pays et l'aliment à éviter restent sur l'appareil. Ils ne sont ni dans le journal ni dans le compte.
- Une app plus ancienne reçoit ces genres par le compte et les garde sans les compter. Un fichier exporté ici, puis importé dans une app plus ancienne, y perd ces lignes : mettre d'abord l'app à jour.

**Plusieurs semaines.** « Mes mots » et la partie « réviser » prennent les mots de toutes les semaines dont un jour est fait ; « Oreille » prend les paires des jours faits et du jour ouvert, toutes semaines confondues (`app/src/engine/langues/reunir.ts`). Une semaine dont les fichiers manquent est laissée de côté et l'écran le dit : ses mots et ses paires attendent, les autres semaines marchent. Les sons restent dans le paquet de leur semaine ; rien n'est décodé à l'avance.

**Citer une semaine d'avant.** Les cartes et les questions d'une semaine citent aussi, par leur clé, les mots, phrases, dialogues, fragments, formes, syllabes et paires qu'une semaine **plus petite** publie (le jour 8 rejoue la scène du jour 6). Un intervalle `prix=` prend de même ses prix, avec leurs sons. Le compilateur les recopie, données et sons, dans les fichiers de la semaine qui les cite : elle se suffit sans réseau. Ils gardent leur jour d'origine, ne sont pas neufs (ni `montre=mots`, ni les compteurs des jours) et ne comptent qu'une fois dans « Mes mots » et « Oreille ». Une réplique citée emmène son dialogue, un son de paire sa paire. Relecture et licence ont été vérifiées dans la semaine d'origine. Une clé d'une semaine plus grande est refusée, comme une clé que rien n'a publiée. Les questions, elles, ne se citent pas d'une semaine à l'autre.

**Prix.** Une semaine publie les prix de ses jours publiés, qu'une carte les tire ou non. Une fois un jour avec des prix fait, « Oreille » propose aussi une série de prix : tous ceux des jours faits, une fois chacun, les ratés d'abord. La série d'une carte comme celle d'« Oreille » écrit un `listen_answered` de `serie` `zh.prix`. Les prix ratés vont dans `prix_rates` (`prix:35`) et `paires_ratees` reste vide : une app plus ancienne ignore cette clé, alors que dans `paires_ratees` ils auraient pris la place de ses paires les plus ratées.

**Hors connexion.** Les fichiers des langues sont dans leur propre réserve, `qa-langues` (`app/src/offline/langues.ts`). Chacun est vérifié avec son empreinte à chaque ouverture. Un paquet abîmé est jeté, puis redemandé. Une mise à jour coupée laisse la semaine d'avant avec ses propres sons. « Moi » ne dit le chinois gardé que si toutes les semaines publiées et leurs sons y sont ; un fichier absent ou abîmé sur le site n'arrête pas le téléchargement des autres.

**Essais dans un navigateur.** `node app/e2e/langues.mjs` joue la semaine d'exemple. `--only prix` joue un jour de prix (`tests/academy/fixtures/semaine_zh_prix`, compilé dans `app/tests/langues/contenu_prix/` par les deux mêmes commandes qu'au §8). `--only deux` joue les deux semaines, `--contenu non` prend la vraie semaine, `--only semaine` la parcourt en entier, `--jours 3,4` choisit des jours. Le son est décodé et joué jusqu'au bout, mais personne ne l'écoute : il faut un vrai téléphone et une oreille.

## 10. Ouvrir une langue

`#/langues` montre toutes les langues, chacune à sa place. `#/langues/zh` est le cours de chinois. Les autres, anglais, espagnol, italien, japonais, russe et arabe, ont une **fiche** : `academy/content/langues/<code>/fiche.toml`.

```toml
rang = 5                       # la place dans la liste
titre = 'Japonais'
nom = '日本語'                  # la langue dans ses propres mots
lang = 'ja'                    # pour l'écran et les lecteurs d'écran
sens = 'ltr'                   # rtl : de droite à gauche
signe = 'あ'                   # une ou deux lettres, pour sa vignette
depart = 'commencer'           # ou reprendre
but = 'Te présenter, te déplacer, commander, et lire les kana sans hésiter.'
ecriture = 'Deux jeux de 46 signes de base, puis les kanji.'
etapes = [{ titre = 'Les sons et les kana', contenu = 'Lire les hiragana par petits groupes.' }, { titre = 'La phrase', contenu = 'Le verbe à la fin.' }]
modules = []                   # des modules déjà écrits qui aident : ['PRO-101']
```

Tous les champs sont obligatoires. Les commentaires en tête de chaque fiche disent les choix à faire avant d'écrire : lis-les.

**Ajouter une langue** (l'allemand, par exemple) : un dossier de deux lettres et sa fiche. Aucun code à changer.

### La première séance

Les six langues ont chacune **un premier jour écrit**, avec ses voix : une scène de rencontre, un contraste de sons, quelques mots, puis parler. Il se joue depuis le bouton « Essayer » de leur page (`#/langues/ja/J1`). Tant que la fiche est là, la langue est une séance à essayer : ses mots n'entrent pas dans « Réviser », et l'app dit que la suite n'est pas écrite et que les phrases n'ont pas été relues par une personne dont c'est la langue. **Retirer la fiche ouvre le cours pour de bon**, comme le chinois : fais-le quand une semaine entière est écrite et relue.

Le format est celui du chinois, avec quatre différences :

| | Règle |
|---|---|
| colonnes | `chinois` s'appelle `texte` et `pinyin` s'appelle `lecture`. La lecture est vide pour l'anglais, l'espagnol et l'italien ; elle est obligatoire pour le japonais, le russe et l'arabe |
| mots inconnus | une langue qui commence (`depart = 'commencer'`) refuse un mot pas encore appris (L002) ; une langue à reprendre l'accepte |
| tons | aucun contrôle de syllabe ni de ton hors du chinois |
| clés | un mot de plusieurs parties garde ses espaces à l'écran ; sa clé les remplace par `_` |

Les identifiants enregistrés commencent par le code de la langue (`ja.J1`). Ne les change jamais : la progression en dépend.

### Ce qui reste propre au chinois

« Mes mots », « Oreille », les prix, la page d'accueil et les rappels ne connaissent encore que le chinois. À ouvrir quand une seconde langue aura une semaine entière.

Pour vérifier une séance dans un vrai navigateur, jusqu'au bout : `node app/e2e/langues.mjs --only autres --contenu non --langues ja --device phone`.
