import { mulberry32 } from './random';

/** `n` rolls of a fair six-sided die from a fixed seed. */
export function rollDice(seed: number, n: number): number[] {
	const random = mulberry32(seed);
	return Array.from({ length: n }, () => Math.floor(random() * 6) + 1);
}

/** The average of the first 1, 2, … values. */
export function runningAverage(values: number[]): number[] {
	let sum = 0;
	return values.map((value, index) => {
		sum += value;
		return sum / (index + 1);
	});
}
