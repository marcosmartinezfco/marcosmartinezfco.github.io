import { glob } from 'astro/loaders';
import { z } from 'astro/zod';
import { defineCollection } from 'astro:content';

const id = z.string().regex(/^[a-z0-9]+(-[a-z0-9]+)*$/, 'ids are lowercase kebab-case');
const status = z.enum(['draft', 'published']);

/** Drop the file name so `quant/expected-value/lesson.yaml` becomes `quant/expected-value`. */
const folderId = ({ entry }: { entry: string }) => entry.split('/').slice(0, -1).join('/');

const courses = defineCollection({
	loader: glob({ pattern: '*/course.yaml', base: '../courses', generateId: folderId }),
	schema: z.object({
		title: z.string(),
		summary: z.string(),
		status,
		parts: z.array(z.object({ title: z.string(), lessons: z.array(id).min(1) })).min(1),
	}),
});

const lessons = defineCollection({
	loader: glob({ pattern: '*/*/lesson.yaml', base: '../courses', generateId: folderId }),
	schema: z.object({
		title: z.string(),
		summary: z.string(),
		kind: z.enum(['lesson', 'project']),
		status,
		requires: z.array(z.string()).default([]),
		youtube: z
			.string()
			.regex(/^[A-Za-z0-9_-]{11}$/, 'a YouTube video id has 11 characters')
			.optional(),
		duration: z
			.string()
			.regex(/^\d+:\d{2}$/, 'duration is m:ss')
			.optional(),
	}),
});

const lessonPages = defineCollection({
	loader: glob({ pattern: '*/*/page.mdx', base: '../courses', generateId: folderId }),
});

const writing = defineCollection({
	loader: glob({ pattern: '*.{md,mdx}', base: '../writing' }),
	schema: z.object({
		title: z.string(),
		date: z.coerce.date(),
		summary: z.string(),
		status,
	}),
});

export const collections = { courses, lessons, lessonPages, writing };
