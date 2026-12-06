import { describe, expect, it } from 'vitest';

import { correlatedCloud, covariance, EXAMPLE, principalAxes } from './pca';

describe('principal axes of a 2 by 2 covariance matrix', () => {
	it('finds eigenvalues (7 ± sqrt 17) / 2 for the worked example', () => {
		const { values } = principalAxes(EXAMPLE);
		expect(values[0]).toBeCloseTo((7 + Math.sqrt(17)) / 2, 12);
		expect(values[1]).toBeCloseTo((7 - Math.sqrt(17)) / 2, 12);
		expect(values[0]).toBeCloseTo(5.5616, 4);
		expect(values[1]).toBeCloseTo(1.4384, 4);
	});

	it('keeps the total variance: eigenvalues add up to the trace', () => {
		const { values } = principalAxes(EXAMPLE);
		expect(values[0] + values[1]).toBeCloseTo(7, 12);
	});

	it('gives the first component 79.5% of the variance and an angle of 37.98 degrees', () => {
		const { values, angle } = principalAxes(EXAMPLE);
		expect(values[0] / 7).toBeCloseTo(0.795, 3);
		expect(angle).toBeCloseTo(37.98, 2);
	});

	it('reads an eigenvector: (A - lambda I) v = 0 along the first axis', () => {
		const { values, angle } = principalAxes(EXAMPLE);
		const v = [Math.cos((angle * Math.PI) / 180), Math.sin((angle * Math.PI) / 180)] as const;
		expect(EXAMPLE.xx * v[0] + EXAMPLE.xy * v[1]).toBeCloseTo(values[0] * v[0], 10);
		expect(EXAMPLE.xy * v[0] + EXAMPLE.yy * v[1]).toBeCloseTo(values[0] * v[1], 10);
	});

	it('draws a cloud whose sample covariance is close to the example', () => {
		const sample = covariance(correlatedCloud(2026, 20000));
		expect(sample.xx).toBeCloseTo(4, 0);
		expect(sample.yy).toBeCloseTo(3, 0);
		expect(sample.xy).toBeCloseTo(2, 0);
	});
});
