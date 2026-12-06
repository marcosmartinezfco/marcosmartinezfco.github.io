import { describe, expect, it } from 'vitest';

import { courseSchema } from './course-schema';

const base = {
	title: 'Quant',
	summary: 'A course.',
	status: 'published',
	parts: [{ title: 'Part 1', lessons: ['odds'] }],
};
const resource = { title: 'Blitzstein', chapters: '1-2', use: 'the proofs' };

describe('courseSchema', () => {
	it('accepts a course with a plan', () => {
		const course = {
			...base,
			routine: [
				{ task: 'Mental maths', minutes: 25, every: 'day' },
				{ task: 'Mock', minutes: 60, every: 'week', from_week: 10 },
			],
			parts: [{ title: 'Part 1', lessons: ['odds'], weeks: [1, 2], resources: [resource], interview: true }],
			moved: { old: 'odds' },
		};
		expect(courseSchema.safeParse(course).success).toBe(true);
	});

	it('accepts a course without a plan', () => {
		expect(courseSchema.safeParse(base).success).toBe(true);
	});

	it.each([
		['weeks of one integer', { weeks: [1] }],
		['weeks that run backwards', { weeks: [4, 2] }],
		['weeks that are not integers', { weeks: [1.5, 2] }],
		['a resource without its use', { resources: [{ title: 'Book', chapters: '1' }] }],
	])('rejects %s', (_name, extra) => {
		const course = { ...base, parts: [{ title: 'Part 1', lessons: ['odds'], ...extra }] };
		expect(courseSchema.safeParse(course).success).toBe(false);
	});

	it.each([
		['task', { minutes: 5, every: 'day' }],
		['minutes', { task: 'x', every: 'day' }],
		['every', { task: 'x', minutes: 5 }],
		['every', { task: 'x', minutes: 5, every: 'month' }],
	])('rejects a routine item with a wrong %s', (_field, item) => {
		expect(courseSchema.safeParse({ ...base, routine: [item] }).success).toBe(false);
	});
});
