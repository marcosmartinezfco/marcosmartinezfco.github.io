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
	/** Drafts may be unfinished: a draft project can wait for its notebook. */
	draft: boolean;
}

/** The course part of a `<course-id>/<lesson-id>` id. */
export const courseOf = (lessonId: string): string => lessonId.slice(0, lessonId.indexOf('/'));
const lessonOf = (lessonId: string): string => lessonId.slice(lessonId.indexOf('/') + 1);

export function checkContent(courses: CourseInfo[], lessons: LessonInfo[]): string[] {
	const lessonIds = new Set(lessons.map((lesson) => lesson.id));
	const courseIds = new Set(courses.map((course) => course.id));
	return [
		...courses.flatMap((course) => checkCourseList(course, lessons, lessonIds)),
		...lessons.flatMap((lesson) => checkLesson(lesson, courseIds, lessonIds)),
	];
}

function checkCourseList(course: CourseInfo, lessons: LessonInfo[], lessonIds: Set<string>): string[] {
	const listed = new Set(course.lessons);
	const missingFolders = course.lessons
		.filter((lessonId) => !lessonIds.has(`${course.id}/${lessonId}`))
		.map(
			(lessonId) =>
				`course "${course.id}" lists "${lessonId}", but courses/${course.id}/${lessonId}/lesson.yaml does not exist`,
		);
	const unlisted = lessons
		.filter((lesson) => courseOf(lesson.id) === course.id && !listed.has(lessonOf(lesson.id)))
		.map((lesson) => `lesson "${lesson.id}" is missing from the parts in courses/${course.id}/course.yaml`);
	const twice = course.lessons
		.filter((lessonId, index) => course.lessons.indexOf(lessonId) !== index)
		.map((lessonId) => `course "${course.id}" lists "${lessonId}" more than once`);
	return [...missingFolders, ...unlisted, ...twice];
}

function checkLesson(lesson: LessonInfo, courseIds: Set<string>, lessonIds: Set<string>): string[] {
	const course = courseOf(lesson.id);
	const errors: string[] = [];
	if (!courseIds.has(course)) errors.push(`lesson "${lesson.id}" has no courses/${course}/course.yaml`);
	if (!lesson.hasPage) errors.push(`lesson "${lesson.id}" has no page.mdx`);
	if (lesson.kind === 'project' && !lesson.draft && lesson.notebooks.length === 0) {
		errors.push(`project "${lesson.id}" has no notebook (.ipynb)`);
	}
	const unknown = lesson.requires.filter(
		(required) => !lessonIds.has(required.includes('/') ? required : `${course}/${required}`),
	);
	return [
		...errors,
		...unknown.map((required) => `lesson "${lesson.id}" requires "${required}", which does not exist`),
	];
}
