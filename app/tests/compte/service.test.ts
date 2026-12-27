// The app has an account only where it is meant to: in the owner's own app, and in a copy given its own service. Anywhere
// else nothing is said about one, and nothing is asked online (vite.config.ts, src/account/config.ts).

import { resolve } from 'node:path';
import { createElement, type FunctionComponent } from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { resolveConfig } from 'vite';
import type { QaEvent } from '../../src/store/db';
import { event } from './cloud';

const OWNER = { VERCEL: '1', VERCEL_GIT_REPO_OWNER: 'gtnzqxkgft-design' };
const OTHER = { VERCEL: '1', VERCEL_GIT_REPO_OWNER: 'quelqu-un' };
const GIVEN = { VITE_QA_CLOUD_URL: 'https://mien.example.com/', VITE_QA_CLOUD_KEY: 'ma-cle' };
const NONE = { url: '', key: '' };
const MINE = { url: 'https://mien.example.com', key: 'ma-cle' };

afterEach(() => {
  vi.unstubAllEnvs();
  vi.unstubAllGlobals();
});

/** The service that vite.config.ts gives to the app, built (`build`) or served (`serve`), in this environment. */
async function cloudFor(env: Record<string, string | undefined>, command: 'build' | 'serve' = 'build') {
  for (const name of ['VERCEL', 'VERCEL_GIT_REPO_OWNER', 'VITE_QA_CLOUD_URL', 'VITE_QA_CLOUD_KEY']) vi.stubEnv(name, env[name]);
  const root = resolve(import.meta.dirname, '../..');
  const { define } = await resolveConfig({ root, configFile: resolve(root, 'vite.config.ts'), logLevel: 'silent' }, command);
  const value = (name: string) => JSON.parse(String(define![`import.meta.env.VITE_QA_CLOUD_${name}`])) as string;
  return { url: value('URL'), key: value('KEY') };
}

describe('le service choisi à la construction', () => {
  it('is the owner\'s only when Vercel builds the owner\'s repository', async () => {
    const owner = await cloudFor(OWNER);
    expect(owner.url).toMatch(/^https:\/\/[a-z]+\.supabase\.co$/);
    expect(owner.key).toMatch(/^sb_publishable_/);                         // the public key, never a secret one
    for (const env of [{}, OTHER, { VERCEL: '1' }, { VERCEL_GIT_REPO_OWNER: OWNER.VERCEL_GIT_REPO_OWNER }, { ...OWNER, VERCEL: '0' }, { ...OWNER, VERCEL_GIT_REPO_OWNER: '' }]) {
      expect(await cloudFor(env)).toEqual(NONE);
    }
  });

  it('is the one given, whoever builds the app, both values or nothing', async () => {
    for (const env of [{}, OTHER, OWNER]) {
      expect(await cloudFor({ ...env, ...GIVEN })).toEqual(MINE);
      expect(await cloudFor({ ...env, VITE_QA_CLOUD_URL: GIVEN.VITE_QA_CLOUD_URL })).toEqual(NONE);      // never the key of one with the address of another
      expect(await cloudFor({ ...env, VITE_QA_CLOUD_KEY: GIVEN.VITE_QA_CLOUD_KEY })).toEqual(NONE);
      expect(await cloudFor({ ...env, VITE_QA_CLOUD_URL: '', VITE_QA_CLOUD_KEY: ' ' })).toEqual(NONE);
    }
  });

  it('is the same while developing', async () => {
    expect(await cloudFor(OTHER, 'serve')).toEqual(NONE);
    expect(await cloudFor(OWNER, 'serve')).toEqual(await cloudFor(OWNER));
    expect(await cloudFor(GIVEN, 'serve')).toEqual(MINE);
  });
});

/** The screens that speak of the account, in an app built with this service, on a device that had an account before. */
async function screens({ url, key }: { url: string; key: string }, record: string | null) {
  const asked = vi.fn(async () => new Response('{}'));
  const page = Object.assign(new EventTarget(), { setTimeout, clearTimeout, requestIdleCallback: (work: () => void) => work() });
  const listened = vi.spyOn(page, 'addEventListener');
  vi.stubGlobal('localStorage', { getItem: (name: string) => (name === 'qa-compte' ? record : null), setItem: () => undefined, removeItem: () => undefined });
  vi.stubGlobal('window', page);
  vi.stubGlobal('document', Object.assign(new EventTarget(), { readyState: 'complete', visibilityState: 'visible', documentElement: { dataset: {} } }));
  vi.stubGlobal('location', new URL('http://localhost/#/'));
  vi.stubGlobal('navigator', { onLine: true });
  vi.stubGlobal('fetch', asked);
  vi.stubEnv('VITE_QA_CLOUD_URL', url);
  vi.stubEnv('VITE_QA_CLOUD_KEY', key);
  vi.resetModules();
  const { AccountHint, AlreadyHere } = await import('../../src/account/AccountHint');
  const { Backup } = await import('../../src/screens/Me');
  const { accountRecord } = await import('../../src/account/record');
  const { startAccount } = await import('../../src/account/start');
  listened.mockClear();
  startAccount();
  const show = <P extends object>(part: FunctionComponent<P>, props: P) => renderToStaticMarkup(createElement(part, props)).replace(/[\u00a0\u202f]/g, ' ');
  const events: QaEvent[] = [event('card_answered', {})];
  return {
    today: show(AccountHint, { events }), first: show(AlreadyHere, {}), backup: show(Backup, { count: 3 }),
    record: accountRecord(), listens: listened.mock.calls.length, asked,
  };
}

describe('ce que l\'app en dit', () => {
  it('nothing without a service, even on a device that had an account', async () => {
    for (const record of [null, JSON.stringify({ id: 'a', email: 'a@example.com', status: 'expired' }), JSON.stringify({ id: 'a', email: 'a@example.com', status: 'ok' })]) {
      const app = await screens(NONE, record);
      expect([app.today, app.first, app.record, app.listens]).toEqual(['', '', null, 0]);
      expect(app.backup).toContain('Ta progression (3 événements) est enregistrée sur cet appareil, dans ce navigateur. Pour la retrouver sur un autre appareil, exporte-la dans un fichier, puis importe ce fichier là-bas.');
      expect(app.backup).toContain('Exporter ma progression');
      expect(app.backup).toContain('Importer un fichier');
      expect(app.backup).not.toMatch(/compte|en ligne|connect/i);
      expect(app.asked).not.toHaveBeenCalled();
    }
  });

  it('the way to it with a service, the owner\'s or the one given', async () => {
    for (const cloud of [await cloudFor(OWNER), MINE]) {
      const app = await screens(cloud, null);
      expect(app.today).toContain('L&#x27;enregistrer en ligne');
      expect(app.first).toContain('Tu as déjà un compte ?');
      expect(app.backup).toContain('crée ton compte en haut de cette page');
      expect(app.listens).toBeGreaterThan(0);
      expect(app.asked).not.toHaveBeenCalled();                            // nothing is asked online while the device has no account
    }
    const over = await screens(MINE, JSON.stringify({ id: 'a', email: 'a@example.com', status: 'question' }));
    expect(over.today).toContain('Une question sur ton compte attend ta réponse.');
    expect(over.record?.email).toBe('a@example.com');
  });
});
