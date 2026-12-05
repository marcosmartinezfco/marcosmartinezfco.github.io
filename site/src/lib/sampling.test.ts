import { describe, expect, it } from 'vitest';

import { addRolls, BARS, emptyCounts, meanTotal, sampledHeights } from './sampling';

/** A fixed sequence of "random" values, repeated. */
const sequence = (values: number[]) => {
	let index = 0;
	return () => values[index++ % values.length] ?? 0;
};

describe('addRolls', () => {
	it('counts one total per roll', () => {
		const counts = addRolls(emptyCounts(), 50, Math.random);
		expect(counts).toHaveLength(BARS);
		expect(counts.reduce((sum, count) => sum + count, 0)).toBe(50);
	});

	it('maps three ones to the first bar and three sixes to the last', () => {
		expect(addRolls(emptyCounts(), 1, sequence([0]))[0]).toBe(1);
		expect(addRolls(emptyCounts(), 1, sequence([0.99]))[BARS - 1]).toBe(1);
	});

	it('leaves the input untouched', () => {
		const counts = emptyCounts();
		addRolls(counts, 5, Math.random);
		expect(counts.every((count) => count === 0)).toBe(true);
	});
});

describe('meanTotal', () => {
	it('is 0 before any roll', () => {
		expect(meanTotal(emptyCounts())).toBe(0);
	});

	it('averages the totals', () => {
		const counts = emptyCounts();
		counts[0] = 1; // total 3
		counts[15] = 1; // total 18
		expect(meanTotal(counts)).toBe(10.5);
	});

	it('settles near 10.5 for many rolls', () => {
		expect(meanTotal(addRolls(emptyCounts(), 20_000, Math.random))).toBeCloseTo(10.5, 0);
	});
});

describe('sampledHeights', () => {
	it('is flat before any roll', () => {
		expect(sampledHeights(emptyCounts(), 14)).toEqual(new Array<number>(BARS).fill(0));
	});

	it('fills the rows when a bar holds the peak share', () => {
		const counts = emptyCounts();
		counts[7] = 27;
		counts[0] = 216 - 27;
		const heights = sampledHeights(counts, 14);
		expect(heights[7]).toBe(14);
		expect(heights[0]).toBe(14); // capped
	});
});
