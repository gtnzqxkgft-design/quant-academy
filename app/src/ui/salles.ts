// The pictures of the rooms and shelves of a very large subject (ui/salles/*.svg): files of the app, kept on the device with it.

const FILES = import.meta.glob<string>('./salles/*.svg', { eager: true, query: '?url&no-inline', import: 'default' });

/** `salle-monde` for a room, `geographie` for a shelf. */
export const imageDeSalle = (id: string): string | null => FILES[`./salles/${id}.svg`] ?? null;
