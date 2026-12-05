import { describe, expect, it } from 'vitest';

import { rollDice, runningAverage } from './running-average';

describe('running average of die rolls', () => {
	it('gives the same rolls for the same seed', () => {
		expect(rollDice(7, 50)).toEqual(rollDice(7, 50));
	});

	it('only rolls faces one to six', () => {
		expect(rollDice(1, 1000).every((face) => face >= 1 && face <= 6)).toBe(true);
	});

	it('averages the values seen so far', () => {
		expect(runningAverage([2, 4])).toEqual([2, 3]);
	});

	it('settles near 3.5 in the long run', () => {
		const averages = runningAverage(rollDice(42, 20000));
		expect(Math.abs((averages.at(-1) ?? 0) - 3.5)).toBeLessThan(0.05);
	});
});
