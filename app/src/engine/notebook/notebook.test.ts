import { describe, expect, it } from 'vitest';
import type { QaEvent } from '../../store/db';
import type { NotionMeta } from '../review/queue';
import { carnetOf, questionsOf } from './notebook';

const meta = (id: string, pool: string[] = []): NotionMeta => ({ id, titre: id, chapter: 'M.C1', domain: 'maths', pool });
const CATALOG = new Map([meta('a', ['K1/1', 'K1/2', 'K2', 'K3']), meta('b'), meta('c')].map((m) => [m.id, m]));
const NOW = new Date('2026-12-30T12:00:00Z');
let n = 0;
const event = (day: number, kind: string, payload: Record<string, unknown>): QaEvent => {
  n += 1;
  return { event_id: `e${n}`, user_id: 'default', ts: `2026-12-${String(day).padStart(2, '0')}T10:00:${String(n % 60).padStart(2, '0')}.000000Z`,
    kind: kind as QaEvent['kind'], module_id: null, ref_id: null, schema_v: 3, payload };
};
const card = (day: number, kp: string, statut: string, extra: Record<string, unknown> = {}): QaEvent =>
  event(day, 'card_answered', { kp, question_id: 'K1/1', raw: { '': '12' }, statut, essai: 1, confiance: null, error_tag: null, ...extra });

describe('le carnet', () => {
  it('garde une ligne par notion ratée, et rien pour une notion toujours juste', () => {
    const c = carnetOf([card(20, 'a', 'incorrect'), card(20, 'b', 'correct'), card(20, 'inconnue', 'incorrect')], CATALOG, NOW);
    expect(c.ouvertes.map((l) => l.meta.id)).toEqual(['a']);
    expect(c.ouvertes[0]!.erreur.raw).toEqual({ '': '12' });
  });
  it('ne compte que le premier essai, jamais une prédiction', () => {
    const c = carnetOf([card(20, 'a', 'incorrect', { essai: 2 }), card(20, 'b', 'incorrect', { carte: 'predire' })], CATALOG, NOW);
    expect(c.ouvertes).toEqual([]);
  });
  it('se ferme après deux réponses justes, dont une un autre jour', () => {
    const same = [card(20, 'a', 'incorrect'), card(20, 'a', 'correct'), card(20, 'a', 'correct')];
    expect(carnetOf(same, CATALOG, NOW).ouvertes[0]).toMatchObject({ etat: 'ouverte', suite: 2 });
    expect(carnetOf([...same, card(22, 'a', 'correct')], CATALOG, NOW).corrigees).toHaveLength(1);
    expect(carnetOf([...same, card(22, 'a', 'correct'), card(23, 'a', 'incorrect')], CATALOG, NOW).ouvertes[0]!.fautes).toBe(2);
  });
  it('ne prend pas pour une preuve une réponse aidée', () => {
    const c = carnetOf([card(20, 'a', 'incorrect'), card(20, 'a', 'correct'), event(22, 'exercise_answered',
      { kp: 'a', question_id: 'K2', raw: {}, statut: 'correct', essai: 1, indices: 1 })], CATALOG, NOW);
    expect(c.ouvertes[0]!.suite).toBe(1);
  });
  it('retrouve la réponse fausse d\'une révision réussie au deuxième essai', () => {
    const c = carnetOf([event(21, 'review_answered', { kp: 'a', question_id: 'K2', raw: { '': '5' }, faux: { '': '-5' }, statut: 'correct', essais: 2, indices: 0, solution: false })], CATALOG, NOW);
    expect(c.ouvertes[0]!.erreur).toMatchObject({ raw: { '': '-5' }, ou: 'revision', juste: false });
  });
  it('lit les erreurs du quiz, sans compter une notion de repli comme réussie', () => {
    const quiz = (statut: string, repli?: boolean) => event(21, 'quiz_submitted', { questions: [{ id: 'Q1', statut, raw: { '': 'x' }, kp: 'b', ...(repli ? { repli } : {}) }] });
    expect(carnetOf([quiz('incorrect', true)], CATALOG, NOW).ouvertes[0]!.erreur.ou).toBe('quiz');
    expect(carnetOf([quiz('incorrect'), quiz('correct', true)], CATALOG, NOW).ouvertes[0]!.suite).toBe(0);
  });
  it('dit ce qui revient d\'une notion à l\'autre, et tait ce qui est trop large', () => {
    const wrong = (kp: string, tag: string) => card(25, kp, 'incorrect', { error_tag: tag });
    const c = carnetOf([wrong('a', 'signe:oublie'), wrong('b', 'signe:double'), wrong('c', 'signe:oublie'), wrong('a', 'notion:x'), wrong('b', 'notion:y'), wrong('c', 'notion:z')], CATALOG, NOW);
    expect(c.habitudes).toEqual([{ famille: 'signe', fois: 3, notions: 3 }]);
  });
  it('place d\'abord l\'erreur faite avec certitude', () => {
    const c = carnetOf([card(20, 'b', 'incorrect', { confiance: 'sur' }), card(28, 'a', 'incorrect')], CATALOG, NOW);
    expect(c.ouvertes.map((l) => l.meta.id)).toEqual(['b', 'a']);
  });
  it('repose la question ratée avec d\'autres valeurs, puis deux autres', () => {
    const line = carnetOf([card(20, 'a', 'incorrect')], CATALOG, NOW).ouvertes[0]!;
    const asked = questionsOf(line, () => true, (item) => (item === 'K1/1' ? '2026-12-20' : null), 'jour');
    expect(asked[0]).toBe('K1/2');
    expect(new Set(asked)).toEqual(new Set(['K1/2', 'K2', 'K3']));
    expect(questionsOf(line, (item) => item === 'K1/1', () => null, 'jour')).toEqual(['K1/1']);
  });
});
