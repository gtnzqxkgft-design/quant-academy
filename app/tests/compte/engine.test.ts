// The account of a device (src/account/engine.ts): sign-in, another account, sign-out, session over.

import { afterEach, describe, expect, it, vi } from 'vitest';
import { Cloud, canonical, device, event, events, password, type Device } from './cloud';

const A = 'a@example.com';
const B = 'b@example.com';
const logRequests = (cloud: Cloud) => cloud.requests.filter((r) => r.url.pathname.startsWith('/rest/'));

async function until(what: () => boolean | Promise<boolean>): Promise<void> {
  for (let k = 0; k < 400; k += 1) {
    if (await what()) return;
    await new Promise((resolve) => setTimeout(resolve, 10));
  }
  throw new Error('jamais arrivé');
}

/** Signs in and waits for the first exchange. */
async function open(one: Device, email: string) {
  const engine = one.startEngine();
  await engine.signIn(email, password);
  if (one.accountRecord()?.status === 'ok') await until(async () => (await one.syncState(email)).saved_at !== null);
  return engine;
}

const used: Device[] = [];
async function fresh(cloud: Cloud): Promise<Device> {
  const one = await device(cloud);
  used.push(one);
  return one;
}

afterEach(async () => {
  for (const one of used.splice(0)) {
    one.setAccountRecord(null);                                          // its timers stop
    const { tail } = one.startEngine() as unknown as { tail: Promise<unknown> };
    await Promise.race([tail, new Promise((resolve) => setTimeout(resolve, 5_000))]);      // its last exchange ends here, not in the next test
  }
  await new Promise((resolve) => setTimeout(resolve, 20));
  vi.unstubAllGlobals();
});

