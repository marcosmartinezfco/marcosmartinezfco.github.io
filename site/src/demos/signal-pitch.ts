import { normalDraw } from './market-model';
import { mulberry32 } from './random';

/** Daily positions and the returns they earn, in percent. Position `t` is set before return `t` happens. */
export interface Backtest {
	positions: number[];
	returns: number[];
}

/** The path of a signal and the paths of the same positions moved to random other days. */
export interface Summary {
	strategy: number[];
	lower: number[];
	upper: number[];
}

const EDGE = 0.15;
const MIN_SHIFT = 20;

/** A backtest whose positions carry a small real edge: the return is `EDGE` times the position plus noise. */
export function simulateBacktest(seed: number, days: number): Backtest {
	const random = mulberry32(seed);
	const signals = Array.from({ length: days }, () => normalDraw(random));
	return {
		positions: signals.map((signal) => Math.max(-1, Math.min(1, signal))),
		returns: signals.map((signal) => EDGE * signal + normalDraw(random)),
	};
}

/** Running total of position times return. */
export function cumulative(positions: number[], returns: number[]): number[] {
	let total = 0;
	return positions.map((position, day) => {
		total += position * (returns[day] ?? 0);
		return total;
	});
}

/** The positions moved `shift` days later, wrapping round, so they keep their pattern but lose their timing. */
export function shiftPositions(positions: number[], shift: number): number[] {
	return positions.map((_, day) => positions[(day + shift) % positions.length] ?? 0);
}

/** The `q` quantile (0 to 1) of the values, by linear interpolation. */
export function quantile(values: number[], q: number): number {
	const sorted = [...values].sort((a, b) => a - b);
	const place = q * (sorted.length - 1);
	const below = Math.floor(place);
	const above = Math.ceil(place);
	return (sorted[below] ?? 0) + ((sorted[above] ?? 0) - (sorted[below] ?? 0)) * (place - below);
}

/** The strategy's path and the 5% to 95% band of `runs` shifted-signal paths, day by day. */
export function summarise({ positions, returns }: Backtest, runs: number, seed: number): Summary {
	const random = mulberry32(seed);
	const days = positions.length;
	const paths = Array.from({ length: runs }, () =>
		cumulative(shiftPositions(positions, MIN_SHIFT + Math.floor(random() * (days - 2 * MIN_SHIFT))), returns),
	);
	const at = (day: number, q: number) =>
		quantile(
			paths.map((path) => path[day] ?? 0),
			q,
		);
	return {
		strategy: cumulative(positions, returns),
		lower: positions.map((_, day) => at(day, 0.05)),
		upper: positions.map((_, day) => at(day, 0.95)),
	};
}

/** Permutation p-value: (k + 1) / (runs + 1), where k shifted-signal paths end at or above the strategy's final total. */
export function shiftedPValue({ positions, returns }: Backtest, runs: number, seed: number): number {
	const random = mulberry32(seed);
	const days = positions.length;
	const final = cumulative(positions, returns).at(-1) ?? 0;
	let beaten = 0;
	for (let run = 0; run < runs; run++) {
		const shift = MIN_SHIFT + Math.floor(random() * (days - 2 * MIN_SHIFT));
		if ((cumulative(shiftPositions(positions, shift), returns).at(-1) ?? 0) >= final) beaten++;
	}
	return (beaten + 1) / (runs + 1);
}
