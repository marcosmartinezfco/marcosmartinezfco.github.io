import { describe, expect, it } from 'vitest';

import { breakEvenCost, netEquity, simulateStrategy } from './cost-drag';

const strategy = simulateStrategy(3, 4000, 0.04);

describe('cost drag', () => {
	it('earns the gross profit when costs are zero', () => {
		const gross = strategy.gross.reduce((sum, g) => sum + g, 0);
		expect(netEquity(strategy, 0).at(-1)).toBeCloseTo(gross);
	});

	it('ends lower the more it pays', () => {
		const final = (cost: number) => netEquity(strategy, cost).at(-1) ?? 0;
		expect(final(0.0001)).toBeLessThan(final(0));
		expect(final(0.0002)).toBeLessThan(final(0.0001));
	});

	it('breaks even where the net profit is zero', () => {
		expect(netEquity(strategy, breakEvenCost(strategy)).at(-1)).toBeCloseTo(0, 10);
	});

	it('trades about one unit a bar', () => {
		const turnover = strategy.turnover.reduce((sum, t) => sum + t, 0) / strategy.turnover.length;
		expect(Math.abs(turnover - 1)).toBeLessThan(0.05);
	});
});
