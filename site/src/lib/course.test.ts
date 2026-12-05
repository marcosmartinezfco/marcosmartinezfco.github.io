import { describe, expect, it } from 'vitest';

import { neighbours, resolveRequire } from './course';

describe('resolveRequire', () => {
	it('prefixes a same-course lesson with its course', () => {
		expect(resolveRequire('quant', 'probability')).toBe('quant/probability');
	});

	it('keeps a lesson from another course as it is', () => {
		expect(resolveRequire('quant', 'stats/mean')).toBe('stats/mean');
	});
});

describe('neighbours', () => {
	const order = ['c/a', 'c/b', 'c/c'];

	it('finds both neighbours in the middle', () => {
		expect(neighbours(order, 'c/b')).toEqual({ step: 2, previous: 'c/a', next: 'c/c' });
	});

	it('has no previous lesson at the start', () => {
		expect(neighbours(order, 'c/a')).toEqual({ step: 1, previous: undefined, next: 'c/b' });
	});
});
