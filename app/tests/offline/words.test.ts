// The sentences of « Cours sur cet appareil » (src/offline/words.ts): true in every state, and in the tone of the app.

import { describe, expect, it } from 'vitest';
import type { CoursesState } from '../../src/offline/courses';
import { coursesWords, keptWords, megabytes } from '../../src/offline/words';

const NOW = new Date('2027-01-05T10:00:00Z');
const base: CoursesState = {
  read: true, possible: true, app: true, behind: false, next: false, persisted: false, total: 23, here: 23, older: 0, size: 3_950_000, left: 0, short: 0,
  checked_at: '2027-01-05T09:58:00Z', busy: false, coming: false, trouble: null, wait: null,
  python: { on: true, total: 6_440_000, here: 6_440_000, ready: true, tools: true },
};
const say = (change: Partial<CoursesState>): string => {
  const { text, more } = coursesWords({ ...base, ...change }, NOW);
  return `${text} ${more}`.replace(/[\u202f\u00a0]/g, ' ').trim();
};
const some = { here: 9, left: 2_300_000, size: 1_500_000 };

describe('phrases des cours gardés', () => {
  it('says that everything is here only when everything is', () => {
    expect(say({})).toBe('Tous les cours sont sur cet appareil. Tu peux les ouvrir sans réseau. 23 chapitres, 4 Mo. Vérifiés il y a 2 min.');
    expect(say({ app: false })).toContain('mais pas encore l\'app elle-même');
    expect(say({ behind: true })).toBe('Les cours sont sur cet appareil, mais pas encore la dernière version de l\'app. Laisse l\'app ouverte avec du réseau, puis reviens voir ici. 23 chapitres, 4 Mo. Vérifiés il y a 2 min. D\'ici là, un cours nouveau ou corrigé peut ne pas s\'afficher.');
    expect(say({ next: true })).toMatch(/^Tous les cours sont sur cet appareil\. .* Ferme l'app et ouvre-la de nouveau pour voir ce qui a changé\.$/);
    expect(say({ checked_at: null })).not.toContain('Vérifiés');
    expect(say({ trouble: 'page' })).toContain('une version plus récente existe peut-être');
    expect(say({ trouble: 'offline' })).toMatch(/^Tous les cours sont sur cet appareil\. .* Mo\. Vérifiés il y a 2 min\.$/);
    for (const change of [some, { ...some, busy: true }, { here: 0, left: 1 }, { here: 20, older: 3, left: 9 }, { total: 0, here: 0 }, { possible: false }, { app: false }, { behind: true }]) {
      const view = coursesWords({ ...base, ...change }, NOW);
      expect(view.done).toBe(false);
      expect(view.text).not.toMatch(/^Tous les cours sont sur cet appareil\./);
    }
  });

  it('counts Python with the courses, as long as it is wanted', () => {
    const partly = { python: { on: true, total: 6_440_000, here: 4_100_000, ready: false, tools: false } };
    expect(say(partly)).toBe('Les cours sont sur cet appareil, mais pas encore Python, qui lance tes programmes. Python : 4,1 sur 6,4 Mo. Le reste se télécharge tout seul quand l\'app est ouverte avec du réseau.');
    expect(say({ ...partly, busy: true })).toContain('Python : 4,1 sur 6,4 Mo. Tu peux continuer à travailler.');
    expect(coursesWords({ ...base, ...partly }, NOW).done).toBe(false);
    expect(coursesWords({ ...base, python: { ...partly.python, on: false, here: 0 } }, NOW).done).toBe(true);
    expect(coursesWords({ ...base, python: { on: true, total: 0, here: 0, ready: false, tools: false } }, NOW).done).toBe(true);     // a site without Python
  });

  it('says what is missing and why', () => {
    expect(say(some)).toBe('9 chapitres sur 23 sont sur cet appareil. Il reste 2,3 Mo à télécharger. Le reste se télécharge tout seul quand l\'app est ouverte avec du réseau.');
    expect(say({ ...some, here: 1 })).toContain('1 chapitre sur 23 est sur cet appareil.');
    expect(say({ ...some, busy: true, coming: true })).toContain('Les cours arrivent : 9 chapitres sur 23.');
    expect(say({ ...some, busy: true })).toMatch(/^L'app demande les cours qui manquent : 9 chapitres sur 23 pour le moment\. Il reste 2,3 Mo à télécharger\. Tu peux continuer à travailler\.$/);
    expect(say({ ...some, app: false })).toContain('L\'app elle-même n\'y est pas encore.');
    expect(say({ ...some, trouble: 'partie' })).toContain('Une partie des cours n\'est pas arrivée comme prévu.');
    expect(say({ ...some, trouble: 'place', short: 2_100_000 })).toContain('libère environ 3 Mo, puis réessaie');
    expect(say({ ...some, trouble: 'place' })).toContain('libère de la place, puis réessaie');
    expect(say({ ...some, wait: 'economie' })).toContain('économise les données');
    expect(say({ here: 21, older: 2, left: 300_000 })).toContain('2 chapitres ont une version plus récente. Celle d\'ici marche aussi.');
    expect(say({ here: 22, older: 1, left: 30_000 })).toContain('1 chapitre a une version plus récente');
    expect(say({ here: 22, older: 1, left: 30_000 })).toContain('moins de 0,1 Mo');
    expect(coursesWords({ ...base, ...some, trouble: 'page' }, NOW).button).toBe('Réessayer');
    expect([megabytes(62_800_000), megabytes(3_600_000)]).toEqual(['63\u00a0Mo', '3,6\u00a0Mo']);
  });

  it('counts what opens, in an older version too, while the new one is asked for', () => {
    const old = { here: 0, older: 23, left: 3_600_000, size: 0 };
    for (const coming of [true, false]) {
      const words = say({ ...old, busy: true, coming });
      expect(words).toMatch(/^Tous les cours sont sur cet appareil\. L'app cherche la dernière version de 23 chapitres\. Il reste 3,6 Mo à télécharger\./);
      expect(words).not.toMatch(/arrivent|0 chapitre/);
    }
    expect(say({ here: 4, older: 15, left: 9e5, busy: true, coming: true })).toContain('Les cours arrivent : 19 chapitres sur 23.');
    expect(say({ here: 4, older: 15, left: 9e5, busy: true, trouble: 'partie' })).toContain('Nouvel essai en cours : 19 chapitres sur 23 pour le moment.');
  });

  it('promises nothing the browser did not promise', () => {
    expect(keptWords(true, false)).toContain('s\'engage à ne pas les effacer');
    for (const told of [false, null]) expect(keptWords(told, false)).toContain('peut les effacer si la place manque');
    expect(keptWords(true, true)).toContain('sept jours');
  });

  it('stays simple', () => {
    const all = [...[true, false].flatMap((busy) => ([null, 'offline', 'sans_reponse', 'page', 'partie', 'place'] as const).flatMap((trouble) =>
      [{}, some, { here: 20, older: 3, left: 9 }, { here: 0, left: 9 }, { app: false }, { behind: true }, { next: true }, { ...some, app: false }]
        .flatMap((change) => [true, false].map((coming) => say({ ...change, busy, trouble, coming: busy && coming }))))),
    ...(['economie', 'lent', 'mobile'] as const).map((wait) => say({ ...some, wait })), keptWords(true, false), keptWords(false, false), keptWords(null, true)];
    for (const text of all) {
      expect(text).not.toMatch(/cache|serveur|synchron|stockage|persist|hors ligne|octet|fichier|\bvous\b|garanti|toujours|[!]|undefined|NaN/i);
      expect(text).not.toMatch(/[^\s][:;?]/);
    }
  });
});
