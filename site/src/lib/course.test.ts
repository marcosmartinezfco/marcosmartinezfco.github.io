import { describe, expect, it } from 'vitest';

import {
	every,
	hasVideo,
	neighbours,
	resolveRequire,
	sectionNumbers,
	studyOrder,
	visibleParts,
	weeksLabel,
} from './course';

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

describe('study plan', () => {
	it("keeps a part's weeks, resources and interview mark", () => {
		const resources = [{ title: 'Blitzstein', chapters: '1-2', use: 'the proofs' }];
		const planned = [
			{ title: 'Ch. 1', lessons: ['a'], weeks: [1, 2] as [number, number], resources, interview: true },
		];
		expect(visibleParts('q', planned, new Set(['q/a']))).toEqual([{ ...planned[0], lessons: ['q/a'] }]);
	});

	it('words a range of weeks and a single week', () => {
		expect(weeksLabel([1, 2])).toBe('Weeks 1–2');
		expect(weeksLabel([3, 3])).toBe('Week 3');
	});

	it('words how often a routine item comes and when it starts', () => {
		expect(every({ task: 'Mental maths', minutes: 25, every: 'day' })).toBe('25 min every day');
		expect(every({ task: 'Mock', minutes: 60, every: 'week', from_week: 10 })).toBe(
			'60 min every week, from week 10',
		);
	});
});

describe('sectionNumbers', () => {
	it('numbers routine, steps and try it when the course has a plan', () => {
		expect(sectionNumbers(true)).toEqual({ routine: '01', steps: '02', tryIt: '03' });
	});

	it('starts at steps when the course has no plan', () => {
		expect(sectionNumbers(false)).toMatchObject({ steps: '01', tryIt: '02' });
	});
});

describe('hasVideo', () => {
	it('gives no video slot to a drill', () => {
		expect(hasVideo('drill')).toBe(false);
	});

	it('keeps the video slot for the other kinds', () => {
		expect(['lesson', 'project', 'guide'].every(hasVideo)).toBe(true);
	});
});
