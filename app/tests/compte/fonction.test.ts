// The online function that creates an account (supabase/functions/compte/index.ts), run here with a stand-in
// for the accounts API: who is let in, what is said, what is never written.

import { createHash } from 'node:crypto';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';

const CODE = 'ESSAI-ESSAI-ESSAI-ESSAI';
const RESCUE = 'SECOURSECOURSECOURS2';
const sha256 = (code: string) => createHash('sha256').update(code).digest('hex');
const HASH = sha256('ESSAIESSAIESSAIESSAI');
const EMAIL = 'eleve@example.com';
const PASSWORD = 'quelques mots faciles';

interface User { id: string; email: string; email_confirmed_at: string | null; password?: string }
let users: User[];
let gate: Promise<void> | null;                                // holds the creations until all of them are asked for
let perPage: number;                                           // the most accounts the API gives in one answer
let env: Record<string, string>;
let calls: { method: string; path: string; headers: Headers }[];
let handler: (request: Request) => Promise<Response>;
let logs: string[];

let serial = 0;

const say = (status: number, body: unknown) => new Response(JSON.stringify(body), { status });

beforeEach(async () => {
  users = [];
  gate = null;
  perPage = 1000;
  serial = 0;
  calls = [];
  logs = [];
  env = { SUPABASE_URL: 'http://auth.test', SUPABASE_SECRET_KEYS: '{"default":"cle-neuve"}', SUPABASE_SERVICE_ROLE_KEY: 'cle-ancienne', QA_CODE_SHA256: HASH };
  vi.stubGlobal('Deno', { env: { get: (name: string) => env[name] }, serve: (h: typeof handler) => { handler = h; } });
  vi.stubGlobal('fetch', async (input: string, init: RequestInit) => {
    const url = new URL(input);
    const headers = new Headers(init.headers);
    calls.push({ method: init.method!, path: url.pathname, headers });
    if (headers.get('apikey') === 'refusee') return say(401, {});
    const body = init.body ? JSON.parse(String(init.body)) as Record<string, unknown> : {};
    if (init.method === 'GET') {
      const size = Math.min(perPage, Number(url.searchParams.get('per_page')));
      const from = (Number(url.searchParams.get('page')) - 1) * size;
      return say(200, { users: users.slice(from, from + size) });
    }
    if (init.method === 'DELETE') {
      users = users.filter((u) => !url.pathname.endsWith(`/${u.id}`));
      return say(200, {});
    }
    if (init.method === 'POST') {
      await gate;
      const user = { id: `u${serial += 1}`, email: String(body['email']), email_confirmed_at: body['email_confirm'] === true ? 'oui' : null, password: String(body['password']) };
      users.push(user);
      return say(200, user);
    }
    const user = users.find((u) => url.pathname.endsWith(`/${u.id}`))!;
    if (body['password']) user.password = String(body['password']);
    if (body['email_confirm'] === true) user.email_confirmed_at = 'oui';
    return say(200, user);
  });
  for (const way of ['log', 'info', 'warn', 'error'] as const) vi.spyOn(console, way).mockImplementation((...args: unknown[]) => { logs.push(args.join(' ')); });
  vi.resetModules();
  await import('../../supabase/functions/compte/index');
});
afterEach(() => {
  const written = logs.join('\n');
  for (const secret of [EMAIL, PASSWORD, CODE, 'ESSAIESSAI', RESCUE, 'cle-']) expect(written).not.toContain(secret);
  vi.restoreAllMocks();
  vi.unstubAllGlobals();
});

async function ask(body: unknown, init: RequestInit = {}): Promise<[number, unknown]> {
  const response = await handler(new Request('http://f.test/compte', { method: 'POST', body: typeof body === 'string' ? body : JSON.stringify(body), ...init }));
  expect(response.headers.get('access-control-allow-origin')).toBe('*');
  return [response.status, response.status === 204 ? null : await response.json()];
}
const create = (change: Record<string, unknown> = {}) => ask({ action: 'creer', email: EMAIL, mot_de_passe: PASSWORD, code: CODE, ...change });

