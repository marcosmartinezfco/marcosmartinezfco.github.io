/**
 * The one place pages get courses, lessons and writing from. It checks the cross-file rules on every
 * entry (drafts included), fails the build on any broken rule, then hides drafts in production.
 */
import { readdirSync } from 'node:fs';
import { dirname, resolve } from 'node:path';

import { type CollectionEntry, getCollection } from 'astro:content';

import { checkContent, courseOf } from './content-rules';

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
		courses.map((course) => ({ id: course.id, lessons: course.data.lessons })),
		lessons.map((lesson) => ({
			id: lesson.id,
			kind: lesson.data.kind,
			requires: lesson.data.requires,
			hasPage: pageIds.has(lesson.id),
			notebooks: notebooksOf(lesson),
		})),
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
	// A course's lessons in study order, without the ones hidden as drafts.
	const courses = visibleCourses.map((course) => ({
		...course,
		lessons: course.data.lessons.map((id) => `${course.id}/${id}`).filter((id) => lessonIds.has(id)),
	}));
	const writing = (await getCollection('writing', visible)).sort(
		(a, b) => b.data.date.valueOf() - a.data.date.valueOf(),
	);
	return { courses, lessons, writing };
}
