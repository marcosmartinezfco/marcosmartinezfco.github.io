/** Everything the index lists: posts and courses (one row per course), gathered from the catalog. */
import { getCatalog } from './catalog';
import { type IndexItem, indexRows } from './index-rows';
import { listed } from './site';

export async function loadIndex() {
	const { courses, writing } = await getCatalog();
	const items: IndexItem[] = writing.map((post) => ({
		title: post.data.title,
		kind: 'Writing',
		href: `/writing/${post.id}/`,
		date: post.data.date,
	}));
	for (const course of courses.filter(listed)) {
		items.push({
			title: course.data.title,
			kind: 'Course',
			href: `/courses/${course.id}/`,
			note: `${String(course.lessons.length)} steps`,
		});
	}
	return indexRows(items);
}
