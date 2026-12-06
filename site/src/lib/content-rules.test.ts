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
const courseOf = (lessons: string[], extra: Partial<CourseInfo> = {}): CourseInfo => ({
	id: 'quant',
	parts: [{ title: 'Part 1', interview: false, lessons }],
	moved: {},
	...extra,
});
const course = courseOf(['odds', 'bayes']);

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
		const twice = courseOf(['odds', 'bayes', 'odds']);
		const lessons = [lesson('quant/odds'), lesson('quant/bayes')];
		expect(checkContent([twice], lessons)).toEqual(['course "quant" lists "odds" more than once']);
	});

	it('lets a draft project wait for its notebook', () => {
		const lessons = [lesson('quant/odds'), lesson('quant/bayes', { kind: 'project', draft: true })];
		expect(checkContent([course], lessons)).toEqual([]);
	});

	it('rejects a published drill without a notebook', () => {
		const lessons = [lesson('quant/odds'), lesson('quant/bayes', { kind: 'drill' })];
		expect(checkContent([course], lessons)).toEqual(['drill "quant/bayes" has no notebook (.ipynb)']);
	});

	it('lets a draft drill, and a guide, go without a notebook', () => {
		const lessons = [
			lesson('quant/odds', { kind: 'guide' }),
			lesson('quant/bayes', { kind: 'drill', draft: true }),
		];
		expect(checkContent([course], lessons)).toEqual([]);
	});
});

describe('interview parts', () => {
	const interview = (lessons: string[]) =>
		courseOf(lessons, { parts: [{ title: 'Ch. 1', interview: true, lessons }] });
	const drill = lesson('quant/bayes', { kind: 'drill', notebooks: ['bayes.ipynb'] });

	it('accepts published lessons without notebooks that close on a published drill', () => {
		expect(checkContent([interview(['odds', 'bayes'])], [lesson('quant/odds'), drill])).toEqual([]);
	});

	it('accepts a part that closes on a published project', () => {
		const project = lesson('quant/bayes', { kind: 'project', notebooks: ['b.ipynb'] });
		expect(checkContent([interview(['odds', 'bayes'])], [lesson('quant/odds'), project])).toEqual([]);
	});

	it('names a part whose last step is not a published drill or project', () => {
		const lessons = [lesson('quant/odds'), lesson('quant/bayes')];
		expect(checkContent([interview(['odds', 'bayes'])], lessons)).toEqual([
			'course "quant" part "Ch. 1" is an interview part with a published lesson, but does not end on a published drill or project',
		]);
	});

	it('names a part whose drill is still a draft', () => {
		const lessons = [lesson('quant/odds'), { ...drill, draft: true }];
		expect(checkContent([interview(['odds', 'bayes'])], lessons)).toHaveLength(1);
	});

	it('lets an interview part with only drafts wait', () => {
		const lessons = [lesson('quant/odds', { draft: true }), { ...drill, draft: true }];
		expect(checkContent([interview(['odds', 'bayes'])], lessons)).toEqual([]);
	});
});

describe('moved lessons', () => {
	const moved = (entries: Record<string, string>) => courseOf(['odds', 'bayes'], { moved: entries });
	const lessons = [lesson('quant/odds'), lesson('quant/bayes')];

	it('accepts a moved lesson whose target is a lesson of the course', () => {
		expect(checkContent([moved({ old: 'bayes' })], lessons)).toEqual([]);
	});

	it('names an old id that is still a lesson folder', () => {
		expect(checkContent([moved({ odds: 'bayes' })], lessons)).toEqual([
			'course "quant" moved "odds" to "bayes", but "odds" is still a lesson folder',
		]);
	});

	it('names a target that does not exist', () => {
		expect(checkContent([moved({ old: 'nope' })], lessons)).toEqual([
			'course "quant" moved "old" to "nope", which is not a lesson of the course',
		]);
	});

	it('names a draft target in production only', () => {
		const draft = [lesson('quant/odds'), lesson('quant/bayes', { draft: true })];
		expect(checkContent([moved({ old: 'bayes' })], draft)).toEqual([]);
		expect(checkContent([moved({ old: 'bayes' })], draft, true)).toEqual([
			'course "quant" moved "old" to "bayes", which is a draft in a production build',
		]);
	});
});
