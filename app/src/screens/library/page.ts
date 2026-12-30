// The page of a module, fetched while he looks at the covers. Once it is here it opens in the same frame: React would hold
// a page that waits for its code 300 ms on the skeleton, and the cover could not grow into it (ui/passage.ts).

import { lazy } from 'react';

type Page = typeof import('./ModulePage');
let here: Page | null = null;

export function fetchModulePage(): Promise<Page> {
  return import('./ModulePage').then((page) => { here = page; return page; });
}

type Default = { default: Page['ModulePage'] };
const now = (page: Page) => ({ then: (use: (value: Default) => unknown) => { use({ default: page.ModulePage }); } }) as unknown as Promise<Default>;

export const ModulePage = lazy(() => (here ? now(here) : fetchModulePage().then((page) => ({ default: page.ModulePage }))));
