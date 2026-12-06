import { describe, expect, it } from 'vitest';

import { dotKinds, groupSizes, posterior } from './bayes';

const classic = { prevalence: 0.01, sensitivity: 0.99, specificity: 0.99 };

describe('bayes', () => {
	it('gives one half for the 99% test on a 1% disease', () => {
		expect(posterior(classic)).toBeCloseTo(0.5);
	});

	it('gives 1/12 for 1% prevalence, 90% sensitivity and 90% specificity', () => {
		expect(posterior({ prevalence: 0.01, sensitivity: 0.9, specificity: 0.9 })).toBeCloseTo(1 / 12);
	});

	it('rises to 0.99 * 0.5 / (0.99 * 0.5 + 0.01 * 0.5) = 0.99 when half the people are sick', () => {
		expect(posterior({ ...classic, prevalence: 0.5 })).toBeCloseTo(0.99);
	});

	it('splits 10,000 people into 99 / 1 / 99 / 9801', () => {
		expect(groupSizes(classic, 10000)).toEqual({
			'true-positive': 99,
			'false-negative': 1,
			'false-positive': 99,
			'true-negative': 9801,
		});
	});

	it('draws one dot per person', () => {
		expect(dotKinds(classic, 1000)).toHaveLength(1000);
	});
});
