// Gestures shared by the walkthroughs (parcours.mjs, integration.mjs, connais.mjs, compte.mjs, outils.mjs): elements put
// in order, a personal work ticked, a spreadsheet file ready to be saved, a learning path chosen. `fail` is the one of
// the script that calls.

const PRIMARY = '[data-primary="true"]';

/** Elements put in this order (their ranks in the right one), with the « Monter » buttons: the way of a keyboard. */
export async function putInOrder(scope, wanted, fail) {
  const list = scope.locator('[data-order]').first();
  for (const [place, element] of wanted.entries()) {
    for (let guard = 0; guard < 8; guard += 1) {
      const order = (await list.getAttribute('data-order')).split(',').map(Number);
      if (order.indexOf(element) <= place) break;
      await list.locator(`[data-element="${element}"] .qa-order-move`).first().click();
    }
  }
  const got = await list.getAttribute('data-order');
  if (got !== wanted.join(',')) fail(`mise en ordre : ${got} au lieu de ${wanted.join(',')}`);
}

/** The right order of the elements of a part, or a wrong one: that of its first trap, else the reverse; never `now`, the
 * wrong order already refused. */
export function orderOf(part, wrong, now = '') {
  const right = part.choix.map((_, k) => k);
  if (!wrong) return right;
  const trap = /^(\d) avant (\d)$/.exec(part.pieges?.[0]?.reponse ?? '');
  if (!trap) return [...right].reverse().join(',') === now ? [...right.slice(1), 0] : right.reverse();
  const [first, second] = [Number(trap[1]) - 1, Number(trap[2]) - 1];
  const rest = right.filter((k) => k !== first);
  const caught = [...rest.slice(0, rest.indexOf(second)), first, ...rest.slice(rest.indexOf(second))];
  return caught.join(',') === now ? right.reverse() : caught;
}

/** Answers a part « ordre »; nothing to do once it is closed. */
export async function fillOrder(scope, part, wrong, fail) {
  if (!(await scope.locator('.qa-order-move').count())) return;
  await putInOrder(scope, orderOf(part, wrong, await scope.locator('[data-order]').first().getAttribute('data-order')), fail);
}

/** « Travail personnel » : nothing ticked, nothing said; then a criterion is ticked by its label, and « C'est fait ». */
export async function playWork(page, card, shoot, fail) {
  if (!(await page.locator(PRIMARY).last().isDisabled())) fail(`${card.id} : « C'est fait » actif sans rien cocher`);
  const boxes = page.locator('.qa-stage .qa-check-row');
  if (await boxes.count() !== card.grille_md.length) fail(`${card.id} : ${await boxes.count()} critère(s) à l'écran, ${card.grille_md.length} écrits`);
  for (let k = 0; k < card.grille_md.length - 1; k += 1) await boxes.nth(k).click();
  await shoot('travail-coche');
  await page.locator(PRIMARY).last().click();
  await page.locator('.qa-sheet-verdict').last().waitFor();
  const verdict = (await page.locator('.qa-sheet-verdict').last().textContent())?.trim();
  if (verdict !== `${card.grille_md.length - 1} critères sur ${card.grille_md.length}`) fail(`${card.id} : résumé « ${verdict} »`);
}

/** The file of a card is ready to be saved: a real link, under the readable name. */
export async function checkFile(page, file, fail) {
  const link = page.locator(`[data-file="${file.nom}"] [data-action="telecharger"]`).first();
  await page.waitForFunction((name) => document.querySelector(`[data-file="${name}"] [data-action="telecharger"]`)?.href.startsWith('blob:'), file.nom, { timeout: 5000 })
    .catch(() => fail(`${file.nom} : le fichier n'est pas prêt`));
  if (await link.getAttribute('download') !== file.nom) fail(`${file.nom} : enregistré sous « ${await link.getAttribute('download')} »`);
}

/** In Moi: the list of the learning paths opened, one of them chosen; the list closes, and the path is the one followed. */
export async function choosePath(page, id) {
  await page.locator('[data-action="changer-parcours"]').click();
  await page.locator(`button[data-path="${id}"]`).click();
  await page.waitForSelector(`[data-path-now="${id}"]`);
}
