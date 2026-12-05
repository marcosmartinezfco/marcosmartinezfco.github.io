/** Seeded pseudo-random generator (mulberry32): the same seed always gives the same sequence. */
function mulberry32(seed: number): () => number {
	let state = seed >>> 0;
	return () => {
		state = (state + 0x6d2b79f5) >>> 0;
		let t = state;
		t = Math.imul(t ^ (t >>> 15), t | 1);
		t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
		return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
	};
}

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
