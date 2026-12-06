/**
 * Cross-file rules of the `lesson-format` spec that a schema on one file cannot express.
 * Pure: takes plain data, returns every broken rule as a readable message.
 */

export interface PartInfo {
	title: string;
	interview: boolean;
	lessons: string[];
}

export interface CourseInfo {
	id: string;
	parts: PartInfo[];
	/** Old lesson id to the lesson that replaced it. */
	moved: Record<string, string>;
}

export interface LessonInfo {
	/** `<course-id>/<lesson-id>` */
	id: string;
	kind: 'lesson' | 'project' | 'drill' | 'guide';
	requires: string[];
	hasPage: boolean;
	notebooks: string[];
	/** Drafts may be unfinished: a draft project can wait for its notebook. */
	draft: boolean;
}

/** The course part of a `<course-id>/<lesson-id>` id. */
export const courseOf = (lessonId: string): string => lessonId.slice(0, lessonId.indexOf('/'));
const lessonOf = (lessonId: string): string => lessonId.slice(lessonId.indexOf('/') + 1);

/** Every broken rule; `production` is a production build, which hides drafts. */
export function checkContent(courses: CourseInfo[], lessons: LessonInfo[], production = false): string[] {
	const lessonIds = new Set(lessons.map((lesson) => lesson.id));
	const courseIds = new Set(courses.map((course) => course.id));
	const byId = new Map(lessons.map((lesson) => [lesson.id, lesson]));
	return [
		...courses.flatMap((course) => checkCourseList(course, lessons, lessonIds)),
		...courses.flatMap((course) => checkInterviewParts(course, byId)),
		...courses.flatMap((course) => checkMoved(course, byId, production)),
		...lessons.flatMap((lesson) => checkLesson(lesson, courseIds, lessonIds)),
	];
}

const allLessons = (course: CourseInfo): string[] => course.parts.flatMap((part) => part.lessons);

function checkCourseList(course: CourseInfo, lessons: LessonInfo[], lessonIds: Set<string>): string[] {
	const listed = new Set(allLessons(course));
	const missingFolders = allLessons(course)
		.filter((lessonId) => !lessonIds.has(`${course.id}/${lessonId}`))
		.map(
			(lessonId) =>
				`course "${course.id}" lists "${lessonId}", but courses/${course.id}/${lessonId}/lesson.yaml does not exist`,
		);
	const unlisted = lessons
		.filter((lesson) => courseOf(lesson.id) === course.id && !listed.has(lessonOf(lesson.id)))
		.map((lesson) => `lesson "${lesson.id}" is missing from the parts in courses/${course.id}/course.yaml`);
	const twice = allLessons(course)
		.filter((lessonId, index) => allLessons(course).indexOf(lessonId) !== index)
		.map((lessonId) => `course "${course.id}" lists "${lessonId}" more than once`);
	return [...missingFolders, ...unlisted, ...twice];
}

/** An interview part with a published lesson ends on a published drill or project. */
function checkInterviewParts(course: CourseInfo, byId: Map<string, LessonInfo>): string[] {
	const published = (lessonId: string) => {
		const found = byId.get(`${course.id}/${lessonId}`);
		return found && !found.draft ? found : undefined;
	};
	return course.parts
		.filter((part) => part.interview && part.lessons.some(published))
		.filter((part) => {
			const closing = published(part.lessons.at(-1) ?? '');
			return closing?.kind !== 'drill' && closing?.kind !== 'project';
		})
		.map(
			(part) =>
				`course "${course.id}" part "${part.title}" is an interview part with a published lesson, but does not end on a published drill or project`,
		);
}

function checkMoved(course: CourseInfo, byId: Map<string, LessonInfo>, production: boolean): string[] {
	return Object.entries(course.moved).flatMap(([old, target]) => {
		const entry = `course "${course.id}" moved "${old}" to "${target}"`;
		const found = byId.get(`${course.id}/${target}`);
		if (byId.has(`${course.id}/${old}`)) return [`${entry}, but "${old}" is still a lesson folder`];
		if (!found) return [`${entry}, which is not a lesson of the course`];
		if (production && found.draft) return [`${entry}, which is a draft in a production build`];
		return [];
	});
}

function checkLesson(lesson: LessonInfo, courseIds: Set<string>, lessonIds: Set<string>): string[] {
	const course = courseOf(lesson.id);
	const errors: string[] = [];
	if (!courseIds.has(course)) errors.push(`lesson "${lesson.id}" has no courses/${course}/course.yaml`);
	if (!lesson.hasPage) errors.push(`lesson "${lesson.id}" has no page.mdx`);
	const needsNotebook = lesson.kind === 'project' || lesson.kind === 'drill';
	if (needsNotebook && !lesson.draft && lesson.notebooks.length === 0) {
		errors.push(`${lesson.kind} "${lesson.id}" has no notebook (.ipynb)`);
	}
	const unknown = lesson.requires.filter(
		(required) => !lessonIds.has(required.includes('/') ? required : `${course}/${required}`),
	);
	return [
		...errors,
		...unknown.map((required) => `lesson "${lesson.id}" requires "${required}", which does not exist`),
	];
}
