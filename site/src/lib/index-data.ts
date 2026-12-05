/** Everything the index lists: posts, courses and their lessons, gathered from the catalog. */
import { getCatalog } from './catalog';
import { type IndexItem, indexRows } from './index-rows';
import { listed } from './site';

export async function loadIndex() {
	const { courses, lessons, writing } = await getCatalog();
	const byId = new Map(lessons.map((entry) => [entry.id, entry]));
	const items: IndexItem[] = writing.map((post) => ({
		title: post.data.title,
		kind: 'Writing',
		href: `/writing/${post.id}/`,
		date: post.data.date,
	}));
	for (const course of courses.filter(listed)) {
		const steps = course.lessons.length;
		items.push({
			title: course.data.title,
			kind: 'Course',
			href: `/courses/${course.id}/`,
			note: `${String(steps)} steps`,
		});
		course.lessons.forEach((id, index) => {
			const lesson = byId.get(id);
			if (!lesson) return;
			items.push({
				title: `${lesson.data.title} — ${course.data.title}`,
				kind: lesson.data.kind === 'project' ? 'Project' : 'Lesson',
				href: `/courses/${id}/`,
				note: `step ${String(index + 1)}/${String(steps)}`,
			});
		});
	}
	return indexRows(items);
}
