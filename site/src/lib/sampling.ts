/**
 * The live dice figure: roll three dice many times and draw the totals as pixel bars. As the rolls
 * pile up, the sampled bars settle on the exact shape drawn underneath (the law of large numbers).
 */

/** Totals 3..18 map to bars 0..15. */
export const BARS = 16;
/** Chance of the most likely totals, 10 and 11: 27 of the 216 outcomes. */
const PEAK = 27 / 216;

export const emptyCounts = (): number[] => new Array<number>(BARS).fill(0);

/** Add `rolls` throws of three dice to `counts`, using `random` (0 ≤ value < 1) for each die. */
export function addRolls(counts: number[], rolls: number, random: () => number): number[] {
	const next = [...counts];
	for (let roll = 0; roll < rolls; roll += 1) {
		let total = 0;
		for (let die = 0; die < 3; die += 1) total += 1 + Math.floor(random() * 6);
		const bar = total - 3;
		next[bar] = (next[bar] ?? 0) + 1;
	}
	return next;
}

/** Average total of the rolls so far, or 0 before the first roll. */
export function meanTotal(counts: number[]): number {
	const rolls = counts.reduce((sum, count) => sum + count, 0);
	if (rolls === 0) return 0;
	return counts.reduce((sum, count, bar) => sum + count * (bar + 3), 0) / rolls;
}

/**
 * Height in squares of each sampled bar, on the same scale as the exact histogram: a bar whose share
 * of the rolls equals the peak chance fills all `rows`. Capped at `rows` so early noise stays inside.
 */
export function sampledHeights(counts: number[], rows: number): number[] {
	const rolls = counts.reduce((sum, count) => sum + count, 0);
	if (rolls === 0) return counts.map(() => 0);
	return counts.map((count) => Math.min(rows, Math.round((count / rolls / PEAK) * rows)));
}
