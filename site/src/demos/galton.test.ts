import { describe, expect, it } from 'vitest';

import { binomialChance, dropBalls, normalChance } from './galton';
import { normalTail } from './stats';

describe('galton board', () => {
	it('lands every ball in some slot', () => {
		const counts = dropBalls(2026, 1000, 12);
		expect(counts).toHaveLength(13);
		expect(counts.reduce((a, b) => a + b, 0)).toBe(1000);
	});

	it('gives binomial chances that add up to one', () => {
		const total = Array.from({ length: 13 }, (_, k) => binomialChance(12, k)).reduce((a, b) => a + b, 0);
		expect(total).toBeCloseTo(1, 12);
		expect(binomialChance(12, 6)).toBeCloseTo(924 / 4096, 12);
	});

	it('is close to the normal curve in the middle', () => {
		expect(Math.abs(binomialChance(12, 6) - normalChance(12, 6))).toBeLessThan(0.005);
	});

	it('fills the slots like the binomial when many balls fall', () => {
		const counts = dropBalls(7, 60000, 12);
		expect(Math.abs((counts[6] ?? 0) / 60000 - binomialChance(12, 6))).toBeLessThan(0.01);
	});

	it('puts the dice question near 3.7%: sum of 100 dice above 380 by the continuity-corrected normal', () => {
		const mu = 100 * 3.5;
		const sigma = Math.sqrt(100 * (35 / 12));
		expect(sigma).toBeCloseTo(17.078, 3);
		expect(normalTail(380.5, mu, sigma)).toBeCloseTo(0.037, 3);
		expect(normalTail(380, mu, sigma)).toBeCloseTo(0.0395, 3);
	});
});
