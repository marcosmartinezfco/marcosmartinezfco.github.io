import { describe, expect, it } from 'vitest';

import { basePoints, fitLine, withMovablePoint } from './regression-fit';

describe('least-squares line', () => {
	it('fits points on a line exactly', () => {
		const fit = fitLine([
			[0, 1],
			[1, 3],
			[2, 5],
		]);
		expect(fit.slope).toBeCloseTo(2, 12);
		expect(fit.intercept).toBeCloseTo(1, 12);
		expect(fit.r2).toBeCloseTo(1, 12);
	});

	it('matches slope = correlation x sy / sx on a small example', () => {
		// x = 1, 2, 3, 4 and y = 2, 1, 4, 3: cov = 1, var x = 5/3, so slope = 0.6.
		const fit = fitLine([
			[1, 2],
			[2, 1],
			[3, 4],
			[4, 3],
		]);
		expect(fit.slope).toBeCloseTo(0.6, 12);
		expect(fit.intercept).toBeCloseTo(1, 12);
		expect(fit.r2).toBeCloseTo(0.36, 12);
	});

	it('is pulled hard by one far-right point', () => {
		const base = basePoints(2026);
		const high = fitLine(withMovablePoint(base, 5.5)).slope;
		const low = fitLine(withMovablePoint(base, -2)).slope;
		expect(high - low).toBeGreaterThan(0.25);
	});
});
