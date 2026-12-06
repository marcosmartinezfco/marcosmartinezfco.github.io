export type Pair = [number, number];

/** Events about two dice, each a yes/no question about one pair of faces. */
export const events: Record<string, (pair: Pair) => boolean> = {
	'The sum is 7': ([a, b]) => a + b === 7,
	'The sum is 5 or 6': ([a, b]) => a + b === 5 || a + b === 6,
	'At least one six': ([a, b]) => a === 6 || b === 6,
	'Both dice show a six': ([a, b]) => a === 6 && b === 6,
	'The dice match': ([a, b]) => a === b,
};

/** All 36 equally likely pairs, first die by rows and second die by columns. */
export const pairs: Pair[] = Array.from({ length: 36 }, (_, index): Pair => [
	Math.floor(index / 6) + 1,
	(index % 6) + 1,
]);

/** How many of the 36 pairs make the event true. */
export function countPairs(name: string): number {
	const event = events[name];
	return event ? pairs.filter(event).length : 0;
}
