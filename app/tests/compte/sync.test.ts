// Sending and receiving (src/account/sync.ts): nothing lost, nothing twice, nothing replaced.

import { afterEach, describe, expect, it, vi } from 'vitest';
import { deriveProgress } from '../../src/store/derive';
import { deriveLearner } from '../../src/store/learner';
import { Cloud, canonical, device, event, events } from './cloud';

const ME = 'moi@example.com';
afterEach(() => { vi.unstubAllGlobals(); });

describe('envoi', () => {
  it('sends the whole log by batches, oldest first, then nothing more', async () => {
    const cloud = new Cloud();
    const pc = await device(cloud);
    const all = events(450);
    await pc.db.events.bulkAdd([...all].reverse());
    expect(await pc.push(pc.remoteOf(ME))).toEqual({ sent: 450, refused: 0 });
    expect(canonical(cloud.of(ME))).toEqual(canonical(all));
    expect(cloud.of(ME).map((row) => row.event_id)).toEqual(all.map((e) => e.event_id));
    expect(cloud.requests.map((r) => (r.body as unknown[]).length)).toEqual([200, 200, 50]);
    expect(cloud.requests[0]!.url.search).toContain('on_conflict=user_id,event_id');
    cloud.requests = [];
    expect(await pc.push(pc.remoteOf(ME))).toEqual({ sent: 0, refused: 0 });
    expect(cloud.requests).toHaveLength(0);
  });

  it('makes neither a double nor a loss when the answer is lost', async () => {
    const cloud = new Cloud();
    const pc = await device(cloud);
    const all = events(30);
    await pc.db.events.bulkAdd(all);
    cloud.failure = 'lost';
    await expect(pc.push(pc.remoteOf(ME))).rejects.toMatchObject({ kind: 'offline' });
    expect(cloud.of(ME)).toHaveLength(30);
    expect(await pc.pendingIds(ME)).toHaveLength(30);
    cloud.failure = 'ok';
    await pc.exchange(ME);
    expect(canonical(cloud.of(ME))).toEqual(canonical(all));
    expect(await pc.pendingIds(ME)).toEqual([]);
    expect(await pc.log()).toEqual(canonical(all));
  });

  it('keeps everything on the device while the service is down or out of reach', async () => {
    const cloud = new Cloud();
    const pc = await device(cloud);
    await pc.db.events.bulkAdd(events(5));
    for (const [failure, kind] of [['down', 'service'], ['cut', 'offline'], ['page', 'service'], ['refus', 'service'], ['half', 'service']] as const) {
      cloud.failure = failure;
      await expect(pc.push(pc.remoteOf(ME))).rejects.toMatchObject({ kind });
    }
    expect(await pc.pendingCount(ME)).toEqual({ all: 5, answers: 5 });       // never « online » on the word of a page of the network
    expect(await pc.db.events.count()).toBe(5);
    cloud.failure = 'ok';
    await pc.exchange(ME);
    expect(canonical(cloud.of(ME))).toEqual(await pc.log());                 // `half` had written them: each one is there once
    expect(await pc.pendingCount(ME)).toEqual({ all: 0, answers: 0 });
  });

  it('isolates the refused events and lets the others through', async () => {
    const cloud = new Cloud();
    const pc = await device(cloud);
    const good = events(260);
    const bad = [event('card_answered', {}, { ts: 'hier' }), event('Genre-7'), event('card_answered', { trop: true })];
    cloud.refuses = (e) => e.payload['trop'] === true;
    await pc.db.events.bulkAdd([...good.slice(0, 100), bad[0]!, ...good.slice(100), bad[1]!, bad[2]!]);
    expect(await pc.push(pc.remoteOf(ME))).toEqual({ sent: 260, refused: 3 });
    expect(canonical(cloud.of(ME))).toEqual(canonical(good));
    expect(await pc.refusedIds(ME)).toEqual(new Set(bad.map((e) => e.event_id)));
    expect(await pc.db.events.count()).toBe(263);
    expect(await pc.pendingIds(ME)).toEqual([]);
    cloud.requests = [];
    await pc.push(pc.remoteOf(ME));
    expect(cloud.requests).toHaveLength(0);                          // not tried again at each exchange
    cloud.refuses = () => false;
    await pc.retryRefused(ME, new Date());
    expect(await pc.push(pc.remoteOf(ME))).toEqual({ sent: 1, refused: 2 });
  });

  it('asks for a new token once, then for a new session', async () => {
    const cloud = new Cloud();
    const pc = await device(cloud);
    await pc.db.events.bulkAdd(events(2));
    const asked: boolean[] = [];
    const late = pc.remoteLog(ME, async (renew) => { asked.push(renew); return renew ? `jeton-${ME}` : 'perime'; });
    expect(await pc.push(late)).toEqual({ sent: 2, refused: 0 });
    expect(asked).toEqual([false, true]);
    await pc.db.events.bulkAdd(events(1));
    await expect(pc.push(pc.remoteLog(ME, async () => 'perime'))).rejects.toMatchObject({ kind: 'session' });
    expect(await pc.pendingIds(ME)).toHaveLength(1);
  });
});

