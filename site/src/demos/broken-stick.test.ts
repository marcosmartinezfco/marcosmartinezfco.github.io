import { describe, expect, it } from 'vitest';

import { breakSticks, makesTriangle, triangleShare } from './broken-stick';

describe('broken stick', () => {
	it('gives the same breaks for the same seed', () => {
		expect(breakSticks(3, 20)).toEqual(breakSticks(3, 20));
	});

	it('makes a triangle when every piece is shorter than a half', () => {
		expect(makesTriangle([0.3, 0.6])).toBe(true);
		expect(makesTriangle([0.6, 0.3])).toBe(true);
	});

	it('fails when one piece is a half or longer', () => {
		expect(makesTriangle([0.1, 0.2])).toBe(false);
		expect(makesTriangle([0.2, 0.8])).toBe(false);
	});

	it('makes a triangle about a quarter of the time', () => {
		expect(Math.abs(triangleShare(breakSticks(42, 40000)) - 0.25)).toBeLessThan(0.01);
	});
});
