/** Everything the editorial lesson page shows, gathered from the real catalog. */
import { dirname, resolve } from 'node:path';

import { getEntry, render } from 'astro:content';

import { getCatalog } from '../../lib/catalog';
import { neighbours, resolveRequire } from '../../lib/course';
import { notebookLinks } from '../../lib/notebooks';

interface Link {
	title: string;
	href: string;
}

export async function loadLesson(lessonId: string, hrefOf: (id: string) => string) {
	const { courses, lessons } = await getCatalog();
	const byId = new Map(lessons.map((entry) => [entry.id, entry]));
	const lesson = byId.get(lessonId);
	const course = courses.find((entry) => lessonId.startsWith(`${entry.id}/`));
	const page = await getEntry('lessonPages', lessonId);
	if (!lesson || !course || !page) throw new Error(`Missing lesson ${lessonId}`);

	const linkTo = (id: string | undefined): Link | undefined => {
		const entry = id ? byId.get(id) : undefined;
		return entry ? { title: entry.data.title, href: hrefOf(entry.id) } : undefined;
	};
	const order = neighbours(course.lessons, lessonId);
	const folder = dirname(resolve(lesson.filePath ?? ''));
	return {
		lesson,
		course,
		Content: (await render(page)).Content,
		step: order.step,
		steps: course.lessons.length,
		builtOn: lesson.data.requires.flatMap((required) => linkTo(resolveRequire(course.id, required)) ?? []),
		previous: linkTo(order.previous),
		next: linkTo(order.next),
		notebooks: lesson.notebooks.map((file) => notebookLinks(folder, lessonId, file)),
	};
}
