import { describe, expect, it } from 'vitest';

import {
	addShuffle,
	couponExpectation,
	emptyTally,
	histogram,
	matchCounts,
	matches,
	rollsToSeeAllFaces,
	shuffledHats,
} from './hats';
import { mulberry32 } from './random';

const average = (values: number[]) => values.reduce((sum, value) => sum + value, 0) / values.length;

describe('hats', () => {
	it('hands back every hat exactly once', () => {
		const hats = shuffledHats(mulberry32(1), 100);
		expect([...hats].sort((a, b) => a - b)).toEqual(Array.from({ length: 100 }, (_, index) => index));
	});

	it('counts the people who got their own hat', () => {
		expect(matches([0, 2, 1, 3])).toBe(2);
	});

	it('has 1 match on average, whether there are 5 hats or 100', () => {
		expect(average(matchCounts(7, 100, 20000))).toBeCloseTo(1, 1);
		expect(average(matchCounts(8, 5, 20000))).toBeCloseTo(1, 1);
	});

	it('has no match about 36.8% of the time', () => {
		const boxes = histogram(matchCounts(9, 100, 20000), 5);
		expect((boxes[0] ?? 0) / 20000).toBeCloseTo(0.368, 1);
	});

	it('puts everything above the last box in it', () => {
		expect(histogram([0, 1, 7, 9], 2)).toEqual([1, 1, 2]);
	});

	it('adds one shuffle at a time to a running tally', () => {
		const random = mulberry32(4);
		let tally = emptyTally;
		for (let step = 1; step <= 3; step++) {
			const next = addShuffle(random, 100, tally);
			expect(next.shuffles).toBe(step);
			expect(next.total).toBe(tally.total + next.latest);
			tally = next;
		}
	});

	it('settles near 1 match per shuffle after many shuffles', () => {
		const random = mulberry32(5);
		let tally = emptyTally;
		for (let step = 0; step < 5000; step++) tally = addShuffle(random, 100, tally);
		expect(tally.total / tally.shuffles).toBeCloseTo(1, 1);
	});

	it('needs 14.7 rolls to see all six faces', () => {
		expect(couponExpectation(6)).toBeCloseTo(14.7);
		const random = mulberry32(3);
		const rolls = Array.from({ length: 20000 }, () => rollsToSeeAllFaces(random, 6));
		expect(average(rolls)).toBeCloseTo(14.7, 0);
	});
});
