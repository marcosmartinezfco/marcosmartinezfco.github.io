import { mulberry32 } from './random';

/** Where `balls` balls land after bouncing left or right at each of `rows` pegs: counts per slot. */
export function dropBalls(seed: number, balls: number, rows: number): number[] {
	const random = mulberry32(seed);
	const counts = Array.from({ length: rows + 1 }, () => 0);
	for (let ball = 0; ball < balls; ball += 1) {
		let slot = 0;
		for (let row = 0; row < rows; row += 1) slot += random() < 0.5 ? 0 : 1;
		counts[slot] = (counts[slot] ?? 0) + 1;
	}
	return counts;
}

/** Chance that a ball lands in slot `k` of `rows` rows: the binomial probability. */
export function binomialChance(rows: number, k: number): number {
	let chance = 1;
	for (let step = 1; step <= k; step += 1) chance *= (rows - k + step) / step;
	return chance / 2 ** rows;
}

/** The normal curve that the slots approach: mean rows/2, variance rows/4, as a chance per slot. */
export function normalChance(rows: number, k: number): number {
	const variance = rows / 4;
	return Math.exp(-((k - rows / 2) ** 2) / (2 * variance)) / Math.sqrt(2 * Math.PI * variance);
}