describe('compte', () => {
  it('joins the progress already on the device with the account, both ways', async () => {
    const cloud = new Cloud();
    const online = events(5);
    cloud.add(A, online);
    const pc = await fresh(cloud);
    const here = events(7);
    await pc.db.events.bulkAdd(here);
    await open(pc, A);
    expect(await pc.log()).toEqual(canonical([...online, ...here]));
    expect(canonical(cloud.of(A))).toEqual(await pc.log());
    expect(await pc.owner()).toEqual({ id: A, email: A });
  });

  it('refuses a wrong password and says when the service does not answer', async () => {
    const cloud = new Cloud();
    const pc = await fresh(cloud);
    const engine = pc.startEngine();
    await expect(engine.signIn(A, 'faux')).rejects.toMatchObject({ problem: 'identifiants' });
    cloud.failure = 'down';
    await expect(engine.signIn(A, password)).rejects.toMatchObject({ problem: 'service' });
    cloud.failure = 'cut';
    await expect(engine.signIn(A, password)).rejects.toMatchObject({ problem: 'sans_reponse' });      // this device has a network
    vi.stubGlobal('navigator', { onLine: false });
    await expect(engine.signIn(A, password)).rejects.toMatchObject({ problem: 'offline' });
    await expect(engine.create(A, password, 'CODE')).rejects.toMatchObject({ problem: 'offline' });
    expect(pc.accountRecord()).toBeNull();
  });

  it('mixes nothing when the device holds the progress of another account', async () => {
    const cloud = new Cloud();
    const pc = await fresh(cloud);
    const ofA = events(4);
    await pc.db.events.bulkAdd(ofA);
    await pc.setKv('test:MATH-101', { test_id: 't1', module: 'MATH-101', chapters: ['MATH-101.C1'], paper: null });
    const engine = await open(pc, A);
    await engine.signOut();
    expect(pc.accountRecord()).toBeNull();
    expect(await pc.db.events.count()).toBe(4);                       // the progress stays on the device
    const ofB = events(3);
    cloud.add(B, ofB);
    cloud.requests = [];
    await engine.signIn(B, password);
    expect(pc.accountRecord()).toMatchObject({ id: B, status: 'question' });
    await engine.exchange('full');
    expect(logRequests(cloud)).toHaveLength(0);
    expect(canonical(cloud.of(B))).toEqual(canonical(ofB));

    expect(await pc.getKv('test:MATH-101')).toBeDefined();
    await engine.answerOtherAccount('replace');
    await until(async () => (await pc.syncState(B)).saved_at !== null);
    expect(await pc.getKv('test:MATH-101')).toBeUndefined();          // the answers of the former student are not shown to this one
    expect(await pc.log()).toEqual(canonical(ofB));
    expect(canonical(cloud.of(A))).toEqual(canonical(ofA));
    expect(canonical(cloud.of(B))).toEqual(canonical(ofB));
  });

  it('refuses to erase answers of the former account that are not online yet', async () => {
    const cloud = new Cloud();
    const pc = await fresh(cloud);
    await pc.db.events.bulkAdd(events(2));
    const engine = await open(pc, A);
    await engine.signOut();
    const alone = event();
    await pc.db.events.add(alone);                                    // answered without an account
    await engine.signIn(B, password);
    await expect(engine.answerOtherAccount('replace')).rejects.toMatchObject({ problem: 'attente' });
    expect(await pc.db.events.count()).toBe(3);
    expect(pc.accountRecord()?.status).toBe('question');
    await engine.answerOtherAccount('join');                          // asked for: both together in the new account
    await until(() => cloud.of(B).length === 3);
    expect(cloud.of(A)).toHaveLength(2);
  });

  it('signs back into the same account without any question', async () => {
    const cloud = new Cloud();
    const pc = await fresh(cloud);
    await pc.db.events.bulkAdd(events(2));
    const engine = await open(pc, A);
    await engine.signOut();
    await pc.db.events.add(event());
    await engine.signIn(A, password);
    expect(pc.accountRecord()?.status).toBe('ok');
    await until(() => cloud.of(A).length === 3);
  });

  it('erases the device only when everything is online', async () => {
    const cloud = new Cloud();
    const pc = await fresh(cloud);
    await pc.db.events.bulkAdd(events(6));
    await pc.setKv('last-chapter', { id: 'MATH-101.C1', ts: '' });
    await pc.setKv('test:MATH-101', { test_id: 't1', module: 'MATH-101', chapters: ['MATH-101.C1'], paper: null });
    await pc.setKv('theme', 'sombre');
    const engine = await open(pc, A);
    await pc.db.events.add(event());
    cloud.failure = 'down';
    await expect(engine.signOut(true)).rejects.toMatchObject({ problem: 'attente' });
    expect(await pc.db.events.count()).toBe(7);
    expect(pc.accountRecord()?.status).toBe('ok');
    expect(await pc.getKv('test:MATH-101')).toBeDefined();             // the module test in progress is not lost either
    cloud.failure = 'ok';
    await engine.signOut(true);
    expect(await pc.db.events.count()).toBe(0);
    expect(await pc.db.kv.toCollection().primaryKeys()).toEqual(['theme']);
    expect(await pc.getKv('theme')).toBe('sombre');
    expect(cloud.of(A)).toHaveLength(7);
    await open(pc, A);
    expect(await pc.log()).toEqual(canonical(cloud.of(A)));
  });

  it('goes on without the session when it is over, and loses nothing', async () => {
    const cloud = new Cloud();
    const pc = await fresh(cloud);
    const engine = await open(pc, A);
    cloud.closed.add(A);
    const answer = event();
    await pc.db.events.add(answer);
    await engine.exchange('full');
    expect(pc.accountRecord()).toMatchObject({ id: A, status: 'expired' });
    await pc.db.events.add(event());
    expect(await pc.db.events.count()).toBe(2);
    await engine.signIn(A, password);
    await until(() => cloud.of(A).length === 2);
    expect(await pc.log()).toEqual(canonical(cloud.of(A)));
  });

  it('keeps the session when the service is down while renewing it', async () => {
    const cloud = new Cloud();
    const pc = await fresh(cloud);
    const engine = await open(pc, A);
    const session = JSON.parse(localStorage.getItem('qa-compte-session')!) as { expires_at: number };
    localStorage.setItem('qa-compte-session', JSON.stringify({ ...session, expires_at: 1000 }));
    const real = cloud.fetch;
    vi.stubGlobal('fetch', async () => new Response('Project paused', { status: 540 }));
    await pc.db.events.add(event());
    await expect(engine.exchange('push')).resolves.toBe(false);
    expect(pc.accountRecord()?.status).toBe('ok');
    expect(localStorage.getItem('qa-compte-session')).not.toBeNull();
    expect((await pc.syncState(A)).trouble).toBe('service');
    vi.stubGlobal('fetch', real);
    expect(await engine.saveNow()).toBe(true);
    expect(cloud.of(A)).toHaveLength(1);
  }, 60_000);

  it('believes nothing a page of the network says in the place of the service', async () => {
    const cloud = new Cloud();
    const pc = await fresh(cloud);
    const engine = await open(pc, A);
    const saved = (await pc.syncState(A)).saved_at;
    await pc.db.events.add(event());
    for (const failure of ['page', 'refus'] as const) {
      cloud.failure = failure;
      const session = JSON.parse(localStorage.getItem('qa-compte-session')!) as { expires_at: number };
      for (const expires_at of [session.expires_at, 1000]) {             // in the exchange, then while renewing the session
        localStorage.setItem('qa-compte-session', JSON.stringify({ ...session, expires_at }));
        await expect(engine.saveNow()).resolves.toBe(false);
        expect(pc.accountRecord()?.status).toBe('ok');
        expect(localStorage.getItem('qa-compte-session')).not.toBeNull();
        expect(await pc.pendingIds(A)).toHaveLength(1);
        expect(await pc.syncState(A)).toMatchObject({ saved_at: saved, trouble: 'service' });
      }
    }
    pc.page.visibilityState = 'hidden';                                   // and on the way out
    pc.page.dispatchEvent(new Event('visibilitychange'));
    await new Promise((resolve) => setTimeout(resolve, 50));
    expect(await pc.pendingIds(A)).toHaveLength(1);
    pc.page.visibilityState = 'visible';
    await expect(engine.newPassword(A, password, 'CODE')).rejects.toMatchObject({ problem: 'service' });
    await expect(engine.signOut(true)).rejects.toMatchObject({ problem: 'attente' });
    expect(await pc.db.events.count()).toBe(1);
    cloud.failure = 'ok';
    expect(await engine.saveNow()).toBe(true);                             // at once: the renewals that failed count no more
    expect(canonical(cloud.of(A))).toEqual(await pc.log());
  }, 60_000);

  it('gives up a service that never answers, and says so', async () => {
    const cloud = new Cloud();
    const pc = await fresh(cloud);
    await pc.db.events.add(event());
    let asked = 0;
    vi.stubGlobal('fetch', (_: string, init: RequestInit) => new Promise((_resolve, reject) => {
      asked += 1;
      init.signal?.addEventListener('abort', () => reject(new DOMException('', 'AbortError')));
    }));
    await expect(pc.timedFetch('https://compte.example/', {}, 50)).rejects.toMatchObject({ kind: 'offline' });
    const slow = () => {                                                 // one byte now and then: it has its time
      let sent = 0;
      return new Response(new ReadableStream({
        async pull(stream) {
          await new Promise((resolve) => setTimeout(resolve, 30));
          if ((sent += 1) > 5) stream.close();
          else stream.enqueue(new TextEncoder().encode(String(sent)));
        },
      }));
    };
    vi.stubGlobal('fetch', async () => slow());
    expect(await (await pc.timedFetch('https://compte.example/', {}, 100)).text()).toBe('12345');
    vi.stubGlobal('fetch', async () => new Response(new ReadableStream({ start(stream) { stream.enqueue(new TextEncoder().encode('[')); } })));
    await expect(pc.timedFetch('https://compte.example/', {}, 50)).rejects.toMatchObject({ kind: 'offline' });       // stops in the middle
    expect(asked).toBe(1);
  });

  it('sends an answer by itself a little after it is written', async () => {
    const cloud = new Cloud();
    const pc = await fresh(cloud);
    await open(pc, A);
    await pc.db.events.add(event());
    expect(cloud.of(A)).toHaveLength(0);
    await new Promise((resolve) => setTimeout(resolve, 3_200));
    expect(cloud.of(A)).toHaveLength(1);
  });

  it('sends what is waiting when the page leaves the screen', async () => {
    const cloud = new Cloud();
    const pc = await fresh(cloud);
    await open(pc, A);
    await pc.db.events.add(event());
    pc.page.visibilityState = 'hidden';
    pc.page.dispatchEvent(new Event('visibilitychange'));
    await until(() => cloud.of(A).length === 1);
    await until(async () => (await pc.pendingIds(A)).length === 0);
  });

  it('opens the account when the answer of a forgotten password was lost on the way', async () => {
    const cloud = new Cloud();
    const pc = await fresh(cloud);
    vi.stubGlobal('fetch', async (input: string, init: RequestInit) => {
      if (String(input).includes('/functions/')) throw new TypeError('Failed to fetch');
      return cloud.fetch(input, init);
    });
    await pc.startEngine().newPassword(A, password, 'CODE');
    expect(pc.accountRecord()).toMatchObject({ id: A, status: 'ok' });
    await expect(pc.startEngine().newPassword(A, 'autre chose', 'CODE')).rejects.toMatchObject({ problem: 'sans_reponse' });
  });
});