describe('fonction compte', () => {
  it('creates a confirmed account with the code, however it is typed', async () => {
    expect(await create({ code: ' essai-ESSAI essai–essai ', email: ' Eleve@Example.com ' })).toEqual([200, { ok: true }]);
    expect(users).toEqual([{ id: 'u1', email: EMAIL, email_confirmed_at: 'oui', password: PASSWORD }]);
    expect(await create()).toEqual([409, { erreur: 'email_pris' }]);
    expect(calls.every((c) => c.headers.get('apikey') === 'cle-neuve' && !c.headers.has('authorization'))).toBe(true);
  });

  it('says nothing and asks nothing without the right code', async () => {
    for (const code of ['', 'ESSAI', `${CODE}X`, undefined, 12, null, HASH]) expect(await create({ code, email: 'faux' })).toEqual([403, { erreur: 'code' }]);
    env['QA_CODE_SHA256'] = 'illisible';
    expect(await create()).toEqual([403, { erreur: 'code' }]);
    expect(calls).toHaveLength(0);
  });

  it('refuses everything while no code is set', async () => {
    for (const value of [undefined, '', '  ']) {
      if (value === undefined) delete env['QA_CODE_SHA256'];
      else env['QA_CODE_SHA256'] = value;
      for (const code of [CODE, '', 'null', 'undefined']) {
        expect(await create({ code })).toEqual([403, { erreur: 'code' }]);
        expect(await create({ code, action: 'nouveau_mot_de_passe' })).toEqual([403, { erreur: 'code' }]);
      }
    }
    expect(calls).toHaveLength(0);
  });

  it('checks the request', async () => {
    expect(await ask('pas du json')).toEqual([400, { erreur: 'requete' }]);
    expect(await ask([CODE])).toEqual([400, { erreur: 'requete' }]);
    expect(await create({ action: 'effacer' })).toEqual([400, { erreur: 'requete' }]);
    expect(await create({ email: 'sans arobase' })).toEqual([422, { erreur: 'email' }]);
    expect(await create({ mot_de_passe: 'neuf-neuf' })).toEqual([422, { erreur: 'mot_de_passe' }]);
    expect(await create({ mot_de_passe: 'é'.repeat(37) })).toEqual([422, { erreur: 'mot_de_passe_long' }]);
    expect(await create({ bourrage: 'x'.repeat(5000) })).toEqual([413, { erreur: 'trop_long' }]);
    expect((await handler(new Request('http://f.test/compte'))).status).toBe(405);
    expect((await handler(new Request('http://f.test/compte', { method: 'OPTIONS' }))).status).toBe(204);
    expect(users).toHaveLength(0);
  });

  it('stops at three accounts, without counting those nobody confirmed', async () => {
    users = [{ id: 'x1', email: 'intrus@example.com', email_confirmed_at: null }, { id: 'x2', email: EMAIL, email_confirmed_at: null, password: 'intrus' }];
    expect(await create()).toEqual([200, { ok: true }]);                    // the address registered by someone else is taken over
    expect(users[1]).toMatchObject({ id: 'x2', email_confirmed_at: 'oui', password: PASSWORD });
    expect(await create({ email: 'deux@example.com' })).toEqual([200, { ok: true }]);
    expect(await create({ email: 'trois@example.com' })).toEqual([200, { ok: true }]);
    expect(await create({ email: 'quatre@example.com' })).toEqual([409, { erreur: 'complet' }]);
  });

  it('never lets more than three accounts through, even asked for at the same moment', async () => {
    let open: () => void = () => undefined;
    gate = new Promise((resolve) => { open = resolve; });
    const asked = Array.from({ length: 12 }, (_, k) => create({ email: `simultane${k}@example.com` }));
    await new Promise((resolve) => setTimeout(resolve, 20));                 // each one has counted: there is room for all
    open();
    const answers = await Promise.all(asked);
    expect(users.length).toBeLessThanOrEqual(3);
    expect(answers.filter(([status]) => status === 200)).toHaveLength(users.length);
    expect(answers.filter(([status]) => status !== 200).every(([, body]) => /complet|trop_d_essais/.test(JSON.stringify(body)))).toBe(true);
    for (let k = 0; users.length < 3; k += 1) expect((await create({ email: `ensuite${k}@example.com` }))[0]).toBe(200);
    expect(await create({ email: 'treize@example.com' })).toEqual([409, { erreur: 'complet' }]);
  });

  it('finds an account behind thousands never confirmed, and decides nothing on a partial list', async () => {
    const crowd = (n: number): User[] => Array.from({ length: n }, (_, k) => ({ id: `x${k}`, email: `x${k}@example.com`, email_confirmed_at: null }));
    const mine: User = { id: 'moi', email: EMAIL, email_confirmed_at: 'oui', password: PASSWORD };
    const change = { action: 'nouveau_mot_de_passe', mot_de_passe: 'une autre phrase' };
    users = [...crowd(2300), mine];
    expect(await create(change)).toEqual([200, { ok: true }]);
    expect(mine.password).toBe('une autre phrase');
    perPage = 200;                                                          // fewer than asked for
    expect(await create()).toEqual([409, { erreur: 'email_pris' }]);
    users = [...crowd(5000), mine];
    expect(await create()).toEqual([502, { erreur: 'panne' }]);
    expect(await create(change)).toEqual([502, { erreur: 'panne' }]);
  });

  it('changes a forgotten password with the same code', async () => {
    await create();
    const change = { action: 'nouveau_mot_de_passe', mot_de_passe: 'une autre phrase' };
    expect(await create({ ...change, code: 'NON' })).toEqual([403, { erreur: 'code' }]);
    expect(await create({ ...change, email: 'inconnu@example.com' })).toEqual([404, { erreur: 'compte_inconnu' }]);
    expect(await create(change)).toEqual([200, { ok: true }]);
    expect(users[0]!.password).toBe('une autre phrase');
  });

  it('asks for the second code, when one is set, to change a forgotten password, and only for that', async () => {
    env['QA_SECOURS_SHA256'] = ` ${sha256(RESCUE).toUpperCase()} `;
    const change = { action: 'nouveau_mot_de_passe', mot_de_passe: 'une autre phrase' };
    expect(await create({ code: RESCUE })).toEqual([403, { erreur: 'code' }]);
    expect(await create()).toEqual([200, { ok: true }]);
    expect(await create(change)).toEqual([403, { erreur: 'code' }]);
    expect(users[0]!.password).toBe(PASSWORD);
    expect(await create({ ...change, code: `${RESCUE}X` })).toEqual([403, { erreur: 'code' }]);
    expect(await create({ ...change, code: RESCUE.toLowerCase() })).toEqual([200, { ok: true }]);
    expect(users[0]!.password).toBe('une autre phrase');
    env['QA_SECOURS_SHA256'] = 'illisible';                                 // set, but wrong: it never falls back on the other code
    expect(await create(change)).toEqual([403, { erreur: 'code' }]);
    env['QA_SECOURS_SHA256'] = ' ';                                         // empty: as if it was not there
    expect(await create({ ...change, mot_de_passe: PASSWORD })).toEqual([200, { ok: true }]);
  });

  it('uses the former key when the new one is missing or refused', async () => {
    env['SUPABASE_SECRET_KEYS'] = '{"default":"refusee"}';
    expect(await create()).toEqual([200, { ok: true }]);
    const last = calls[calls.length - 1]!.headers;
    expect([last.get('apikey'), last.get('authorization')]).toEqual(['cle-ancienne', 'Bearer cle-ancienne']);
    delete env['SUPABASE_SECRET_KEYS'];
    delete env['SUPABASE_SERVICE_ROLE_KEY'];
    expect(await create({ email: 'autre@example.com' })).toEqual([500, { erreur: 'panne' }]);
  });
});
