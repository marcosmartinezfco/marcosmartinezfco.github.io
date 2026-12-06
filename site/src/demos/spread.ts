/** A game as the chance of each payout of 1 to 6 pounds. */
export interface Game {
	name: string;
	chances: number[];
}

export const games: Game[] = [
	{ name: 'Fair die', chances: [1 / 6, 1 / 6, 1 / 6, 1 / 6, 1 / 6, 1 / 6] },
	{ name: 'Coin: 1 or 6', chances: [0.5, 0, 0, 0, 0, 0.5] },
];

export const mean = (chances: number[]): number =>
	chances.reduce((sum, chance, index) => sum + chance * (index + 1), 0);

export function variance(chances: number[]): number {
	const centre = mean(chances);
	return chances.reduce((sum, chance, index) => sum + chance * (index + 1 - centre) ** 2, 0);
}
