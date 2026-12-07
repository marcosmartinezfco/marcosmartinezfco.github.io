import { readFileSync } from 'node:fs';

import { expect, test } from '@playwright/test';

test('the routine comes before the steps, and part headings show weeks and resources', async ({ page }) => {
	await page.goto('/courses/quant-interviews/');
	const routine = page.locator('[data-routine]');
	const firstStep = page.locator('[data-course-step]').first();
	await expect(routine).toContainText('every day');
	await expect(routine).toContainText('from week 10');
	const [routineBox, stepBox] = await Promise.all([routine.boundingBox(), firstStep.boundingBox()]);
	expect(routineBox?.y).toBeLessThan(stepBox?.y ?? 0);
	await expect(page.locator('[data-part]').first()).toContainText('Week 1');
	await expect(page.locator('[data-resources]').first()).toContainText('Green Book');
});

test('step numbers run across parts, and parts with only drafts stay hidden', async ({ page }) => {
	await page.goto('/courses/quant-interviews/');
	// The hidden part must still exist, or this check would pass for nothing.
	expect(readFileSync('../courses/quant-interviews/course.yaml', 'utf8')).toContain(
		'title: Statistics for traders',
	);
	await expect(page.locator('[data-part]', { hasText: 'Statistics for traders' })).toHaveCount(0);
	const steps = page.locator('[data-course-step]');
	const ids = await steps.evaluateAll((items) => items.map((item) => item.getAttribute('data-course-step')));
	const index = ids.indexOf('quant-interviews/counting');
	await expect(steps.nth(index)).toContainText(String(index + 1).padStart(2, '0'));
});