describe('réception', () => {
  it('receives by pages, then asks one tiny question when there is nothing new', async () => {
    const cloud = new Cloud();
    const all = events(1230);
    cloud.add(ME, all);
    const phone = await device(cloud);
    expect(await phone.pull(phone.remoteOf(ME))).toEqual({ added: 1230 });
    expect(await phone.log()).toEqual(canonical(all));
    expect((await phone.db.events.toArray()).every((e) => e.user_id === 'default')).toBe(true);
    cloud.requests = [];
    expect(await phone.pull(phone.remoteOf(ME))).toEqual({ added: 0 });
    expect(cloud.requests.map((r) => r.method)).toEqual(['HEAD']);
    expect(await phone.push(phone.remoteOf(ME))).toEqual({ sent: 0, refused: 0 });   // what was received is not sent back
  });

  it('never replaces an event of the device', async () => {
    const cloud = new Cloud();
    const phone = await device(cloud);
    const mine = event('card_answered', { raw: 'ici' });
    await phone.db.events.add(mine);
    cloud.add(ME, [{ ...mine, payload: { ...mine.payload, raw: 'là-bas' } }, event()]);
    await phone.pull(phone.remoteOf(ME));
    expect((await phone.db.events.get(mine.event_id))!.payload['raw']).toBe('ici');
    expect(await phone.db.events.count()).toBe(2);
  });

  it('does not download its own sendings again', async () => {
    const cloud = new Cloud();
    const pc = await device(cloud);
    await pc.db.events.bulkAdd(events(150));
    await pc.exchange(ME);
    cloud.add(ME, events(1));
    cloud.requests = [];
    await pc.pull(pc.remoteOf(ME));
    const read = cloud.requests.filter((r) => r.method === 'GET');
    expect(read).toHaveLength(1);
    expect(read[0]!.url.searchParams.get('seq')).toBe('gt.150');
    expect(await pc.db.events.count()).toBe(151);
  });

  it('fills a gap: a sending that appears after a later one, near then far behind the cursor', async () => {
    const cloud = new Cloud();
    const phone = await device(cloud);
    const late = events(3);
    const far = events(2);
    cloud.add(ME, far, false);
    cloud.add(ME, events(phone.OVERLAP + 100));
    cloud.add(ME, late, false);
    cloud.add(ME, events(10));
    await phone.pull(phone.remoteOf(ME));
    expect(await phone.db.events.count()).toBe(phone.OVERLAP + 110);
    cloud.hidden = new Set([...cloud.hidden].filter((seq) => seq <= 2));           // the near ones appear
    cloud.requests = [];
    expect(await phone.pull(phone.remoteOf(ME))).toEqual({ added: 3 });
    expect(cloud.requests.some((r) => r.url.searchParams.get('select') === 'event_id,seq')).toBe(false);
    cloud.hidden.clear();                                                          // the far ones: every identifier is read
    expect(await phone.pull(phone.remoteOf(ME))).toEqual({ added: 2 });
    expect(await phone.log()).toEqual(canonical(cloud.of(ME)));
  });

  it('sends again what the service no longer has, and brings back what the device lost', async () => {
    const cloud = new Cloud();
    const pc = await device(cloud);
    const all = events(40);
    await pc.db.events.bulkAdd(all);
    await pc.exchange(ME);
    cloud.rows = cloud.rows.slice(0, 25);                                          // an older copy was restored online
    await pc.exchange(ME);
    await pc.push(pc.remoteOf(ME));
    expect(canonical(cloud.of(ME))).toEqual(canonical(all));
    await pc.db.events.bulkDelete(all.slice(5, 9).map((e) => e.event_id));         // the browser lost some
    await pc.audit(ME);
    await pc.exchange(ME);
    expect(await pc.log()).toEqual(canonical(all));
  });

  it('keeps an event of a kind it does not know, and the state is not changed by it', async () => {
    const cloud = new Cloud();
    const known = [...events(12), event('quiz_submitted', { chapitre: 'MATH-101.C1', reussi: true, points: 4, awarded: 4, questions: [] })];
    const future = [
      event('chapitre_connu', { chapitre: 'MATH-101.C2', portee: ['a', { b: 1 }] }, { ref_id: null, module_id: null }),
      event('note_libre', { card_id: 'MATH-101.C1.S1.c02', texte: 'x', kp: 'MATH-101.C1:S1', statut: 'correct' }),
      event('note_libre', { card_id: 7, edition: 'x' }, { schema_v: 4 as 3, ref_id: 'autre chose' }),
    ];
    cloud.add(ME, [...known, ...future]);
    const phone = await device(cloud);
    await phone.pull(phone.remoteOf(ME));
    const log = await phone.db.events.toArray();
    expect(canonical(log)).toEqual(canonical([...known, ...future]));
    const before = known;
    expect(deriveLearner(log)).toEqual(deriveLearner(before));
    const cards = (list: typeof log) => [...deriveProgress(list).get('MATH-101.C1')!.cards.values()].map((c) => [c.id, c.done, c.errors, c.questions]);
    expect(cards(log)).toEqual(cards(before));
  });
});

