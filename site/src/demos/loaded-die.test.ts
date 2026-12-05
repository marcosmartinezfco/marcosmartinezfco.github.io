import { describe, expect, it } from 'vitest';

import { barHeights, expectedValue, loadedDie } from './loaded-die';

describe('loaded die', () => {
	it('is fair when the six has probability 1/6', () => {
		expect(expectedValue(loadedDie(1 / 6))).toBeCloseTo(3.5);
	});

	it('always sums to one', () => {
		const total = loadedDie(0.5).reduce((sum, p) => sum + p, 0);
		expect(total).toBeCloseTo(1);
	});

	it('scales bars so the likeliest face is full height', () => {
		expect(barHeights([0.1, 0.5])).toEqual([20, 100]);
	});

	it('moves towards six as the six gets likelier', () => {
		expect(expectedValue(loadedDie(0.5))).toBeCloseTo(4.5);
	});
});
