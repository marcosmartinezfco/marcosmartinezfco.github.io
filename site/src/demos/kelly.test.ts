import { describe, expect, it } from 'vitest';

import { coinFlips, combinedSharpe, growthRate, kellyFraction, wealthPath } from './kelly';

describe('Kelly', () => {
	it('bets 20% on a 60% coin at even odds', () => {
		expect(kellyFraction(0.6)).toBeCloseTo(0.2, 12);
	});

	it('bets p - q / b when the win pays b to 1', () => {
		expect(kellyFraction(0.5, 2)).toBeCloseTo(0.25, 12);
	});

	it('grows 2.01% a bet at the Kelly fraction, 1.50% at half and loses at double', () => {
		expect(growthRate(0.6, 0.2)).toBeCloseTo(0.020136, 6);
		expect(growthRate(0.6, 0.1)).toBeCloseTo(0.015042, 6);
		expect(growthRate(0.6, 0.4)).toBeCloseTo(-0.002447, 6);
	});

	it('has zero growth near a bet of 0.39, a little under twice Kelly, for p = 0.6', () => {
		expect(growthRate(0.6, 0.38)).toBeGreaterThan(0);
		expect(growthRate(0.6, 0.39)).toBeCloseTo(0, 3);
		expect(growthRate(0.6, 0.4)).toBeLessThan(0);
	});

	it('has its best growth at the Kelly fraction', () => {
		const grid = Array.from({ length: 99 }, (_, index) => (index + 1) / 100);
		const best = grid.reduce((a, b) => (growthRate(0.6, a) >= growthRate(0.6, b) ? a : b));
		expect(best).toBeCloseTo(0.2, 12);
	});

	it('multiplies wealth by 1 + f on a win and 1 - f on a loss', () => {
		expect(wealthPath([true, false], 0.5)).toEqual([1.5, 0.75]);
	});

	it('ends the plotted run (seed 2026, 200 bets) with 20% ahead of 10%, 40% and 60%', () => {
		const flips = coinFlips(2026, 200, 0.6);
		const [tenth, fifth, twoFifths, sixTenths] = [0.1, 0.2, 0.4, 0.6].map(
			(f) => wealthPath(flips, f).at(-1) ?? 0,
		);
		expect(fifth).toBeGreaterThan(Math.max(tenth ?? 0, twoFifths ?? 0));
		expect(sixTenths).toBeLessThan(1);
	});

	it('grows at the expected rate over many bets', () => {
		const flips = coinFlips(2026, 20000, 0.6);
		const path = wealthPath(flips, 0.2);
		expect(Math.abs(Math.log(path.at(-1) ?? 1) / 20000 - 0.020136)).toBeLessThan(0.006);
	});
});

describe('two signals', () => {
	it('adds the squared Sharpe ratios when the signals are uncorrelated', () => {
		expect(combinedSharpe(1, 1, 0)).toBeCloseTo(Math.SQRT2, 12);
		expect(combinedSharpe(3, 4, 0)).toBeCloseTo(5, 12);
	});

	it('gives 1.15 and 1.03 at correlations 0.5 and 0.9 for two Sharpe-1 signals', () => {
		expect(combinedSharpe(1, 1, 0.5)).toBeCloseTo(1.1547, 4);
		expect(combinedSharpe(1, 1, 0.9)).toBeCloseTo(1.026, 4);
	});
});
