import { describe, expect, it } from 'vitest';

import { games, mean, variance } from './spread';

describe('spread', () => {
	it('gives both games an average of 3.5', () => {
		for (const game of games) expect(mean(game.chances)).toBeCloseTo(3.5);
	});

	it('gives the die a variance of 35/12', () => {
		expect(variance(games[0]?.chances ?? [])).toBeCloseTo(35 / 12);
	});

	it('gives the 1-or-6 coin a variance of 6.25', () => {
		expect(variance(games[1]?.chances ?? [])).toBeCloseTo(6.25);
	});

	it('equals E[X²] − E[X]² for the die', () => {
		const chances = games[0]?.chances ?? [];
		const secondMoment = chances.reduce((sum, chance, index) => sum + chance * (index + 1) ** 2, 0);
		expect(secondMoment - mean(chances) ** 2).toBeCloseTo(variance(chances));
	});
});
