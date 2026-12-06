import { describe, expect, it } from 'vitest';

import { minVarianceWeight, portfolioVariance, portfolioView, VOL_RISKY, VOL_SAFE } from './portfolio';

const RISKY_SAFE = { vol1: VOL_RISKY, vol2: VOL_SAFE, rho: 0.3 };

describe('two-asset portfolio', () => {
	it('puts 2/19 of the money in the risky asset when the correlation is 0.3', () => {
		expect(minVarianceWeight(RISKY_SAFE)).toBeCloseTo(2 / 19, 12);
	});

	it('has a minimum volatility of 9.79% there, below both assets', () => {
		const view = portfolioView(0.3);
		expect(view.volatility).toBeCloseTo(0.0979, 4);
		expect(view.volatility).toBeLessThan(VOL_SAFE);
	});

	it('has zero derivative at the minimum weight', () => {
		const w = minVarianceWeight(RISKY_SAFE);
		const step = 1e-6;
		const slope = portfolioVariance(w + step, RISKY_SAFE) - portfolioVariance(w - step, RISKY_SAFE);
		expect(Math.abs(slope / (2 * step))).toBeLessThan(1e-9);
	});

	it('splits equal assets evenly when they are uncorrelated', () => {
		expect(minVarianceWeight({ vol1: 0.15, vol2: 0.15, rho: 0 })).toBeCloseTo(0.5, 12);
	});

	it('shorts the risky asset once the correlation passes vol2 / vol1', () => {
		expect(minVarianceWeight({ ...RISKY_SAFE, rho: 0.7 })).toBeLessThan(0);
	});
});
