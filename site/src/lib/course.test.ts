import { describe, expect, it } from 'vitest';

import { neighbours, resolveRequire, studyOrder, visibleParts } from './course';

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

describe('parts', () => {
	const parts = [
		{ title: 'Part 1 · Probability', lessons: ['a', 'b'] },
		{ title: 'Part 2 · Statistics', lessons: ['c', 'd'] },
	];

	it('orders lessons part by part', () => {
		expect(studyOrder(parts)).toEqual(['a', 'b', 'c', 'd']);
	});

	it('keeps visible lessons with their course prefix', () => {
		expect(visibleParts('q', parts, new Set(['q/a', 'q/b', 'q/c', 'q/d']))).toEqual([
			{ title: 'Part 1 · Probability', lessons: ['q/a', 'q/b'] },
			{ title: 'Part 2 · Statistics', lessons: ['q/c', 'q/d'] },
		]);
	});

	it('numbers steps across parts', () => {
		const order = studyOrder(visibleParts('q', parts, new Set(['q/a', 'q/b', 'q/c', 'q/d'])));
		expect(neighbours(order, 'q/c').step).toBe(3);
	});

	it('hides a part whose lessons are all hidden', () => {
		expect(visibleParts('q', parts, new Set(['q/a', 'q/b']))).toEqual([
			{ title: 'Part 1 · Probability', lessons: ['q/a', 'q/b'] },
		]);
	});
});
