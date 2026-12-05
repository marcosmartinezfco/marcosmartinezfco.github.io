/** Single-key navigation: `A`, `C`, `W` follow the matching link unless the visitor is typing. */

export interface KeyPress {
	key: string;
	modified: boolean;
	typing: boolean;
}

/** The href bound to this key press, or undefined when it should be left alone. */
export function shortcutTarget(press: KeyPress, bindings: Record<string, string>): string | undefined {
	if (press.modified || press.typing || press.key.length !== 1) return undefined;
	return bindings[press.key.toUpperCase()];
}

/** Count how many ids the browser has marked done. */
export const doneCount = (ids: string[], isDone: (id: string) => boolean): number =>
	ids.filter((id) => isDone(id)).length;
