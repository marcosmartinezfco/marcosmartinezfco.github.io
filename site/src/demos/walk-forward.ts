import { mulberry32 } from './random';

/** One cross-validation fold: half-open index ranges `[start, end)` of the days used to train and to test. */
export interface Fold {
	train: [number, number];
	test: [number, number];
}

/**
 * Expanding-window walk-forward folds over `days` days. The first block is only training data; each later
 * block is a test block, trained on everything before it except the last `purge` days, whose labels reach into the test block.
 */
export function walkForwardFolds(days: number, folds: number, purge: number): Fold[] {
	const block = Math.floor(days / (folds + 1));
	return Array.from({ length: folds }, (_, index): Fold => {
		const testStart = block * (index + 1);
		return { train: [0, testStart - purge], test: [testStart, testStart + block] };
	});
}

/** Shuffled k-fold: the fold (0 to k-1) each day is assigned to, from a fixed seed. */
export function shuffledAssignment(days: number, folds: number, seed: number): number[] {
	const random = mulberry32(seed);
	const order = Array.from({ length: days }, (_, day) => day);
	for (let index = days - 1; index > 0; index--) {
		const swap = Math.floor(random() * (index + 1));
		[order[index], order[swap]] = [order[swap] ?? 0, order[index] ?? 0];
	}
	const assignment = new Array<number>(days).fill(0);
	order.forEach((day, position) => {
		assignment[day] = position % folds;
	});
	return assignment;
}

/**
 * Training days whose label window (the next `horizon` days) overlaps the label window of a test day:
 * the days within `horizon` of a test day, in the training set.
 */
export function leakedTrainDays(assignment: number[], testFold: number, horizon: number): number {
	const testDays = assignment.flatMap((fold, day) => (fold === testFold ? [day] : []));
	return assignment.filter(
		(fold, day) => fold !== testFold && testDays.some((testDay) => Math.abs(testDay - day) < horizon),
	).length;
}

/** The same count for a walk-forward fold: training days within `horizon` of the first test day or later. */
export function leakedInFold(fold: Fold, horizon: number): number {
	const [start, end] = fold.train;
	let leaked = 0;
	for (let day = start; day < end; day++) {
		if (fold.test[0] - day < horizon) leaked++;
	}
	return leaked;
}
