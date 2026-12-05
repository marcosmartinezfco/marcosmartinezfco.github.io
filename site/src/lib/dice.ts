/** Maths behind the dice figure: sums of fair dice drift towards a bell curve as dice are added. */

/** Exact probability of each total for `count` fair six-sided dice, from `count` to `6 * count`. */
export function diceSumDistribution(count: number): number[] {
	let distribution = [1];
	for (let die = 0; die < count; die += 1) {
		const next = new Array<number>(distribution.length + 5).fill(0);
		distribution.forEach((chance, total) => {
			for (let face = 0; face < 6; face += 1) next[total + face] = (next[total + face] ?? 0) + chance / 6;
		});
		distribution = next;
	}
	return distribution;
}

/** Total of `count` dice, given a source of uniform numbers in [0, 1). */
export function rollSum(count: number, random: () => number): number {
	let total = 0;
	for (let die = 0; die < count; die += 1) total += Math.floor(random() * 6) + 1;
	return total;
}

/** Number of dice for a pointer at `fraction` (0 to 1) across the figure, from 1 to `most`. */
export const diceForPointer = (fraction: number, most: number): number =>
	Math.min(most, Math.max(1, Math.round(1 + fraction * (most - 1))));
