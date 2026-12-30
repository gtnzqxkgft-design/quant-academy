// Where a course was opened from: a search leaves its words here, so that the course offers the way back to its results.

let words = '';
const opened = new Set<string>();

/** A result was opened from this search. */
export function openedFrom(asked: string, id: string): void {
  if (asked !== words) { words = asked; opened.clear(); }
  opened.add(id);
}

/** The search was erased: nothing to go back to. */
export function forgetSearch(): void { words = ''; opened.clear(); }

/** The words of the search this module or chapter was opened from, or null. */
export function searchOf(id: string): string | null { return opened.has(id) ? words : null; }
