/**
 * Cross-file rules of the `lesson-format` spec that a schema on one file cannot express.
 * Pure: takes plain data, returns every broken rule as a readable message.
 */

export interface CourseInfo {
	id: string;
	lessons: string[];
}

export interface LessonInfo {
	/** `<course-id>/<lesson-id>` */
	id: string;
	kind: 'lesson' | 'project';
	requires: string[];
	hasPage: boolean;
	notebooks: string[];
}

export function checkContent(courses: CourseInfo[], lessons: LessonInfo[]): string[] {
	const errors: string[] = [];
	const lessonIds = new Set(lessons.map((lesson) => lesson.id));

	for (const course of courses) {
		const listed = new Set(course.lessons);
		for (const lessonId of course.lessons) {
			if (!lessonIds.has(`${course.id}/${lessonId}`)) {
				errors.push(
					`course "${course.id}" lists "${lessonId}", but courses/${course.id}/${lessonId}/lesson.yaml does not exist`,
				);
			}
		}
		for (const lesson of lessons.filter((l) => courseOf(l.id) === course.id)) {
			if (!listed.has(lessonOf(lesson.id))) {
				errors.push(
					`lesson "${lesson.id}" is missing from the lessons list in courses/${course.id}/course.yaml`,
				);
			}
		}
	}

	const courseIds = new Set(courses.map((course) => course.id));
	for (const lesson of lessons) {
		if (!courseIds.has(courseOf(lesson.id))) {
			errors.push(`lesson "${lesson.id}" has no courses/${courseOf(lesson.id)}/course.yaml`);
		}
		if (!lesson.hasPage) {
			errors.push(`lesson "${lesson.id}" has no page.mdx`);
		}
		if (lesson.kind === 'project' && lesson.notebooks.length === 0) {
			errors.push(`project "${lesson.id}" has no notebook (.ipynb)`);
		}
		for (const required of lesson.requires) {
			const target = required.includes('/') ? required : `${courseOf(lesson.id)}/${required}`;
			if (!lessonIds.has(target)) {
				errors.push(`lesson "${lesson.id}" requires "${required}", which does not exist`);
			}
		}
	}
	return errors;
}

export const courseOf = (lessonId: string) => lessonId.split('/')[0];
export const lessonOf = (lessonId: string) => lessonId.split('/')[1];