describe('appareil sans place', () => {
  it('sends the answer it cannot write, says so, and writes it when there is room again', async () => {
    const cloud = new Cloud();
    const pc = await fresh(cloud);
    await pc.append(event());
    const engine = await open(pc, A);
    pc.fill(true);
    const lost = event();
    await pc.append(lost);
    expect(await pc.db.events.get(lost.event_id)).toBeUndefined();
    expect(pc.unsaved()).toMatchObject({ full: true, events: [{ event_id: lost.event_id }] });
    expect(pc.onlyHere()).toHaveLength(1);
    await engine.saveNow();
    expect(cloud.of(A).map((row) => row.event_id)).toContain(lost.event_id);
    expect(pc.onlyHere()).toEqual([]);
    expect(pc.unsaved().events).toHaveLength(1);                       // still not on the device: the screen goes on saying it
    expect((await pc.exportEvents()).events.map((e) => e.event_id)).toContain(lost.event_id);       // the exported file has it
    pc.fill(false);
    expect(await engine.saveNow()).toBe(true);
    expect(pc.unsaved()).toMatchObject({ full: false, events: [] });
    expect(await pc.log()).toEqual(canonical(cloud.of(A)));
  });

  it('sends it when the page closes, and erases nothing meanwhile', async () => {
    const cloud = new Cloud();
    const pc = await fresh(cloud);
    const engine = await open(pc, A);
    pc.fill(true);
    cloud.failure = 'down';
    await pc.append(event());
    await expect(engine.signOut(true)).rejects.toMatchObject({ problem: 'attente' });
    cloud.failure = 'ok';
    pc.page.dispatchEvent(new Event('pagehide'));
    await until(() => cloud.of(A).length === 1);
    await until(() => pc.onlyHere().length === 0);
  });

  it('keeps it without an account too, and writes it with the next answer', async () => {
    const pc = await fresh(new Cloud());
    pc.fill(true);
    const [first, second] = [event(), event()];
    await pc.append(first);
    expect(await pc.retryUnsaved()).toBe(false);
    pc.fill(false);
    await pc.append(second);
    await until(() => pc.unsaved().events.length === 0);
    expect(await pc.log()).toEqual(canonical([first, second]));
  });

  it('does not take a reception it cannot write for a failure of the service', async () => {
    const cloud = new Cloud();
    const pc = await fresh(cloud);
    const engine = await open(pc, A);
    cloud.add(A, events(3));
    pc.fill(true);
    expect(await engine.exchange('full')).toBe(false);
    expect((await pc.syncState(A)).trouble).toBeNull();
    expect(pc.unsaved()).toMatchObject({ full: true, events: [] });
    pc.fill(false);
    expect(await engine.saveNow()).toBe(true);
    expect(pc.unsaved().full).toBe(false);
    expect(await pc.log()).toEqual(canonical(cloud.of(A)));
    pc.noteRoom(false);                                                // room again, and nothing more to receive
    await engine.saveNow();
    expect(pc.unsaved().full).toBe(false);
  });
});

