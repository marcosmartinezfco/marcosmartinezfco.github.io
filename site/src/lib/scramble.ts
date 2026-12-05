/** Terminal-style text reveal: settled letters on the left, random glyphs still cycling on the right. */

const GLYPHS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789/[]+#';

/** The text at `progress` (0 to 1); spaces and settled letters stay put. */
export function scrambleFrame(text: string, progress: number, random: () => number): string {
	const settled = Math.floor(text.length * Math.min(1, Math.max(0, progress)));
	return Array.from(text, (char, index) =>
		index < settled || char === ' ' ? char : (GLYPHS[Math.floor(random() * GLYPHS.length)] ?? char),
	).join('');
}
