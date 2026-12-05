// @ts-check
import mdx from '@astrojs/mdx';
import tailwindcss from '@tailwindcss/vite';
import { defineConfig } from 'astro/config';

export default defineConfig({
	site: 'https://marcosmartinezfco.github.io',
	output: 'static',
	trailingSlash: 'always',
	integrations: [mdx()],
	vite: { plugins: [tailwindcss()] },
});
