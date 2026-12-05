/** Links and repository facts shared by every page. */
export const LINKEDIN_URL = 'https://www.linkedin.com/in/marcosmartinezfco/';
export const GITHUB_URL = 'https://github.com/marcosmartinezfco';
export const REPO = 'marcosmartinezfco/marcosmartinezfco.github.io';

/** The example course only exercises the build checks; it is never listed on the site. */
export const listed = (course: { id: string }): boolean => course.id !== 'example';

/** Split a title so its last word can be set in the pixel face: "Expected value" → "Expected" + "value". */
export function splitTitle(title: string): { lead: string; pixel: string } {
	const words = title.trim().split(/\s+/);
	const pixel = words.pop() ?? '';
	return { lead: words.join(' '), pixel };
}

/** Two-digit step numbers: 2 → "02". */
export const two = (value: number): string => String(value).padStart(2, '0');
