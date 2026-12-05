/** Pixel art built at build time: the distribution of the sum of three dice, drawn as squares. */

export type Tone = 'solid' | 'dither' | 'mean';

export interface Cell {
	x: number;
	y: number;
	tone: Tone;
}

/** Number of ways to roll each total with `dice` six-sided dice, from the lowest total upwards. */
function waysPerTotal(dice: number): number[] {
	let ways = [1];
	for (let die = 0; die < dice; die += 1) {
		const next = new Array<number>(ways.length + 5).fill(0);
		ways.forEach((count, index) => {
			for (let face = 0; face < 6; face += 1) next[index + face] = (next[index + face] ?? 0) + count;
		});
		ways = next;
	}
	return ways;
}

/**
 * Cells for a histogram of three-dice totals (3 to 18), each bar `barWidth` squares wide and at most
 * `rows` tall. The top two squares of every bar are dithered; the two bars around the mean (10.5)
 * are marked, because that is where the expected value sits.
 */
export function diceHistogram(rows: number, barWidth: number): Cell[] {
	const ways = waysPerTotal(3);
	const tallest = Math.max(...ways);
	const cells: Cell[] = [];
	ways.forEach((count, bar) => {
		const height = Math.max(1, Math.round((count / tallest) * rows));
		const isMean = bar === 7 || bar === 8;
		for (let level = 0; level < height; level += 1) {
			const y = rows - 1 - level;
			for (let column = 0; column < barWidth; column += 1) {
				const x = bar * (barWidth + 1) + column;
				const top = level >= height - 2;
				if (top && !isMean && (x + y) % 2 === 1) continue;
				cells.push({ x, y, tone: isMean ? 'mean' : top ? 'dither' : 'solid' });
			}
		}
	});
	return cells;
}

/** Width in squares of the histogram drawn by `diceHistogram`. */
export const histogramWidth = (barWidth: number): number => 16 * (barWidth + 1) - 1;
