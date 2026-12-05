import { describe, expect, it } from 'vitest';

import { checkContent, type CourseInfo, type LessonInfo } from './content-rules';

const lesson = (id: string, extra: Partial<LessonInfo> = {}): LessonInfo => ({
	id,
	kind: 'lesson',
	requires: [],
	hasPage: true,
	notebooks: [],
	draft: false,
	...extra,
});
const course: CourseInfo = { id: 'quant', lessons: ['odds', 'bayes'] };

describe('checkContent', () => {
	it('accepts a consistent course', () => {
		const lessons = [lesson('quant/odds'), lesson('quant/bayes', { requires: ['odds'] })];
		expect(checkContent([course], lessons)).toEqual([]);
	});

	it('names a listed lesson whose folder does not exist', () => {
		expect(checkContent([course], [lesson('quant/odds')])).toEqual([
			'course "quant" lists "bayes", but courses/quant/bayes/lesson.yaml does not exist',
		]);
	});

	it('names a lesson folder missing from the course list', () => {
		const lessons = [lesson('quant/odds'), lesson('quant/bayes'), lesson('quant/extra')];
		expect(checkContent([course], lessons)).toEqual([
			'lesson "quant/extra" is missing from the parts in courses/quant/course.yaml',
		]);
	});

	it('names an unknown prerequisite, in the same or another course', () => {
		const lessons = [
			lesson('quant/odds', { requires: ['nope'] }),
			lesson('quant/bayes', { requires: ['other/x'] }),
		];
		expect(checkContent([course], lessons)).toEqual([
			'lesson "quant/odds" requires "nope", which does not exist',
			'lesson "quant/bayes" requires "other/x", which does not exist',
		]);
	});

	it('rejects a project without a notebook', () => {
		const lessons = [lesson('quant/odds'), lesson('quant/bayes', { kind: 'project' })];
		expect(checkContent([course], lessons)).toEqual(['project "quant/bayes" has no notebook (.ipynb)']);
	});

	it('rejects a lesson without page.mdx', () => {
		const lessons = [lesson('quant/odds', { hasPage: false }), lesson('quant/bayes')];
		expect(checkContent([course], lessons)).toEqual(['lesson "quant/odds" has no page.mdx']);
	});

	it('names a lesson listed twice', () => {
		const twice: CourseInfo = { id: 'quant', lessons: ['odds', 'bayes', 'odds'] };
		const lessons = [lesson('quant/odds'), lesson('quant/bayes')];
		expect(checkContent([twice], lessons)).toEqual(['course "quant" lists "odds" more than once']);
	});

	it('lets a draft project wait for its notebook', () => {
		const lessons = [lesson('quant/odds'), lesson('quant/bayes', { kind: 'project', draft: true })];
		expect(checkContent([course], lessons)).toEqual([]);
	});
});
