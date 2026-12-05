/** Probabilities of faces 1..6 when the six has probability `pSix` and the rest share what is left. */
export function loadedDie(pSix: number): number[] {
	const other = (1 - pSix) / 5;
	return [other, other, other, other, other, pSix];
}

/** Bar heights in percent, scaled so the likeliest face fills the chart. */
export function barHeights(probabilities: number[]): number[] {
	const tallest = Math.max(...probabilities);
	return probabilities.map((p) => (p / tallest) * 100);
}

export function expectedValue(probabilities: number[]): number {
	return probabilities.reduce((sum, p, index) => sum + p * (index + 1), 0);
}
