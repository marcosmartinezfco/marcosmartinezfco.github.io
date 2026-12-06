import { describe, expect, it } from 'vitest';

import { countPairs, pairs } from './dice-pairs';

describe('dice pairs', () => {
	it('has 36 pairs', () => {
		expect(pairs).toHaveLength(36);
	});

	it('counts each event out of 36', () => {
		expect(countPairs('The sum is 7')).toBe(6);
		expect(countPairs('The sum is 5 or 6')).toBe(9);
		expect(countPairs('At least one six')).toBe(11);
		expect(countPairs('Both dice show a six')).toBe(1);
		expect(countPairs('The dice match')).toBe(6);
	});

	it('adds exclusive events: sum 5 (4 pairs) plus sum 6 (5 pairs)', () => {
		expect(countPairs('The sum is 5 or 6')).toBe(4 + 5);
	});

	it('is 0 for an unknown event', () => {
		expect(countPairs('nothing')).toBe(0);
	});
});
