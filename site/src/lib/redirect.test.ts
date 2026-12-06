import { describe, expect, it } from 'vitest';

import { redirectPage } from './redirect';

describe('redirectPage', () => {
	const html = redirectPage('/courses/quant/story-counting/', 'https://example.org');

	it('sends the browser on at once', () => {
		expect(html).toContain('<meta http-equiv="refresh" content="0; url=/courses/quant/story-counting/">');
	});

	it('names the new page as canonical, so search engines follow it', () => {
		expect(html).toContain('<link rel="canonical" href="https://example.org/courses/quant/story-counting/">');
	});

	it('links to the new page for visitors without refresh', () => {
		expect(html).toContain('<a href="/courses/quant/story-counting/">');
	});
});
