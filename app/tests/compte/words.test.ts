// The sentences of « Mon compte » (src/account/words.ts).

import { describe, expect, it } from 'vitest';
import { agoText, PROBLEMS, roomOf, statusWords, type AccountView } from '../../src/account/words';
import { unsavedWords } from '../../src/ui/Unsaved';
import { event } from './cloud';

const NOW = new Date('2026-12-22T12:00:00Z');
const at = (minutes: number) => new Date(NOW.getTime() - minutes * 60_000).toISOString();
const view = (change: Partial<AccountView> = {}, all = 0, answers = all): AccountView => ({
  waiting: { all, answers }, refused: 0, saved_at: at(2), checked_at: at(2), trouble: null, room: 'ok', ...change,
});
const say = (v: AccountView, online = true, busy = false) => statusWords(v, online, busy, NOW).text.replace(/[\u00a0\u202f]/g, ' ');

describe('état du compte', () => {
  it('says how long ago everything was saved', () => {
    expect(say(view())).toBe('Tout est enregistré en ligne, il y a 2 min');
    expect(say(view({ saved_at: at(0) }))).toBe('Tout est enregistré en ligne, à l\'instant');
    expect(say(view({ saved_at: at(-3) }))).toBe('Tout est enregistré en ligne, à l\'instant');       // a clock set back
    expect(say(view({ saved_at: at(185) }))).toBe('Tout est enregistré en ligne, il y a 3 h');
    expect(agoText(at(3 * 24 * 60), NOW)).toMatch(/^le 19 décembre à \d{1,2} h 00$/);
  });

  it('counts the answers that wait, and only answers', () => {
    expect(say(view({}, 3))).toBe('3 réponses en attente d\'envoi');
    expect(say(view({}, 1))).toBe('1 réponse en attente d\'envoi');
    expect(say(view({}, 4, 0))).toBe('Derniers changements en attente d\'envoi');
    expect(say(view({}, 3), true, true)).toBe('Enregistrement en cours…');
  });

  it('says what happens without a network or when the service is down', () => {
    expect(say(view({}, 3), false)).toBe('Hors connexion : tes 3 réponses partiront au retour du réseau.');
    expect(say(view({}, 1), false)).toBe('Hors connexion : ta réponse partira au retour du réseau.');
    expect(say(view(), false)).toBe('Hors connexion. Tout ce que tu as fait sur cet appareil est déjà enregistré en ligne.');
    expect(say(view({ trouble: 'service' }, 2))).toBe('L\'enregistrement en ligne ne marche pas pour le moment. Tes 2 réponses restent sur cet appareil, un nouvel essai se fera tout seul.');
    expect(say(view({ trouble: 'service' }, 1))).toContain('Ta réponse reste sur cet appareil');
    expect(say(view({ trouble: 'offline' }))).toContain('Tes prochaines réponses restent sur cet appareil');
    expect(say(view({ saved_at: null, checked_at: null }), false)).toBe('Hors connexion : l\'échange avec ton compte se fera au retour du réseau.');
  });

  it('says a first exchange as it is, whatever its direction', () => {
    expect(say(view({ saved_at: null, checked_at: null }), true, true)).toBe('Premier enregistrement en cours…');
    expect(say(view({ checked_at: null }))).toBe('Pas encore enregistré en ligne');
  });

  it('never says that everything is online when an event was refused', () => {
    expect(statusWords(view({ refused: 1 }), true, false, NOW)).toMatchObject({ tone: 'off' });
    expect(say(view({ refused: 1 }))).toBe('Presque tout est enregistré en ligne : 1 élément reste seulement sur cet appareil.');
    expect(say(view({ refused: 2 }))).toContain('2 éléments restent seulement sur cet appareil');
    expect(say(view({ refused: 1 }), false)).toBe('Hors connexion. 1 élément reste seulement sur cet appareil.');
  });

  it('never says that everything is fine when the device has no room left', () => {
    const [here, there] = [event(), event()];
    const none = new Set<string>();
    const tests = new Map();
    const full = { events: [here], online: none, tests, full: true };
    expect(roomOf(full)).toBe('page');
    expect(say(view({ room: 'page' }, 1))).toBe('Ta dernière réponse n\'est enregistrée ni sur cet appareil, ni en ligne. Ne ferme pas l\'app.');
    expect(say(view({ room: 'page' }, 2), false)).toContain('Tes 2 dernières réponses ne sont enregistrées ni sur cet appareil, ni en ligne.');
    expect(roomOf({ ...full, online: new Set([here.event_id]) })).toBe('en_ligne');
    expect(say(view({ room: 'en_ligne' }))).toBe('Cet appareil n\'a plus de place : tes dernières réponses sont en ligne, dans ton compte, mais pas ici.');
    expect(roomOf({ events: [], online: none, tests, full: true })).toBe('reception');
    expect(say(view({ room: 'reception' }))).toContain('il ne peut pas recevoir toute ta progression');
    const notice = (state: Parameters<typeof unsavedWords>[0]) => unsavedWords(state).replace(/[\u00a0\u202f]/g, ' ');
    expect(notice(full)).toBe('Cet appareil n\'a plus de place : ta dernière réponse n\'est pas enregistrée. Libère de la place, puis réessaie sans fermer l\'app.');
    expect(notice({ ...full, events: [here, there], online: new Set([here.event_id]) })).toContain('ta dernière réponse n\'est pas enregistrée');
    expect(notice({ ...full, online: new Set([here.event_id]) })).toBe('Cet appareil n\'a plus de place : ta dernière réponse n\'est pas enregistrée ici, mais ton compte en ligne l\'a bien. Libère de la place, puis réessaie.');
    expect(notice({ events: [event('block_logged')], online: none, tests, full: false })).toBe('Cet appareil n\'arrive plus à enregistrer : tes derniers changements ne sont pas enregistrés. Réessaie sans fermer l\'app.');
    // The answers of a module test in progress never go online: they are said apart, whatever the account has.
    const paper = { chapter: 'MATH-101.C1', tentative: 1, quizzes: 0, items: ['Q01', 'Q02'], answers: { Q01: null }, index: 1, ms: 0 };
    const waiting = new Map([['test:MATH-101', { test_id: 't', module: 'MATH-101', chapters: ['MATH-101.C1'], paper }]]);
    expect(notice({ events: [], online: none, tests: waiting, full: true })).toBe('Cet appareil n\'a plus de place : tes dernières réponses au test en cours ne sont pas enregistrées. Libère de la place, puis réessaie sans fermer l\'app.');
    expect(notice({ ...full, tests: waiting })).toBe('Cet appareil n\'a plus de place : ta dernière réponse n\'est pas enregistrée. Tes réponses au test en cours non plus. Libère de la place, puis réessaie sans fermer l\'app.');
    expect(notice({ ...full, online: new Set([here.event_id]), tests: waiting })).toContain('ton compte en ligne l\'a bien. Il n\'a pas tes réponses au test en cours. Libère de la place, puis réessaie sans fermer l\'app.');
  });

  it('never shows a technical word', () => {
    const all = [...Object.values(PROBLEMS), ...[0, 1, 2].flatMap((n) => [true, false].flatMap((o) => [true, false].flatMap((b) => [
      say(view({}, n), o, b), say(view({ trouble: 'service', saved_at: null, checked_at: null }, n), o, b),
      ...(['page', 'en_ligne', 'reception'] as const).map((room) => say(view({ room, refused: n }, n), o, b))])))].join(' ');
    expect(all).not.toMatch(/supabase|token|jeton|serveur|synchron|session|API|erreur \d|!/i);
  });
});
