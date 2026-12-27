// The languages follow the account (src/account/): what is done on the phone is on the computer, once, with the settings; what the
// student keeps for himself (his first name, the food to avoid, his country, where he stopped) never leaves the device.

import { afterEach, describe, expect, it, vi } from 'vitest';
import { deriveLangue } from '../../src/store/langues';
import { Cloud, canonical, device, event } from '../compte/cloud';

const ME = 'moi@example.com';
afterEach(() => { vi.unstubAllGlobals(); });

const said = (kind: string, ref_id: string | null, payload: Record<string, unknown>) => event(kind, {}, { ref_id, module_id: null, payload });
const langue = () => [
  said('dose_done', 'zh.J1', { langue: 'zh', jour: 'zh.J1', court: 'non', duree_ms: 1000 }),
  said('word_reviewed', 'zh.m.谢谢', { item: 'zh.m.谢谢', sens: 1, note: 'good', duree_ms: 900 }),
  said('listen_answered', 'zh.oreille', { serie: 'zh.oreille', ecoutes: 10, reussites: 8, paires_ratees: ['ma1-ma4', 'ma1-ma4'], duree_ms: 60_000 }),
  said('scene_checked', 'zh.d01', { scene: 'zh.d01', genre: 'dialogue', criteres: [0], sur: 3, par: 'moi' }),
  said('time_declared', null, { type: 'langue', minutes: 10, jour: '2026-12-22' }),
  said('settings_changed', null, { langue_depart: '2028-09-04', langue_motif: 'etudes' }),
];

describe('le chinois suit le compte', () => {
  it('is the same on both devices, and each event is there once', async () => {
    const cloud = new Cloud();
    const phone = await device(cloud);
    const all = langue();
    await phone.db.events.bulkAdd(all);
    for (const [key, value] of [['langue-prenom', 'Alix'], ['langue-aliment', 'arachide'], ['langue-pays', 'be'], ['langue-place:zh.J2', { key: 'zh.J2.c01' }]] as const) await phone.setKv(key, value);
    await phone.exchange(ME);
    await phone.exchange(ME);
    expect(canonical(cloud.of(ME))).toEqual(canonical(all));
    expect(JSON.stringify(cloud.requests.map((request) => request.body))).not.toMatch(/Alix|arachide|langue-/);

    const pc = await device(cloud);
    await pc.exchange(ME);
    expect(await pc.log()).toEqual(canonical(all));
    const state = deriveLangue(await pc.db.events.toArray());
    expect([state.doses.length, state.words.length, state.listens.length, state.scenes.size, state.depart]).toEqual([1, 1, 1, 1, '2028-09-04']);
    expect((await pc.db.kv.toArray()).filter((row) => row.key.startsWith('langue-'))).toEqual([]);
  });
});
