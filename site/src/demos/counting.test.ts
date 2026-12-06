import { describe, expect, it } from 'vitest';

import { combinations, countsFor, factorial, fullHouses, permutations, starsAndBars } from './counting';

const isFullHouse = (hand: number[]): boolean => {
	const sizes = new Map<number, number>();
	for (const card of hand) sizes.set(card % 13, (sizes.get(card % 13) ?? 0) + 1);
	return [...sizes.values()].sort().join() === '2,3';
};

/** Every 5-card hand of a 52-card deck, built one card at a time, counting the full houses. */
function bruteForceFullHouses(hand: number[] = [], from = 0): number {
	if (hand.length === 5) return isFullHouse(hand) ? 1 : 0;
	let found = 0;
	for (let card = from; card < 52; card++) found += bruteForceFullHouses([...hand, card], card + 1);
	return found;
}

describe('counting', () => {
	it('computes factorials exactly', () => {
		expect(factorial(5)).toBe(120n);
		expect(factorial(20)).toBe(2432902008176640000n);
	});

	it('counts ordered and unordered picks', () => {
		expect(permutations(5, 3)).toBe(60n);
		expect(combinations(5, 3)).toBe(10n);
		expect(permutations(3, 5)).toBe(0n);
	});

	it('counts 5-card hands', () => {
		expect(combinations(52, 5)).toBe(2598960n);
	});

	it('shares identical items among people', () => {
		expect(starsAndBars(3, 5)).toBe(35n);
		expect(starsAndBars(10, 3)).toBe(66n);
	});

	it('finds 3744 full houses, by formula and by brute force', () => {
		expect(fullHouses()).toBe(3744n);
		expect(bruteForceFullHouses()).toBe(3744);
	});

	it('gives the demo counts', () => {
		expect(countsFor(5, 3)).toEqual({ ordered: 60n, unordered: 10n, shared: 35n });
	});
});
