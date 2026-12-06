/**
 * The one place pages get courses, lessons and writing from. It checks the cross-file rules on every
 * entry (drafts included), fails the build on any broken rule, then hides drafts in production.
 */
import { readdirSync } from 'node:fs';
import { dirname, resolve } from 'node:path';

import { type CollectionEntry, getCollection } from 'astro:content';

import { checkContent, courseOf } from './content-rules';
import { studyOrder, visibleParts } from './course';

const showDrafts = !import.meta.env.PROD;
const visible = (entry: { data: { status: string } }) => showDrafts || entry.data.status === 'published';

function notebooksOf(entry: CollectionEntry<'lessons'>): string[] {
	if (!entry.filePath) return [];
	const folder = dirname(resolve(entry.filePath));
	return readdirSync(folder)
		.filter((file) => file.endsWith('.ipynb'))
		.sort();
}

let checked: Promise<void> | undefined;

async function checkOnce(): Promise<void> {
	const [courses, lessons, pages] = await Promise.all([
		getCollection('courses'),
		getCollection('lessons'),
		getCollection('lessonPages'),
	]);
	const pageIds = new Set(pages.map((page) => page.id));
	const errors = checkContent(
		courses.map((course) => ({
			id: course.id,
			parts: course.data.parts.map((part) => ({ ...part, interview: part.interview ?? false })),
			moved: course.data.moved ?? {},
		})),
		lessons.map((lesson) => ({
			id: lesson.id,
			kind: lesson.data.kind,
			requires: lesson.data.requires,
			hasPage: pageIds.has(lesson.id),
			notebooks: notebooksOf(lesson),
			draft: lesson.data.status === 'draft',
		})),
		!showDrafts,
	);
	if (errors.length > 0) {
		throw new Error(`Content rules broken:\n- ${errors.join('\n- ')}`);
	}
}

export async function getCatalog() {
	checked ??= checkOnce();
	await checked;

	const visibleCourses = await getCollection('courses', visible);
	const courseIds = new Set(visibleCourses.map((course) => course.id));
	const lessons = (await getCollection('lessons', visible))
		.filter((lesson) => courseIds.has(courseOf(lesson.id)))
		.map((lesson) => ({ ...lesson, notebooks: notebooksOf(lesson) }));
	const lessonIds = new Set(lessons.map((lesson) => lesson.id));
	// A course's parts and lessons in study order, without the ones hidden as drafts.
	const courses = visibleCourses.map((course) => {
		const parts = visibleParts(course.id, course.data.parts, lessonIds);
		return { ...course, parts, lessons: studyOrder(parts) };
	});
	// Where each old lesson URL of a visible course sends the visitor.
	const redirects = courses.flatMap((course) =>
		Object.entries(course.data.moved ?? {}).map(([old, target]) => ({
			course: course.id,
			from: old,
			to: target,
		})),
	);
	const writing = (await getCollection('writing', visible)).sort(
		(a, b) => b.data.date.valueOf() - a.data.date.valueOf(),
	);
	return { courses, lessons, writing, redirects };
}
