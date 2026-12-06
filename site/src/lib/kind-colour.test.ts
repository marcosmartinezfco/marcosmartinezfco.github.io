import { describe, expect, it } from 'vitest';

import { kindColour } from './kind-colour';

describe('kindColour', () => {
	it('gives each kind its own colour', () => {
		expect(kindColour('writing')).toBe('text-lavender');
		expect(kindColour('course')).toBe('text-mint');
		expect(kindColour('lesson')).toBe('text-peach');
		expect(kindColour('project')).toBe('text-pink');
	});

	it('ignores case, so index rows and course steps agree', () => {
		expect(kindColour('Writing')).toBe(kindColour('writing'));
		expect(kindColour('Project')).toBe(kindColour('project'));
	});

	it('falls back to peach for an unknown kind', () => {
		expect(kindColour('other')).toBe('text-peach');
	});
});
