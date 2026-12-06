import { mulberry32 } from './random';

/** Hats 0..n-1 handed back in a random order (Fisher-Yates), from a fixed seed. */
export function shuffledHats(random: () => number, n: number): number[] {
	const hats = Array.from({ length: n }, (_, index) => index);
	for (let index = n - 1; index > 0; index--) {
		const other = Math.floor(random() * (index + 1));
		[hats[index], hats[other]] = [hats[other] ?? 0, hats[index] ?? 0];
	}
	return hats;
}

/** People who got their own hat back. */
export const matches = (hats: number[]): number => hats.filter((hat, person) => hat === person).length;

/** The number of matches in each of `trials` shuffles of `n` hats. */
export function matchCounts(seed: number, n: number, trials: number): number[] {
	const random = mulberry32(seed);
	return Array.from({ length: trials }, () => matches(shuffledHats(random, n)));
}

/** How many shuffles had 0, 1, 2, … `top` matches (the last box also holds anything higher). */
export function histogram(counts: number[], top: number): number[] {
	const boxes = Array.from({ length: top + 1 }, () => 0);
	for (const count of counts) boxes[Math.min(count, top)] = (boxes[Math.min(count, top)] ?? 0) + 1;
	return boxes;
}

/** A running tally of shuffles: how many were drawn and the matches in the latest and in all of them. */
export interface Tally {
	shuffles: number;
	latest: number;
	total: number;
}

export const emptyTally: Tally = { shuffles: 0, latest: 0, total: 0 };

/** Draw one more shuffle of `n` hats and add its matches to the tally. */
export function addShuffle(random: () => number, n: number, tally: Tally): Tally {
	const latest = matches(shuffledHats(random, n));
	return { shuffles: tally.shuffles + 1, latest, total: tally.total + latest };
}

/** Rolls of a fair die until every face has shown, from a fixed seed. */
export function rollsToSeeAllFaces(random: () => number, faces: number): number {
	const seen = new Set<number>();
	let rolls = 0;
	while (seen.size < faces) {
		seen.add(Math.floor(random() * faces));
		rolls++;
	}
	return rolls;
}

/** Exact expected rolls to see every one of `faces` faces: faces × (1 + 1/2 + … + 1/faces). */
export function couponExpectation(faces: number): number {
	let harmonic = 0;
	for (let step = 1; step <= faces; step++) harmonic += 1 / step;
	return faces * harmonic;
}
