import { describe, expect, it } from 'vitest';

import { diceForPointer, diceSumDistribution, rollSum } from './dice';
import { dotResponse } from './dots';
import { scrambleFrame } from './scramble';

describe('dice figure', () => {
	it('gives one die a flat distribution', () => {
		expect(diceSumDistribution(1)).toEqual(Array(6).fill(1 / 6));
	});
	it('peaks two dice at a total of 7 with chance 6/36', () => {
		const two = diceSumDistribution(2);
		expect(two).toHaveLength(11);
		expect(two[5]).toBeCloseTo(6 / 36);
		expect(two.reduce((sum, chance) => sum + chance, 0)).toBeCloseTo(1);
	});
	it('rolls the lowest and highest totals at the ends of the random range', () => {
		expect(rollSum(3, () => 0)).toBe(3);
		expect(rollSum(3, () => 0.999)).toBe(18);
	});
	it('maps the pointer from one die to the most', () => {
		expect(diceForPointer(0, 8)).toBe(1);
		expect(diceForPointer(1, 8)).toBe(8);
		expect(diceForPointer(2, 8)).toBe(8);
	});
});

describe('dot grid', () => {
	it('ignores dots out of reach', () => {
		expect(dotResponse(100, 0, 50)).toEqual({ strength: 0, dx: 0, dy: 0 });
	});
	it('pushes near dots away from the pointer', () => {
		const near = dotResponse(10, 0, 50);
		expect(near.strength).toBeGreaterThan(0.5);
		expect(near.dx).toBeGreaterThan(0);
		expect(near.dy).toBe(0);
	});
});

describe('text scramble', () => {
	it('settles the whole text at the end', () => {
		expect(scrambleFrame('NOW', 1, () => 0)).toBe('NOW');
	});
	it('keeps spaces and settled letters while the rest cycles', () => {
		expect(scrambleFrame('AB CD', 0.4, () => 0)).toBe('AB AA');
	});
});
