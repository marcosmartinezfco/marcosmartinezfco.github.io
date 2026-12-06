import type { APIRoute } from 'astro';

import { getCatalog } from '../../../../lib/catalog';
import { redirectPage } from '../../../../lib/redirect';

export async function getStaticPaths() {
	const { redirects } = await getCatalog();
	return redirects.map((move) => ({
		params: { course: move.course, lesson: move.from },
		props: { to: `/courses/${move.course}/${move.to}/` },
	}));
}

export const GET: APIRoute = ({ props, site }) =>
	new Response(redirectPage(props.to as string, String(site).replace(/\/$/, '')), {
		headers: { 'Content-Type': 'text/html; charset=utf-8' },
	});
