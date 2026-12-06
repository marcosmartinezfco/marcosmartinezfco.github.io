export interface Test {
	prevalence: number;
	sensitivity: number;
	specificity: number;
}
export type Kind = 'true-positive' | 'false-negative' | 'false-positive' | 'true-negative';

/** Chance of being sick given a positive test (Bayes' rule). */
export function posterior({ prevalence, sensitivity, specificity }: Test): number {
	const positive = prevalence * sensitivity + (1 - prevalence) * (1 - specificity);
	return (prevalence * sensitivity) / positive;
}

/** How many of `population` people fall in each box, rounded to whole people. */
export function groupSizes(test: Test, population: number): Record<Kind, number> {
	const sick = Math.round(population * test.prevalence);
	const truePositive = Math.round(sick * test.sensitivity);
	const falsePositive = Math.round((population - sick) * (1 - test.specificity));
	return {
		'true-positive': truePositive,
		'false-negative': sick - truePositive,
		'false-positive': falsePositive,
		'true-negative': population - sick - falsePositive,
	};
}

/** One kind per person, in the order the dots are drawn: sick first, then healthy. */
export function dotKinds(test: Test, population: number): Kind[] {
	const sizes = groupSizes(test, population);
	const order: Kind[] = ['true-positive', 'false-negative', 'false-positive', 'true-negative'];
	return order.flatMap((kind) => Array.from({ length: sizes[kind] }, () => kind));
}
