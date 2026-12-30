# Licences

Ce dépôt mélange deux choses : ce qui a été écrit pour Quant Academy, et du matériel fait par d'autres. Chaque partie garde sa propre licence. Ce fichier dit laquelle, qui en sont les auteurs, et ce que tu dois faire si tu réutilises quelque chose.

## 1. Le code et les cours de Quant Academy

- **Le code** (tout ce qui n'est pas dans `academy/content/` ni dans `docs/`) est sous [licence MIT](LICENSE) : tu peux l'utiliser, le modifier et le republier, même dans un projet payant, en gardant la notice de licence.
- **Les cours et les documents** (`academy/content/` et `docs/`) sont sous [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr) : tu peux les réutiliser et les modifier, à trois conditions. Cite « Quant Academy » avec un lien vers ce dépôt, dis ce que tu as changé, et garde la même licence.

Ces deux licences ne couvrent pas ce qui vient d'autres personnes : le matériel cité dans les parties 2 à 5 garde la sienne.

## 2. Le cours de chinois

Tout est dans `academy/content/langues/zh/`. Le fichier `sources.toml` donne la source de chaque fichier de données. Les fichiers `S1/sons/sons.tsv`, `S2/sons/sons.tsv`, etc. donnent, son par son, la voix, la licence et les retouches. Dans l'app, la liste des sources est dans « Moi », sur la carte du chinois, sous « Sources et licences ».

### Les mots et les syllabes dits par de vraies personnes

- **Source** : Audio-CMN, <https://github.com/hugolpz/audio-cmn>
- **Citation demandée par le projet** : Audio-CMN (CC BY-SA 4.0, 2015), Chen Wang, Yue Tan, Nicolas Vion, Hugo Pierre Lopez.
- **Mots** (source `audio-cmn` dans `sons.tsv`) : voix de Yue Tan, enregistrements venus du projet Shtooka (`cmn-caen-tan`), licence [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).
- **Syllabes** (source `audio-cmn-syllabes`) : voix de Chen Wang, « Copyright © 2013 Wang Chen, Lopez Hugo, Vion Nicolas », licence [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr). C'est la licence écrite dans les fichiers d'origine ; la page du projet dit 4.0.
- **Ce qui a été modifié** : silences coupés, volume égalisé, conversion en AAC mono ; durée changée, sans toucher à la hauteur, pour les paires et les séries de tons.
- **Les sons modifiés restent sous la même licence que l'original.** Leurs auteurs n'ont ni relu ni approuvé ce cours.

### Le sens des mots

- **Source** : CFDICT, dictionnaire chinois-français, par les contributeurs de CFDICT, <https://chine.in>, licence [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr).
- **Fichiers adaptés** : `mots.tsv` et `paires.tsv`. Les sens ont été raccourcis et réécrits ; le jour, le thème et le choix des mots ont été ajoutés.
- **Contrôle du pinyin** : CC-CEDICT, dictionnaire chinois-anglais, par les contributeurs de CC-CEDICT (MDBG), <https://www.mdbg.net/chinese/dictionary?page=cc-cedict>, licence [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).
- **`mots.tsv` et `paires.tsv` sont diffusés sous [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr)**, une version plus récente de la même licence, ce que la version 3.0 permet. Cela vaut aussi pour les extraits de ces fichiers recopiés dans les tests et dans les fichiers que l'app télécharge.

### Les phrases tirées de Tatoeba

- **Source** : Tatoeba, <https://tatoeba.org>, licence [CC BY 2.0 France](https://creativecommons.org/licenses/by/2.0/fr/).
- **Phrases concernées** : celles marquées « Tatoeba » dans la colonne `attestation` de `phrases.tsv`.
- **Auteurs** : xjjAstrus, fucongcong, adjusting, iMaple, paperwings, mikulthegreat, jan_OkulaJu, sysko, theresiachen, Sprachprofi, minshirui, GlossaMatik, \_LoLa\_, kellenparker, aliene, urgan, mimosawang, LeeSooHa, cosecose, LeviHighway, offdare, verdastelo9604, ecl1, Martha, Nina\_1A, Sethlang, Takuya, Vortarulo, albuseer, egg0073, musclegirlxyp. `sources.toml` fait foi : il donne l'auteur et le numéro de chaque phrase d'origine ; sa page est `https://tatoeba.org/fr/sentences/show/` suivi de ce numéro.
- **Ce qui a été modifié** : certaines phrases sont des extraits ou suivent le modèle de l'original ; le prénom et le pays sont devenus des cases à remplir ; le pinyin et le français ont été ajoutés.

### Les phrases dites par une voix de synthèse

- **Source** : ElevenLabs, <https://elevenlabs.io>, voix « Sage » et « Evan Zhao ». Dans `sons.tsv`, ces sons ont la source `elevenlabs`. Ils ont été ralentis et coupés pour le cours.
- **Ces sons ne sont pas sous licence libre**, et aucune licence de Quant Academy ne les couvre. Ils ont été faits avec l'offre payante d'ElevenLabs, dont les [règles de publication](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform) s'appliquent. Pour les réutiliser hors de Quant Academy, lis ces règles, ou fabrique tes propres sons.

### Le reste

Les dialogues, les autres phrases, les prix et les cartes ont été écrits pour ce cours (partie 1). Les sons des tests (`tests/academy/fixtures/`, `app/tests/langues/`) sont des sifflements fabriqués pour les tests, sans aucune voix.

### Si tu réutilises un fichier CC BY-SA ou CC BY

1. Cite les auteurs et la source, comme ci-dessus.
2. Mets un lien vers la licence.
3. Dis ce que tu as changé, et garde la trace des changements déjà faits.
4. Pour CC BY-SA seulement : si tu modifies le fichier et que tu le publies, publie ta version sous la même licence, ou une version plus récente de cette licence.
5. N'ajoute pas de condition ni de verrou technique qui retire ces droits aux autres.
6. Ne laisse pas croire que les auteurs approuvent ton projet.

L'usage commercial est permis par ces licences.

## 3. Les chiffres réels des cours

Un chiffre isolé (un cours de clôture, un taux, une distance) est un fait, pas une œuvre. Les cours en citent, avec leur date et leur source. Mais une liste de données peut appartenir à celui qui la produit. **Les données de cette partie ne sont couvertes par aucune licence de Quant Academy, ni maintenant ni plus tard** : elles restent à ceux qui les produisent. Pour les reprendre, va à la source.

| Fichier de `academy/content/data/` | Contenu | À qui sont les données |
|---|---|---|
| `sp500_fin_annee.csv` | dernier niveau de l'indice S&P 500 de chaque année | S&P Dow Jones Indices LLC, lu sur Yahoo Finance |
| `spy_fin_annee.csv` | dernier cours ajusté de l'ETF SPY de chaque année | lu sur Yahoo Finance |
| `cac40_fin_annee.csv` | dernier niveau du CAC 40 de chaque année | Euronext, lu sur Yahoo Finance |
| `eurusd_fin_annee.csv` | valeur de l'euro en dollars à la fin de chaque année | lue sur Yahoo Finance |
| `comptes_exemples.csv` | quelques lignes des comptes de LVMH, Carrefour et Air Liquide | comptes publiés par ces sociétés, lus sur Yahoo Finance |
| `comptes_loreal.csv` | lignes des comptes de L'Oréal, 2023 à 2025 | document d'enregistrement universel 2025 de L'Oréal |
| `constantes_physiques.csv`, `constantes_finance.csv` | mesures, taux, règles de jeux | organismes nommés ligne par ligne (NASA, ESA, BIPM, Insee, administrations, etc.) |

Les séries jour par jour du S&P 500 (2007 à 2013, `sp500_2007_2013.csv`) et de SPY (2025, `spy_2025.csv`), utilisées pour calculer quelques chiffres des cours, **ne sont pas publiées ici** : le projet n'a pas l'autorisation de les redistribuer. Les chiffres calculés restent dans `faits.toml`. Quelques exercices et projets lisent ces deux fichiers. Pour les obtenir toi-même depuis Yahoo Finance, pour ton usage personnel :

```
python -m pip install yfinance
python -m academy.tools.donnees
```

Ne les republie pas. L'origine de tous les fichiers est décrite dans `academy/content/data/SOURCES.md`.

Rien dans ce dépôt n'est un conseil d'investissement.

## 4. Le code et les données de programmes repris

- **`app/src/engine/grading/pyrandom.ts`** réécrit en TypeScript le générateur de nombres aléatoires « Mersenne Twister » de Python, lui-même tiré du programme de Takuji Nishimura et Makoto Matsumoto. Leur avis est dans le fichier et en annexe A.
- **`app/src/engine/grading/unicodeData.ts`** est un tableau calculé à partir de la base de caractères Unicode 15.1, copyright © Unicode, Inc., licence Unicode v3, recopiée en annexe B. L'app construite donne les deux avis dans `licences-polices-et-donnees.txt`.

## 5. Les logiciels et les polices

Ils ne sont pas copiés dans ce dépôt : `npm` les installe d'après `app/package-lock.json`, qui donne la licence de chacun. L'app construite contient ceux-ci. Les textes complets de leurs licences y sont dans deux fichiers, `licences-logiciels.txt` (fabriqué à chaque construction) et `licences-polices-et-donnees.txt` (copié de `app/public/`), ouverts depuis « Moi », sous « Sources et mentions ».

| Élément | Licence |
|---|---|
| React, React DOM, scheduler, use-sync-external-store (Meta Platforms) | MIT |
| KaTeX (Khan Academy et contributeurs) | MIT ; ses polices : SIL Open Font License 1.1, © 2009-2010 Design Science, Inc., © 2014-2018 Khan Academy |
| ts-fsrs (Open Spaced Repetition) | MIT |
| @supabase/auth-js (Supabase) et tslib (Microsoft), seulement si la construction reçoit l'adresse d'un compte en ligne | MIT ; tslib : 0BSD |
| Dexie.js (David Fahlander) | Apache 2.0 |
| wouter | Unlicense (domaine public) |
| regexparam (Luke Edwards) | MIT |
| Workbox (Google LLC) | MIT |
| pypdf (Mathieu Fenniak et les auteurs de pypdf), lecture des PDF ; sa licence est dans `app/python/pypdf.zip` | BSD à 3 clauses |
| Tailwind CSS (styles), Vite (petit chargeur) | MIT |
| Gabarito (The Gabarito Project Authors) | SIL Open Font License 1.1 |
| Figtree (The Figtree Project Authors) | SIL Open Font License 1.1 |
| Kalam (Indian Type Foundry) | SIL Open Font License 1.1 |
| Inter (The Inter Project Authors), pour les lettres accentuées du pinyin | SIL Open Font License 1.1 |

Les autres outils de construction et de test (Vitest, TypeScript, etc.) ne sont pas dans l'app construite.

La première version de l'app (`web/`, `academy/ui/`) charge depuis Internet stlite et Streamlit (Apache 2.0), Pyodide (MPL 2.0), et les polices DM Sans, DM Mono, JetBrains Mono et Space Grotesk depuis Google Fonts (SIL Open Font License 1.1).

Les icônes et les figures des cours ont été dessinées pour ce projet (partie 1).

## 6. Les livres et les cours cités

`academy/content/references.toml` liste des livres, des cours et des pages officielles (MIT OpenCourseWare, OpenStax, Exo7, manuels du commerce, etc.). Ils servent de référence et de lecture pour aller plus loin. **Leur texte, leurs exercices et leurs figures ne sont pas recopiés ici**, et leurs licences ne s'appliquent pas aux cours de Quant Academy. Attention si tu vas t'y servir : plusieurs, dont Exo7 et des manuels OpenStax, interdisent l'usage commercial (CC BY-NC-SA).

## 7. Les noms et les marques

S&P 500, SPY, CAC 40, Yahoo Finance, L'Oréal, LVMH, Carrefour, Air Liquide, ElevenLabs, Python, Excel et les autres noms cités appartiennent à leurs propriétaires. Quant Academy n'est lié à aucun d'eux et aucun ne l'approuve.

## 8. Une erreur, un oubli ?

Si tu es l'auteur d'un élément présent ici et qu'il est mal cité, ou que tu veux le voir retiré, ouvre une « issue » : il sera corrigé ou retiré.

---

## Annexe A. Mersenne Twister

```
A C-program for MT19937, with initialization improved 2002/1/26.
Coded by Takuji Nishimura and Makoto Matsumoto.

Copyright (C) 1997 - 2002, Makoto Matsumoto and Takuji Nishimura,
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:

  1. Redistributions of source code must retain the above copyright
     notice, this list of conditions and the following disclaimer.

  2. Redistributions in binary form must reproduce the above copyright
     notice, this list of conditions and the following disclaimer in the
     documentation and/or other materials provided with the distribution.

  3. The names of its contributors may not be used to endorse or promote
     products derived from this software without specific prior written
     permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
"AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
A PARTICULAR PURPOSE ARE DISCLAIMED.  IN NO EVENT SHALL THE COPYRIGHT OWNER OR
CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL,
EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO,
PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR
PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF
LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING
NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```

## Annexe B. Unicode

```
UNICODE LICENSE V3

COPYRIGHT AND PERMISSION NOTICE

Copyright © 1991-2026 Unicode, Inc.

NOTICE TO USER: Carefully read the following legal agreement. BY
DOWNLOADING, INSTALLING, COPYING OR OTHERWISE USING DATA FILES, AND/OR
SOFTWARE, YOU UNEQUIVOCALLY ACCEPT, AND AGREE TO BE BOUND BY, ALL OF THE
TERMS AND CONDITIONS OF THIS AGREEMENT. IF YOU DO NOT AGREE, DO NOT
DOWNLOAD, INSTALL, COPY, DISTRIBUTE OR USE THE DATA FILES OR SOFTWARE.

Permission is hereby granted, free of charge, to any person obtaining a
copy of data files and any associated documentation (the "Data Files") or
software and any associated documentation (the "Software") to deal in the
Data Files or Software without restriction, including without limitation
the rights to use, copy, modify, merge, publish, distribute, and/or sell
copies of the Data Files or Software, and to permit persons to whom the
Data Files or Software are furnished to do so, provided that either (a)
this copyright and permission notice appear with all copies of the Data
Files or Software, or (b) this copyright and permission notice appear in
associated Documentation.

THE DATA FILES AND SOFTWARE ARE PROVIDED "AS IS", WITHOUT WARRANTY OF ANY
KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT OF
THIRD PARTY RIGHTS.

IN NO EVENT SHALL THE COPYRIGHT HOLDER OR HOLDERS INCLUDED IN THIS NOTICE
BE LIABLE FOR ANY CLAIM, OR ANY SPECIAL INDIRECT OR CONSEQUENTIAL DAMAGES,
OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS,
WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION,
ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THE DATA
FILES OR SOFTWARE.

Except as contained in this notice, the name of a copyright holder shall
not be used in advertising or otherwise to promote the sale, use or other
dealings in these Data Files or Software without prior written
authorization of the copyright holder.

SPDX-License-Identifier: Unicode-3.0
```
