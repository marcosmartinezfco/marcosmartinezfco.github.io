import { describe, expect, it } from 'vitest';

import {
	cumulative,
	quantile,
	shiftedPValue,
	shiftPositions,
	simulateBacktest,
	summarise,
} from './signal-pitch';

describe('signal pitch summary', () => {
	it('adds up position times return', () => {
		expect(cumulative([1, -1, 0.5], [2, 3, 4])).toEqual([2, -1, 1]);
	});

	it('shifts positions round the end', () => {
		expect(shiftPositions([1, 2, 3, 4], 1)).toEqual([2, 3, 4, 1]);
	});

	it('interpolates quantiles', () => {
		expect(quantile([1, 2, 3, 4, 5], 0.5)).toBe(3);
		expect(quantile([0, 10], 0.25)).toBe(2.5);
	});

	it('keeps the lower band under the upper band', () => {
		const { lower, upper } = summarise(simulateBacktest(2026, 300), 100, 1);
		lower.forEach((value, day) => {
			expect(value).toBeLessThanOrEqual(upper[day] ?? Number.NEGATIVE_INFINITY);
		});
	});

	it('finishes the seeded strategy above the 95% band, because the edge is real', () => {
		const backtest = simulateBacktest(2026, 500);
		const { strategy, upper } = summarise(backtest, 200, 7);
		expect(strategy.at(-1)).toBeGreaterThan(upper.at(-1) ?? Number.POSITIVE_INFINITY);
		expect(shiftedPValue(backtest, 200, 7)).toBeLessThan(0.05);
		expect(shiftedPValue(backtest, 200, 7)).toBeGreaterThanOrEqual(1 / 201);
	});

	it('gives a large p-value to positions that carry no edge', () => {
		const real = simulateBacktest(2026, 500);
		const noEdge = { positions: real.positions, returns: simulateBacktest(99, 500).returns };
		expect(shiftedPValue(noEdge, 200, 7)).toBeGreaterThan(0.05);
	});
});
