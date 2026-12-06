import { mulberry32 } from './random';

/** States of the "two heads in a row" chain: 0 = no head streak, 1 = last flip was heads, 2 = done. */
export type State = 0 | 1 | 2;

export const DONE: State = 2;

export function nextState(state: State, heads: boolean): State {
	if (state === DONE) return DONE;
	if (!heads) return 0;
	return state === 0 ? 1 : DONE;
}

/** Flips from a fixed seed. */
export function flipSequence(seed: number, n: number): boolean[] {
	const random = mulberry32(seed);
	return Array.from({ length: n }, () => random() < 0.5);
}

/** Flips until the chain is done (two heads in a row), from a fixed seed. */
export function flipsUntilTwoHeads(random: () => number): number {
	let state: State = 0;
	let flips = 0;
	while (state !== DONE) {
		state = nextState(state, random() < 0.5);
		flips++;
	}
	return flips;
}

type Matrix = number[][];

/** Row `col` scaled so its pivot is 1, then subtracted from every other row to clear that column. */
function clearColumn(rows: Matrix, col: number): void {
	const pivotRow = rows[col] ?? [];
	const scaled = pivotRow.map((value) => value / (pivotRow[col] ?? 1));
	rows[col] = scaled;
	rows.forEach((row, index) => {
		if (index === col) return;
		const factor = row[col] ?? 0;
		rows[index] = row.map((value, j) => value - factor * (scaled[j] ?? 0));
	});
}

/**
 * Expected steps to be absorbed from each transient state, given the chances `q` of moving between
 * transient states. Solves (I - Q) x = 1 by Gauss-Jordan elimination (the pivots are never zero for
 * an absorbing chain).
 */
export function expectedSteps(q: number[][]): number[] {
	const rows: Matrix = q.map((row, i) => [...row.map((value, j) => (i === j ? 1 : 0) - value), 1]);
	rows.forEach((_, col) => {
		clearColumn(rows, col);
	});
	return rows.map((row) => row[q.length] ?? 0);
}