describe('plusieurs onglets, plusieurs horloges', () => {
  const other = (key: string, value: string) => {                      // what another tab writes
    localStorage.setItem(key, value);
    window.dispatchEvent(Object.assign(new Event('storage'), { key }));
  };

  it('never sends to the next account what this tab wrote for the former one', async () => {
    const cloud = new Cloud();
    const pc = await fresh(cloud);
    await open(pc, A);
    cloud.failure = 'down';
    await pc.db.events.add(event());                                   // waits in this tab
    cloud.failure = 'ok';
    await pc.db.events.clear();                                        // another tab: sent, erased, signed in as B
    const session = { ...JSON.parse(localStorage.getItem('qa-compte-session')!), access_token: `jeton-${B}`, refresh_token: `suite-${B}`, user: { id: B, email: B } };
    localStorage.setItem('qa-compte-session', JSON.stringify(session));
    other('qa-compte', JSON.stringify({ id: B, email: B, status: 'ok' }));
    await until(async () => (await pc.syncState(B)).saved_at !== null);
    pc.page.visibilityState = 'hidden';
    pc.page.dispatchEvent(new Event('visibilitychange'));
    await new Promise((resolve) => setTimeout(resolve, 50));
    expect(cloud.of(B)).toEqual([]);
  });

  it('forgets the time being measured when the progress is erased, here or in another tab', async () => {
    const cloud = new Cloud();
    const pc = await fresh(cloud);
    vi.stubGlobal('location', new URL('http://localhost/#/lecon/MATH-101.C1'));
    const engine = await open(pc, A);
    const now = Date.now();
    pc.ping(now - 60_000);
    pc.ping(now - 30_000);
    await engine.signOut(true);
    pc.ping(now);                                                      // less than 2 min later, maybe with another account
    pc.flushActivity();
    await new Promise((resolve) => setTimeout(resolve, 20));
    expect(await pc.db.events.count()).toBe(0);
    pc.ping(now + 60_000);
    other('qa-compte-efface', 'ailleurs');
    pc.flushActivity();
    await new Promise((resolve) => setTimeout(resolve, 20));
    expect(await pc.db.events.count()).toBe(0);
  });

  it('asks about what was written at the very moment of the erasing', async () => {
    const cloud = new Cloud();
    const pc = await fresh(cloud);
    await pc.db.events.bulkAdd(events(3));
    const engine = await open(pc, A);
    const late = event();
    const write = localStorage.setItem.bind(localStorage);
    localStorage.setItem = (key, value) => {                           // another tab, right when the erasing starts
      write(key, value);
      if (key === 'qa-compte-efface') void pc.db.events.add(late);
    };
    await engine.signOut(true);
    expect(await pc.log()).toEqual(canonical([late]));
    expect(await pc.owner()).toMatchObject({ id: A });
    await engine.signIn(B, password);
    expect(pc.accountRecord()?.status).toBe('question');
    expect(cloud.of(B)).toEqual([]);
  });

  it('receives what the other device did while the student answers here', async () => {
    const cloud = new Cloud();
    const pc = await fresh(cloud);
    const engine = await open(pc, A);
    await pc.updateSyncState(A, { checked_at: new Date(Date.now() - 70_000).toISOString() });
    cloud.add(A, events(1));
    await pc.append(event());
    await engine.exchange('push');                                     // a sending, a moment ago
    const tick = () => (engine as unknown as { tick(): Promise<void> }).tick();
    await tick();
    expect(await pc.db.events.count()).toBe(2);
    cloud.add(A, events(1));
    await tick();                                                      // both ways a moment ago: nothing asked
    expect(await pc.db.events.count()).toBe(2);
    await pc.updateSyncState(A, { checked_at: new Date(Date.now() + 3_600_000).toISOString() });       // a clock put right since
    await tick();
    expect(await pc.db.events.count()).toBe(3);
  });

  it('works the same on a device whose clock is hours ahead', async () => {
    const cloud = new Cloud();
    cloud.ahead = 2.5 * 3_600_000;
    const pc = await fresh(cloud);
    const engine = await open(pc, A);
    for (let k = 0; k < 4; k += 1) {
      await pc.append(event());
      await engine.exchange('full');
    }
    expect(cloud.requests.filter((r) => r.url.searchParams.get('grant_type') === 'refresh_token')).toHaveLength(0);
    await pc.append(event());
    pc.page.dispatchEvent(new Event('pagehide'));
    await until(() => cloud.of(A).length === 5);
  });
});
