import { describe, expect, it } from 'vitest';

import { linePath } from './plot-path';

describe('line path', () => {
	it('puts the first value on the left and the largest at the top', () => {
		const box = { width: 100, height: 50, yMin: 0, yMax: 10 };
		expect(linePath([0, 10, 5], box)).toBe('M0.0,50.0L50.0,0.0L100.0,25.0');
	});
});
