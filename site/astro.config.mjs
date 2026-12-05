// @ts-check
import mdx from '@astrojs/mdx';
import tailwindcss from '@tailwindcss/vite';
import { defineConfig } from 'astro/config';
import rehypeKatex from 'rehype-katex';
import remarkMath from 'remark-math';

export default defineConfig({
	site: 'https://marcosmartinezfco.github.io',
	output: 'static',
	trailingSlash: 'always',
	markdown: { remarkPlugins: [remarkMath], rehypePlugins: [rehypeKatex] },
	integrations: [mdx()],
	vite: { plugins: [tailwindcss()] },
});