describe('longue réception', () => {
  it('ends even when the network is cut after every page', async () => {
    const cloud = new Cloud();
    cloud.add(ME, events(4600));
    const phone = await device(cloud);
    const here: number[] = [];
    for (let opening = 0; opening < 6; opening += 1) {
      cloud.readsLeft = 1;                                       // one page, then nothing more
      await phone.pull(phone.remoteOf(ME)).catch(() => undefined);
      here.push(await phone.db.events.count());
    }
    expect(here).toEqual([1000, 2000, 3000, 4000, 4600, 4600]);
    cloud.readsLeft = Infinity;
    await phone.pull(phone.remoteOf(ME));
    expect(await phone.log()).toEqual(canonical(cloud.of(ME)));
  });

  it('still finds what appeared late behind the place it had reached', async () => {
    const cloud = new Cloud();
    cloud.add(ME, events(20), false);
    cloud.add(ME, events(2500));
    const phone = await device(cloud);
    cloud.readsLeft = 1;
    await phone.pull(phone.remoteOf(ME)).catch(() => undefined);
    cloud.hidden.clear();
    cloud.readsLeft = Infinity;
    await phone.pull(phone.remoteOf(ME));
    expect(await phone.log()).toEqual(canonical(cloud.of(ME)));
  });

  it('writes by large packets: the screens read the whole log again after each writing', async () => {
    const cloud = new Cloud();
    cloud.add(ME, events(12_000));
    const phone = await device(cloud);
    const write = vi.spyOn(phone.db.events, 'bulkAdd');
    await phone.pull(phone.remoteOf(ME));
    expect(await phone.db.events.count()).toBe(12_000);
    expect(write.mock.calls.length).toBeLessThanOrEqual(5);
  });
});

describe('réponse qui ne finit pas', () => {
  it('gives up a body that never ends, and leaves a slow one its time', async () => {
    const cloud = new Cloud();
    const pc = await device(cloud);
    /** Headers at once, then a piece of the body every `every` ms; the end only if `ends`. */
    const slow = (pieces: number, every: number, ends: boolean) => async (_url: unknown, init: RequestInit) => new Response(new ReadableStream({
      start(controller) {
        init.signal!.addEventListener('abort', () => controller.error(new DOMException('', 'AbortError')));
        for (let k = 1; k <= pieces; k += 1) setTimeout(() => controller.enqueue(new TextEncoder().encode('[1]'.slice(k - 1, k))), k * every);
        if (ends) setTimeout(() => controller.close(), pieces * every + 1);
      },
    }), { status: 200 });
    vi.stubGlobal('fetch', slow(1, 1, false));
    await expect(pc.timedFetch('http://x.test/', {}, 150)).rejects.toMatchObject({ kind: 'offline' });
    vi.stubGlobal('fetch', slow(3, 100, true));                       // 300 ms in all, never 150 ms without anything
    expect(await (await pc.timedFetch('http://x.test/', {}, 150)).json()).toEqual([1]);
  });
});

describe('deux appareils', () => {
  it('end up with the same log and the same state, whatever the order of the exchanges and the failures', async () => {
    let seed = 20261222;
    const random = () => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; };
    for (let round = 0; round < 12; round += 1) {
      const cloud = new Cloud();
      const both = [await device(cloud), await device(cloud)];
      const written: ReturnType<typeof event>[] = [];
      for (let step = 0; step < 40; step += 1) {
        const one = both[random() < 0.5 ? 0 : 1]!;
        const act = random();
        if (act < 0.5) {
          const fresh = events(1 + Math.floor(random() * 6));
          written.push(...fresh);
          await one.db.events.bulkAdd(fresh);
        } else {
          cloud.failure = (['ok', 'ok', 'lost', 'down', 'cut', 'page', 'refus', 'half'] as const)[Math.floor(random() * 8)]!;
          await one.exchange(ME).catch(() => undefined);
          cloud.failure = 'ok';
        }
      }
      for (const one of [...both, ...both]) await one.exchange(ME);
      const [a, b] = await Promise.all(both.map((one) => one.log()));
      expect(a).toEqual(canonical(written));
      expect(b).toEqual(a);
      expect(canonical(cloud.of(ME))).toEqual(a);
      const [stateA, stateB] = await Promise.all(both.map(async (one) => deriveLearner(await one.db.events.toArray())));
      expect(stateA).toEqual(stateB);
    }
  });
});
