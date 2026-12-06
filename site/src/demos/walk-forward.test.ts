import { describe, expect, it } from 'vitest';

import { leakedInFold, leakedTrainDays, shuffledAssignment, walkForwardFolds } from './walk-forward';

describe('walk-forward folds', () => {
	it('puts every test block after its training days', () => {
		for (const fold of walkForwardFolds(60, 5, 5)) {
			expect(fold.train[1]).toBeLessThanOrEqual(fold.test[0]);
		}
	});

	it('cuts the last `purge` days off the training window', () => {
		expect(walkForwardFolds(60, 5, 5)[0]).toEqual({ train: [0, 5], test: [10, 20] });
		expect(walkForwardFolds(60, 5, 0)[0]).toEqual({ train: [0, 10], test: [10, 20] });
	});

	it('leaks nothing with a purge as long as the label horizon, and leaks without one', () => {
		for (const fold of walkForwardFolds(60, 5, 5)) expect(leakedInFold(fold, 5)).toBe(0);
		for (const fold of walkForwardFolds(60, 5, 0)) expect(leakedInFold(fold, 5)).toBe(4);
	});
});

describe('shuffled k-fold', () => {
	it('gives each fold the same number of days', () => {
		const assignment = shuffledAssignment(60, 5, 2026);
		for (let fold = 0; fold < 5; fold++) {
			expect(assignment.filter((value) => value === fold)).toHaveLength(12);
		}
	});

	it('is the same for the same seed', () => {
		expect(shuffledAssignment(30, 5, 1)).toEqual(shuffledAssignment(30, 5, 1));
	});

	it('leaks most of the training set next to a test day when labels span 5 days', () => {
		const leaked = leakedTrainDays(shuffledAssignment(60, 5, 2026), 0, 5);
		expect(leaked).toBeGreaterThan(30);
	});
});
