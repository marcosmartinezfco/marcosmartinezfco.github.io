/** The shape of `course.yaml` (the `lesson-format` spec's Course folder requirement). */
import { z } from 'astro/zod';

export const id = z.string().regex(/^[a-z0-9]+(-[a-z0-9]+)*$/, 'ids are lowercase kebab-case');

const weeks = z
	.tuple([z.number().int(), z.number().int()])
	.refine(([first, last]) => first <= last, 'weeks: the first week is no later than the last');

const resource = z.object({ title: z.string(), chapters: z.string(), use: z.string() });

const part = z.object({
	title: z.string(),
	lessons: z.array(id).min(1),
	weeks: weeks.optional(),
	resources: z.array(resource).optional(),
	interview: z.boolean().optional(),
});

const routineItem = z.object({
	task: z.string(),
	minutes: z.number().int().positive(),
	every: z.enum(['day', 'week']),
	from_week: z.number().int().positive().optional(),
});

export const courseSchema = z.object({
	title: z.string(),
	summary: z.string(),
	status: z.enum(['draft', 'published']),
	parts: z.array(part).min(1),
	routine: z.array(routineItem).optional(),
	moved: z.record(id, id).optional(),
});
